# ai-form-demo

> **用配置生成前端页面的最小可行 Demo**
>
> 你只需要写一份「描述」，表单和表格就自动渲染出来——不需要手写重复的 template。

---

## 为什么做这个？

前端开发中有一类工作高度重复：

```vue
<!-- 每个项目都在重复写这些 -->
<el-form-item label="姓名">
  <el-input v-model="form.name" />
</el-form-item>
<el-form-item label="年龄">
  <el-input-number v-model="form.age" />
</el-form-item>
<!-- ... 还有 20 个字段 -->
```

字段越多、项目越多，就一直在复制粘贴。**这个项目的目标是用「配置」替代这些重复代码**。

---

## 核心思想：Spec 驱动

只需在 `src/core/spec.ts` 里写一份配置（Spec），页面就自动生成：

```ts
export const demoSpec = {
  title: '员工信息管理',

  // 描述表单有哪些字段
  form: [
    { field: 'name',   label: '姓名', type: 'input',  required: true },
    { field: 'age',    label: '年龄', type: 'number', min: 18, max: 65 },
    { field: 'dept',   label: '部门', type: 'select', options: [...] },
    { field: 'remark', label: '备注', type: 'textarea' },
  ],

  // 描述表格有哪些列
  table: [
    { field: 'name', label: '姓名', width: 120 },
    { field: 'age',  label: '年龄', width: 80, align: 'center' },
    { field: 'dept', label: '部门' },
  ],
}
```

**改这个文件 → 表单和表格自动跟着变，不需要碰其他任何文件。**

---

## 快速上手

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

打开 http://localhost:5173 即可看到 Demo 页面。

---

## 项目结构

```
src/
├─ core/
│   ├─ types.ts       # Spec 的 TypeScript 类型定义（FieldType、FormField、TableColumn...）
│   ├─ spec.ts        # ⭐ 配置入口，改这里页面就变
│   └─ validator.ts   # 校验引擎（必填、number 范围等）
│
├─ components/
│   ├─ SpecForm.vue   # 读取 spec.form，自动渲染表单
│   └─ SpecTable.vue  # 读取 spec.table，自动渲染表格
│
├─ pages/
│   └─ DemoPage.vue   # 主页面，把三者串起来
│
└─ style.css          # 全局设计系统（CSS Variables + 深色模式）
```

---

## 当前支持的字段类型

| type | 说明 | 额外配置 |
|------|------|---------|
| `input` | 单行文本输入 | `placeholder` |
| `number` | 数字输入 | `min` / `max` / `placeholder` |
| `select` | 下拉选择 | `options: [{ label, value }]` |
| `date` | 日期选择 | — |
| `textarea` | 多行文本 | `rows` / `placeholder` |

所有类型均支持 `required: true` 必填校验。

---

## 怎么扩展（以新增"手机号"类型为例）

**第一步**：在 `src/core/types.ts` 的 `FieldType` 联合类型中加入新值：

```ts
export type FieldType = 'input' | 'number' | 'select' | 'date' | 'textarea' | 'phone'
```

**第二步**：在 `src/components/SpecForm.vue` 中加一个 `v-else-if` 分支：

```vue
<input
  v-else-if="field.type === 'phone'"
  class="input"
  type="tel"
  pattern="[0-9]{11}"
  ...
/>
```

**第三步**：在 `spec.ts` 里直接用：

```ts
{ field: 'phone', label: '手机号', type: 'phone', required: true }
```

完成。

---

## 路线图

| 阶段 | 目标 | 状态 |
|------|------|------|
| 第 1 周 | Spec 驱动表单 + 表格渲染，必填校验 | ✅ 完成 |
| 第 2 周 | 对接真实 API，提交数据到后端 | 🔲 计划中 |
| 第 3 周 | AI 对话生成 Spec（你说需求，AI 写配置） | 🔲 计划中 |
| 第 4 周 | 封装为可复用库，在真实项目中落地 | 🔲 计划中 |

---

## 技术栈

- **Vue 3** + `<script setup>` Composition API
- **TypeScript** 全量类型覆盖
- **Vite** 构建与开发服务器
- 原生 **CSS Variables** 设计系统，自动适配深色模式
