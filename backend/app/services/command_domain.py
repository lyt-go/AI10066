"""指令领域领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class CommandDomainService(BaseModuleService):
    MODULE = "command_domain"
    ENTITY = "领域定义"
    OPERATION_TERM = "启用领域"
    ACTION_HOLD = None
    LIST_FIELDS = ["领域编号", "领域名称", "适用场景", "覆盖意图数", "语音提示", "回复话术", "创建人", "启用状态"]
    REQUIRED_FIELDS = ["领域编号", "领域名称", "适用场景"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用领域": "已启用", "停用领域": "已停用", "更新话术": "已启用"}
    NEGATIVE_ACTIONS = ["停用领域"]
