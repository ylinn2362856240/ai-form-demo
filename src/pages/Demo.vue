<script setup lang="ts">
import { reactive, watch } from 'vue'
import { parseSpec } from '@/core/parser'
import FormRenderer from '@/components/form/FormRenderer.vue'
import TableRenderer from '@/components/table/TableRenderer.vue'
import { spec } from '@/spec/demoSpec'

// 1. 解析配置
const { form, table } = parseSpec(spec)

// 2. 初始化数据
const formData = reactive<Record<string, any>>({})
const tableData = reactive<any[]>([])

// 简单实现一个“提交”按钮功能，将表单数据压入表格中
const handleSubmit = () => {
  // 深拷贝，防止对象引用导致修改同步
  tableData.push(JSON.parse(JSON.stringify(formData)))
}
</script>

<template>
  <div class="demo-container">
    <h2>第二周：可扩展的表单引擎 Demo</h2>
    
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div class="card-header">
              <span>📝 添加数据 (FormRenderer)</span>
            </div>
          </template>
          <!-- 表单核心：只需传入配置和 model -->
          <FormRenderer :schema="form" :model="formData" />
          
          <div class="actions">
            <el-button type="primary" @click="handleSubmit">添加至表格</el-button>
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
          <!-- 表格核心：只需传入配置和 data -->
          <TableRenderer :columns="table" :data="tableData" />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<style scoped>
.demo-container {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}
.actions {
  margin-top: 20px;
  text-align: right;
}
</style>
