# 耦合滞回子（二态 vs 三态铁弹/应变玻璃）多周期与禁行定理：文献查重任务书

> **用途说明**：本文档用于交给**分支对话**独立执行深度文献查重（Novelty Audit）。请围绕下方精确定义和 4 条核心待核查命题（Claim 1–4），系统检索近 10 年（重点 2019–2026）凝聚态物理、软物质、力学超材料与统计物理文献（arXiv `cond-mat.soft` / `cond-mat.dis-nn` / `cond-mat.mtrl-sci`、PRL、PRX、PRE、Sci. Adv.、PNAS、JMPS、RSOS、NJP），确认哪些结论**已被证明/构造**、哪些属于**真实研究空白**。

---

## 一、研究背景与精确数学模型

我们在探索与**应变玻璃（Strain Glass）/ 铁弹马氏体相变**紧密结合的离散记忆理论，目标是发掘适合 **AI + 求解器（LP/SAT/SMT）+ Lean 4 形式化证明**、且具备 **PRL 级物理意义**的严格定理或反例。

### 1. 对照模型：标准二态耦合滞回子（2-state Interacting Hysterons）
- $N$ 个单元，状态 $s = (s_1, \dots, s_N) \in \{0, 1\}^N$。
- 局域有效场：$h_i(U, s) = U + \sum_{j \neq i} C_{ij} s_j$（其中 $U$ 为单轴标量循环外驱动，$U \in [U_{\min}, U_{\max}]$，$C_{ii} = 0$）。
- 翻转规则（$u_i^- < u_i^+$）：
  - $s_i = 0 \to 1$ 当 $h_i > u_i^+$；
  - $s_i = 1 \to 0$ 当 $h_i < u_i^-$。
- 三种耦合层级区分（**查重时务必严格区分！**）：
  1. **严格对称耦合（Strictly Symmetric）**：$C = C^T$（对应保守弹性能 + 各单元对外场耦合权重相同 $\alpha_i \equiv 1$）。
  2. **加权互易耦合（Weighted Reciprocal / Symmetrizable）**：$C = D^{-1} J$，其中 $J = J^T$ 且 $D = \mathrm{diag}(\alpha_1, \dots, \alpha_N)$（$\alpha_i > 0$，对应保守弹性能 $E_{\text{int}} = -\frac{1}{2} s^T J s$ 但各畴施密特因子 $\alpha_i$ 不同）。
  3. **一般非对称/非互易耦合（Asymmetric / Non-reciprocal）**：$C \neq C^T$。

### 2. 核心研究模型：三态铁弹/超弹性耦合滞回子（3-state Ferroelastic / Strain-Glass Hysterons）
- $N$ 个铁弹纳米畴，状态 $s_i \in \{-1, 0, +1\}$：
  - $s_i = 0$：母相奥氏体（Austenite）；
  - $s_i = \pm 1$：一对对称马氏体剪切变体（Martensitic variants）。
- 局域有效场：$h_i(U, s) = U + b_i + \sum_{j \neq i} C_{ij} s_j$（$b_i$ 对应应变玻璃中点缺陷引起的局域随机应力偏置场）。
- 翻转规则（正向阈值 $f_i$、逆相变阈值 $r_i$，满足 $-f_i < r_i < f_i$；当 $r_i > 0$ 时为标准**超弹性双旗形 double-flag 滞回环**，当 $r_i < 0$ 时为**铁弹残余滞回**）：
  - $0 \to +1$ 当 $h_i > +f_i$；$0 \to -1$ 当 $h_i < -f_i$；
  - $+1 \to 0$ 当 $h_i < +r_i$；$-1 \to 0$ 当 $h_i > -r_i$。
- **保守弹性能泛函（严格对称耦合 $C = C^T$ 时）**：
  $$\Phi(s; U) = -\frac{1}{2} \sum_{i \neq j} C_{ij} s_i s_j - \sum_i (U + b_i) s_i + \sum_i \frac{f_i + r_i}{2} |s_i|$$
  固定 $U$ 下每次单步翻转均严格降低 $\Phi(s; U)$（$\Delta \Phi < -\frac{f_i - r_i}{2} < 0$），因此严格对称耦合下**永无动态自循环（self-loop）**，所有雪崩必有限步终止。
- **一般四阈值推广**（仅用于检验 $N=2$ 禁行猜想的最强版本）：$-1 \leftrightarrow 0$ 阈值为 $(d_1, a_1)$，$0 \leftrightarrow +1$ 阈值为 $(d_2, a_2)$，满足 $d_1 < a_1, d_2 < a_2, d_1 < a_2$。

---

## 二、需要逐条查重的 4 个核心命题（Claim 1–4）

> 请对以下 4 条命题**逐条检索一手原文**，不要仅依赖二手综述转述。

