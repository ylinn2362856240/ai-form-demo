<script setup lang="ts">
defineProps({
  label: String,
  modelValue: Number
})

defineEmits(['update:modelValue'])
</script>

<template>
  <el-form-item :label="label">
    <el-input-number
      :model-value="modelValue"
      @update:modelValue="$emit('update:modelValue', $event)"
    />
  </el-form-item>
</template>
