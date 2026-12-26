# 🧠 AI Coding & Research Skill Collection (`skill-collection`)

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)
[![Auto Catalog](https://github.com/yid83136-design/skill-collection/actions/workflows/update-catalog.yml/badge.svg)](https://github.com/yid83136-design/skill-collection/actions/workflows/update-catalog.yml)

模块化 **AI 编码与学术研究技能库**（兼容 Codex CLI、Claude Code、Antigravity、Gemini CLI 等支持 `SKILL.md` 规范的智能体工具）。涵盖**顶刊学术论文写作与润色、中文校对、开源项目挖宝雷达、仓库安全体检、双语文档架构与 ESP32 硬件调试**。

> English: A modular collection of `SKILL.md` agent skills for academic writing (including Nature-style polishing), token optimization, GitHub open-source tech radar, repository security auditing, bilingual README architecture, and ESP32/MicroPython debugging — automatically validated and indexed via GitHub Actions.

---

## 📚 技能总览 | Skill Catalog

<!-- SKILL-CATALOG:START -->
当前共收录 **11** 项模块化技能（由 [`scripts/update_catalog.py`](scripts/update_catalog.py) 自动扫描生成）：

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

### 📂 开源工程、安全与雷达

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`bilingual-readme-packager`](bilingual-readme-packager/SKILL.md) | 为开源仓库打造高辨识度的中英双语 README、Mermaid 架构图、GitHub Topics 标签体系与零门槛上手指南。在开源新项目或升级现有仓库门面时使用。 | `1` |
| [`github-open-source-radar`](github-open-source-radar/SKILL.md) | 在 GitHub 上高效挖掘高价值开源项目、过滤停更僵尸仓库、横向对比技术选型并追踪上游仓库更新差异。当需要找开源轮子、调研技术方案、寻找最新参考实现或同步二开项目上游提交时使用。 | `1` |
| [`repo-security-hygiene`](repo-security-hygiene/SKILL.md) | 代码仓库推送或开源发布前的隐私与密钥安全体检技能。自动排查硬编码 API Key、JSONBin/图床密钥、云服务器公网 IP、个人 Wi-Fi 凭据与误提交的构建缓存。 | `1` |

### 📂 效率优化与硬件调试

| 技能目录 | 核心用途 | 文件数 |
| :--- | :--- | :---: |
| [`esp32-micropython-debug`](esp32-micropython-debug/SKILL.md) | ESP32 与 ESP32-S3 MicroPython 硬件项目（ST7735 彩屏、SSD1306 OLED、SHT3x、MAX6675、I2S 音频）接线核对、mpremote 部署与黑屏/通信故障排查… | `1` |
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
