---
name: realtime-voice-and-webgl-vfx
description: 面向实时语音合成（本地极速 TTS 切片与无缝拼接）、ESP32-S3 智能硬件（设备端 MCP Server + 控制/音频双通道分离）及 Three.js 高帧率批处理粒子特效的跨端实时交互架构技能。
---

# 实时语音合成、ESP32-S3 双通道 MCP 与高性能粒子渲染架构

融合自 `78/xiaozhi-esp32`、`huangjunsen0406/py-xiaozhi`、`ysharma3501/LuxTTS` 与 `Alchemist0823/three.quarks` 的核心源码设计。

## 1. 本地高速 TTS 语音克隆无缝长文本管线（`LuxTTS` 模式）

在本地 GPU（如 RTX 5060 Ti 16GB）或短视频流水线中进行长文本配音时，避免爆显存、吞字与句间爆音的三步算法：

1. **标点感知切句 + 贪心合并（`chunk_tokens_punctuation`）**：
   - 先按中英文标点（`；：，。！？;:,.!?`）切分自然语义子句（若句首遇到孤立标点自动归并至上一句末尾）；
   - 再在 `max_tokens`（如 `100` tokens）上限内将相邻短句贪心合并，既不断句破音，又避免过短片段导致韵律失真。
2. **按时长排序分桶批处理（`batchify_tokens`）**：
   - 记录每段原始序号后按 Token 长度排序组 Batch（满足 `batch_tokens * token_dur + batch_len * prompt_dur <= max_duration`），最小化 GPU Padding 空算浪费，推理完再按原始序号还原顺序。
3. **句间线性交叉淡入淡出拼接（`cross_fade_concat`）**：
   - 严禁直接硬拼接相邻音频张量！取重叠窗口 `k = min(int(0.08 * sample_rate), prev_len, next_len)`，用线性权重 `fade = linspace(1, 0, k)` 计算重叠区 `prev[-k:] * fade + next[:k] * (1 - fade)`，彻底消除句间咔哒爆音，并在编码参考音频前做 `rms_norm` 音量归一化与首尾静音裁剪。

## 2. ESP32-S3 / 物联网智能硬件双通道与设备端 MCP 架构（`xiaozhi` 模式）

1. **反转 MCP 拓扑（Device as MCP Server）**：
   - 智能硬件本身作为 **MCP Server** 暴露本地外设工具（如 `self.screen.set_brightness`、`self.audio_speaker.set_volume`、`self.sensor.read`），云端或电脑端网关作为 **MCP Client** 在连接建立阶段一次性完成 `tools/list` 目录预热并按 TTL 缓存（单包 JSON-RPC 控制在 `8000 bytes` 内），唤醒对话时零额外握手延迟。
2. **控制流与音频流严格物理分离**：
   - JSON-RPC / MCP 控制指令与字幕走可靠的 **MQTT 控制主题或 WebSocket 文本帧**；
   - 实时低延迟语音走 **Opus 编码 + 加密 UDP 通道**，互不阻塞。
3. **极简四态设备状态机与音频焦点**：
   - 设备 UI 仅维护 `IDLE`、`LISTENING`、`SPEAKING`、`NOTIFYING` 四个正交状态（网络连接重连归属底层协议生命周期，不污染设备状态机）；
   - 进入 `SPEAKING` 时由 `AudioMixer` 自动接管音频焦点压低背景音，并将播放回采通道（`MR`）送入端侧 AEC 回声消除；第三方扩展工具使用独立子进程 + 超时隔离（`call_timeout: 30s`），绝不卡死主事件循环。
   - **小屏字库省 Flash 技巧**：嵌入式小屏无需在 Flash 内塞入完整数 MB 中文字库，可通过服务端按需下发缺失字符位图（`glyph_push`）或预编译高频字模 + `.dsv`/`deflate` 压缩帧流式解码。

## 3. Three.js 零 GC 高帧率粒子特效架构（`three.quarks` 模式）

- **单批渲染器合并 Draw Call（`BatchedRenderer`）**：禁止为每个粒子或每个发射器单独创建 `THREE.Mesh` / `THREE.Points` 或在 `requestAnimationFrame` 循环内 `new THREE.Vector3()`（引发严重 GC 卡顿）。
- 同材质渲染模式的粒子统一写入**单块交错式 `Float32Array` 缓冲区（每粒子 48~64 字节，每帧仅一次 Buffer 上传）**；移动端/核显模式下默认关闭迫使渲染通道分裂的软粒子深度解析（Soft Particles Depth Resolve），并用多项式近似替代片元着色器中的 `pow()` 色彩空间解码。