### Claim 1（潜在普适禁行定理）：$N = 2$ 多态滞回子无法多周期
- **我们的初步数值证据**：在 42,000 次全区间 $t$-graph 穷举扫描中（覆盖严格对称 $C = C^T$、加权互易 $C = D^{-1}J$、任意非对称 $C \neq C^T$、以及一般四阈值模型），$N = 2$ 个三态滞回子（共 $3^2 = 9$ 个状态，**多于二态 $N=3$ 的 $2^3 = 8$ 个状态**）产生的多周期轨道（$T \ge 2$）数为 **0**。
- **核心待核查问题**：
  1. 文献中是否已经研究过 **3-state / tristable / multistate / Potts hysterons** 在单轴标量循环驱动下的最小多周期单元数？
  2. 是否已经有人证明过（或提出过猜想）：“**$N = 2$ 个线性耦合 $q$-态滞回子在标量循环驱动下永远无法实现 $T \ge 2$**”？
  3. 反过来，文献中是否有人通过某种不同定义（例如非单调耦合、状态依赖耦合 $C_{ij}(s)$、允许 $-1 \leftrightarrow +1$ 直接跳变、或二维矢量驱动）在 $N = 2$ 三态单元上构造出了 $T \ge 2$？

### Claim 2（核心突破构造 — 已获小整数严格验算）：三态严格对称耦合在 $N = 3$ 打破二态对称 $N \ge 4$ 门槛
- **我们的初步严格发现**：
  - 在**严格对称耦合 $C = C^T$** 下，仅 **$N = 3$ 个三态铁弹滞回子**就能产生**完全无雪崩（avalanche-free）、动力学规则无关的精确 $T = 2$ 轨道**，已找到全小整数且经精确有理数验证的构造：
    $$b = (-1, -1, -3),\quad r = (1, -1, 2),\quad f = (5, 3, 3),\quad C = \begin{pmatrix} 0 & -6 & -8 \\ -6 & 0 & -8 \\ -8 & -8 & 0 \end{pmatrix},\quad U \in [-17, 9]$$
    循环态为 $(-1,-1,-1) \leftrightarrow (0,-1,-1)$，核心物理机制是**母相奥氏体态 $0$ 充当门控暂存位**。
  - 在**纯超弹性双旗形（所有 $r_i > 0$）+ 严格对称 $C = C^T$ + $N = 3$** 下，数值扫描也已命中无歧义的 **$T = 2$ 与 $T = 3$** 轨道。
- **核心待核查问题**：
  1. 文献中是否已有人在 **tristable / 3-state / multistate / ferroelastic hysterons** 模型里发现或证明过：$N = 3$ 严格对称耦合即可产生 $T = 2$ 或 $T = 3$ 次谐波轨道？
  2. 是否有力学超材料或铁弹链文献（尤其是 Martin van Hecke 组、Keim/Paulsen 组、Puglisi/Truskinovsky 组）已经报道过基于三稳态单元的 $N = 3$ 对称耦合次谐波/多周期响应或“中间态门控”机制？

### Claim 3（待与应变玻璃深度绑定的关键检验）：零偏置场 $b_i = 0$（反演对称）的约束
- **研究设想**（主分支正在同步测试）：若强加无点缺陷条件 $b_i = 0$（单滞回子满足严格的 $\pm 1$ 反演对称）及对称循环驱动 $[-U_0, +U_0]$，严格对称耦合的 $N = 3$ 三态滞回子能否仍产生 $T \ge 2$？如果不能（或门槛升高），则“点缺陷局域随机场 $b_i \neq 0$ 解锁保守弹性体次谐波记忆”将直接把理论与**应变玻璃掺杂物理**绑定。
- **核心待核查问题**：文献中是否讨论过反演对称性（$s \to -s, U \to -U$）或随机偏置场 $b_i$ 对二态/三态滞回子多周期轨道的禁行约束？

### Claim 4（基础对照组的一手原文核实）：二态滞回子已知严格界精确核对
- **必须从一手原文核实的具体问题**（防止引用二手摘要出错）：
  1. **二态严格对称耦合（$C = C^T$）下“$N = 3$ 严格不可能出现 $T \ge 2$”**：哪篇论文最先证明或声称了这一结论？它是严格数学证明（例如穷举全部 $t$-graph + LP 不可行性），还是仅基于数值采样？
  2. **二态加权互易耦合（$C = D^{-1} J, J = J^T, \alpha_i > 0$）**：我们探针在 $N = 3$ 搜到了无歧义的 $T = 2$。请核实 Keim & Paulsen (2021) / Lindeman & Nagel (2021) / van Hecke (2021) / Teunisse & van Hecke (2025) 对“reciprocal / symmetric / gradient / energy-based coupling”在 $N = 3$ 能否多周期的精确定义与结论！（特别注意他们有没有区分 $C = C^T$ 与 $C = D^{-1} J$！）
  3. **二态严格对称耦合（$C = C^T$）下 $N = 4$ 的最大周期 $T_{\max}^{\text{sym}}(4)$**：我们探针已搜到无歧义的 $T = 3$（纯反铁磁对称 $4\times 4$ 矩阵）。文献中已知的 $N = 4$ 对称耦合最大周期是多少？是否已经报道过 $T = 3$ 或更高？

