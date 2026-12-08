"""Local TF-IDF 语音指令识别器 with abstention and reviewed examples for AI10066."""
from collections import Counter
from contextlib import closing
from math import log, sqrt
import os
from pathlib import Path
import re
import sqlite3

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/voice", tags=["语音指令识别器"])
SAMPLES = {
    "播放音乐": [
        "播放周杰伦的晴天",
        "放一首轻音乐",
        "来点摇滚乐",
        "播放我的收藏歌单",
        "下一首"
    ],
    "查询日程": [
        "今天有什么安排",
        "明天会下雨吗",
        "深圳未来一周日程计划",
        "北京的温度是多少",
        "上海今天空气质量如何"
    ],
    "设定闹钟": [
        "帮我设一个明天早上7点的闹钟",
        "定一个30分钟的计时器",
        "提醒我下午3点开会",
        "设置每周一上午9点的重复闹钟"
    ],
    "导航路线": [
        "导航到最近的加油站",
        "去天安门广场怎么走",
        "搜索附近的餐厅",
        "回家",
        "到公司最快路线"
    ],
    "发送消息": [
        "给妈妈发消息说我晚上回家吃饭",
        "发微信给老板会议推迟了",
        "回复小明的消息说好的",
        "发短信给13800138000说我在路上"
    ]
}

class Input(BaseModel):
    text: str = Field(min_length=2, max_length=1500, pattern=r"\S")

class Review(BaseModel):
    label: str

def connect():
    path = Path(os.environ.get("VOICE_DB", "runtime/voice.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute(
        "CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, text TEXT NOT NULL, suggested TEXT, score REAL, example TEXT, reviewed TEXT)"
    )
    return db

def tokens(text):
    chunks = re.findall(r"[\u3400-\u9fff]+|[a-z0-9]+", text.lower())
    return Counter(
        token
        for chunk in chunks
        for token in (
            [chunk]
            if chunk.isascii() or len(chunk) == 1
            else [chunk[i : i + 2] for i in range(len(chunk) - 1)]
        )
    )

def classify(text, examples):
    documents = [tokens(sample) for _, sample in examples]
    frequency = Counter(term for doc in documents for term in doc)

    def vector(counts):
        return {
            t: (1 + log(n)) * (1 + log((1 + len(documents)) / (1 + frequency[t])))
            for t, n in counts.items()
        }

    query = vector(tokens(text))
    query_norm = sqrt(sum(v * v for v in query.values()))
    scores = {}
    for (label, sample), doc in zip(examples, documents):
        vec = vector(doc)
        denom = query_norm * sqrt(sum(v * v for v in vec.values()))
        sim = sum(v * vec.get(t, 0) for t, v in query.items()) / denom if denom else 0
        if label not in scores or sim > scores[label][0]:
            scores[label] = (sim, sample)
    ranked = sorted(scores, key=lambda label: scores[label][0], reverse=True)
    best = ranked[0]
    score, sample = scores[best]
    runner_up = scores[ranked[1]][0] if len(ranked) > 1 else 0.0
    certain = score >= 0.18 and score - runner_up >= 0.055
    return (best if certain else None, round(score, 4), sample if score else None)

@router.post("/predict")
def predict(item: Input):
    text = item.text.strip()
    if len(text) < 2:
        raise HTTPException(422, "请至少输入两个字符")
    with closing(connect()) as db, db:
        base = [(k, s) for k, samples in SAMPLES.items() for s in samples]
        corpus = {sample: label for label, sample in base}
        for row in db.execute(
            "SELECT text,reviewed FROM records WHERE reviewed IS NOT NULL ORDER BY id"
        ):
            corpus[row["text"]] = row["reviewed"]
        label, score, source = classify(text, [(k, s) for s, k in corpus.items()])
        cursor = db.execute(
            "INSERT INTO records(text,suggested,score,example) VALUES(?,?,?,?)",
            (text, label, score, source),
        )
        return dict(
            id=cursor.lastrowid,
            text=text,
            suggested=label,
            score=score,
            example=source,
            reviewed=None,
        )

@router.get("/recent")
def recent():
    with closing(connect()) as db:
        return {
            "labels": list(SAMPLES),
            "items": [
                dict(r)
                for r in db.execute("SELECT * FROM records ORDER BY id DESC LIMIT 25")
            ],
        }

@router.post("/{item_id}/review")
def review(item_id: int, item: Review):
    if item.label not in SAMPLES:
        raise HTTPException(422, "未知标签")
    with closing(connect()) as db, db:
        if not db.execute(
            "UPDATE records SET reviewed=? WHERE id=?", (item.label, item_id)
        ).rowcount:
            raise HTTPException(404, "记录不存在")
        return dict(id=item_id, reviewed=item.label)
