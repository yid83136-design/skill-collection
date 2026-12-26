---
name: llm-cache-and-context-compression
description: 优化大模型应用、Agent 工作流与本地 API 代理网关的 Prompt Cache（KV 缓存）命中率、降低输入/输出 Token 消耗并实现无重启上游路由切换。在开发 LLM 网关、Token 监控工具、RAG 管线或长会话智能体时使用。
---

# LLM KV 缓存保真、异常保留压缩与热切路由架构

提炼自 `headroomlabs-ai/headroom`（缓存安全不变量与 SmartCrusher 架构）与 `farion1231/cc-switch`（契约摘要热切路由与会话用量去重设计）。

## 1. 守护大模型 KV 缓存命中率的 5 条铁律

长会话 Token 费用暴涨的首要元凶往往不是历史太长，而是**历史前缀发生字节级漂移导致云端 KV Cache 全量失效**：

1. **字节级原样透传（Byte-Faithful Passthrough）**：代理网关转发请求时，未修改的历史 `messages[0 .. frozen_count-1]` 必须保持原始字节（如使用 `RawValue` 或原字节切片），**严禁把整段请求 `JSON.parse` 后重新美化/序列化**（键序变化、浮点数格式或 UTF-8 `\uXXXX` 转义差异都会直接击穿前缀缓存）。
2. **动态内容后置（Cache Aligner）**：绝不在 `system` 提示词开头或中部拼接 `当前时间：YYYY-MM-DD HH:mm`、随机请求 ID 或动态工作目录状态；将静态指令固定在前缀，动态元数据统一剥离追加到最新一轮消息末尾。
3. **工具定义确定性排序**：发送 `tools[]` 前按工具名做字典序固定排序，并对 JSON Schema 键做递归确定性排序，防止插件加载顺序抖动击穿工具前缀缓存。
4. **仅压缩活跃区（Live-Zone-Only & Append-Only）**：一旦某条消息已发送给上游模型，其字节即永久冻结（`frozen_message_count`）；任何裁剪或压缩**只能作用于最新一轮刚产生的 `tool_result` 或当前输入块**，绝不回头篡改旧轮次消息或带签名的 `thinking` / `reasoning` 块。
5. **Token 收益门禁（Token-Validated Fallback）**：对小文本设免压缩阈值（日志 < 500B、JSON < 1KB、代码 < 2KB 直接跳过）；压缩后必须核验 Token 数，若 `tokens_after >= tokens_before` 则立即回退发送原文。

## 2. 拒绝盲目截断：SmartCrusher + CCR 可逆压缩模式

处理超长工具输出、JSON 数组或报错日志时，**严禁简单截取前 N 条（`items[:10]`）**——真实故障（如第 45 条的 CPU 飙升或末尾的 `FATAL` 堆栈）恰恰藏在中间或尾部：

1. **常量提取（Constant Factoring）**：扫描 JSON 对象数组，将所有元素值完全相同的字段（如 `"host": "prod-1"`, `"env": "production"`）提取到顶层 `"__constants"`，从每行子项中剥离。
2. **关键信号必留集**：
   - 首尾锚点（第 1~2 项与最后 2 项）；
   - 所有包含 `ERROR` / `FATAL` / `Exception` / `Traceback` / 非 2xx 状态码的条目；
   - 数值序列中的方差突变点（Change Points / Outliers）；
   - 其余平稳重复区间合并为一行统计摘要（如 `"items 2..44: status=ok, latency ~42ms"`）。
3. **CCR（Compress-Cache-Retrieve）本地可逆兜底**：压缩前按内容哈希（SHA-256 / BLAKE3）将原始完整输出存入本地临时缓存，并在压缩块末尾附注 `[CCR key=<hash>: 如需查看完整原始片段可按 key 取回]`，兼顾低成本与零信息丢失。

## 3. 本地代理网关无重启热切与防重复计费

- **契约摘要热切换（Contract-Digest Hot-Swap）**：客户端配置只指向本地固定代理端口；仅当上游协议或模型能力表摘要变化时才改写客户端配置文件，同协议切换供应商只更新代理内存路由表，下一个请求零重启无缝切换。
- **双源用量幂等去重**：当代理层实时日志与客户端本地会话文件同时采集 Token 用量时，统一构造确定性主键 `<app>:<session_id>:<step_index>`（`INSERT OR REPLACE` 以代理实测值为准），彻底消除重复计费统计。
