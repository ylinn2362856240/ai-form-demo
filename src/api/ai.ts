/**
 * 后端 AI 生成接口对接
 */
export async function generateByAI(text: string) {
  try {
    const response = await fetch('http://localhost:8000/generate', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ text })
    })

    if (!response.ok) {
      throw new Error('网络请求失败')
    }

    const resData = await response.json()
    
    if (resData.success) {
      return resData.data
    } else {
      throw new Error(resData.message || '生成失败')
    }
  } catch (error) {
    console.error('AI API Error:', error)
    throw error
  }
}
