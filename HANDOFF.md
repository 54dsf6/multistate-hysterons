# HANDOFF.md — `multistate-hysterons` 项目交接文档（P0 冻结 → P1 启动）

- **交接日期**：2026-11-29
- **项目根目录**：`/Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons`
- **Git 里程碑**：tag `p0-frozen`（建议新对话直接将本目录设为工作区）
- **研究定位**：面向 **Physical Review Letters (PRL)** 的凝聚态/铁弹/应变玻璃与软物质理论物理研究 + **Lean 4 形式化证明**。核心主题：**线性耦合有序多态滞回子（Linearly Coupled Ordered Multistate Hysterons）的最小多周期门槛定理、严格对称破界构造与反演对称性周期选择机制**。

---

## 一、快速上手：新对话必读的“事实真相源”文件

请新对话先阅读以下 4 个核心文件以建立完整上下文（其余文件按需查阅）：

1. [MODEL_SPEC.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/MODEL_SPEC.md)（**v1.2，已冻结**）：一般有序 $q$-态、二态基准、铁弹/纯超弹性三态定义，三层耦合分类（$C=C^T$ / $C=D^{-1}J$ / 非互易），统一符号单侧事件语义 `(W, D)`，以及严格正裕量无雪崩见证验收标准。
2. [CLAIM_STATUS.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/CLAIM_STATUS.md)：全部命题（`T1a–T3`, `B1`）的查重等级、当前独立审计状态与证据路径总账。
3. [proofs/theorem_n2_reciprocal_nogo_v3.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/proofs/theorem_n2_reciprocal_nogo_v3.md)（**v3.1，已通过第三轮独立手工数学审计**）：`Theorem 1a` 完整严格证明。
4. [docs/audit_round3_T1a_v3_T3.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/docs/audit_round3_T1a_v3_T3.md)：最新第三轮独立审计结论与剩余 P1/P2 任务标准。

### 仓库目录地图
```text
multistate-hysterons/
├── HANDOFF.md                                      # 本交接文档
├── MODEL_SPEC.md                                   # 冻结数学模型契约 (v1.2)
├── CLAIM_STATUS.md                                 # 命题与审计状态总账
├── proofs/
│   ├── theorem_n2_reciprocal_nogo.md               # v1（历史）
│   ├── theorem_n2_reciprocal_nogo_v2.md            # v2（历史）
│   └── theorem_n2_reciprocal_nogo_v3.md            # v3.1（当前冻结版，独立手工审计 PASS）
├── witnesses/
│   ├── n3_superelastic_b0_symmetric_t5_robust.json # T2b：b=0 纯超弹性对称 T=5（独立精确 PASS）
│   ├── n3_tristate_symmetric_t2_robust.json        # T2a：铁弹对称 T=2（独立精确 PASS）
│   ├── n3_ferroelastic_bnonzero_symdrive_t2_robust.json # T2a 对称驱动 [-130,+130] 控制变量版
│   ├── n3_ferroelastic_b0_symmetric_t3_robust.json # T2c：b=0 铁弹对称 T=3（主分支 PASS）
│   ├── n3_binary_weighted_reciprocal_t2_robust.json# B1：二态加权互易 N=3 T=2（主分支 PASS）
│   └── n3_tristate_symmetric_t2_original_zeromargin.json # 零裕量回归用例（必须 REJECT）
├── scripts/
│   ├── verify_witness.py                           # 零依赖精确 Fraction 独立验收器
│   ├── build_witnesses.py                          # 见证生成脚本
│   ├── find_symdrive_bnonzero_t2.py                # 对称驱动有偏置 T=2 控制变量脚本
│   ├── solve_n2_avalanche_free.py                  # T1c：N=2 非互易三态无雪崩 T=2 LP 求解器
│   ├── solve_completeness_suite.py                 # T1c：N=2 非互易三态全周期 T=2..9 枚举
│   └── solve_b0_all_Q4.py                          # T3：b=0 N=3 对称驱动全部 Q4 精确枚举（无 Z2）
├── tests/
│   └── test_audit_boundary_cases.py                # 5 项正/反向边界回归测试（全部 PASS）
├── reports/
│   ├── q4_exact_recheck_independent.py             # 独立分支 HiGHS + 精确 Fraction Farkas 复算脚本
│   └── q4_exact_recheck_independent.log            # 独立复算日志（4,386 精确 UNSAT 证书全通过）
├── docs/
│   ├── novelty_check_brief.md                      # 查重任务书
│   ├── novelty_audit_branch1.md                    # 独立查重分支 1（含 Meulblok & van Hecke 基准）
│   ├── novelty_audit_branch2.md                    # 独立查重分支 2（20 篇一手文献全文核对）
│   ├── independent_audit_T1a_T2b.md                # 第 1 轮独立审计（T2b PASS）
│   ├── reaudit_T1a_v2.md                           # 第 2 轮独立审计（抓出 P0-A/B/C 与 Z2 问题）
│   └── audit_round3_T1a_v3_T3.md                   # 第 3 轮独立审计（T1a PASS + T3 Q4 独立复核 PASS）
├── certificates/                                   # 待 P1 存放持久化精确有理数 Farkas 证书包
└── lean/                                           # 待 P1 搭建 Lean 4 形式化证明工程
```

