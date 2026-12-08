"""训练管道领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TrainingPipelineService(BaseModuleService):
    MODULE = "training_pipeline"
    ENTITY = "训练任务"
    OPERATION_TERM = "提交训练"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务名称", "目标模型", "训练数据量", "参数配置", "当前轮次", "训练状态", "提交人", "提交时间"]
    REQUIRED_FIELDS = ["任务名称", "目标模型", "训练数据量"]
    STATUS_ORDER = ["排队中", "运行中", "已完成", "已失败"]
    ACTION_RULES = {"提交训练": "排队中", "取消训练": "排队中", "重新训练": "排队中"}
    NEGATIVE_ACTIONS = []
