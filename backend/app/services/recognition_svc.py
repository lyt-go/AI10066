"""识别服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RecognitionSvcService(BaseModuleService):
    MODULE = "recognition_svc"
    ENTITY = "识别请求"
    OPERATION_TERM = "重新识别"
    ACTION_HOLD = None
    LIST_FIELDS = ["请求编号", "音频来源", "识别结果", "意图解析", "置信度", "识别耗时", "识别时间", "调用方"]
    REQUIRED_FIELDS = ["请求编号", "音频来源", "识别结果"]
    STATUS_ORDER = ["已完成", "识别失败"]
    ACTION_RULES = {"重新识别": "识别失败", "查看详情": "识别失败", "标记错误": "识别失败"}
    NEGATIVE_ACTIONS = []
