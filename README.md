# 🧠 AI Coding & Research Skill Collection (`skill-collection`)

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)
[![Auto Catalog](https://github.com/yid83136-design/skill-collection/actions/workflows/update-catalog.yml/badge.svg)](https://github.com/yid83136-design/skill-collection/actions/workflows/update-catalog.yml)

模块化 **AI 编码与学术研究技能库**（兼容 Codex CLI、Claude Code、Antigravity、Gemini CLI 等支持 `SKILL.md` 规范的智能体工具）。涵盖**顶刊学术论文写作与润色、中文校对、开源项目挖宝雷达、仓库安全体检、双语文档架构与 ESP32 硬件调试**。

> English: A modular collection of `SKILL.md` agent skills for academic writing (including Nature-style polishing), token optimization, GitHub open-source tech radar, repository security auditing, bilingual README architecture, and ESP32/MicroPython debugging — automatically validated and indexed via GitHub Actions.

---

## 📚 技能总览 | Skill Catalog

<!-- SKILL-CATALOG:START -->
当前共收录 **26** 项模块化技能（由 [`scripts/update_catalog.py`](scripts/update_catalog.py) 自动扫描生成）：

### 📂 学术写作与论文润色

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`academic-writing`](academic-writing/SKILL.md) | 学术写作专家。用户说"写论文""学术写作""文献综述""研究方法""写开题报告""写学位论文""论文润色""学术英语""引用格式""写综述"时触发。 严格学术标准：仅引用同行评审期刊/会议/学术书籍/学位论文… | `1` |
| [`nature-polishing`](nature-polishing/SKILL.md) | Nature / Nat. Comms. 顶刊风格学术英语润色、段落重构、中译英及 LaTeX 图表排版排障（含句式库与学科片段） | `30` |
| [`paper-summarize-academic`](paper-summarize-academic/SKILL.md) | 学术论文高级摘要生成(动态 SOP 分类)。用户说"总结这篇论文""论文摘要""paper summary""论文批判分析""学术论文评价""论文优缺点"时触发。 按论文主题类型自动选择分析模板:method… | `1` |
| [`paper-translation`](paper-translation/SKILL.md) | ArXiv 论文精读级中文翻译,同步 IMA 知识库+腾讯文档。用户说"翻译论文""翻译arxiv""论文精读""论文中文翻译""paper translation""translate paper""翻译这… | `1` |

### 📂 中文表达与风格定制

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`chinese-sentence-correction`](chinese-sentence-correction/SKILL.md) | 中文病句修改最小编辑。用户说"改病句""这句对吗""语病""句子不通""这个句子有毛病""修改中文"时触发。 按一读二找三改四检查流程:读通确定原意→定位九类语病(成分残缺/用词不当/搭配不当/前后矛盾/词序… | `1` |
| [`yidie-writing-style`](yidie-writing-style/SKILL.md) | 小龙虾写作风格指南——去 AI 味,保持自然人类语气。用户说"说话自然点""别像AI""不要那么官方""口语化一点""来点人话""自然语气""去掉AI味""写作风格"时触发。包含语气要求(直说重点、有态度)、… | `1` |

### 📂 计算科学前沿：食品科学、生物分子与材料

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`biomolecular-and-materials-ai-workflows`](biomolecular-and-materials-ai-workflows/SKILL.md) | 从头蛋白质/多肽/抗体结合物设计（BoltzGen/BindCraft）、生物分子复合物结构与结合亲和力联合预测（Boltz-2），以及等变机器学习原子间势能面（MACE MLIP）与周期表生成式晶体材料设计… | `1` |
| [`computational-food-science-and-bioprocess`](computational-food-science-and-bioprocess/SKILL.md) | 计算食品科学、风味/食品组学（Foodomics/Flavoromics）、功能蛋白与活性肽 INFOGEST 模拟消化及致敏性筛查、精准发酵与肠道菌群代谢通量建模（COBRApy/MICOM）、高光谱/近红… | `1` |

### 📂 AI 智能体驾驭、情报、量化与商业增长

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`ai-context-and-agent-mastery`](ai-context-and-agent-mastery/SKILL.md) | 高效驾驭 AI 编程与研究智能体的工程化手册，涵盖五级上下文工程（Write/Select/Compress/Isolate）、Guide+Sensor 目标驱动闭环、极简防过度设计决策阶梯、零历史独立审校、… | `1` |
| [`ai-frontier-radar-research`](ai-frontier-radar-research/SKILL.md) | 系统化追踪、研判与去噪评估 AI 前沿技术的方法论技能。覆盖八大前沿坐标（测试时计算与 RLVR/GRPO、Harness 工程、长期记忆与图谱、MCP/A2A 协议、CUA 与世界模型、消费级显卡显存选型法… | `1` |
| [`indie-opencore-and-agent-distribution`](indie-opencore-and-agent-distribution/SKILL.md) | 一人公司与独立开发者 Open-Core 商业化分层、AI SaaS 推理毛利护城河、Agent-Native 四件套分发架构（llms.txt 护栏 + MCP + SKILL.md + CLI）、无痛升级… | `1` |
| [`osint-signal-and-evidence-decision`](osint-signal-and-evidence-decision/SKILL.md) | 多源公开情报（OSINT）交叉验证、热点趋势侦察与高严谨循证决策写作指南。涵盖社交/预测市场/招聘专利信号三角印证、A/B/C 证据分级、OR/HR/RR 统计量防误译、DCF 敏感性区间纪律、法律与决策过程… | `1` |
| [`quant-microstructure-and-clob-arbitrage`](quant-microstructure-and-clob-arbitrage/SKILL.md) | 高频订单簿（L2/L3 LOB）微观结构、队列位置与延迟精准回测、做市商库存偏斜与逆向选择防御，以及预测市场混合 CLOB（Polymarket/Kalshi）双边合并套利、NegRisk 组合约束与状态机风… | `1` |

