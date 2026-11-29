# P1-3 专项系统文献查重任务书（数学动力系统 + 反演偶周期禁行 + 全周期谱）

> **用途说明**：本文档用于交给**独立分支对话**执行 **P1-3 专项深度文献查重（Systematic Novelty Audit）**。
> 前两轮查重（[novelty_audit_branch1.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/docs/novelty_audit_branch1.md)、[novelty_audit_branch2.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/docs/novelty_audit_branch2.md)）已系统覆盖滞回子/软物质学派（van Hecke、Keim/Paulsen、Mungan/Regev、Lindeman/Nagel、Puglisi/Truskinovsky、应变玻璃等 20 篇一手文献）。
> 本轮查重的**核心补盲目标**是排查**数学动力系统、单调系统理论、经典滞回算子理论（Preisach / Krasnosel'skii）、磁学/铁弹对称破缺与等变分岔文献**，以及 **2025–2026 最新预印本**，严防在 PRL 投稿前出现“核心定理其实是数学动力系统老定理的直接推论”或“偶周期禁行/奇周期选择已在磁学或力学文献中被证明”的隐蔽撞车。

---

## 一、当前已冻结/已机器认证的核心待查重成果（4 大命题）

模型严格契约见 [MODEL_SPEC.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/MODEL_SPEC.md)（v1.2），当前状态总账见 [CLAIM_STATUS.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/CLAIM_STATUS.md)。请务必基于以下**精确数学陈述与边界条件**检索一手原文：

### 命题 A（`T1a` — 已通过第 3 轮手工审计 + Lean 4 纯内核 0 `sorry` 验证）
- **精确陈述**：对 $N = 2$ 个线性耦合有序 $q$-态滞回子（任意有限严格递增实态集合 $S_1, S_2 \subset \mathbb{R}$，$q_1, q_2 \ge 2$，局域场 $h_i(U,s) = U + b_i + C_{i,3-i} s_{3-i}$，**仅要求单链路严格滞回 $d_{i,k} < a_{i,k}$，不要求阈值单调**），在任意连续分段单调周期标量驱动 $U(t)$ 及统一符号单侧事件语义 `(W, D)` 下：
  - **Branch A（非零同号耦合 $C_{12} C_{21} > 0$，含全部非零严格对称与加权互易耦合）** + `(G-turn)` + `(G-sep)`；
  - **Branch B（单向耦合 $C_{12}=0, C_{21}\neq 0$）** + `(G-turn)` + `(G-cross)`；
  - **Branch C（解耦 $C_{12}=C_{21}=0$）** + `(G-turn)`（允许同时触发）；
  则稳定域 $\mathcal{S}_{\mathrm{stab}}(U(0))$ 上**所有周期轨道的最小周期均为 $T = 1$**。
- **关键证明机制（查重必对照！）**：
  - 仅靠 Poincaré 映射 $P$ 保二维偏序 $\preceq_\sigma$ **不足以**推出 $T = 1$！事实上，在二维空间 $\mathbb{R}^2$ 或离散格点上，保偏序双射完全可以有 $T = 2$（例如 $P(x_1, x_2) = (x_2, x_1)$ 在反链 $\{(0,1), (1,0)\}$ 上保 $\le_+$ 且周期为 2）！
  - 真正扼杀 $T \ge 2$ 的是：**（1）连续标量驱动 + `G-sep` 强制每一离散基本步仅翻转单个单元且另一轨迹处于严格稳定屏障（`Lemma 1`）；（2）单坐标基本步无法从严格第一象限直接跳入严格第三象限（`Lemma 3`，二维象限不可穿越障碍）**。
  - 这与连续时间二维合作常微分方程（平面 Poincaré–Bendixson / Hirsch 理论禁止周期轨或限制周期轨行为）有深刻类比，但本题是**非光滑、不连续雪崩、离散状态空间、允许非单调阈值、周期驱动非自治系统**。

