"""效果报告领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PerformanceReportService(BaseModuleService):
    MODULE = "performance_report"
    ENTITY = "分析报告"
    OPERATION_TERM = "生成报告"
    ACTION_HOLD = None
    LIST_FIELDS = ["报告编号", "统计周期", "领域范围", "识别率", "意图匹配率", "用户满意度", "瓶颈分析", "生成时间", "报告状态"]
    REQUIRED_FIELDS = ["报告编号", "统计周期", "领域范围"]
    STATUS_ORDER = ["生成中", "已生成", "已发布", "已归档"]
    ACTION_RULES = {"生成报告": "生成中", "发布报告": "已发布", "导出": "生成中"}
    NEGATIVE_ACTIONS = []