**一键回归自检命令**（新对话接手后可先跑一遍确认基线绿灯）：
```bash
cd /Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons
python3 tests/test_audit_boundary_cases.py && python3 scripts/verify_witness.py witnesses/*.json
```

---

## 二、当前已确立的核心成果（三支柱架构）与严格表述边界

经过两轮独立文献查重与三轮独立数学/计算审计，项目已冻结以下 **三大独立过审支柱**：

### 支柱 1：`T1a` — $N = 2$ 同号耦合有序任意 $q$-态普适禁行定理（**INDEPENDENT MANUAL PROOF PASS**）
* **结论**：在 `MODEL_SPEC.md` v1.2 统一符号单侧语义 `(W, D)` 下，对任意有限有序实态集合 $S_1, S_2$（$q_1, q_2 \ge 2$，不要求阈值单调）与任意分段单调周期标量驱动 $U(t)$：
  * **Branch A**：$C_{12}C_{21} > 0$（涵盖全部非零严格对称与加权互易耦合）+ `G-turn` + `G-sep` $\implies$ 稳定域上所有周期轨道 $T = 1$（二维对偶偏序 $\preceq_\sigma / \preceq_{-\sigma}$ + 稳定屏障 + 象限不可穿越证明）；
  * **Branch B**：单向耦合（$C_{12}=0, C_{21}\neq 0$）+ `G-turn` + `G-cross`（$\Theta_1 \cap \Theta_2 = \emptyset$）$\implies T = 1$（一维稳定初态单调跳跃与任意部分松弛交错不变性）；
  * **Branch C**：解耦（$C_{12}=C_{21}=0$）+ `G-turn` $\implies T = 1$。
* **立题价值与审稿防线**：
  * 直接回应 **Lindeman & Nagel (*NJP* 2025, `arXiv:2403.01679`)** 的公开开放问题；
  * 正面反杀“二态编码质疑”：把 $2(q-1)$ 个二态位打包进 $N=2$ 个有序共享场互易单元后多周期数为 **0**（对比 4 个独立严格对称二态有 68 类，$T=2,3$）；
  * 明确区分于 4 态 *toggleron*（Meulblok & van Hecke, *NJP* 2026）和二维非单调三势阱（Lindeman et al., *PRL* 2023）。
* **严禁越界表述**：这是泛型、确定性无记忆终止松弛下的定理，不得省略泛型假设或宣称自动覆盖任意受约束物理子族或任意退化参数。

### 支柱 2：`T2a` & `T2b` — $N = 3$ 严格对称有序三态破界构造（**INDEPENDENT EXACT WITNESS PASS**）
* **`T2b` 皇冠见证**（`witnesses/n3_superelastic_b0_symmetric_t5_robust.json`）：
  * 参数：$b = (0,0,0)$、纯超弹性 $r = (7, 1, 1) > 0$、$f = (10, 9, 4)$、严格对称耦合 $C_{\text{off}} = (-14, -13, -9)$、对称拉压驱动 $U \in [-10, +10]$、初态 $(1,-1,-1)$。
  * 独立精确 `Fraction` 复核结果：**16 次单步事件、0 雪崩、最小切换后稳定裕量 `1`、最小竞争阈值间隔 `1`、最小端点稳定裕量 `2`**；$P$、半周期映射 $Q = R \circ F_\uparrow$ 以及等权宏观总应变 $S = \sum s_i$（低场序列 `(-1,-1,0,-1,-1)`）的最小周期均为 **5**。
  * **文献突破**：不仅打破二态严格对称 $N \ge 4$ 下界（Keim & Paulsen 2021; Meulblok & van Hecke *NJP* 2026 Table SI），还**在无雪崩基本周期高度上直接反超二态严格对称 $N = 4$ 的 $T_{\max} = 3$ 上界**，并直接承接 Faulí & van Hecke (*Sci. Adv.* 2026) 的单个三稳态单元实验。
