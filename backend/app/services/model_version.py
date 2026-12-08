"""模型版本领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ModelVersionService(BaseModuleService):
    MODULE = "model_version"
    ENTITY = "模型版本"
    OPERATION_TERM = "注册版本"
    ACTION_HOLD = None
    LIST_FIELDS = ["版本号", "模型架构", "训练样本量", "识别准确率", "模型大小", "训练人", "注册时间", "在线状态"]
    REQUIRED_FIELDS = ["版本号", "模型架构", "训练样本量"]
    STATUS_ORDER = ["训练中", "已注册", "已评估", "已下线"]
    ACTION_RULES = {"注册版本": "已注册", "启动评估": "已评估", "下线版本": "已下线"}
    NEGATIVE_ACTIONS = ["下线版本"]
