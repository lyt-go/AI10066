"""运营复核领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class OperationReviewService(BaseModuleService):
    MODULE = "operation_review"
    ENTITY = "复核复核记录"
    OPERATION_TERM = "领取复核"
    ACTION_HOLD = None
    LIST_FIELDS = ["复核编号", "识别结果", "复核人", "复核意见", "复核结论", "复核时间", "是否采纳", "是否通知"]
    REQUIRED_FIELDS = ["复核编号", "识别结果", "复核人"]
    STATUS_ORDER = ["待复核", "复核中", "已确认", "已纠正"]
    ACTION_RULES = {"领取复核": "复核中", "确认结果": "已确认", "纠正结果": "已纠正"}
    NEGATIVE_ACTIONS = []