* **`T2a` 铁弹 $T=2$ 见证**（`n3_tristate_symmetric_t2_robust.json` 及对称驱动控制变量版 `n3_ferroelastic_bnonzero_symdrive_t2_robust.json`）：$b = (-50,-50,-70)$、$U \in [-130,+130]$ 下 14 事件、0 雪崩、最小裕量 `1`、宏观 $S$ 周期 2。

### 支柱 3：`T3 (Q4)` — 零偏置对称驱动无雪崩 $T = 2$ 严格禁行（**INDEPENDENT EXACT RECHECK PASS**）
* 在 $b = (0,0,0)$、$N = 3$、严格对称 $C = C^T$、对称驱动 $[-U_0, +U_0]$、严格正裕量无雪崩铁弹/超弹性三态模型下：
  * 经严格双射 `Z4 × S3` 约化（已移除有缺陷的 `Z2` 商）：**1,980** 个 $Z_4$ 独立状态四环 $\to$ **341** 个规范类 $\to$ **1,713** 条闭合路径 $\to$ **`0 SAT`**。
  * 已由独立脚本 `q4_exact_recheck_independent.py`（SciPy HiGHS + 精确 `Fraction` 重建）复算通过：**6,180** 个唯一非平凡 LP 组（1,794 精确 SAT 前缀 + **4,386 精确 UNSAT Farkas/Gordan 证书** $y \ge 0, \sum y=1, A^T y = 0$ 逐条校验通过），且 `T2b` 的 $Q$ 五周期正对照全部行裕量 $\ge 1$。
* **严禁越界表述**：目前**仅证明了 $T = 2$（$Q=4$）禁行**，尚未排除 $T = 4, 6, \dots$（$Q = 8, 12, \dots$），因此**不得提前宣称“完整偶周期选择定则已证明”**；也不得将 `b != 0` 宣称为无条件“随机场必要且充分”（需进一步区分均匀偏置与零均值非均匀随机场 $\sum b_i = 0$）。

### 明确止损项（不作为核心原创卖点）
* 二态 $N = 3$ 对称禁行（无雪崩）与 $N = 4$ 对称 $T = 3$（6 类）已被 **Meulblok & van Hecke (*NJP* 2026, `arXiv:2505.09517`, Table SI)** 发表，仅作对比基线；
* 被动弹性二态 $N = 3$ 的 $T = 2$ 已有 **Shohat & van Hecke (*PRL* 2025, Fig. 4a)** 实现，我们的 `B1` 加权互易 $C = D^{-1}J$ 见证仅作为三层耦合分类的精炼代数澄清。

---

## 三、本机环境现状

* OS：macOS；Python 3.9，仅预装 `numpy`（`scipy`、`sympy`、`z3`、`lean`/`lake` 当前本机均未安装）。
* 现有项目脚本（`verify_witness.py`、`solve_*.py`、`test_audit_boundary_cases.py`）均零外部依赖（仅用 Python 标准库 + `numpy`）。
* 下一阶段若需运行 `q4_exact_recheck_independent.py` 或导出精确有理数 Farkas 证书，可用 `uv` / `venv` 安装 `scipy`（或写纯 `Fraction` 精确单纯形/高斯消元重建）；若启动 Lean 4，需先安装 `elan`。

---

## 四、下一步工作计划（P1 → P2，按优先级排序）

### P1-1（最高优先级）：Lean 4 形式化证明工程（`lean/`）
* **目标**：将已冻结的 `MODEL_SPEC` v1.2、`T1a v3.1` 核心定理与 `T2a`/`T2b` 整数正裕量见证通过 Lean 4 内核 **0 `sorry`** 机器认证。
* **建议分步顺序**：
  1. 在本机安装 `elan` / Lean 4（初始化 `lean/` Lake 工程，尽量减少对重型 Mathlib 编译的阻塞，有限偏序/整数算术可先用 Lean 4 core + `Init`/`Std` 或按需引入轻量 Mathlib 模块）；
  2. **第一里程碑**：形式化 **1D 部分松弛单调引理（`Lemma 4a`）** + **2D 稳定屏障、反链与象限穿越核心（`Lemmas 1–3`）**；
  3. **第二里程碑**：形式化 **Lyapunov 能量下降引理** + **`T2b`（16 步 $T=5$）与 `T2a`（14 步 $T=2$）整数正裕量见证的精确校验定理**；
  4. **第三里程碑**：接入符号单侧事件语义 `(W, D)` 与 `Branch A/B/C` 完整串联。
* **验收标准**：`lake build` 退出码 0、全仓库 0 `sorry`、`#print axioms` 仅含标准 Lean 公理、保存完整构建日志至 `reports/lean_build.log`。

