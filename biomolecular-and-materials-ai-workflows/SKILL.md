---
name: biomolecular-and-materials-ai-workflows
description: >-
  从头蛋白质/多肽/抗体结合物设计（BoltzGen/BindCraft）、生物分子复合物结构与结合亲和力联合预测（Boltz-2），以及等变机器学习原子间势能面（MACE MLIP）与周期表生成式晶体材料设计（MatterGen）的工程规范与物理校验门禁。在执行 AI 药物发现、从头蛋白/活性肽结合物设计、高通量亲和力筛选或计算材料生成与弛豫评估时使用。
---

# 生物分子设计、亲和力预测与计算材料 AI 工程规范

本技能提炼自 `jwohlwend/boltz`（Boltz-2）、`HannesStark/boltzgen`（BoltzGen）、`ACEsuit/mace`（MACE）与 `microsoft/mattergen`（MatterGen）四大核心开源科学基座，聚焦**输出头误用防护、协议路由、坐标系陷阱与量子力学终验红线**。

---

## 一、Boltz-2 结构与结合亲和力联合预测纪律

1. **严禁混用两大亲和力预测头（监督信号完全不同）**
   - **`affinity_probability_binary`（0–1 概率）**：专门用于 **Hit Discovery（苗头化合物初筛）**，区分真实结合物与诱饵分子（Decoys）。
   - **`affinity_pred_value`（$\log_{10}(\text{IC}_{50}[\mu\text{M}])$）**：专门用于 **Hit-to-Lead / Lead Optimization（先导化合物优化）**，比较同系列真实结合物经微小结构修饰后的相对亲和力排序。
   - **反模式**：用 `affinity_pred_value` 给全库非结合物打分，或用二分类概率做微小构效关系（SAR）精修。
2. **输入物理边界与推理配置检查**
   - **配体尺寸限制**：亲和力模块单次仅支持 **1 个小分子配体**，推荐重原子数（RDKit `RemoveHs` 后）$\le 56$（训练分布上限），硬上限为 $128$；超界预测迅速失真。
   - **靶标类型红线**：Boltz-2 亲和力模块仅对**蛋白靶标-小分子**可靠；输入 RNA/DNA/辅因子靶标时代码不会报错但结果完全不可信，必须拦截或显式标注无效。
   - **物理合理性增强**：生产级对接默认启用 `--use_potentials`（推理期物理势能引导，大幅减少原子碰撞与键长畸变）；对已知口袋或共价体系，使用 YAML `constraints`（`pocket`/`contact`/`bond` + `force: true`）与模板 `threshold` 施加显式几何约束；NVIDIA GPU 环境优先启用 `cuEquivariance` 加速核。

---

## 二、BoltzGen 通用从头结合物设计（De Novo Binder Design）流水线

1. **按靶标与分子模态选定精确协议（Protocol）**

| 协议名 | 适用场景 | 关键内部差异 |
|---|---|---|
| `protein-anything` | 设计微型蛋白结合蛋白/多肽 | 包含单链 `design folding` 自折叠检验 |
| `peptide-anything` | 设计线性/环状功能肽（含活性肽） | 逆折叠不生成 Cys（防乱配二硫键），跳过单链折叠与最大疏水斑块过滤 |
| `protein-small_molecule` | 设计结合小分子的酶/传感器/结合蛋白 | 切换为 `BoltzIF` 逆折叠 + **Boltz-2 结合亲和力联合打分** |
| `antibody-anything` / `nanobody-anything` | 抗体 / 纳米抗体（VHH）CDR 从头设计 | 禁 Cys + 自动运行抗体可开发性缺陷（Liability）规则审计 |
| `protein-redesign` | 现有蛋白/食品酶稳定性或功能改造 | 使用 `design_mask` 局部重设计，保留骨架模板 |

