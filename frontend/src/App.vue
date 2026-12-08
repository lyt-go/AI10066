<template>
  <div class="app-shell">
    <aside class="app-side">
      <h1 class="app-title">智能语音指令识别与训练系统</h1>
      <nav class="nav-list">
        <RouterLink v-for="item in navItems" :key="item.path" :to="item.path" class="nav-item">
          {{ item.label }}
        </RouterLink>
      </nav>
    </aside>
    <main class="app-main">
      <header class="app-head">
        <span class="head-desc">对语音指令进行自动识别和意图解析，标注员标注语音指令的文本转写和意图标签，训练识别模型后上线语音指令交互服务，经运营复核识别准确性和意图匹配度。</span>
      </header>
      <RouterView :key="$route.path" />
    </main>
  </div>
</template>

<script setup lang="ts">
const navItems = [{ label: "运营概览", path: "/" }, { label: "指令领域", path: "/command_domain" }, { label: "意图定义", path: "/intent_define" }, { label: "音频采集", path: "/audio_collect" }, { label: "转写规则", path: "/transcription_rule" }, { label: "标注批次", path: "/annotation_batch" }, { label: "标注审核", path: "/annotation_audit" }, { label: "样本数据库", path: "/sample_database" }, { label: "模型版本", path: "/model_version" }, { label: "训练管道", path: "/training_pipeline" }, { label: "模型评估", path: "/model_eval" }, { label: "识别服务", path: "/recognition_svc" }, { label: "运营复核", path: "/operation_review" }, { label: "用户反馈", path: "/user_feedback" }, { label: "热词管理", path: "/hotword_manager" }, { label: "效果报告", path: "/performance_report" }, { label: "A/B测试", path: "/ab_test" }, { label: "通知服务", path: "/notify_service" }, { label: "导出服务", path: "/export_service" }, { label: "数据备份", path: "/data_backup" }, { label: "全局配置", path: "/global_config" }]
</script>