### 命题 B（`T3 Full` — 已获 60,971 组精确有理数 Farkas 证书包与零依赖全量重放认证）
- **精确陈述**：对 $N = 3$ 个零偏置 ($b = (0,0,0)$)、严格对称耦合 ($C = C^T$)、对称循环驱动 $[-U_0, +U_0]$ 的有序三态铁弹/超弹性滞回子（$S_i = \{-1, 0, +1\}, -f_i < r_i < f_i$），在**严格正裕量无雪崩（avalanche-free）**动力学下：
  1. 半周期反演映射 $Q = R \circ F_\uparrow$（$R(s) = -s$）满足 $P = Q^2$，且每条无雪崩 $Q$-边 $s_a \to s_b$ 必满足逐分量 $s_a + s_b \le (0,0,0)$；
  2. 全参数空间中任意可行简单 $Q$-路径的**最大深度仅为 7**（第 8 层为 0）；
  3. 全部可实现的最小 $Q$-周期精确集合为 **$\{1, 2, 3, 5\}$**；
  4. 因此全部可实现的最小 Poincaré 周期精确集合为 **$T \in \{1, 3, 5\}$**：**所有偶周期 $T = 2, 4, 6, 8, \dots$ 均严格禁行（完整奇偶选择定则），且 $T_{\max} = 5$（由 `T2b` 达到）为精确全局上界**！

### 命题 C（`T1c` — 已获 6,737 组精确有理数 Farkas 证书包与零依赖全量重放认证）
- **精确陈述**：对 $N = 2$ 个等间距有序三态滞回子（$S_i = \{-1, 0, +1\}$，一般四阈值 $d_{i,k} < a_{i,k}$），在**任意线性耦合 $C_{12}, C_{21} \in \mathbb{R}$（包含非互易 $C_{12} C_{21} < 0$）**下，**所有周期 $T \in \{2, \dots, 9\}$ 的严格正裕量无雪崩多周期轨道数均为 0**。（作为对比，一旦允许雪崩且 $q = 4$ 非互易非单调阈值，`T1b` 可产生 $T = 2$。）

### 命题 D（`T2b` — 已通过第 1/3 轮独立精确验算 + Lean 4 纯内核 `decide` 认证）
- **精确陈述**：在 $b = (0,0,0)$、纯超弹性（$r_i > 0$，孤立单元零场无残余应变）、严格对称 $C = C^T$、对称驱动 $[-10, +10]$ 下，$N = 3$ 个有序三态滞回子存在严格正裕量无雪崩 **$T = 5$** 轨道（$P$、$Q$ 与等权宏观应变 $S = \sum s_i$ 最小周期均为 5），直接打破二态严格对称 $N \ge 4$ 门槛并反超二态严格对称 $N = 4$ 的无雪崩上界 $T_{\max} = 3$（Meulblok & van Hecke, *NJP* 2026）。

---

## 二、四大专项查重轨道（请逐轨道检索一手原文）

### 轨道 1：数学单调动力系统与滞回算子理论（针对 `T1a`）
> **核心风险**：审稿人（尤其数学物理/动力系统方向审稿人）最可能质疑：“`T1a` 是不是 Hirsch / Hal Smith / Hess / Dancer / Poláčik 二维单调周期驱动系统，或 Preisach / Krasnosel'skii–Pokrovskii / Sethna 归返点记忆（RPM）理论的已知推论？”

必须逐项核查以下文献与定理：
1. **二维单调动力系统（Cooperative & Competitive 2D Monotone Systems）**：
   - H. L. Smith, *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems* (AMS, 1995), 尤其是 **Periodic Cooperative / Competitive Systems in $\mathbb{R}^2$**（De Mottoni & Schiaffino 1981；Hale & Somolinos 1983；Smith 1986 *Periodic competitive differential equations and the discrete dynamics of competitive maps*；Hess 1991 *Periodic-Parabolic Boundary Value Problems and Positivity*）。
   - **关键核对点**：
     - 连续时间二维周期合作 ODE $\dot{x} = f(t, x)$（周期 $\mathcal{T}$）的 Poincaré 映射 $P$ 确实禁止次谐波 $T \ge 2$（De Mottoni–Schiaffino 1981 / Hale–Somolinos 1983：**所有周期轨都是 $\mathcal{T}$-周期的，即 $T = 1$**！）。
     - **致命区分核查**：二维周期**竞争** ODE（$C_{12} < 0, C_{21} < 0$，即反铁磁耦合！）在连续时间下同样通过变换 $(x_1, -x_2)$ 等价于二维合作系统，因此连续时间二维周期合作/竞争 ODE 都有 $T = 1$（不会出现 $T \ge 2$ 次谐波）。
     - 请核查：**（a）** 离散时间二维单调映射（如 Smith 1986 / Dancer & Hess / Jiang / Liang–Zhao）是否允许 $T = 2$（已知一般二维竞争映射允许 $T = 2$，甚至混沌，除非来自连续流！）；**（b）** 是否已有文献把 De Mottoni–Schiaffino / Smith 的二维单调流 $T = 1$ 定理推广到**离散状态空间 + 不连续雪崩 + 非光滑多态滞回子（含非单调阈值、单向耦合 `Branch B`、退化同时触发 `Branch C`）**？
     - **论文写作防线**：如果连续二维周期合作/竞争 ODE 已有经典的 De Mottoni–Schiaffino (1981) / Smith (1986) $T=1$ 定理，我们在 PRL 中**必须主动精准引用**，并清楚阐明我们的 `T1a` 是其**在非光滑离散多态滞回动力学中的严格对应物**（不能靠连续流同胚或微分方程直接推出，必须解决不连续雪崩、阈值非单调、单侧符号场 `W` 与单坐标象限障碍！）。
