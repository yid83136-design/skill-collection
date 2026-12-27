---
name: rf-sdr-and-lora-mesh-engineering
description: >-
  嵌入式射频通信、LoRa 离网网格路由协议（Meshtastic SNR 加权受控洪泛与双层加密）、软件定义无线电 ISM 频段协议逆向与解码（rtl_433），以及高可靠嵌入式 C++ 固件防呆测试（帧注入、变异证伪测试与多协议总线诊断）方法论。在开发 LoRa/Sub-GHz 无线硬件、SDR 信号解码或高可靠 ESP32/nRF52 嵌入式固件时使用。
---

# 嵌入式射频、SDR 协议解码与 LoRa 网格固件工程方法论

本技能提炼自 `meshtastic/firmware`、`merbanan/rtl_433` 与 `geo-tp/ESP32-Bit-Pirate` 的生产级无线固件与信号处理架构。

---

## 一、LoRa 物理层与 Meshtastic 受控洪泛（Managed Flooding）路由

1. **为何离网低带宽网络放弃路由表而采用 SNR 边缘偏置受控洪泛**
   - 传统 AODV/OLSR 协议需要高频 Hello 包与路由表同步，在 LoRa 低占空比（如 1%–10%）窄带信道中会迅速耗尽空口时间。
   - **核心算法（边缘优先退避 + 重复抑制）**：
     1. 收到 `hop_limit > 0` 的合法帧时，节点维护近期 `(sender_id, packet_id)` 缓存，**绝不立即转发**，而是进入随机竞争退避窗口。
     2. **SNR 反比退避映射（Edge-Bias）**：测得 **SNR 越低**（说明节点位于发射半径最边缘）的节点获得**越短**的退避时隙，优先转发以最大化单跳地理覆盖；**SNR 越高**（靠近发送方）的节点等待更久。
     3. **监听抑制**：若在退避等待期间监听到邻居已经转发了同一 `packet_id`，立即取消自身转发，将广播风暴压缩为向外的单一波前；默认跳数严格封顶（典型 `hop_limit = 3`，最大 `7`）防环路。
2. **LoRa 关键物理层隔离参数**
   - 调整 **BW（带宽，常 125 kHz）**、**SF（扩频因子 SF7–SF12，每 +1 SF 约增 ~2.5 dB 灵敏度但空口时长翻倍）**与 **CR（编码率）** 平衡链路预算与信道拥塞。
   - **同步字（Sync Word）隔离**：使用专有同步字（如 Meshtastic `0x2B`，避开 LoRaWAN 公网 `0x34`）在物理层硬件过滤非本网流量。
3. **双层加密与密钥轮换致盲陷阱（`CryptoEngine` 铁律）**
   - **频道群发层**：对称 **AES-128/256-CTR**，Nonce 构造为 `packet_id || from_node || block_counter`（无 AEAD，靠 `channel_hash` 软过滤）。
   - **点对点私信（DM）与远程管理层**：**X25519 ECDH → SHA-256 → AES-256-CCM**（带 8 字节 MAC + 32-bit 明文 `extraNonce`，仅增 12 字节载荷开销），远程管理由 `admin_key` 白名单门控（业余无线电 Ham 持照模式下强制关闭加密以符合法规）。
   - **灾难级运维红线**：区分**配置软重置（`factory_reset_config`，保留节点私钥）**与**整机出厂重置（`factory_reset_device`，擦除私钥并重新生成密钥对）**！随意触发整机重置会导致全网所有对端节点仍缓存旧公钥，后续全部 DM 静默解密失败，直到重新交换 NodeInfo。

---

## 二、SDR 信号采集与 ISM 无线传感器协议逆向（`rtl_433` 范式）

1. **SDR 选型与调制边界清晰认知**
   - 低成本 RTL-SDR（RTL2832U，有效带宽 ~2.4–3.2 MHz）配合零依赖便携 C99 的 `rtl_433`，原生统治 315 / 433.92 / 868 / 915 MHz 的 **OOK / ASK / FSK / 脉冲宽调制** 传感器（气象站、胎压 TPMS、冷链温湿度探头、水浸/门磁等 250+ 协议）。
   - **LoRa 宽带扩频边界**：`rtl_433` 的 `-Y lora-fm` 需高采样率（1000k–2000k）且对多 SF 深度解码有限；完整 LoRa 物理层解调应使用 `gr-lora` / GNU Radio + HackRF/LimeSDR/SX1262 硬件芯片。
2. **未知射频协议四步标准逆向与回归工作流**
   1. **禁用已知解码器 + 启动脉冲分析器**：`rtl_433 -R 0 -A -Y autolevel -Y squelch`，观察调制方式、脉宽直方图、前导码（Preamble）与同步字。
   2. **自动落盘原始 I/Q 样本**：使用 `-S unknown` 自动为每个未知发射保存 `uint8` 2 通道 PCM 原始 I/Q 文件，供离线反复重放（`-r <file>`）而无需守在设备旁按遥控器。
   3. **离线比特流解码回归验证**：使用 `rtl_433 -y "{25}fb2dd58"` 直接向指定解码器注入十六进制比特流，作为 CI 单元测试永久固化协议解析逻辑，不依赖物理射频硬件。
   4. **结构化遥测接入**：通过 `-F json` / `-F mqtt` / `-F influx` 并附加 `-M time:iso -M level -M noise` 元数据，直接打通冷链/环境监控与本地时序库。

---

## 三、嵌入式多协议硬件诊断与高可靠固件测试纪律

1. **Web Serial 免驱多协议硬件诊断（`ESP32-Bit-Pirate` 范式）**
   - 调试陌生传感器、EEPROM、CAN/UART/I2C/SPI 总线或 Sub-GHz/LoRa 射频模块时，利用带 **Web Serial 烧录与浏览器 CLI** 的 ESP32-S3 多协议分析固件快速执行：I2C 地址扫描与寄存器转储、UART 波特率自动侦测、Sub-GHz/LoRa 频段嗅探与逻辑分析，大幅缩短硬件 Bring-up 周期。
2. **高可靠固件 5 条保命铁律（源自 `meshtastic/firmware` 工程规范）**
   - **严禁裸比较 `millis()`**：32 位毫秒计数器约 49.7 天溢出回绕，所有超时与节流判断必须通过回绕安全原语（如 `Throttle.h` 差值减法 `(uint32_t)(now - last) >= interval`）。
   - **核验真实 Flash 边界而非百分比**：构建输出的 `Flash: xx%` 分母常不含 Bootloader/保留区而偏乐观，必须校验链接器真实镜像结束地址与暖启动/OTA 保留区的字节净空。
   - **PlatformIO 构建严禁并发**：多个环境共享 `.pio/build/` 目录，并发执行 `pio run` 会相互覆盖目标文件，必须串行排队编译；串口 MCP/调试工具严格执行**单端口排他锁**（open → op → close）。
   - **真机 RX 管线帧注入测试（Frame Injection）**：在测试构建中开启条件编译（如 `-D ENABLE_FRAME_INJECTION=1`），将构造的原始射频帧直接注入 `injectAsReceived()`，覆盖普通串口 API 无法触达的解密、远控鉴权与畸形包 fuzzing 路径。
   - **双向变异证伪测试（Prove It Both Ways）**：只绿过的单元测试等于未证明！新增或修改任何边界测试后，**必须人为破坏对应源码边界**（如翻转 `<` ↔ `<=`、删除状态重置或反转枚举）重跑测试，亲眼看到**正是该测试用例变红（RED）**，再还原代码跑绿（GREEN），杜绝断言空转的“表演式测试”。
