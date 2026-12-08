"""A/B测试领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AbTestService(BaseModuleService):
    MODULE = "ab_test"
    ENTITY = "测试方案"
    OPERATION_TERM = "启动测试"
    ACTION_HOLD = None
    LIST_FIELDS = ["方案编号", "对照组模型", "实验组模型", "评估指标", "流量比例", "测试状态", "开始时间", "负责人"]
    REQUIRED_FIELDS = ["方案编号", "对照组模型", "实验组模型"]
    STATUS_ORDER = ["准备中", "运行中", "已完成", "已终止"]
    ACTION_RULES = {"启动测试": "运行中", "终止测试": "已完成", "查看结论": "已完成"}
    NEGATIVE_ACTIONS = []