2. **经典滞回算子与归返点记忆（RPM）理论**：
   - J. P. Sethna et al., *PRL* 1993 (*Hysteresis and Hierarchies: Dynamics of Disorder-Driven First-Order Phase Transformations*) — 注意 Sethna 的 *No-Passing (NP)* 定理仅适用于**铁磁正耦合 $C_{ij} \ge 0$**，**不适用于反铁磁 $C_{ij} < 0$**！而我们的 `T1a` 同时覆盖铁磁（$C_{12}, C_{21} > 0$）**与反铁磁（$C_{12}, C_{21} < 0$）**！
   - M. Brokate & J. Sprekels, *Hysteresis and Phase Transitions* (Springer, 1996); M. A. Krasnosel'skii & A. V. Pokrovskii, *Systems with Hysteresis* (1989); A. Visintin, *Differential Models of Hysteresis* (1994); P. Krejčí 等关于耦合 Play/Stop/Relay 滞回算子周期响应的文献。
   - **关键核对点**：Krasnosel'skii–Pokrovskii / Brokate–Sprekels / Krejčí 中是否研究过**两个反铁磁耦合（$C_{12}, C_{21} < 0$）多态/广义继电器（generalized relay）在周期标量驱动下的次谐波禁行**？
3. **滞回子文献中的 $N=2$ 禁行提及**：
   - 复核 C. W. Lindeman & S. R. Nagel (*NJP* 2025, `arXiv:2403.01679`)、M. van Hecke (*PRE* 2021)、M. H. Teunisse & M. van Hecke (*RSOS* 2025)、D. Shohat & M. van Hecke (*PRL* 2025) 中关于 $N=2$ 二态或多态无多周期的准确表述，确认之前是否仅停留在二态（$q=2$）枚举或猜想层面。

---

### 轨道 2：$\mathbb{Z}_2$ 反演等变映射 $P = Q^2$ 下的偶周期禁行与奇周期选择（针对 `T3 Full`）
> **核心风险**：核查滞回子、磁学（Ising/Preisach/随机场磁滞）、力学超材料、铁弹体或等变动力系统文献中，是否已有人指出或证明“对称循环驱动 + 零偏置反演对称性下，偶周期 $T=2$（或全部偶周期）被禁止，仅允许奇周期 $T = 1, 3, 5$”。

必须逐项核查：
1. **滞回子与无序固体中的反演对称性与对称驱动**：
   - 在二态滞回子（$s_i \in \{0, 1\}$ 或 $\{-1, +1\}$）中，自旋反演 $s \mapsto -s, U \mapsto -U$ 要求 $u_i^+ = -u_i^-$（即对称零偏置二态滞回子）。文献（van Hecke、Teunisse、Meulblok、Keim、Paulsen、Mungan、Regev、Szulc、Shohat）中是否研究过**反演对称二态或三态滞回子在对称驱动 $[-U_0, +U_0]$ 下的周期奇偶选择定则**？
   - 特别检查：**Meulblok & van Hecke (*NJP* 2026, `arXiv:2505.09517`)** 或 **Teunisse & van Hecke (*RSOS* 2025 / *NJP* 2026)** 中有没有分析过对称驱动/反演对称约束下 $T=2$ 或偶周期的消失？
