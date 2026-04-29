<script setup lang="ts">
import { ref, reactive } from 'vue'
import { parseSpec } from '@/core/parser'
import { initFormData } from '@/core/initFormData'
import { generateSpecByText } from '@/core/aiGenerator'
import FormRenderer from '@/components/form/FormRenderer.vue'
import TableRenderer from '@/components/table/TableRenderer.vue'
import { spec as initialSpec } from '@/spec/demoSpec'
import { ElMessage } from 'element-plus'

// 1. 响应式 Spec
const currentSpec = ref(initialSpec)
// 由于 parseSpec 只是简单的解构，我们这里用 computed 或者直接在 generate 时处理
const form = ref(parseSpec(currentSpec.value).form)
const table = ref(parseSpec(currentSpec.value).table)

// 2. 初始化数据（使用 initFormData）
const formData = ref(initFormData(form.value))
const tableData = reactive<any[]>([])

// 3. AI 生成逻辑
const aiInput = ref('')
const isAiLoading = ref(false)
const handleAiGenerate = () => {
  if (!aiInput.value.trim()) return
  
  isAiLoading.value = true
  // 模拟 AI 思考过程
  setTimeout(() => {
    const newSpec = generateSpecByText(aiInput.value)
    // 更新当前 Spec 和解析出的 schema
    const parsed = parseSpec(newSpec)
    form.value = parsed.form
    // 如果 AI 返回了表格配置就更新，否则保留原样
    if (parsed.table && parsed.table.length > 0) {
      table.value = parsed.table
    }
    
    // 重新初始化数据
    formData.value = initFormData(form.value)
    isAiLoading.value = false
    ElMessage.success('Spec 已根据描述更新')
  }, 800)
}

// 4. 表单引用与提交校验
const formRendererRef = ref()
const handleSubmit = async () => {
  if (!formRendererRef.value) return
  
  try {
    // 调用子组件暴露的校验方法
    await formRendererRef.value.validate()
    
    // 校验通过
    tableData.push(JSON.parse(JSON.stringify(formData.value)))
    ElMessage.success('添加成功')
    
    // 重置表单为初始值
    formData.value = initFormData(form.value)
  } catch (error) {
    ElMessage.error('请完善表单信息')
  }
}
</script>

<template>
  <div class="demo-container">
    <div class="header-section">
      <h2>第3周：AI 驱动的配置化表单</h2>
      <p class="subtitle">校验配置化 | 自动初始化 | AI 接入感</p>
    </div>

    <!-- AI 助手入口 -->
    <el-card class="ai-card" shadow="never">
      <div class="ai-input-wrap">
        <el-input 
          v-model="aiInput" 
          placeholder="试试输入：生成一个用户信息表单..." 
          @keyup.enter="handleAiGenerate"
        >
          <template #prefix>✨</template>
        </el-input>
        <el-button 
          type="primary" 
          :loading="isAiLoading"
          @click="handleAiGenerate"
        >
          AI 生成 Spec
        </el-button>
      </div>
    </el-card>
    
    <el-row :gutter="20" class="main-content">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>📝 动态表单 (FormRenderer)</span>
            </div>
          </template>
          <!-- 表单核心：传入 schema, model, 并获取 ref -->
          <FormRenderer 
            ref="formRendererRef"
            :schema="form" 
            :model="formData" 
          />
          
          <div class="actions">
            <el-button type="primary" @click="handleSubmit">校验并提交</el-button>
          </div>
        </el-card>
      </el-col>

      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>📊 数据列表 (TableRenderer)</span>
            </div>
          </template>
          <TableRenderer :columns="table" :data="tableData" />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<style scoped>
.demo-container {
  padding: 40px 20px;
  max-width: 1200px;
  margin: 0 auto;
  background-color: #f8fafc;
  min-height: 100vh;
}

.header-section {
  margin-bottom: 30px;
  text-align: center;
}

.header-section h2 {
  font-size: 28px;
  color: #1e293b;
  margin-bottom: 8px;
}

.subtitle {
  color: #64748b;
  font-size: 16px;
}

.ai-card {
  margin-bottom: 30px;
  border: 1px dashed #3b82f6;
  background-color: #eff6ff;
}

.ai-input-wrap {
  display: flex;
  gap: 12px;
}

.main-content {
  margin-top: 20px;
}

.card-header {
  font-weight: 600;
  color: #334155;
}

.actions {
  margin-top: 24px;
  padding-top: 16px;
  border-top: 1px solid #f1f5f9;
  text-align: right;
}
</style>
