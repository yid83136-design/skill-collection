---
name: bilingual-readme-packager
description: 为开源仓库打造高辨识度的中英双语 README、Mermaid 架构图、GitHub Topics 标签体系与零门槛上手指南。在开源新项目或升级现有仓库门面时使用。
---

# 开源项目中英双语 README 与门面打磨

好项目不仅要代码能跑，还要让访客在 **10 秒内看懂价值、3 分钟内跑通体验**。

## 1. 黄金页面结构

1. **首屏定调（Above the Fold）**：
   - 一句话中英双语标题 + 核心痛点定位；
   - 徽章栏：License、主要语言/运行时版本、CI 状态、**在线体验链接（GitHub Pages Live Demo）** 或最新 Release 下载入口。
2. **可视化工作原理（Mermaid 架构图）**：
   - 使用 GitHub 原生支持的 `mermaid` 流程图（`flowchart LR` / `sequenceDiagram`）替代纯文本箭头草图，直观展示数据流（如 `浏览器插件 -> 本地/云端服务 -> LLM -> 页面回填`）。
3. **三步极速上手（Quick Start）**：
   - 前置依赖表（标清最低版本与免费额度获取入口）；
   - 可直接复制执行的安装/启动代码块；
   - 配置与环境变量对照表（配套提供 `.env.example`）。
4. **English Summary 区块**：
   - 面向国际检索用户提供精炼的英文简介、Feature Bullets 与 Quick Start，显著提升全球开发者检索命中率与 Star 转化率。

## 2. GitHub 曝光度三件套检查

- **About Description**：一句话说清“是什么 + 核心技术栈”（不超过 120 字）。
- **Homepage URL**：若有 GitHub Pages 或在线演示，务必填入仓库 `homepage` 字段，使右上角直接出现可点击入口。
- **Topics 标签（6~10 个）**：组合“领域词 + 技术栈 + 硬件/平台词”（例如：`esp32-s3`, `micropython`, `st7735`, `deepseek`, `chrome-extension`, `threejs`）。
