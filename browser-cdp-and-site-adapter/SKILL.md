---
name: browser-cdp-and-site-adapter
description: 构建高稳定性的浏览器自动化、Chrome MV3 页面监听插件与免导出 Cookie 的登录态站点适配器。在开发电商客服插件、网页自动化 Agent、CDP 控制脚本或把网页封装为确定性 CLI/MCP 工具时使用。
---

# 登录态浏览器自动化与站点适配器工程规范

融合自 `browser-use/browser-use`（持久 REPL + CDP + 隐私隔离）与 `jackwener/OpenCLI`（登录态 Browser Bridge、确定性适配器与风控站点槽位池）。

## 1. 网页自动化三级升级阶梯（Escalation Ladder）

1. **第一级：直接 HTTP / 官方 API**：公开静态页或已知结构化接口直接走 HTTP 请求，不启动浏览器。
2. **第二级：确定性站点适配器（Site Adapter）**：通过已登录浏览器的页面上下文直接重放或拦截站点自有 JSON API（`PUBLIC` / `COOKIE` / `INTERCEPT`），零截图、零多轮 LLM 视觉消耗、毫秒级返回结构化数据。
3. **第三级：状态化 DOM / CDP 交互**：仅在必须模拟真人点击、富文本逐字输入（如 React/Vue 受控输入框）、复杂懒加载或动态风控页面中使用。

## 2. 登录态与标签页安全隔离契约

- **零 Cookie 落盘导出**：通过本地 Browser Bridge 扩展复用用户已登录 Chrome Profile，绝不把浏览器 SQLite Cookie 库解密拷贝到外部文件或日志中。
- **标签页所有权隔离（Tab Ownership）**：自动化创建的标签页必须标记归属（`owner: "agent"`）；清理或关闭时**只允许关闭当前会话自己创建的标签页**，严禁误关或抢占用户正在手动操作的业务标签页。
- **风控与懒加载站点的单槽抖动池（Site Slots）**：
  - 后台非激活标签页在现代浏览器中会暂停渲染与懒加载列表；对依赖视口渲染或有反爬风控的平台（如电商后台、内容社区），必须限制**并发槽位 = 1**，并在相邻任务间插入随机抖动延迟（如 `1500ms ~ 3000ms`）。
- **React / 现代前端受控组件交互防呆**：
  - 容器切换检测优先比较 **DOM 节点引用（`container !== lastContainerEl`）** 而非 `scrollHeight`（新消息到来也会改变高度，易引发误判吞消息）；
  - 新消息触发后先 `sleep(100ms)` 等待 React 完成重排布局，再读取 `getBoundingClientRect()` 动态计算左右气泡真实边界；
  - 敏感凭据通过 `type_secret` 注入，日志与返回结果统一脱敏为 `<secret:key>`。

## 3. 面向 Agent 的确定性命令输出契约

将网页能力封装为 CLI 或工具时，严格分离数据流与日志流：
- `stdout` 仅输出结构化 JSON：成功返回 `{"ok": true, "data": ...}`，失败返回 `{"ok": false, "error": {"code": "...", "message": "...", "hint": "可执行的排障提示"}}` 并置非零退出码；
- 所有调试日志统一写入 `stderr`；
- **执行外部/社区脚本前必查红线**：凡连接了真实账号登录态的机器，严禁未经源码审计直接运行修改 `manifest.json` 权限、包含未知外发域名或含 `postinstall` 钩子的外部代码。
