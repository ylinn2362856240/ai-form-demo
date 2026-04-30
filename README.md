# AI Form Demo - 配置驱动表单引擎 (第四周演进)

> **从“本地原型”到“全链路真 AI 驱动”**
>
> 这是一个基于 Vue 3 + FastAPI + 大模型（LLM）的动态 UI 生成引擎。
> **核心理念**：通过自然语言描述，实时生成符合业务逻辑的 Spec 配置，并自动驱动前端渲染。
> **最新进展**：打通了 **Vue 3 <-> FastAPI <-> LLM** 的全链路，实现了真正的“言出法随”式页面构建。

---

## ✨ 第四周全新特性

### 1. 🚀 FastAPI 后端集成 (Backend Powered)
引入了 Python 后端作为 AI 调度中枢。相比之前的纯前端模拟，现在的架构更符合工业标准：
- **安全性**：API Key 存储在后端，杜绝前端泄露风险。
- **高性能**：基于 FastAPI 的异步处理能力，快速响应 AI 生成请求。
- **跨域支持**：内置 CORS 方案，与 Vite 开发环境无缝对接。

### 2. 🤖 真 AI 全链路打通 (Full-Stack AI Flow)
系统现在支持真正的“自然语言 -> UI”转化：
- **语义理解**：利用大模型解析用户输入的模糊需求（如“帮我做一个员工请假单”）。
- **结构化输出**：通过严格的 Prompt Engineering 强制 AI 返回符合项目规范的 JSON Spec。
- **自动渲染**：前端接收到后端返回的 Spec 后，瞬间完成表单与表格的重构。

### 3. 🛡️ 智能化容错与 Mock
为了保证开发体验，后端实现了**智能 Mock 兜底**。在没有 API Key 或网络环境受限时，系统会基于关键词匹配自动模拟 AI 生成逻辑，确保“产品/用户/反馈”等核心场景依然可用。

---

## 🏗️ 核心架构图

```mermaid
graph LR
A[Vue 前端] -- "POST /generate" --> B(FastAPI 后端)
B -- "Structured Prompt" --> C{LLM / Mock}
C -- "JSON Spec" --> B
B -- "Spec Data" --> A
A -- "Component Map" --> D[动态渲染 UI]
```

---

## 📂 项目结构

```
ai-form-demo/
├─ backend/                 # 🐍 Python 后端
│  ├─ main.py               # FastAPI 入口与路由配置
│  └─ ai/
│     ├─ llm.py             # 大模型调用逻辑与智能 Mock
│     └─ prompt.py          # 核心 Prompt 模板
│
├─ src/                     # ⚡ 前端源码
│  ├─ api/
│  │  └─ ai.ts              # 后端接口对接层
│  ├─ components/
│  │  ├─ form/
│  │  │  ├─ FormRenderer.vue # 核心表单渲染器
│  │  │  └─ fields/          # 基础组件库
│  └─ core/
│     ├─ parser.ts          # Spec 解析器
│     ├─ initFormData.ts    # 自动化数据流工具
│     └─ renderer.ts        # 动态组件调度器
│
└─ spec/                    # 📝 Spec 配置定义
```

---

## 🚀 快速上手

### 1. 启动后端服务器
```bash
# 进入项目根目录
pip install fastapi uvicorn openai
python backend/main.py
```
后端将运行在 `http://localhost:8000`。

### 2. 启动前端项目
```bash
npm install
npm run dev
```
访问页面并在 AI 助手输入框中输入：“生成一个带有商品名称和单价的订单表”，见证 AI 生成的魅力！

---

## 🗺️ 路线图

| 阶段 | 目标 | 状态 |
|------|------|------|
| 第 1 周 | 原生实现：基于配置驱动的基础表单与表格 | ✅ 完成 |
| 第 2 周 | 架构升级：引入 Element Plus，分离渲染器结构 | ✅ 完成 |
| 第 3 周 | 智能化原型：表单校验配置化、数据流自动化及 Mock AI 助手 | ✅ 完成 |
| **第 4 周** | **真 AI 全链路打通：搭建 FastAPI 后端，实现全流程 Spec 实时生成** | ✅ **当前进度** |
| 第 5 周 | AI 稳定性优化、支持复杂联动与更多组件类型 | 🔲 计划中 |

---

## 🛠️ 技术栈

- **前端**：Vue 3 + TypeScript + Element Plus + Vite
- **后端**：Python 3.10+ + FastAPI + Uvicorn
- **AI**：OpenAI / DeepSeek (兼容 OpenAI 协议)
