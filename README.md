# AI Form Engine - 高级配置驱动 UI 引擎

> **从“本地原型”走向“工业级工程化”**
> 
> 本项目是一个基于 **Vue 3 + FastAPI + 大模型 (LLM)** 的动态 UI 生成引擎。通过自然语言描述，系统能够实时生成业务 Spec 并自动驱动前端渲染。

---

## 🛠️ 技术演进状态

目前项目正处于从 **第三周 (Mock 阶段)** 向 **第五周 (全自动化 AI 阶段)** 过渡的关键期。

### 📅 第 4 周：工程化基座与稳定性优化 (当前进度)
本周核心目标是打通前后端物理链路，并解决工程实践中的“最后一公里”体验问题：
- **后端架构落成**：基于 FastAPI 搭建了高性能异步后端，实现了 API Key 的安全隔离与调度。
- **稳定性修复**：彻底解决了由于代码引用错误导致的后端启动死循环问题，确保服务 7x24 稳定。
- **体验细节打磨**：
  - 优化了“接口返回触发校验”的逻辑，通过 `nextTick` 与 `clearValidate` 确保新生成表单的纯净。
  - 完善了前后端跨域 (CORS) 策略，支持 Vite 开发环境无缝联调。

### 🚀 第 5 周：真 AI 深度驱动与业务赋能 (下周预告)
*注：此部分为原第四周进阶目标，现已升级为第五周核心里程碑。*
- **全链路真 AI 闭环**：弃用关键词匹配，实现基于 LLM 语义理解的 100% 自动化 Spec 生成。
- **复杂联动支持**：支持表单项之间的隐藏/显示、校验逻辑动态关联。
- **业务场景扩充**：预置更多金融、审批流等复杂业务组件。

---

## 🏗️ 核心架构

```mermaid
graph LR
A[Vue 3 前端] -- "POST /generate" --> B(FastAPI 后端)
B -- "Structured Prompt" --> C{LLM / Intelligent Mock}
C -- "JSON Spec" --> B
B -- "Spec Data" --> A
A -- "Component Map" --> D[动态渲染 UI]
```

---

## 📂 项目结构

```text
ai-form-demo/
├─ backend/                 # 🐍 Python 后端 (FastAPI)
│  ├─ main.py               # 服务入口：处理路由、CORS 与生命周期
│  └─ ai/
│     ├─ llm.py             # AI 核心：LLM 调用与智能 Mock 切换
│     └─ prompt.py          # 提示词工程：定义 JSON Spec 生成规范
├─ src/                     # ⚡ 前端源码 (Vue 3)
│  ├─ api/ai.ts              # API 通讯层
│  ├─ core/                  # 引擎核心：解析器、数据流初始化、渲染调度
│  └─ pages/Demo.vue         # 实验室页面：自然语言生成演示
└─ spec/                    # 📝 Spec 标准定义
```

---

## 🚀 快速启动

### 1. 后端 (Python 3.10+)
```bash
cd backend
pip install -r requirements.txt
python main.py
```
*后端默认运行在：http://localhost:8000*

### 2. 前端 (Node 18+)
```bash
npm install
npm run dev
```
*前端默认运行在：http://localhost:5173 (若端口占用则顺延至 5174)*

---

## 🗺️ 路线图 (Roadmap)

| 周次 | 阶段 | 核心任务 | 状态 |
|:---:|:---|:---|:---:|
| **W1** | 基础原型 | 配置驱动表单/表格基础渲染 | ✅ |
| **W2** | UI 升级 | 集成 Element Plus，组件解耦 | ✅ |
| **W3** | 智能化 | 表单校验配置化，初版 Mock AI 助手 | ✅ |
| **W4** | **工程化** | **FastAPI 后端集成，修复启动死循环，优化校验体验** | 🟡 **进行中** |
| **W5** | **AI 闭环** | **全流程 LLM 动态生成，支持复杂组件联动** | ⏳ 计划 |

---