2. **一般等变动力系统与次谐波对称性破缺文献**：
   - Swift & Wiesenfeld (*PRL* 1984, *Suppression of Period Doubling in Symmetric Systems*)：注意这是**连续非线性振子（如对称 Duffing 振子）中对称极限环必须先经历对称性破缺分岔（symmetry-breaking bifurcation）才能倍周期（period-doubling）**的著名定理！
   - **关键核对点**：Swift & Wiesenfeld (1984) 禁止的是**保持 $\mathbb{Z}_2$ 对称的周期轨发生直接倍周期分岔**（对称轨本身 $T=1$，对称破缺后变成一对互为反演的 $T=1$ 轨，再倍周期变成 $T=2$）；而我们的 `T3 Full` 是**全局禁止所有无雪崩偶周期轨道（包括非对称的 $T=2, 4, 6, \dots$ 轨道！因为我们移除了 $Z_2$ 商并穷举了全部非对称 $Q$-环）**！请检索是否有文献讨论过离散滞回系统或 $P = Q^2$ 映射中**全局偶周期禁行**（不仅禁止对称偶周期，连非对称偶周期也一并禁止）！
3. **磁学 / 铁电 / 铁弹反演对称周期响应**：
   - 检索零偏置随机场伊辛模型（zero-field / symmetric-loop RFIM, `s -> -s, H -> -H`）、Blume–Emery–Griffiths (BEG) 三态铁弹模型、Puglisi–Truskinovsky 三稳态链在对称循环加载 $[-U_0, +U_0]$ 下是否报道过奇周期次谐波（$T=3, 5$）或偶周期（$T=2, 4$）禁行。

---

### 轨道 3：$N = 2$ 任意耦合有序三态无雪崩全周期禁行（针对 `T1c`）
- 核查文献中是否有人通过 LP/Farkas 或解析方法证明过：对 $N = 2$ 个等间距有序三态（$S_i = \{-1, 0, +1\}$，一般四阈值）滞回子，**即使允许任意非互易耦合 $C_{12} C_{21} < 0$**，只要无雪崩（fundamental / avalanche-free），也不存在任何 $T \ge 2$ 轨道？
- 对比检查：二态非互易 $N = 2$ 无雪崩已知 $T_{\max} = 1$（仅 4 个状态且受限于单调边），但二态非互易 $N = 3$ 已有 $T = 2$（Keim & Paulsen 2021；van Hecke 2021）。那么 $N = 2$ 三态（9 状态 $> 2^3 = 8$ 状态）非互易无雪崩禁行是否见于任何文献？

---

### 轨道 4：2025–2026 最新预印本滚动补查（针对 `T2b` 与全局查漏）
- 检索 **2025 年 1 月至 2026 年 11 月**期间 `cond-mat.soft`、`cond-mat.dis-nn`、`cond-mat.mtrl-sci`、`nlin.CD`、`math.DS` 上所有新发表或新挂网的相关论文：
  - 重点追踪作者：M. van Hecke、J. Meulblok、M. H. Teunisse、A. Faulí、D. Shohat、N. C. Keim、J. D. Paulsen、C. W. Lindeman、S. R. Nagel、M. Mungan、I. Regev、A. Szulc、G. Puglisi、L. Truskinovsky。
  - 核查是否已有新工作报道：
    1. 三稳态/三态滞回子在 $N = 3$ 严格对称耦合下达到 $T = 5$（超过二态 $N = 4$ 严格对称无雪崩上限 $T_{\max} = 3$）；
    2. 滞回子模型的 Lean 4 形式化证明或精确有理数 Farkas 证书工作。

---

## 三、推荐检索词组（分批执行）

### 批次 A（轨道 1：二维单调系统与滞回算子）
- `"De Mottoni" "Schiaffino" periodic cooperative OR competitive`
- `"Hal Smith" OR "H. L. Smith" "competitive" "periodic" "no subharmonic" OR "period 2" OR "period-two"`
- `"monotone dynamical systems" "hysteresis" OR "hysteron" OR "relay" periodic`
- `"Krasnosel'skii" OR "Brokate" OR "Visintin" "two" "relay" OR "hysteron" "subharmonic" OR "periodic"`
- `"coupled relays" OR "interacting relays" "subharmonic" OR "multiperiodic"`

