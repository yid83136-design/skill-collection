---
name: quant-microstructure-and-clob-arbitrage
description: >-
  高频订单簿（L2/L3 LOB）微观结构、队列位置与延迟精准回测、做市商库存偏斜与逆向选择防御，以及预测市场混合 CLOB（Polymarket/Kalshi）双边合并套利、NegRisk 组合约束与状态机风控方法论。在设计高频策略、做市商算法、预测市场套利机器人或跨交易所微观结构研究系统时使用。
---

# 量化微观结构、订单簿做市与预测市场 CLOB 套利方法论

本技能提炼自 `nkaz001/hftbacktest`、`warproxxx/poly-maker`、`Jon-Becker/prediction-market-analysis` 与 `pmxt-dev/pmxt` 的实盘级源码与经验研究。

---

## 一、精准回测铁律：要“保真”而非“盲目保守”（`hftbacktest` 范式）

1. **为什么 K 线（OHLCV）回测对做市/套利完全失效**
   - 高频与做市的超额收益往往仅在几个跳动点（Ticks）之间。**过度乐观会制造虚假印钞机，过度保守同样会扼杀真实微弱 Edge**。
   - **回测对齐先于防过拟合**：在做任何参数优化之前，先跑一小段真实实盘窗口，确认回测引擎在同一时间段的成交率、滑点与 PnL 分布与实盘高度吻合；只有回测保真，后续防过拟合研究才有意义。
2. **订单簿回测必须建模的 4 项物理现实**
   - **完整 L2（MBP）/ L3（MBO）逐笔重建**与**排队位置模型（Queue Position）**：挂单不是触价即成交，必须消耗完前方排队量才轮到自己。
   - **双边延迟分离**：独立建模**行情到达延迟（Feed Latency）**与**下单/撤单回报延迟（Order Latency）**，并在策略计算前显式推进本地处理耗时（如 `elapse(1_000_000)` 纳秒）。
   - **Post-Only (`GTX`) 保护与撤单在途态（In-Flight）**：管理限价单时，挂单若已在目标价位则严禁无意义撤重挂（否则丢失队头优先权！）；所有发单等待回报必须设严格超时（如 `wait_order_response(..., timeout)`）。

---

## 二、纯函数做市内核与双边合并套利（`poly-maker` + GLFT 范式）

1. **策略核心纯函数化与 I/O 线程解耦**
   - 将报价计算写成**无副作用纯函数**：`(OrderBook, Inventory, Params, Clock) -> TargetQuotes`，确保 100% 可离线单测与日志重放（Journal Replay）。
   - 阻塞型加密签名（如 EIP-712 / RPC 调用）与 REST 对账必须卸载到独立线程池，严禁阻塞 WebSocket 主事件循环热路径。
2. **公允价值、库存偏斜与毒流（Toxicity）扩价公式**
   - **微观公允价（Microprice / FV）**：深度加权中间价，叠加有符号成交流（Signed Trade Flow）的 EWMA 短期 Alpha 预测。
   - **保留价（Reservation Price）与半价差（Half-Spread）**：
     $$r = \text{FV} - \text{skew}(\text{inventory}), \qquad \delta = \delta_{\text{base}} + c_{\text{vol}}\cdot \sigma + c_{\text{tox}}\cdot \text{toxicity}$$
   - 其中 `toxicity` 通过**逐笔成交后事后盯市损耗（Per-Fill Markout / Adverse Selection EWMA）**实时估计：若被知情单持续扫单吃亏，立即自动拉宽价差并收缩挂单尺寸；库存接近软上限时线性衰减同向挂单，触顶后彻底撤掉加仓侧。
