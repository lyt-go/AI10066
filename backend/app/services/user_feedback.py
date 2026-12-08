"""用户反馈领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class UserFeedbackService(BaseModuleService):
    MODULE = "user_feedback"
    ENTITY = "反馈记录"
    OPERATION_TERM = "采纳反馈"
    ACTION_HOLD = None
    LIST_FIELDS = ["记录编号", "识别请求", "用户纠正", "反馈渠道", "反馈人", "反馈时间", "处理状态", "是否采纳"]
    REQUIRED_FIELDS = ["记录编号", "识别请求", "用户纠正"]
    STATUS_ORDER = ["待处理", "已采纳", "已忽略"]
    ACTION_RULES = {"采纳反馈": "已采纳", "忽略反馈": "已忽略", "标记改进": "待处理"}
    NEGATIVE_ACTIONS = ["忽略反馈"]
