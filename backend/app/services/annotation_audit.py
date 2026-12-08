"""标注审核领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AnnotationAuditService(BaseModuleService):
    MODULE = "annotation_audit"
    ENTITY = "审核记录"
    OPERATION_TERM = "通过审核"
    ACTION_HOLD = None
    LIST_FIELDS = ["审核对象", "审核人", "合格率", "问题类型", "审核意见", "审核结果", "审核时间", "关联批次"]
    REQUIRED_FIELDS = ["审核对象", "审核人", "合格率"]
    STATUS_ORDER = ["待审核", "已通过", "已驳回"]
    ACTION_RULES = {"通过审核": "已通过", "驳回重标": "已驳回", "申请复审": "待审核"}
    NEGATIVE_ACTIONS = ["驳回重标"]
