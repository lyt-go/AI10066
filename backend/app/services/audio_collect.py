"""音频采集领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AudioCollectService(BaseModuleService):
    MODULE = "audio_collect"
    ENTITY = "采集任务"
    OPERATION_TERM = "启动采集"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务名称", "采集渠道", "音频数量", "采样率", "采集状态", "负责人", "开始时间", "完成时间"]
    REQUIRED_FIELDS = ["任务名称", "采集渠道", "音频数量"]
    STATUS_ORDER = ["运行中", "已暂停", "已完成", "采集异常"]
    ACTION_RULES = {"启动采集": "运行中", "暂停采集": "已暂停", "重新采集": "运行中"}
    NEGATIVE_ACTIONS = []
