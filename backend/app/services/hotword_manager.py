"""热词管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class HotwordManagerService(BaseModuleService):
    MODULE = "hotword_manager"
    ENTITY = "热词库"
    OPERATION_TERM = "发布生效"
    ACTION_HOLD = None
    LIST_FIELDS = ["词条编号", "热词", "所属领域", "权重等级", "生效时间", "失效时间", "创建人", "启用状态"]
    REQUIRED_FIELDS = ["词条编号", "热词", "所属领域"]
    STATUS_ORDER = ["草稿", "已生效", "已失效"]
    ACTION_RULES = {"发布生效": "已生效", "标记失效": "已失效", "更新权重": "已生效"}
    NEGATIVE_ACTIONS = []
