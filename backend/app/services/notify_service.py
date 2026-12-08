"""通知服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class NotifyServiceService(BaseModuleService):
    MODULE = "notify_service"
    ENTITY = "通知记录"
    OPERATION_TERM = "重新发送"
    ACTION_HOLD = None
    LIST_FIELDS = ["通知类型", "接收人", "通知内容", "推送渠道", "发送状态", "发送时间", "是否已读"]
    REQUIRED_FIELDS = ["通知类型", "接收人", "通知内容"]
    STATUS_ORDER = ["待发送", "已发送", "发送失败"]
    ACTION_RULES = {"重新发送": "已发送", "标记已读": "发送失败"}
    NEGATIVE_ACTIONS = []
