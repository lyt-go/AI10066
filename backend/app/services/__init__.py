"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.command_domain import CommandDomainService
from app.services.intent_define import IntentDefineService
from app.services.audio_collect import AudioCollectService
from app.services.transcription_rule import TranscriptionRuleService
from app.services.annotation_batch import AnnotationBatchService
from app.services.annotation_audit import AnnotationAuditService
from app.services.sample_database import SampleDatabaseService
from app.services.model_version import ModelVersionService
from app.services.training_pipeline import TrainingPipelineService
from app.services.model_eval import ModelEvalService
from app.services.recognition_svc import RecognitionSvcService
from app.services.operation_review import OperationReviewService
from app.services.user_feedback import UserFeedbackService
from app.services.hotword_manager import HotwordManagerService
from app.services.performance_report import PerformanceReportService
from app.services.ab_test import AbTestService
from app.services.notify_service import NotifyServiceService
from app.services.export_service import ExportServiceService
from app.services.data_backup import DataBackupService
from app.services.global_config import GlobalConfigService

SERVICES: dict[str, BaseModuleService] = {
    "command_domain": CommandDomainService(),
    "intent_define": IntentDefineService(),
    "audio_collect": AudioCollectService(),
    "transcription_rule": TranscriptionRuleService(),
    "annotation_batch": AnnotationBatchService(),
    "annotation_audit": AnnotationAuditService(),
    "sample_database": SampleDatabaseService(),
    "model_version": ModelVersionService(),
    "training_pipeline": TrainingPipelineService(),
    "model_eval": ModelEvalService(),
    "recognition_svc": RecognitionSvcService(),
    "operation_review": OperationReviewService(),
    "user_feedback": UserFeedbackService(),
    "hotword_manager": HotwordManagerService(),
    "performance_report": PerformanceReportService(),
    "ab_test": AbTestService(),
    "notify_service": NotifyServiceService(),
    "export_service": ExportServiceService(),
    "data_backup": DataBackupService(),
    "global_config": GlobalConfigService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