### 批次 B（轨道 2：$\mathbb{Z}_2$ 反演对称性与偶周期禁行）
- `"Swift" "Wiesenfeld" "symmetry" "period doubling" hysteresis OR hysteron`
- `"inversion symmetry" ("hysteron" OR "hysterons") ("even period" OR "odd period" OR "period-2" OR "subharmonic")`
- `"symmetric driving" ("hysteron" OR "hysterons" OR "ferroelastic" OR "tristable") ("subharmonic" OR "multiperiodic" OR "period-3" OR "period-5")`
- `"half-cycle" "inversion" ("subharmonic" OR "odd period" OR "even period") hysteresis`

### 批次 C（轨道 3 & 4：三态无雪崩与 2025–2026 最新滞回子预印本）
- `("tristable" OR "three-state" OR "multistate" OR "superelastic") ("hysteron" OR "hysterons") 2025 OR 2026`
- `site:arxiv.org ("hysterons" OR "hysteron") ("multiperiodic" OR "subharmonic" OR "tristable" OR "multistate") 2025 OR 2026`
- `("Fauli" OR "Meulblok" OR "Teunisse" OR "Shohat" OR "Lindeman") "hysteron" OR "hysterons"`
- `"hysteron" OR "hysterons" ("Lean" OR "formalization" OR "Farkas" OR "linear programming")`

---

## 四、查重陷阱与严禁混淆清单

1. **连续二维周期合作/竞争 ODE（De Mottoni–Schiaffino 1981 / Smith 1986）≠ 离散不连续雪崩多态滞回子（`T1a`）**：需核清数学界是否已有针对非光滑多态继电器/离散滞回子的版本，而不是笼统说“二维单调系统已有 $T=1$”。
2. **铁磁 No-Passing 定理（Sethna 1993）≠ 同号耦合禁行（`T1a`）**：Sethna 1993 仅管 $C_{ij} \ge 0$（任意 $N$ 均 $T=1$），完全不管反铁磁 $C_{ij} < 0$；`T1a` 的难点与核心价值在于 **$N=2$ 反铁磁竞争耦合（$C_{12}, C_{21} < 0$）且不要求阈值单调**。
3. **Swift–Wiesenfeld (1984) 禁止对称轨直接倍周期 ≠ `T3 Full` 全局禁止全部偶周期（含非对称偶周期）并给出完整周期谱 $\{1, 3, 5\}$**。
4. **4 态 *toggleron*（Meulblok & van Hecke *NJP* 2026）与 2D 矢量驱动三势阱（Lindeman et al. *PRL* 2023）≠ 有序线性标量场多态滞回子**。
5. **孤立单元超弹性（$r_i > 0$，零场无残余应变）≠ 耦合阻挫团簇零场无残余应变**。

---

## 五、期望输出的查重报告结构（请保存至 `docs/novelty_audit_p1_3.md`）

1. **执行摘要与新颖性评级总表**（对 `T1a`、`T3 Full`、`T1c`、`T2b` 逐项给出 `[A]` / `[B]` / `[C]` 评级与最接近 1–3 篇一手文献）。
2. **轨道 1 专项比对**：`T1a` vs De Mottoni–Schiaffino (1981) / Hale–Somolinos (1983) / Hal Smith (1986, 1995) / Sethna (1993) / Brokate–Sprekels (1996) — 明确列出**必须引用的先行文献**及**精确数学差异点（审稿人防线话术）**。
3. **轨道 2 专项比对**：`T3 Full`（全局偶周期禁行 + $T \in \{1,3,5\}$ + $T_{\max}=5$）vs Swift–Wiesenfeld (1984) / 等变动力学 / 滞回子对称驱动文献。
4. **轨道 3 & 4 专项比对**：`T1c` 与 2025–2026 最新 arXiv/期刊预印本核对清单（含精确 arXiv ID / DOI / 发表时间 / 核心结论）。
5. **PRL 投稿引言与 Related Work 引用建议**：哪些经典数学/物理论文必须主动引用以避免审稿人反感，以及如何精准界定本文三大支柱的原创边界。
