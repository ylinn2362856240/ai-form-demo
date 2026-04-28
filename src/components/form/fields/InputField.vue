<script setup lang="ts">
defineProps({
  label: String,
  modelValue: String
})

defineEmits(['update:modelValue'])
</script>

<template>
  <el-form-item :label="label">
    <el-input
      :model-value="modelValue"
      @update:modelValue="$emit('update:modelValue', $event)"
    />
  </el-form-item>
</template>