2. **三段式工业工作流与坐标系防踩坑**
   - **阶段 1（规范预检）**：写完 `.yaml` 设计规范后，**先跑 `boltzgen check <spec.yaml>`** 并在 3D 结构查看器（Mol* / PyMOL）肉眼核对靶标结合位点高亮无误。
   - **mmCIF 残基编号致命陷阱**：所有残基索引均为 1-based，且**必须读取 mmCIF 的 `label_seq_id`**，严禁使用作者编号 `auth_seq_id`（PDB 常见跳号/插入码会导致结合位点完全错位）；链标识认准 `*_asym_id`。
   - **阶段 2（小样冒烟 → 大规模生成）**：先用 `--num_designs 50` 验证全链路、显存（Boltz ~6GB + ESMFold2 ~33GB）与输出合理性，再扩展至 `--num_designs 10000–60000` 并利用 `--reuse` 断点续跑。
   - **阶段 3（快速重跑多样性过滤）**：生成、逆折叠（SolubleMPNN）与复合物重折叠（Boltz-2/ESMFold2）成本最高；最终筛选只需 ~15 秒，可反复调用 `boltzgen run --steps filtering --budget <K>` 调节质量/多样性权衡与 `--config filtering filter_bindingsite=true` 结合位点接触硬门禁（注意：`bindsite_under_8rmsd` 实际度量的是距离阈值内的接触比例分数，且作用于生成结构而非重折叠结构）。

---

## 三、等变原子间势能面（MACE MLIP）与生成式无机晶体设计（MatterGen）

1. **MACE 等变力场训练与微调铁律**
   - **优先从预训练基座起步**：无机晶体/界面用 `MACE-MP`（配合 `dispersion=True` D3 色散修正），有机小分子/生物分子体系用 `MACE-OFF`，强极性/离子界面用 `MACE-Polar`。
   - **孤立原子参考能（`E0s`）决定 MD 是否炸飞**：
     - 从零训练：务必在训练集加入 `config_type=IsolatedAtom` 的 DFT 孤立原子能量，让模型拟合原子化能；避免 `--E0s="average"`（分子动力学易失稳）。
     - 微调基座模型：使用 `--E0s="estimated"`（通过最小二乘修正基座与目标 DFT 泛函的系统能量偏移）。
   - **超参缩放黄金法则**：
     - 恒定梯度更新步数启发式：$\text{max\_num\_epochs} \times \frac{N_{\text{train}}}{\text{batch\_size}} \approx 200{,}000$，数据量增大时加大 `batch_size` 并相应缩减 epoch。
     - 启用 `--stage_two`（后 ~20% epoch 提高能量项损失权重）与 `--ema`，显著压低能量 RMSE；异质数据（含周期性块体应力与孤立分子）必须给分子构型标注 `config_stress_weight = 0.0`。
     - 仅做推理评估或大模型微调时，可使用 `float32` 提速 ~2×，高精度声子/Hessian 计算保持 `float64`。
2. **MatterGen 属性引导晶体生成与 DFT 终验红线**
   - **多目标无分类器引导（CFG）**：微调检查点支持单属性或联合属性引导（如 `chemical_system` + `energy_above_hull`，或 `dft_mag_density` + 供应链稀缺度 `hhi_score`）。默认引导系数 `--diffusion_guidance_factor=2.0`；过大将导致样本多样性崩塌或畸变晶体。
   - **评估管线（SUN 指标）**：使用 `mattergen-evaluate --relax=True --structure_matcher='disordered' --energy_correction_scheme='TRI2024'` 配合 `MatterSim` MLFF 弛豫计算 **S.U.N.（Stable, Unique, Novel）**。
   - **物理终验铁律（严禁跳过）**：MLFF（MatterSim / MACE）预测的凸包以上能量（$E_{\text{hull}}$）在冷门化学体系中可能与真实量子力学偏差数十 meV/atom。**MLFF 仅用于初筛与弛豫排序，任何宣称热力学稳定或投入合成的候选晶体，必须经过第一性原理 DFT（如 VASP/Quantum ESPRESSO）复核确认。**

---

## 四、交付前核验清单

- [ ] Boltz-2 亲和力是否区分了 Hit 初筛（概率头）与先导优化（$\log_{10}\text{IC}_{50}$ 头）并核查了配体原子数与靶标类型？
- [ ] BoltzGen 是否通过 `boltzgen check` 核验了 `label_seq_id` 位点坐标并先完成小样冒烟？
- [ ] MACE 微调是否采用 `--E0s="estimated"` 与 `--stage_two`，并按 20 万步更新量校准了 epoch/batch？
- [ ] MatterGen 筛选出的候选新材料是否已明确标注“MLFF 初筛结果，待 DFT 终验”？
