---
name: github-open-source-radar
description: 在 GitHub 上高效挖掘高价值开源项目、过滤停更僵尸仓库、横向对比技术选型并追踪上游仓库更新差异。当需要找开源轮子、调研技术方案、寻找最新参考实现或同步二开项目上游提交时使用。
---

# GitHub 开源挖宝与技术选型雷达

不要仅依赖普通网页搜索引擎找开源项目——网页结果往往滞后且充斥停更老仓库。优先使用已认证的 `gh` CLI 进行结构化检索、代码级验证与健康度打分。

## 1. 结构化搜索四步法

1. **锁定活跃窗口与质量下限**：
   - 成熟选型：`gh search repos "<关键词>" --language=<lang> --sort=stars --limit=15 --json fullName,stargazersCount,updatedAt,license,description,url`
   - 近期黑马（挖掘近 90 天飙星新项目）：`gh api "search/repositories?q=created:>YYYY-MM-DD+stars:>1000&sort=stars&order=desc&per_page=10"`
2. **僵尸仓库快速排除（满足任一即降权）**：
   - 最近一次代码提交（`pushedAt`）距今超过 9 个月且无明确稳定完结声明；
   - Open Issues 堆积严重且最近 10 个 Issue 均无作者/维护者回复；
   - 无明确开源协议（License 为空或专有限制且不符合当前用途）。
3. **代码级验证（Code Search）**：
   - 选定 2~3 个候选项目后，不急着全量克隆，先在线直读目录树与核心入口：
     - `gh api repos/{owner}/{repo}/contents`
     - `gh search code "<核心函数或配置项>" --repo {owner}/{repo}`
4. **上游差异追踪（适用于二次开发仓库）**：
   - 检查上游最新 Release 与最近 10 条 Commit：`gh api repos/{upstream}/commits?per_page=10`
   - 优先挑选 `fix(...)` 与独立模块 `feat(...)` 做精准 Cherry-Pick，避免盲目全量合并覆盖本地定制逻辑。

## 2. 标准输出模板（兼容 Obsidian 归档）

每次完成开源选型调研时，按以下结构输出：
- **推荐首选**（1 个）：给出星标数、最近活跃日期、开源协议、入选核心理由与快速落地命令。
- **备选方案对比表**（2~4 个）：对比维度包含 `Stars`、`最近更新`、`技术栈/依赖重度`、`优缺点`。
- **避坑提示**：标注实测发现的硬伤（如显存门槛、仅支持特定系统、闭源后端依赖等）。
