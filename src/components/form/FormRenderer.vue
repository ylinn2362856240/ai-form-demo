<script setup lang="ts">
import { resolveComponent } from '@/core/renderer'

defineProps({
  schema: {
    type: Array as () => any[],
    default: () => []
  },
  model: {
    type: Object as () => Record<string, any>,
    default: () => ({})
  }
})
</script>

<template>
  <!-- 动态组件渲染容器 -->
  <el-form :model="model" label-width="100px">
    <template v-for="item in schema" :key="item.model">
      <!-- 核心：通过 componentMap 决定渲染哪个组件 -->
      <component
        :is="resolveComponent(item.type)"
        v-bind="item"
        v-model="model[item.model]"
      />
    </template>
  </el-form>
</template>
