/**
 * 自动根据 spec 初始化表单数据
 */
export function initFormData(schema: any[]) {
  const data: Record<string, any> = {}

  schema.forEach(item => {
    // 优先使用 default，如果没有则设为空字符串
    data[item.model] = item.default ?? ''
  })

  return data
}
