"""导出服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ExportServiceService(BaseModuleService):
    MODULE = "export_service"
    ENTITY = "导出任务"
    OPERATION_TERM = "提交导出"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务名称", "导出内容", "数据格式", "筛选条件", "任务状态", "文件大小", "创建人", "创建时间"]
    REQUIRED_FIELDS = ["任务名称", "导出内容", "数据格式"]
    STATUS_ORDER = ["排队中", "导出中", "已完成", "导出失败"]
    ACTION_RULES = {"提交导出": "排队中", "下载文件": "已完成", "重新导出": "排队中"}
    NEGATIVE_ACTIONS = []