### 📂 开源工程、安全审计与证据驱动

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`bilingual-readme-packager`](bilingual-readme-packager/SKILL.md) | 为开源仓库打造高辨识度的中英双语 README、Mermaid 架构图、GitHub Topics 标签体系与零门槛上手指南。在开源新项目或升级现有仓库门面时使用。 | `1` |
| [`evidence-driven-engineering`](evidence-driven-engineering/SKILL.md) | 在复杂排障、逆向分析、代码审查、编写技术文档与持续迭代项目时，执行“证据账本调查法、实跑事实核验与 3× 缺陷自动晋升门禁”闭环。 | `1` |
| [`github-open-source-radar`](github-open-source-radar/SKILL.md) | 在 GitHub 上高效挖掘高价值开源项目、过滤停更僵尸仓库、横向对比技术选型并追踪上游仓库更新差异。当需要找开源轮子、调研技术方案、寻找最新参考实现或同步二开项目上游提交时使用。 | `1` |
| [`repo-security-hygiene`](repo-security-hygiene/SKILL.md) | 代码仓库推送或开源发布前的隐私与密钥安全体检技能。自动排查硬编码 API Key、JSONBin/图床密钥、云服务器公网 IP、个人 Wi-Fi 凭据与误提交的构建缓存。 | `1` |
| [`security-audit-and-ai-redteam`](security-audit-and-ai-redteam/SKILL.md) | 多阶段代码安全审计与 AI/RAG/MCP 应用攻防检验手册。涵盖增量基线 Diff 审校、分层单元审计与二审去误报、会话生命周期与入口异常比对、间接提示词注入带外证明、多轮工具链越权（STAC）、跨租户记忆… | `1` |

### 📂 高性能系统、网关、自动化、UI与射频硬件

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`browser-cdp-and-site-adapter`](browser-cdp-and-site-adapter/SKILL.md) | 构建高稳定性的浏览器自动化、Chrome MV3 页面监听插件与免导出 Cookie 的登录态站点适配器。在开发电商客服插件、网页自动化 Agent、CDP 控制脚本或把网页封装为确定性 CLI/MCP 工具… | `1` |
| [`esp32-micropython-debug`](esp32-micropython-debug/SKILL.md) | ESP32 与 ESP32-S3 MicroPython 硬件项目（ST7735 彩屏、SSD1306 OLED、SHT3x、MAX6675、I2S 音频）接线核对、mpremote 部署与黑屏/通信故障排查… | `1` |
| [`llm-cache-and-context-compression`](llm-cache-and-context-compression/SKILL.md) | 优化大模型应用、Agent 工作流与本地 API 代理网关的 Prompt Cache（KV 缓存）命中率、降低输入/输出 Token 消耗并实现无重启上游路由切换。在开发 LLM 网关、Token 监控工具… | `1` |
| [`local-first-and-high-perf-systems`](local-first-and-high-perf-systems/SKILL.md) | 高性能本地优先（Local-First）与引擎驱动系统架构设计指南。涵盖 Engine-First 命令总线、Arc 写时复制 O(1) 事务快照与不变量自动回滚、Rust/C 核心+Python/TS 控制… | `1` |
| [`realtime-voice-and-webgl-vfx`](realtime-voice-and-webgl-vfx/SKILL.md) | 面向实时语音合成（本地极速 TTS 切片与无缝拼接）、ESP32-S3 智能硬件（设备端 MCP Server + 控制/音频双通道分离）及 Three.js 高帧率批处理粒子特效的跨端实时交互架构技能。 | `1` |
| [`rf-sdr-and-lora-mesh-engineering`](rf-sdr-and-lora-mesh-engineering/SKILL.md) | 嵌入式射频通信、LoRa 离网网格路由协议（Meshtastic SNR 加权受控洪泛与双层加密）、软件定义无线电 ISM 频段协议逆向与解码（rtl_433），以及高可靠嵌入式 C++ 固件防呆测试（帧注入… | `1` |
| [`ui-anti-slop-cjk`](ui-anti-slop-cjk/SKILL.md) | 消除网页、桌面应用与可视化图表的“AI 塑料感（Vibecoded Slop）”，打造具备真实产品质感的中文/双语界面与暗色 SVG 架构图。在设计或重构前端页面、控制台、监控看板、Electron/Taur… | `1` |
| [`省token`](省token/SKILL.md) | 切换到极简模式，大幅减少 token 消耗。当用户说"省token""省着点""token太多""精简模式""少废话"时触发。此模式下回复极短、跳过解释、避免多余工具调用、不写标记、不说客套话。 | `1` |
<!-- SKILL-CATALOG:END -->

---

## ⚡ 快速上手 | Quick Start

### 1. 按需安装单个技能
将所需技能文件夹复制到你的智能体技能目录中：
- **Codex / 通用 `.agents` 目录**：`~/.agents/skills/<skill-name>/`
- **Claude Code**：`~/.claude/skills/<skill-name>/`

```bash
git clone https://github.com/yid83136-design/skill-collection.git
cp -r skill-collection/nature-polishing ~/.agents/skills/
```

### 2. 自动化目录维护（闭环工作流）
本仓库内置 [`scripts/update_catalog.py`](scripts/update_catalog.py) 与 GitHub Actions 工作流：
- 每次新增或修改任意 `<skill>/SKILL.md` 并推送到 `main` 分支，CI 会自动校验技能文件完整性，并同步更新本页目录表与机器可读索引 [`catalog.json`](catalog.json)。
- 本地手动刷新目录：
  ```bash
  python scripts/update_catalog.py
  ```