---

## 三、必查的核心学派与文献范围

请务必覆盖以下 **6 个核心研究群体的工作（含 2024–2026 最新 arXiv 预印本）**：

1. **Martin van Hecke 组（AMOLF / Leiden）**：
   - M. van Hecke, *Profusion of transition pathways for interacting hysterons*, PRE 2021
   - M. H. Teunisse & M. van Hecke, *Transition Graphs of Interacting Hysterons: Structure, Design, Organization and Statistics*, arXiv:2404.11344 / RSOS 2025
   - M. H. Teunisse & M. van Hecke, *Interacting Hysterons with Asymptotically Small or Large Spans*, arXiv:2512.15449 / NJP 2026
   - D. Shohat, P. Baconnier, H. Bense, C. Sirote-Katz, M. van Hecke 等关于 *material bits / togglerons / mechanical hysterons / multistate metamaterials / rate-dependent hysterons* 的 2023–2026 论文。
2. **Nathan C. Keim & Joseph D. Paulsen 组**：
   - N. C. Keim & J. D. Paulsen, *Multiperiodic orbits from interacting soft spots in cyclically sheared amorphous solids*, Sci. Adv. 2021
   - J. D. Paulsen & N. C. Keim, *Mechanical memories in solids, from disorder to design*, Annu. Rev. Condens. Matter Phys. 2025
   - C. W. Lindeman, T. R. Jalowiec, N. C. Keim (2024–2026) 关于 *non-reciprocal / frustrated hysterons / hysteron latches* 的工作。
3. **Muhittin Mungan / Ido Regev / A. Szulc / M. Mert Terzi 组**：
   - M. Mungan & M. M. Terzi, *The structure of state transition graphs in systems with return point memory* (Ann. Henri Poincaré / PRE)
   - A. Szulc, M. Mungan, I. Regev 关于 *cooperative effects / multiperiodic orbits / subharmonic cycles / transient lengths* 的工作。
4. **Chloe W. Lindeman & Sidney R. Nagel 组**：
   - *Multiple memory formation in glassy landscapes*, Sci. Adv. 2021 及后续耦合滞回子/记忆论文。
5. **铁弹链与三稳态力学滞回理论（最易发生交叉撞车，务必重点排查！）**：
   - **Giuseppe Puglisi & Lev Truskinovsky** 系列关于 *bistable / tristable snap-spring chains, ferroelastic hysteresis, phase-transforming solids, return-point memory* 的论文；
   - **Kartha / Krumhansl / Sethna / Lookman / Shenoy / Saxena / Ren（任晓兵）** 关于应变玻璃、铁弹滞回、赝自旋三态模型（Blume-Emery-Griffiths / Potts-like ferroelastic models）在循环应力下多周期响应的文献。
6. **三稳态/多态滞回子与矢量驱动（2023–2026）**：
   - 搜索明确包含 `"tristable hysteron"`、`"three-state hysteron"`、`"multistate hysteron"`、`"higher-spin hysteron"`、`"vectorial driving"`、`"ferroelastic hysteron"` 的所有 arXiv 与 APS 论文。

---

## 四、推荐检索词组（可直接分批执行）

- `"interacting hysterons" "symmetric" ("multiperiodic" OR "subharmonic" OR "period-2" OR "period-3")`
- `("tristable" OR "three-state" OR "multistate" OR "multi-state") ("hysteron" OR "hysterons") ("multiperiodic" OR "subharmonic" OR "transition graph" OR "memory")`
- `"hysterons" ("reciprocal" OR "energy landscape" OR "conservative") ("multiperiodic" OR "subharmonic" OR "N = 3" OR "N = 4")`
- `"hysterons" ("N = 2" OR "two hysterons") ("impossible" OR "cannot" OR "no-go" OR "multiperiodic")`
- `"Puglisi" "Truskinovsky" ("tristable" OR "multiperiodic" OR "subharmonic" OR "return-point memory")`
- `"strain glass" ("hysteron" OR "multiperiodic" OR "subharmonic" OR "return-point memory")`

---

## 五、期望的查重报告输出格式

请分支对话完成检索后，按以下结构返回一份可执行的查重结论：

1. **逐条判定总表（Claim 1–4）**：
   - 判定等级：`[A] 未见报道（强创新）` / `[B] 部分重叠但关键缺口明确（可精准差异化）` / `[C] 已被明确证明或发表（需放弃或改道）`
   - 对应最接近的 1–3 篇一手文献（作者、年份、期刊/arXiv ID、最接近的具体结论/定理编号）。
2. **定义对齐检查**：
   - 文献中对“symmetric / reciprocal interacting hysterons”和“three-state / tristable hysterons”的标准数学记号是否与本文档一致？如果有差异（例如是否允许 $-1 \leftrightarrow +1$ 直接跳变、阈值如何参数化），请明确指出。
3. **最值得主分支优先攻坚的 1–2 个具体切入点建议**：
   - 基于查重结果，指出哪个方向最安全、最硬、最容易形成一篇结构完整的 PRL 论文。
