"""数据备份领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DataBackupService(BaseModuleService):
    MODULE = "data_backup"
    ENTITY = "备份任务"
    OPERATION_TERM = "启动备份"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务名称", "备份类型", "备份范围", "数据量", "备份策略", "备份状态", "操作人", "操作时间"]
    REQUIRED_FIELDS = ["任务名称", "备份类型", "备份范围"]
    STATUS_ORDER = ["等待中", "备份中", "已完成", "已恢复"]
    ACTION_RULES = {"启动备份": "备份中", "恢复数据": "已恢复", "清理备份": "已完成"}
    NEGATIVE_ACTIONS = []
