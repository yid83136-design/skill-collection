---
name: indie-opencore-and-agent-distribution
description: >-
  一人公司与独立开发者 Open-Core 商业化分层、AI SaaS 推理毛利护城河、Agent-Native 四件套分发架构（llms.txt 护栏 + MCP + SKILL.md + CLI）、无痛升级水印与异步任务契约，以及全栈日志/数据库联动 QA 工程方法论。在规划独立软件商业模式、设计 Open-Core/Micro-SaaS 架构、打造 AI Agent 原生分发增长漏斗或构建高可靠付费云服务时使用。
---

# 独立商业化、Open-Core 架构与 Agent-Native 分发工程方法论

本技能提炼自 `mutonby/openshorts`、`dubinc/dub.link`、`twentyhq/twenty` 与 `pmxt-dev/pmxt` 等 2026 商业化开源标杆的真实架构与运营设计。

---

## 一、Open-Core 商业分层与单位经济毛利防线

1. **两种经市场验证的 Open-Core 切刀模型**
   - **模式 A：99% AGPLv3 核心 + 1% `/ee` 企业版目录（`dub.link` / `twenty` 模式）**
     - 核心产品 99% 完整开源建立开发者信任与 SEO/GitHub 漏斗；仅将大组织强付费刚需（SAML/SSO、审计日志、细粒度 RBAC、多地域合规、托管 SLA）置于商业许可 `/ee` 目录。
   - **模式 B：100% MIT 免费自托管 + 云端硬件/省心托管版（`openshorts` / `pmxt` 模式）**
     - 自托管版永久免费、无水印、BYOK（自带 API Key）但需自备 GPU/环境与维护成本；云端付费版（如 \$12–\$149/月）直接打包**高速 GPU 推理（50 秒 vs 本地 CPU 8 分钟）、零配置托管密钥、全自动定时发布（Autopilot）与 7×24 托管 MCP 端点**。
     - **诚实定价铁律**：任何营销与文档提及“开源免费”时，必须并列写明云端价格与免费额度限制（单一真相源如 `seo/data.js` 驱动全站与 `llms.txt`），杜绝诱导差评。
2. **逃离 AI SaaS“推理毛利陷阱”的 3 条杠杆**
   - 2026 年代码生成边际成本趋零，但高频重度调用闭源多模态/长上下文 API 会把 SaaS 毛利率压穿 40%。守住 **70%–80%+ 健康毛利**的三大工程手段：
     1. **客户端/本地算力卸载**：能用浏览器 WASM / PGlite / WebGPU 或本地轻量模型（如 Flash-Lite 选片段、纯规则前置过滤）解决的，绝不走昂贵旗舰云端推理。
     2. **按价值/算力消耗精准计量 + 软成本上限**：所有付费代理、第三方 API 写入独立成本账本（Proxy/Spend Ledger）；支持廉价路由 + 主模型自动回退（如文本任务走低价路由，多模态/搜索严格走主模型且共用同一 Schema）。
     3. **Clean-Twin 无重算水印升级（`openshorts` 绝技）**：存储侧 Canonical 成品永远保持干净无水印，免费版仅在分发拷贝（`wm_`）上叠加水印或保存轻量化合成配方（Recipe）；用户一键付费升级后**零 GPU 重算即可秒解无水印原片**，既拉高转化又省下双倍算力成本！

---

## 二、Agent-Native 分发四件套（2026 增长新护城河）

传统 SaaS 靠 Google SEO 获取人类点击；2026 年开发者与企业越来越通过编码智能体（Cursor / Claude Code / Codex / Antigravity）自主选型、试用并集成工具。上线产品时同步交付以下**四件套**：

