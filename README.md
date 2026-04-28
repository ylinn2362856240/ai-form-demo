# AI Form Demo - 配置驱动表单引擎 (第二周演进)

> **从“能跑的 Demo”到“结构化的引擎架构”**
>
> 这是一个基于 Vue 3 + TypeScript + Element Plus 的动态渲染引擎。
> **核心理念**：用一份 JSON 描述文件（Spec），自动驱动出复杂的表单和表格，彻底告别重复手写 `<el-form-item>` 的日子。

---

## 🎯 为什么需要引擎化？

前端开发中，表单和表格占据了大量的开发时间，且代码高度重复。

**传统的开发模式（体力劳动）：**
```vue
<!-- 每次加新页面，都要重写一堆类似的模板 -->
<el-form-item label="姓名">
  <el-input v-model="form.name" />
</el-form-item>
<el-form-item label="年龄">
  <el-input-number v-model="form.age" />
</el-form-item>
```

**本引擎的开发模式（脑力劳动）：**
```ts
// 你只需要维护一份配置
export const spec = {
  form: [
    { type: 'input', label: '姓名', model: 'name' },
    { type: 'number', label: '年龄', model: 'age' },
  ]
}
```
引擎会自动将配置解析并挂载为完整的 Element Plus 组件。

---

## 🏗️ 核心架构：组件映射机制 (Component Map)

本项目在第二周完成了架构的脱胎换骨，其核心是**组件映射机制**。

**我们不再使用臃肿的 `v-if / v-else` 来判断渲染哪个组件：**

```ts
// src/config/componentMap.ts
import InputField from '@/components/form/fields/InputField.vue'
import NumberField from '@/components/form/fields/NumberField.vue'
import SelectField from '@/components/form/fields/SelectField.vue'

// 核心机制：把“字符串类型”映射为“真实的 Vue 组件”
export const componentMap = {
  input: InputField,
  number: NumberField,
  select: SelectField
}
```

而在渲染器 (`FormRenderer.vue`) 中，通过 `<component :is="...">` 动态挂载：
```vue
<component
  :is="resolveComponent(item.type)"
  v-bind="item"
  v-model="model[item.model]"
/>
```

> 💡 **设计意义**：
> 以后你需要支持新的组件（比如日期选择器），**主渲染逻辑完全不用改**。只需要建一个 `DateField.vue`，并在 `componentMap` 里注册一行即可。符合开闭原则（对扩展开放，对修改封闭）。

---

## 📂 项目结构

结构清晰分层，职责明确：

```
src/
├─ config/
│  └─ componentMap.ts       # ⚙️ 核心映射表：类型 -> 组件
├─ core/
│  ├─ parser.ts             # 解析器：负责读取并标准化 Spec
│  └─ renderer.ts           # 调度器：提供 resolveComponent 方法
│
├─ components/
│  ├─ form/
│  │  ├─ FormRenderer.vue   # 表单整体渲染器（容器）
│  │  └─ fields/            # 具体的表单控件（独立文件）
│  │     ├─ InputField.vue
│  │     ├─ NumberField.vue
│  │     └─ SelectField.vue
│  └─ table/
│     └─ TableRenderer.vue  # 表格整体渲染器
│
├─ spec/
│  └─ demoSpec.ts           # 📝 页面描述配置
└─ pages/
   └─ Demo.vue              # 视图层：将配置与渲染器组合
```

---

## 🚀 快速上手

```bash
# 1. 安装依赖（已包含 Element Plus）
npm install

# 2. 启动开发服务器
npm run dev
```

打开 `http://localhost:5173` 即可查看由 Spec 自动生成的表单与表格。

---

## 扩展指南：如何新增一个“开关 (Switch)”组件？

借助目前的架构，新增组件极其简单：

1. **新建组件** `src/components/form/fields/SwitchField.vue`：
   ```vue
   <script setup lang="ts">
   defineProps({ label: String, modelValue: Boolean })
   defineEmits(['update:modelValue'])
   </script>
   <template>
     <el-form-item :label="label">
       <el-switch :model-value="modelValue" @update:modelValue="$emit('update:modelValue', $event)" />
     </el-form-item>
   </template>
   ```
2. **注册组件** 修改 `src/config/componentMap.ts`：
   ```ts
   import SwitchField from '@/components/form/fields/SwitchField.vue'
   export const componentMap = {
     // ...
     switch: SwitchField
   }
   ```
3. **在配置中使用** 修改 `src/spec/demoSpec.ts`：
   ```ts
   { type: 'switch', label: '是否启用', model: 'enabled' }
   ```

**完成！页面上就会自动渲染出开关组件，且数据绑定自动生效。**

---

## 🗺️ 路线图

| 阶段 | 目标 | 状态 |
|------|------|------|
| 第 1 周 | 原生实现：基于配置驱动的基础表单与表格 | ✅ 完成 (main分支) |
| **第 2 周** | **架构升级：引入 Element Plus，实现动态组件映射 (componentMap)，分离渲染器结构** | ✅ **当前进度** |
| 第 3 周 | 加入表单校验（规则配置化）与初探 AI 生成 Spec | 🔲 计划中 |
| 第 4 周 | 封装为可供生产环境复用的标准库 | 🔲 计划中 |

---

## 🛠️ 技术栈

- **Vue 3** + Composition API
- **TypeScript** 
- **Element Plus** (UI 组件底座)
- **Vite** 
