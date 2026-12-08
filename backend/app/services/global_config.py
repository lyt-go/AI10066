"""全局配置领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class GlobalConfigService(BaseModuleService):
    MODULE = "global_config"
    ENTITY = "系统参数"
    OPERATION_TERM = "应用配置"
    ACTION_HOLD = None
    LIST_FIELDS = ["参数名称", "参数值", "参数说明", "生效范围", "修改人", "修改时间", "版本编号"]
    REQUIRED_FIELDS = ["参数名称", "参数值", "参数说明"]
    STATUS_ORDER = ["已保存", "已生效"]
    ACTION_RULES = {"应用配置": "已生效", "重置默认": "已生效"}
    NEGATIVE_ACTIONS = []
