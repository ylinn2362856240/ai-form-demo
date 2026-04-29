# AI Form Demo - 配置驱动表单引擎 (第三周演进)

> **从“结构化的引擎架构”到“智能化与数据闭环”**
>
> 这是一个基于 Vue 3 + TypeScript + Element Plus 的动态渲染引擎。
> **核心理念**：用一份 JSON 描述文件（Spec），自动驱动出复杂的表单和表格。
> **最新进展**：引入了校验规则配置化、自动化数据流（`initFormData`），以及**智能 AI 助手原型**，只需一句话即可动态构建出专属的业务表单！

---

## ✨ 第三周全新特性

### 1. 🤖 智能 AI 生成 (AI-Powered Spec)
无需手动编写 JSON，直接输入自然语言指令（如：“生成一个包含商品名称、价格和库存的表单”），内置的智能引擎（`aiGenerator`）会自动解析意图、匹配场景，并实时构建出对应的表单与表格 UI。

### 2. 🛡️ 校验逻辑配置化 (Rule-Driven Validation)
彻底告别繁琐的 `v-model` 校验代码绑定。如今你只需在 Spec 中声明规则：
```ts
{
  type: 'input',
  label: '姓名',
  model: 'name',
  rules: [{ required: true, message: '请输入姓名', trigger: 'blur' }] // 校验被提取到配置层
}
```
引擎 (`FormRenderer`) 会自动将其挂载到 Element Plus 的底层校验体系中。

### 3. 🔄 自动化数据流 (Automatic Data Initialization)
新增 `initFormData` 核心逻辑。当页面加载或 AI 切换表单结构时，系统会基于 Spec 中的 `default` 字段自动完成响应式数据 (`formData`) 的初始化，实现**真正的配置驱动数据**闭环。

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

---

## 🏗️ 核心架构：组件映射机制 (Component Map)

本项目底层的核心是**组件映射机制**。我们不再使用臃肿的 `v-if / v-else` 来判断渲染哪个组件：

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

而在渲染器 (`FormRenderer.vue`) 中，统一使用 `<el-form-item>` 包裹并通过 `<component :is="...">` 动态挂载，同时实现 UI 与校验的绑定。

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
│  ├─ aiGenerator.ts        # 🤖 AI 智能生成引擎（文本 -> Spec）
│  ├─ initFormData.ts       # 🔄 数据流初始化工具
│  ├─ useFormRules.ts       # 🛡️ 校验规则解析工具
│  ├─ parser.ts             # 🛠️ 解析器：负责读取并标准化 Spec
│  └─ renderer.ts           # 🛠️ 调度器：提供 resolveComponent 方法
│
├─ components/
│  ├─ form/
│  │  ├─ FormRenderer.vue   # 表单整体渲染器（容器，负责布局与校验）
│  │  └─ fields/            # 具体的表单控件（独立文件，无需自带 el-form-item）
│  │     ├─ InputField.vue
│  │     ├─ NumberField.vue
│  │     └─ SelectField.vue
│  └─ table/
│     └─ TableRenderer.vue  # 表格整体渲染器
│
├─ spec/
│  └─ demoSpec.ts           # 📝 页面描述配置
└─ pages/
   └─ Demo.vue              # 视图层：集成 AI 助手与渲染器
```

---

## 🚀 快速上手

```bash
# 1. 安装依赖（已包含 Element Plus）
npm install

# 2. 启动开发服务器
npm run dev
```

打开 `http://localhost:5173`，在顶部的 AI 助手输入框中输入“生成商品登记表”，体验一键生成引擎的魅力！

---

## 扩展指南：如何新增一个“开关 (Switch)”组件？

借助目前的架构，新增组件极其简单（注意：子组件内不需要写 `<el-form-item>`）：

1. **新建组件** `src/components/form/fields/SwitchField.vue`：
   ```vue
   <script setup lang="ts">
   defineProps({ modelValue: Boolean })
   defineEmits(['update:modelValue'])
   </script>
   
   <template>
     <el-switch 
       :model-value="modelValue" 
       @update:modelValue="$emit('update:modelValue', $event)" 
     />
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
   { type: 'switch', label: '是否启用', model: 'enabled', default: true }
   ```

**完成！页面上就会自动渲染出带有完整校验、默认值和正确布局的开关组件。**

---

## 🗺️ 路线图

| 阶段 | 目标 | 状态 |
|------|------|------|
| 第 1 周 | 原生实现：基于配置驱动的基础表单与表格 | ✅ 完成 |
| 第 2 周 | 架构升级：引入 Element Plus，实现动态组件映射 (componentMap)，分离渲染器结构 | ✅ 完成 |
| **第 3 周** | **智能化与闭环：加入表单校验配置化、数据流自动化，以及智能 AI 生成 Spec 原型** | ✅ **当前进度** |
| 第 4 周 | 封装为可供生产环境复用的标准库及 API 真实对接 | 🔲 计划中 |

---

## 🛠️ 技术栈

- **Vue 3** + Composition API
- **TypeScript** 
- **Element Plus** (UI 组件底座)
- **Vite**
