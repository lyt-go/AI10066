// AI AI10066 AI 语音指令识别器 — Vue composable
import { ref, reactive, onUnmounted } from 'vue'

export interface PredictionResult {
  id: number
  text: string
  suggested: string | null
  score: number
  example: string | null
  reviewed: string | null
}

export interface RecentResponse {
  labels: string[]
  items: PredictionResult[]
}

export function useVoice(baseURL = '') {
  const input = ref('')
  const predicting = ref(false)
  const message = ref('')
  const results = ref<PredictionResult[]>([])
  const labels = ref<string[]>([])
  const recentItems = ref<PredictionResult[]>([])

  // Map our backend service to actual triage endpoint
  const apiBase = `${baseURL}/api/voice`

  async function predict(text: string): Promise<PredictionResult> {
    predicting.value = true
    message.value = ''
    try {
      const res = await fetch(`${apiBase}/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      })
      if (!res.ok) {
        const err = await res.json()
        throw new Error(err.detail || '预测失败')
      }
      const data = await res.json()
      results.value.unshift(data)
      return data
    } catch (error) {
      message.value = error instanceof Error ? error.message : '预测失败'
      throw error
    } finally {
      predicting.value = false
    }
  }

  async function loadRecent() {
    try {
      const res = await fetch(`${apiBase}/recent`)
      const data: RecentResponse = await res.json()
      labels.value = data.labels
      recentItems.value = data.items
    } catch (error) {
      message.value = '加载预测记录失败'
    }
  }

  async function review(itemId: number, label: string) {
    message.value = ''
    try {
      const res = await fetch(`${apiBase}/${itemId}/review`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ label }),
      })
      if (!res.ok) {
        const err = await res.json()
        throw new Error(err.detail || '复核失败')
      }
      await loadRecent()
      return await res.json()
    } catch (error) {
      message.value = error instanceof Error ? error.message : '复核失败'
    }
  }

  function clear() {
    input.value = ''
    message.value = ''
  }

  return {
    input,
    predicting,
    message,
    results,
    labels,
    recentItems,
    predict,
    loadRecent,
    review,
    clear,
  }
}