1. **发现与防幻觉层：`/llms.txt` + `/llms-full.txt`（Stripe 护栏范式）**
   - `/llms.txt` 不仅是文档链接索引，更必须包含 **`## Instructions for AI Agents` 强约束区**：显式列出**已废弃接口（Do Not Use）**、推荐的默认 SDK 版本与最小集成路径，防止智能体基于过时训练语料写出旧版报错代码。
   - `/llms-full.txt` 提供去除营销废话与 CSS 噪音的扁平纯 Markdown 核心参考拼接，供智能体单次吞吐。
   - 静态 SEO 页面、Sitemap 与 `llms.txt` 在构建期由单一数据源自动生成，避免目录斜杠 301 重定向破坏 Canonical。
2. **执行与试用层：托管 Streamable-HTTP MCP + 本地 stdio MCP**
   - 提供一行配置即连的远程 MCP 端点（如 `https://mcp.example.com/mcp` + `Bearer` Key），使智能体在对话内即可查配额、跑任务、验收结果。
   - **内置 `send_feedback` 工具**：让调用受阻的 AI 智能体直接把缺失参数、报错歧义反馈回开发者后台（严禁回传用户隐私内容），形成“智能体帮产品挑刺”的自动化产品迭代飞轮。
3. **契约与容错层：面向 Agent 的确定性 HTTP 语义与 `SKILL.md`**
   - 随仓库发布一份面向外部用户的 `skills/<product>/SKILL.md`（标注明确触发场景、异步 Webhook/轮询闭环与不可逆操作人工二次确认规则）。
   - **三种禁止 Agent 死循环重试的语义响应**：
     - `HTTP 200 + status: "needs_confirmation"`：源质量不足或高危动作需用户拍板，禁止自动重试；
     - `HTTP 402 quota_exceeded`：返回 `{ required, remaining, upgrade_url }`，直接呈现升级链接并终止；
     - `HTTP 429`：返回并发上限与重试窗口，禁止拆包绕过。
4. **一键迁移增长钩子（`pmxt` 范式）**
   - 切入存量竞品市场时，附带**确定性 AST 迁移工具（Codemod CLI，如 `npx old-to-new ./src`）**，将用户切换成本从 2 天压低至 30 秒。

---

## 三、全栈 SaaS 生产稳定性工程规范

1. **统一异步任务信封与 Outbox 兜底（`dub.link` `defineJob` 范式）**
   - 所有 Payload 驱动后台任务收口到单一路由 `/api/jobs/process/[jobName]` 与静态注册表，强制 Zod Schema 校验。
   - **严格区分 2xx 终止与 5xx 重试**：业务逻辑完成、跳过（Not Found / 已处理）或**坏载荷（ZodError）**一律返回 `HTTP 200` 防止队列死循环重试；仅瞬时外部故障抛出异常返回 `HTTP 500` 触发退避重试；队列发布失败自动落盘数据库 Outbox 表补发。
2. **多进程安全与零停机排空（`openshorts` + `twenty` 范式）**
   - 队列/任务引擎单进程独占内存状态，前置 N 个无状态 Front 进程仅本地响应健康/静态只读路由，其余代理至 Engine；配置排空超时 `DRAIN_TIMEOUT_SECONDS` 必须严格小于部署平台（Coolify/K8s）的停机宽限期，被排空中断的任务保留清单以自动续跑而非标死。
   - 多租户云端数据库升级命令严格使用单调递增时间戳，绝不修改已提交的历史迁移逻辑，且禁止在每租户循环中扫描 `information_schema` 拖垮主库。
3. **“脏日志即失败”的 PR 级智能 QA（`twenty` `qa-scout` 范式）**
   - 合并前/后做端到端浏览器验证时：**先用 `wc -l` 锁定服务端与 Worker 日志偏移量**，执行 2–4 个高风险写入场景后，不仅验证界面无报错，还**直接查库确认异步副作用落地（如时间线/账单表）并扫描偏移量后的日志窗**——界面绿灯但后台 Worker 抛出吞掉的异常，**一律判 FAIL**！
   - 配套 API 契约测试（Playwright API project）全程 `fullyParallel: true`，使用随机唯一名并在 `finally` 块强制清理测试数据，且统一断言精确错误结构 `{ error: { code, message, doc_url } }`。