### P1-2：冲击 `T3` 更高偶周期（$Q = 8, 12, \dots$）与持久化精确 Farkas 证书包（`certificates/`）
* **目标 A（攻克完整奇偶选择猜想 `T3 Full`）**：
  * 先推导或穷举 $b = 0, N = 3, C = C^T$ 对称驱动下低场稳定构型数上界（`T2b` 中为 7 个）与结构性限制，优先用精确 LP 枚举或定向优化检验 **$Q = 8$（即 $T = 4$）** 是否存在！
  * **分支决策**：若找到 $T = 4$ 反例，立即撤销“全偶周期禁行”猜想、固化精确整数 $T=4$ 见证，并转为精准刻画“为何偏偏 $T=2$ 禁行而 $T=3,4,5$ 存在”；若 $Q=8, 12, \dots$ 均禁行或找到结构性证明，则拿下完整奇偶选择定理！
  * 同时补测**零均值非均匀随机场（$\sum b_i = 0$）+ 对称驱动 $[-U_0, +U_0]$** 下的纯超弹性 $T = 2$（或证明需净偏置/驱动偏心）。
* **目标 B（持久化证书包与 `T1c` / `T1b` 独立化）**：
  * 将 `T3 (Q4)` 的全部 4,386 组 UNSAT 精确有理数 Farkas 证书（规范整数行 $A$ + 非负有理向量 $y$，校验 $A^T y = 0, \sum y = 1$）与 `T1c`（$N=2$ 非互易三态无雪崩 $T=2\dots 9$）全部不可行证书持久化导出到 `certificates/q4/` 与 `certificates/n2_tristate/`，配独立零依赖 `Fraction` 证书核验器；
  * 将 `T1b`（$N=2, q=4$ 非互易非单调 $T=2$ 边界反例）导出为严格有理数 JSON 见证。

### P1-3（投稿前必做）：新命题专项文献查重
* 重点检索以下两块（此前两轮查重主要覆盖滞回子学派，尚未专门覆盖数学动力系统老文献）：
  1. **二维单调动力系统理论**（Hirsch、Hal Smith、cooperative/competitive 2D monotone maps）中是否已有可直接推出 `T1a`（双单元同号离散滞回子 $T=1$）的现成定理；
  2. **$\mathbb{Z}_2$ 反演等变映射 $P = Q^2$ 下的周期奇偶禁行**（尤其检查滞回/磁学/力学文献是否讨论过 $Q=4$ 不可行现象）。

### P2：应变玻璃/铁弹物理可实现性与 PRL 出版图
* **真实弹性核检验（`C2`）**：验证二维/三维铁弹相容性核（St. Venant / Eshelby 偶极-四极核 $U(\mathbf{r}) \propto \cos(4\theta)/r^2$ 或 3D 核）下，3 个局域铁弹纳米畴的几何排布能否产生满足 `T2b`（或近似开邻域内）的全反铁磁对称阻挫耦合矩阵 $C_{12}, C_{13}, C_{23} < 0$；
* **宏观可观测性与实验预测（`C3`）**：计算并绘制 `T2b`（$T=5$）与 `T2a`（$T=2$）的完整宏观应力-应变滞回环 $\bar{\varepsilon}(U)$、奥氏体母相分数 $f_A(U)$、单圈滞回耗散 $\Delta W_n$，讨论多畴/团簇系综平均下的信号保留条件与可证伪实验方案；
* **PRL 论文框架起草**：暂定主标题 *Minimal Conditions for Subharmonic Memory in Linearly Coupled Ordered Multistate Hysterons*（三支柱：`T1a` + `T2b` + `T3 Q4`，附 Lean 4 形式化与精确证书作为 Supplemental Material）。

---

## 五、给新对话的硬纪律（必须沿用）

1. **严禁把数值扫描写成证明、严禁把 `float64` 单纯形结果称为精确证书**（必须用 `fractions.Fraction` 验算解或 Farkas 对偶 $A^T y = 0, \sum y = 1, y \ge 0$）；
2. **任何枚举/剪枝脚本必须先过正例自检（如 `T2b` $T=5$）并严格论证对称约化为双射**（吸取此前 `Z2` 商教训）；
3. **发现反例立刻更新 `CLAIM_STATUS.md`**，绝不事后暗改模型假设掩盖反例；
4. **严格区分子类**：`strict_symmetric` vs `weighted_reciprocal`；`avalanche-free` vs `general avalanche`；`isolated superelastic` vs `coupled cluster zero-field recovery`；`T=2 forbidden` vs `all even T forbidden`；
5. **每次重大定理或证书包完成后，保留给独立分支做对抗式审计的接口**。