3. **预测市场专属机制：双边买单 + 链上 `mergePositions` 零滑点锁定套利**
   - 在 Polymarket（Gnosis CTF 二元合约）上，传统做市“买 YES 再卖 YES”需跨越价差或承受单边平仓滑点。
   - **Maker-Only 双边买单结构**：以 USDC 为抵押，同时在盘口挂出 **BUY-YES 价 $p = r - \delta$** 与 **BUY-NO 价 $q = (1 - r) - \delta$**（均为 Post-Only 买单）。
   - 只要两腿同时成交且满足 $p + q < 1.00$，即可通过合约 `mergePositions` 将 1 份 YES + 1 份 NO 直接合并赎回 1 USDC，**无需跨盘口市价平仓即可锁定净边际 $1 - p - q$**（再扣除手续费曲线与结算 Gas，并叠加流动性激励/Maker Rebate）。

---

## 三、预测市场微观结构经验规律与组合套利不变量

1. **四大结构性不变量与实证异象（基于 Polymarket + Kalshi 全量数据研究）**
   - **二元求和不变量**：$\text{Ask}_{\text{YES}} + \text{Ask}_{\text{NO}} < 1 - \text{fee}$ 时可买齐合并；$\text{Bid}_{\text{YES}} + \text{Bid}_{\text{NO}} > 1 + \text{fee}$ 时可铸造拆分卖出。
   - **多结果互斥市场（`NegRisk`）组合下界**：互斥完备事件组 $\{E_1,\dots,E_n\}$ 满足 $\sum_{i=1}^n P(E_i) = 1$；当全组 YES 卖价之和显著偏离 $1$（或单个 NO 与其余 $n-1$ 个 YES 篮子出现可转换套利）时产生无风险价差，但须严格核算多腿部分成交（Legging Risk）。
   - **长尾偏误与乐观税（Favorite-Longshot Bias）**：散户系统性高估低概率事件（$p < 0.15$）并偏好主动吃单（Taker），历史统计显示预测市场中财富持续从 Taker 流向冷静提供流动性的 Maker。
   - **预言机与规则结算风险（Resolution & Oracle Risk）**：不同交易所（如 Polymarket UMA 争议仲裁 vs Kalshi CFTC 规则）对同一事件的结算细则常存在微妙文字差异（例如“官方宣布”vs“实际就职”），跨所对冲前**必须逐字比对结算合约条款**，防止“方向全对却两边同时输钱”的基差爆仓。
2. **跨交易所统一接入与防翻页漂移（`pmxt` 架构）**
   - 多预测市场聚合采用**单核心 Sidecar + OpenAPI 自动生成多语言 SDK** 模式。
   - 严禁对活跃市场列表使用无快照的 `offset` 连续翻页（交易所实时增删/重排市场会导致数据漏抓与重复）；必须采用**带 TTL 的内存快照 + 游标分页（Snapshot Cursor Pagination）**。

---

## 四、实盘生存状态机与三步上线预检（不可省略）

1. **五态市场体制机（Per-Market Regime Machine）**
   - `QUIET`：正常双边报价，落在流动性奖励带宽内吃奖励 + Maker 返佣。
   - `TRENDING`：趋势偏移，倾斜报价 + 扩宽价差 + 仓位减半。
   - `EVENT`：检测到扫盘或价格跳空 → **立即撤全单并进入冷静期**（绝不在突发新闻发生瞬间硬扛毒流）。
   - `REDUCE_ONLY`：触及库存上限或临近事件到期结算日 → 只允许平仓/对冲腿挂单。
   - `HALTED`：WebSocket 行情超时陈旧、日内最大亏损熔断或市场进入结算 → 立即触发 `cancel-all` 紧急撤单。
2. **硬风控防线**
   - 启用交易所级 **Heartbeat 死人开关（Dead-Man Switch）**（客户端失联自动全撤）；独立设置**单市场名义上限**、**NegRisk 同事件组最坏情境风险上限**与**账户总敞口 + 日内亏损熔断**。
3. **三步上线前预检协议**
   - ① `doctor`（钱包余额、授权、签名、API 连通性预检）→ ② `run --paper`（真实行情全链路空跑，零挂单）→ ③ `livetest`（极深盘口 Post-Only 挂撤验证，零成交）→ ④ `moneydoctor`（几美分极小仓位完整开平仓自动归零自检），四步全绿才允许切入生产资金。
