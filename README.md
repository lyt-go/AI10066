# 智能语音指令识别与训练系统

对语音指令进行自动识别和意图解析，标注员标注语音指令的文本转写和意图标签，训练识别模型后上线语音指令交互服务，经运营复核识别准确性和意图匹配度。

界面使用 Vue 3 + Vite + TypeScript，服务使用 FastAPI（Python）。
两边各自独立启动，前端 dev server 已关掉自动打开页面，启动后按终端打印的地址手工打开。

## 目录结构

```text
.
├── frontend/                 Vue 3 + Vite + TypeScript 前端
│   ├── src/views/WorkbenchView.vue|tsx  全部模块共享工作台
│   ├── src/data/modules.ts              18个业务模块配置
│   ├── src/api/              统一请求封装
│   └── vite.config.ts        dev server 配置（open: false）
├── backend/                  FastAPI（Python） 后端
│   ├── app/routers/resource.py  通用查询/导出/登记/动作接口
│   ├── app/services/<key>.py    每个模块独立领域逻辑
│   ├── app/services/base.py     共享服务骨架
│   └── app/store.py          内存数据仓库与示例数据
├── .gitignore
└── docker-compose.yml
```

## 启动

### 后端

```bash
cd backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
./run.sh
```

健康检查：`curl http://127.0.0.1:8000/api/health`

### 前端

```bash
cd frontend
npm ci
npm run dev
```

前端默认监听 `http://127.0.0.1:5173/`，dev server 不会自动打开浏览器，
需要自己访问。`/api` 由 vite 代理到后端 `http://127.0.0.1:8000`。

## 业务模块

| 模块 | 目录 | 业务对象 | 主要字段 |
| --- | --- | --- | --- |
| 指令领域 | `command_domain` | 领域定义 | 领域编号、领域名称、适用场景 |
| 意图定义 | `intent_define` | 意图模板 | 意图编号、意图名称、所属领域 |
| 音频采集 | `audio_collect` | 采集任务 | 任务名称、采集渠道、音频数量 |
| 转写规则 | `transcription_rule` | 转写规则 | 规则名称、语言、规则类型 |
| 标注批次 | `annotation_batch` | 标注任务 | 批次名称、音频数量、标注指南 |
| 标注审核 | `annotation_audit` | 审核记录 | 审核对象、审核人、合格率 |
| 样本数据库 | `sample_database` | 训练样本 | 样本ID、音频摘要、转写文本 |
| 模型版本 | `model_version` | 模型版本 | 版本号、模型架构、训练样本量 |
| 训练管道 | `training_pipeline` | 训练任务 | 任务名称、目标模型、训练数据量 |
| 模型评估 | `model_eval` | 评估报告 | 评估模型、测试集、识别准确率 |
| 识别服务 | `recognition_svc` | 识别请求 | 请求编号、音频来源、识别结果 |
| 运营复核 | `operation_review` | 复核复核记录 | 复核编号、识别结果、复核人 |
| 用户反馈 | `user_feedback` | 反馈记录 | 记录编号、识别请求、用户纠正 |
| 热词管理 | `hotword_manager` | 热词库 | 词条编号、热词、所属领域 |
| 效果报告 | `performance_report` | 分析报告 | 报告编号、统计周期、领域范围 |
| A/B测试 | `ab_test` | 测试方案 | 方案编号、对照组模型、实验组模型 |
| 通知服务 | `notify_service` | 通知记录 | 通知类型、接收人、通知内容 |
| 导出服务 | `export_service` | 导出任务 | 任务名称、导出内容、数据格式 |
| 数据备份 | `data_backup` | 备份任务 | 任务名称、备份类型、备份范围 |
| 全局配置 | `global_config` | 系统参数 | 参数名称、参数值、参数说明 |

## 约定

- 全部模块共享`frontend/src/views/WorkbenchView.vue|tsx`和一套资源路由。
- 各模块的校验和状态流转位于对应的服务文件中。
- 列表接口统一返回 `{ items, total, page, size }`，动作接口统一返回 `{ ok, message }`。
- 状态流转只允许在 `app/services` 里改，路由层不做业务判断。

## 工作台使用

分类器在本机用带标签的反馈样本构建 TF-IDF 向量，按余弦相似度寻找邻近样本。样本不足或类别分数接近时转人工复核，复核记录会进入后续预测。无需模型密钥。
