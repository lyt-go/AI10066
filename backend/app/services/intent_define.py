"""意图定义领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class IntentDefineService(BaseModuleService):
    MODULE = "intent_define"
    ENTITY = "意图模板"
    OPERATION_TERM = "启用意图"
    ACTION_HOLD = None
    LIST_FIELDS = ["意图编号", "意图名称", "所属领域", "触发短语", "参数槽位", "回复模板", "创建人", "启用状态"]
    REQUIRED_FIELDS = ["意图编号", "意图名称", "所属领域"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用意图": "已启用", "停用意图": "已停用", "更新模板": "已启用"}
    NEGATIVE_ACTIONS = ["停用意图"]
