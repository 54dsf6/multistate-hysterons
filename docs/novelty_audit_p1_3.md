# P1-3 专项系统文献查重报告：数学动力系统、反演偶周期禁行与 2025–2026 预印本补盲

- **日期**：2026-11-29
- **对应任务书**：[novelty_check_p1_3_brief.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/docs/novelty_check_p1_3_brief.md)
- **模型与总账基线**：[MODEL_SPEC.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/MODEL_SPEC.md)（v1.2）、[CLAIM_STATUS.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/CLAIM_STATUS.md)（2026-11-29）、[theorem_n2_reciprocal_nogo_v3.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/proofs/theorem_n2_reciprocal_nogo_v3.md)（v3.1）
- **检索数据源与合规说明**：本轮查重综合使用了 `literature-search-openalex`（OpenAlex 期刊/预印本/学位论文库，检索时间跨度至 2026 年 11 月 29 日）、`literature-search-arxiv`（arXiv `cond-mat.soft` / `cond-mat.dis-nn` / `cond-mat.mtrl-sci` / `nlin.CD` / `math.DS` / `math.OC` 实时索引与一手全文检索）及公开网络检索，核验了 40 余篇一手文献的精确元数据/DOI/摘要及关键全文（包括 `arXiv:2505.09517` 完整 HTML 文本扫描）。请遵守 [arXiv API 使用条款](https://info.arxiv.org/help/api/index.html)、[OpenAlex 使用文档](https://help.openalex.org/) 及各单篇论文的版权协议。

---

## 一、执行摘要与新颖性评级总表

### 核心结论（PRL 投稿放行判断）

1. **四项核心命题（`T1a`、`T3 Full`、`T1c`、`T2b`）均通过专项补盲查重，全部维持 `[A]`（候选原创 / 真实研究空白）评级，未发现任何隐蔽撞车或直接退化为已有定理推论的致命隐患。**
2. **两项必须主动设防的经典数学/物理近邻边界（审稿人最可能发难处）已精准定位**：
   - **针对 `T1a`**：数学动力系统界存在经典的 **De Mottoni–Schiaffino (1981) / Hale–Somolinos (1983) / Hal Smith (1986, 1995)** 二维连续时间周期合作/竞争常微分方程 $T=1$ 定理（禁止次谐波）。PRL 正文必须**主动精准引用**这一脉络，并清晰阐明为何离散状态空间 + 不连续雪崩 + 非单调阈值下的 `T1a` **绝非**连续流定理的推论（离散二维单调映射一般允许 $T=2$，必须依赖本文独创的符号单侧场 `(W, D)`、稳定屏障 `Lemma 1` 与二维象限不可穿越障碍 `Lemma 3`）。
   - **针对 `T3 Full`**：非线性动力学界存在经典的 **Swift & Wiesenfeld (1984, *PRL* 52, 705)** 对称系统倍周期抑制定理。PRL 正文必须**主动精准引用并明确区分**：Swift–Wiesenfeld 仅禁止连续 $\mathbb{Z}_2$ 对称轨在局部余维-1 分岔中直接倍周期（对称破缺后仍允许非对称 $T=2, 4, \dots$ 轨道）；而 `T3 Full` 证明的是**全局多面体-组合禁行**——不仅禁止对称偶周期，连全部非对称无雪崩偶周期（$T=2, 4, 6, \dots$）亦全部严格禁行，并给出精确完整周期谱 $T \in \{1, 3, 5\}$。
3. **2025–2026 滚动补查（至 2026 年 11 月底）零撞车**：对 van Hecke、Meulblok、Teunisse、Faulí、Shohat、Keim、Paulsen、Lindeman、Nagel、Mungan、Regev、Szulc、Puglisi、Truskinovsky 等核心课题组及全网最新预印本的穷举核查表明，**无任何文献报道 $N=3$ 严格对称有序三态/纯超弹性滞回子达到 $T=5$，无任何文献报道 $N=2$ 任意耦合三态无雪崩全周期禁行，亦无任何文献将 Lean 4 形式化证明或持久化精确有理数 Farkas 证书引入滞回子动力学。**

### 评级总表

> 判定标准（与前两轮 [novelty_audit_branch1.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/docs/novelty_audit_branch1.md)、[novelty_audit_branch2.md](file:///Users/taoxuchen/.gemini/antigravity/scratch/multistate-hysterons/docs/novelty_audit_branch2.md) 完全一致）：
> - **`[A]`**：当前系统检索未见直接重复或等价证明（真实研究空白 / 候选原创）；
> - **`[B]`**：存在较强先行工作或局部重叠，但精确数学/物理缺口清晰；
> - **`[C]`**：已被明确证明或公开发表。

| 命题 | 评级 | 专项补盲结论与原创边界 | 最接近的 1–3 篇一手文献（精确出处与差异锚点） |
| :--- | :---: | :--- | :--- |
| **命题 A (`T1a`)**<br>$N=2$ 同号/单向/解耦有序 $q$-态滞回子普适 $T=1$ 禁行（含非单调阈值与任意终止雪崩，Lean 4 零 `sorry` 认证） | **`[A]`** | **强原创；数学结构上是二维连续单调周期系统 $T=1$ 定理在非光滑离散雪崩滞回动力学中的首次严格离散对应物**。核心突破在于反铁磁竞争耦合（$C_{12}, C_{21} < 0$，超出 Sethna 1993 铁磁 No-Passing 适用范围）与不连续雪崩下的二维象限不可穿越障碍。 | 1. **P. de Mottoni & A. Schiaffino** (1981), *J. Math. Biol.* 11, 319–335 (`10.1007/bf00276900`) & **H. L. Smith** (1986), *J. Differ. Equ.* 64, 165–194 (`10.1016/0022-0396(86)90086-0`)（连续光滑 2D 周期竞争/合作 ODE 禁行次谐波，但不涵盖离散态、不连续雪崩与非单调多态滞回）<br>2. **J. P. Sethna et al.** (1993), *PRL* 70, 3347 (`10.1103/physrevlett.70.3347`)（No-Passing 定理仅适用于铁磁正耦合 $C_{ij}\ge 0$，不覆盖反铁磁 $C_{12}, C_{21} < 0$）<br>3. **H. L. Smith** (1998), *J. Differ. Equ. Appl.* 3, 335–357 (`10.1080/10236199708808108`)（离散平面单调/竞争映射普遍允许 $T=2$ 周期轨，反证单靠 $P$ 保序无法推出 `T1a`） |
| **命题 B (`T3 Full`)**<br>$N=3, b=0, C=C^T$ 对称驱动 $[-U_0,+U_0]$ 有序三态无雪崩完整周期谱 $T \in \{1, 3, 5\}$、全部偶周期严格禁行与 $T_{\max}=5$（60,971 组精确有理数 Farkas 证书） | **`[A]`** | **极强原创；全网文献零重复**。与 Swift–Wiesenfeld (1984) 仅禁止对称轨直接局部倍周期截然不同，`T3 Full` 通过无 $\mathbb{Z}_2$ 商损耗的全路径穷举与 Farkas 证书，**全局禁止全部对称与非对称偶周期 $T=2,4,6,\dots$**，并锁死全局上界 $T_{\max}=5$。 | 1. **J. W. Swift & K. Wiesenfeld** (1984), *PRL* 52, 705–708 (`10.1103/physrevlett.52.705`)（连续对称系统局部 Floquet 倍周期抑制，允许对称破缺后的非对称 $T=2,4,\dots$，非全局偶周期禁行）<br>2. **C. M. Meulblok & M. van Hecke** (2026), *NJP* 28, 025002 / `arXiv:2505.09517`（全文 HTML 核查确认：0 次提及反演对称或偶周期禁行，仅研究二态基本轨道计数与非有序 4 态 toggleron）<br>3. **N. C. Keim & J. D. Paulsen** (2021), *Sci. Adv.* 7, eabg7685 / `arXiv:2101.01240`（仅零散展示反演对称 $T=3$ 与破缺反演对称 $N=4, T=2$ 个例，未提出或证明任何奇偶选择定则） |
| **命题 C (`T1c`)**<br>$N=2$ 等间距有序三态在**任意线性耦合**（含非互易 $C_{12}C_{21}<0$）与一般四阈值下无雪崩全周期 $T \in \{2,\dots,9\}$ 禁行（6,737 组精确 Farkas 证书） | **`[A]`** | **真实研究空白；零先行报道**。尽管 9 状态 $> 2^3=8$ 状态（二态非互易 $N=3$ 已有 4 类 $T=2$ 与 1 类 $T=3$），但 $N=2$ 有序三态即便放开非互易耦合，在无雪崩语义下仍彻底锁死 $T=1$；与 `T1b`（$q=4$ 非互易 + 雪崩产生 $T=2$）形成精确边界切割。 | 1. **C. M. Meulblok & M. van Hecke** (2026), *NJP* 28, 025002 / `arXiv:2505.09517`, Table SI & Fig. S1（仅枚举二态 $q=2$ 基本轨道，确认二态 $N=2$ 为 0、二态非互易 $N=3$ 有 $T=2, 3$）<br>2. **C. W. Lindeman & S. R. Nagel** (2025), *NJP* 27 / `arXiv:2403.01679`（明确将多态滞回子与二态相互作用的区分列为开放问题） |
| **命题 D (`T2b`)**<br>$N=3, b=0$、纯超弹性（$r_i>0$）、严格对称 $C=C^T$、对称驱动 $[-10,+10]$ 无雪崩 $T=5$ 轨道（Lean 4 `decide` 认证） | **`[A]`** | **极强原创；2025–2026 全量滚动核查零撞车**。在更少单元数（$N=3$）、严格对称、零偏置与纯超弹性强约束下，同时打破二态严格对称 $N=3$ 禁行（$T_{\max}=1$）并反超二态严格对称 $N=4$ 无雪崩上界（$T_{\max}=3$）。 | 1. **C. M. Meulblok & M. van Hecke** (2026), *NJP* 28, 025002 / `arXiv:2505.09517`, Table SI（确立二态严格对称无雪崩基准：$N=3 \Rightarrow T_{\max}=1$；$N=4 \Rightarrow T_{\max}=3$，共 62 类 $T=2$、6 类 $T=3$、0 类 $T\ge 4$）<br>2. **B. D. Faulí, L. J. Kwakernaak & M. van Hecke** (2026), *Sci. Adv.* (`10.1126/sciadv.aeb9750`) / `arXiv:2509.07696`（单切缝屈曲梁三稳态实验，未研究耦合三态多周期） |

---

## 二、轨道 1 专项比对：数学单调动力系统与经典滞回算子理论（针对 `T1a`）

### 2.1 二维连续时间周期单调 ODE vs 离散平面单调映射

本轮对数学动力系统核心文献的一手核验澄清了一个极其关键的层次结构：

1. **二维连续时间光滑周期合作/竞争 ODE（确实有 $T=1$，禁止次谐波）**：
   - **P. de Mottoni & A. Schiaffino** (1981), *Competition systems with periodic coefficients: A geometric approach*, *J. Math. Biol.* **11**, 319–335 (`10.1007/bf00276900`) 与 **J. K. Hale & A. S. Somolinos** (1983), *Competition for fluctuating nutrient*, *J. Math. Biol.* **18**, 255–280 (`10.1007/bf00276091`) 首次用周期映射几何方法证明：二维时间周期竞争常微分方程的每一条有界解均渐近收敛于同周期（$\mathcal{T}$-周期，即 $T=1$）解，从而排除次谐波。
   - **H. L. Smith** (1986), *Periodic competitive differential equations and the discrete dynamics of competitive maps*, *J. Differ. Equ.* **64**(2), 165–194 (`10.1016/0022-0396(86)90086-0`) 与专著 **H. L. Smith** (1995), *Monotone Dynamical Systems: An Introduction to the Theory of Competitive and Cooperative Systems* (AMS Mathematical Surveys and Monographs Vol. 41, `10.1090/surv/041`, Ch. 3；以及综述 **M. W. Hirsch & H. L. Smith**, *Handbook of Differential Equations: ODEs*, Vol. 2, Ch. 4, 2005/2006, `10.1016/s1874-5725(05)80006-9`) 将该结论系统化：在二维空间 $\mathbb{R}^2$ 中，竞争系统（$\partial f_i/\partial x_j \le 0, i\neq j$）经坐标反演 $(x_1, -x_2)$ 严格等价于合作系统（东南锥偏序 $\le_K$ 保序），且连续时间流生成的 Poincaré 同胚 $P$ **保定向且在连续演化中满足平面连通性/不可穿越性**，从而完全禁止 $T \ge 2$ 次谐波。
   - **P. Takáč** (1992), *Asymptotic behavior of strongly monotone time-periodic dynamical processes with symmetry*, *J. Differ. Equ.* **100**, 355–378 (`10.1016/0022-0396(92)90119-8`) 在抽象空间框架下同样强调维度门槛：$n=1, 2$ 时周期合作 ODE 的 $\omega$-极限集锁死在 $T$ 的不动点（$T=1$），但一旦到达 $n \ge 3$，**P. Takáč** (1992), *Linearly stable subharmonic orbits in strongly monotone time-periodic dynamical systems*, *Proc. AMS* **115**(3), 691–698 (`10.1090/s0002-9939-1992-1098406-9`) 构造出强单调时间周期系统中的线性稳定任意 $k$-周期次谐波轨（与滞回子在 $N \ge 3$ 解锁次谐波形成深刻的维度呼应！）。

2. **离散时间二维单调映射（一般允许 $T=2$，不自动保证 $T=1$！）**：
   - **E. N. Dancer & P. Hess** (1991), *Stability of fixed points for order-preserving discrete-time dynamical systems*, *J. Reine Angew. Math.* **419**, 125–139 (`10.1515/crll.1991.419.125`) 与 **H. L. Smith** (1998), *Planar competitive and cooperative difference equations*, *J. Differ. Equ. Appl.* **3**(5–6), 335–357 (`10.1080/10236199708808108`) 明确表明：**脱离连续流的一般二维离散保序/竞争映射天然允许周期-2 轨道**（例如在有限反链 $\{(0,1),(1,0)\}$ 上交换两点的映射保标准偏序 $\le_+$，却具有 $T=2$；二维离散竞争差分方程亦可在坐标轴或反链上出现稳定 2-周期循环与倍周期分岔）。
   - 这一事实是**抵御“单靠 $P$ 单调就平凡推出 $T=1$”质疑的最强数学盾牌**：对于离散状态空间 $\mathcal{S} = S_1 \times S_2$ 上的滞回 Poincaré 映射 $P$，证明 $P$ 关于 $\preceq_\sigma$ 单调（`Corollary 1`）**仅仅把周期轨限制为 $\preceq_\sigma$-反链（即 $\preceq_{-\sigma}$-链）**，根本不足以排除 $T=2$！

### 2.2 经典滞回算子理论与归返点记忆（RPM）边界

| 先行经典文献 | 精确适用范围 | 与 `T1a` 的决定性差异 |
| :--- | :--- | :--- |
| **A. A. Middleton** (1992), *PRL* 68, 670 (`10.1103/physrevlett.68.670`)；**J. P. Sethna et al.** (1993), *PRL* 70, 3347 (`10.1103/physrevlett.70.3347`) | 铁磁正耦合（$C_{ij} \ge 0$，任意 $N$）下的 No-Passing (NP) 定理与完全归返点记忆（RPM） | **完全不适用于反铁磁竞争耦合 $C_{12}, C_{21} < 0$**（此时 NP 破缺且失去完全 RPM）；`T1a` 同时覆盖铁磁、**反铁磁（$C_{12}, C_{21} < 0$）**、一般加权互易（$C_{12}C_{21} > 0$）、单向（`Branch B`）与解耦同时触发（`Branch C`），且允许**非单调阈值**（单胞可无完全 RPM，仍保证 $T=1$）。 |
| **M. A. Krasnosel'skii & A. V. Pokrovskii** (1989), *Systems with Hysteresis* (`10.1007/978-3-642-61302-9`)；**A. Visintin** (1994), *Differential Models of Hysteresis* (`10.1007/978-3-662-11557-2`)；**M. Brokate & J. Sprekels** (1996), *Hysteresis and Phase Transitions* (`10.1007/978-1-4612-4048-8`)；**P. Krejčí** (1996) | 单个/并联非相互作用继电器（Preisach/Play/Stop 算子）的单调性、带滞回非线性项的微分方程（如 Bliman & Krasnosel'skii 1997; Brokate, Pokrovskii & Rachinskii 2006）以及正/负平均场反馈（Moving Preisach） | 经典专著讨论的是标量算子的输入-状态保序性或连续微分方程耦合滞回算子；**均未研究两个反铁磁线性耦合有限 $q$-态广义继电器（允许不连续雪崩与非单调阈值）在准静态周期标量驱动下的次谐波禁行定理**。 |
| **C. Grussler** (2026), *SIAM J. Control Optim.* (`10.1137/25m1772022`, `arXiv:2503.23520`)；**K. Tong, C. Grussler & M. S. Chong** (`arXiv:2504.05941`, 2025; `arXiv:2603.15393`, 2026) | 离散时间线性时不变（LTI）系统与单个死区继电器构成的自激反馈环，利用全正性（total positivity）刻画单峰自激振荡的符号对称性 | 属于**自治动态 LTI 反馈环的自激振荡**（时间步为动力学节拍），与本文的**准静态非自治标量周期驱动下的耦合多态滞回子 Poincaré 映射**分属完全不同数学类别。 |
| **C. W. Lindeman & S. R. Nagel** (2021, *Sci. Adv.*; 2025, *NJP* 27, `10.1088/1367-2630/adf7ce`, `arXiv:2403.01679`)；**M. van Hecke** (2021, *PRE* 104, 054608)；**M. H. Teunisse & M. van Hecke** (2025, *RSOS* 12, 250753)；**D. Shohat & M. van Hecke** (2025, *PRL* 134, 188201) | 二态滞回子（$q=2$）$N=2$ 的穷举禁行与转迁图分析 | 此前仅停留在**二态 $q=2$** 的有限状态穷举；**Lindeman & Nagel (2025)** 明确将多态滞回子列为未决开放问题。 |

### 2.3 针对审稿人的核心数学防线话术（`T1a`）

> **可直接用于 PRL 正文或 Rebuttal 的精准定位**：
> *"In smooth two-dimensional time-periodic cooperative or competitive ODEs, subharmonics ($T \ge 2$) are forbidden by the classical theorems of de Mottoni–Schiaffino (1981), Hale–Somolinos (1983), and Smith (1986, 1995), whereas general discrete-time planar monotone maps readily admit period-2 orbits (Smith 1998; Dancer–Hess 1991). Our Theorem 1a establishes the exact discrete, nonsmooth counterpart for two linearly coupled ordered $q$-state hysterons ($q_1, q_2 \ge 2$): despite discontinuous avalanches, non-monotone thresholds, and antiferromagnetic competition ($C_{12}, C_{21} < 0$, where Sethna's ferromagnetic no-passing rule fails), continuous scalar driving together with generic threshold separation forces single-unit elementary updates against a strictly stable barrier (`Lemma 1`), erecting a discrete 2D quadrant-crossing obstruction (`Lemma 3`) that forbids all $T \ge 2$ orbits—verified completely in the Lean 4 kernel with zero `sorry`."*

---

## 三、轨道 2 专项比对：$\mathbb{Z}_2$ 反演等变 $P = Q^2$ 下的全局偶周期禁行与完整周期谱（针对 `T3 Full`）

### 3.1 与 Swift–Wiesenfeld (1984) 及等变分岔理论的本质区别

- **一手文献核验**：**J. W. Swift & K. Wiesenfeld** (1984), *Suppression of Period Doubling in Symmetric Systems*, *Phys. Rev. Lett.* **52**(9), 705–708 (`10.1103/physrevlett.52.705`)。
- **Swift–Wiesenfeld 定理的精确内涵**：对具有半周期反演对称性（如 $x(t + \mathcal{T}/2) = -x(t)$，即驱动阻尼单摆、对称 Duffing 振子等连续光滑 $\mathbb{Z}_2$ 等变系统）的**对称周期轨**（本身为 $T=1$，对应半周期反演映射 $Q = R \circ \Phi_{\mathcal{T}/2}$ 的不动点），全周期 Poincaré 映射的线性化满足 $DP = (DQ)^2$。因此单重实 Floquet 乘子不可能通过 $-1$ 引发标准的余维-1 倍周期分岔；系统必须**先经历对称性破缺分岔（pitchfork bifurcation）产生一对互为反演的非对称 $T=1$ 轨，再由这两条非对称轨各自倍周期产生非对称 $T=2, 4, 8, \dots$ 级联**。
- **与 `T3 Full` 的四重决定性差异**：
  1. **局部光滑分岔 vs 全局离散多面体禁行**：Swift–Wiesenfeld 是连续可微系统在参数空间局部余维-1 处对*对称轨直接失稳*的限制；`T3 Full` 是离散率无关非光滑系统在整个连续参数空间 $\{(f_i, r_i, C_{ij}, U_0)\}$ 上的**全局存在性禁行定理**。
  2. **是否允许非对称偶周期**：Swift–Wiesenfeld **完全允许**对称破缺后的非对称 $T=2, 4, 6, \dots$ 轨道（在对称 Duffing/单摆系统中非对称 $T=2$ 随处可见）；而 `T3 Full` 明确**移除了 $\mathbb{Z}_2$ 商并穷举了全部非对称 $Q$-环**，证明在 $N=3, b=0, C=C^T$ 对称驱动下，**无论对称（$Q^2(s)=-s$）还是非对称（$Q^2(s)\neq -s$），所有无雪崩偶周期 $T=2, 4, 6, \dots$ 均严格不存在（0 个可行解）**！
  3. **机制本质不同**：`T3 Full` 的禁行机制不是 Floquet 乘子平方非负，而是有序三态反演半周期边不等式 $s_a + s_b \le (0,0,0)$、严格对称耦合 $C = C^T$ 的多面体几何相容性以及有限最大简单路径深度（第 8 层归零）的联合结果（由 60,971 组精确有理数 Farkas/Gordan 对偶证书与原问题整数证人完全封闭认证）。
  4. **给出精确全周期谱与全局上界**：`T3 Full` 不仅禁止全部偶周期，还给出完整可实现最小周期谱 $T \in \{1, 3, 5\}$，证明 `T2b`（$T=5$）是全参数空间精确全局上界。

### 3.2 滞回子、自旋玻璃与铁弹模型文献核查

| 文献体系 | 代表一手文献（经本轮复核） | 对称驱动 / 奇偶周期选择定则核查结果 |
| :--- | :--- | :--- |
| **van Hecke 组（二态与 toggleron）** | **C. M. Meulblok & M. van Hecke** (*NJP* 28, 025002, 2026, `arXiv:2505.09517`)；**M. H. Teunisse & M. van Hecke** (*RSOS* 2025, *NJP* 2026)；**M. H. Teunisse** (Leiden PhD Thesis, Jun 2026, `10.60602/1887-4304702`) | 对 `arXiv:2505.09517` 完整 50KB HTML 正文检索证实：`"inversion"`（0 命中）、`"even period"`（0 命中）、`"parity"`（0 命中）、`"half-cycle"`（0 命中）；仅 2 处提到 2 个 4 态 toggleron 可实现 `"odd period"`，**完全未研究反演对称驱动下的偶周期禁行**。Teunisse 2026 博士论文亦聚焦二态滞回子转迁图、自循环与 span 极限，未涉及三态或反演奇偶选择定则。 |
| **Keim & Paulsen 组** | **N. C. Keim & J. D. Paulsen** (*Sci. Adv.* 7, eabg7685, 2021, `arXiv:2101.01240`) | 其文中展示的二态非对称 $N=3$（$T=3$）与 $N=5$ 对称反铁磁自旋（$T=3$）虽碰巧具有 $H_i^+=-H_i^-$ 反演对称性、而 $N=4$ 对称 $T=2$ 破缺反演对称性，但**原文从未分析 $P=Q^2$ 半周期映射、从未提出或证明偶周期禁行定则**。 |
| **磁滞 / 自旋玻璃与纳米磁阵列** | **J. M. Deutsch & O. Narayan** (*PRL* 91, 200601, 2003, `10.1103/physrevlett.91.200601`)；**J. M. Deutsch, T. Mai & O. Narayan** (*PRE* 71, 026120, 2005, `10.1103/physreve.71.026120`) | 2003 年在三维 EA 自旋玻璃中发现次谐波（较大 $N$ 与雪崩下存在 $T=2, 3, \dots$，无奇偶禁行）；2005 年指出连续矢量 LLG 方程破坏 Ising 自旋反演对称性从而产生多周期，**完全没有针对零偏置反演对称有序三态体系的全局偶周期禁行或完整周期谱定理**。 |
| **自旋-1 RFBC/RFBEG 与铁弹链** | **Sumedha & B. E. Aldrin** (*J. Stat. Phys.* 2026, `10.1007/s10955-026-03731-x`, `arXiv:2607.16561`)；**G. Puglisi & L. Truskinovsky** (*JMPS* 2000, 2002, 2005)；**R. Vasseur & T. Lookman** (*PRB* 81, 094107, 2010) | 仅研究单周期滞回环（含双滞回环）、无穿越违背或准静态塑性/应变玻璃相图，**均未报道奇周期选择（$T=3, 5$）或偶周期（$T=2, 4, \dots$）禁行**。 |

---

## 四、轨道 3 & 4 专项比对：`T1c` 核查与 2025–2026 最新预印本滚动清单

### 4.1 轨道 3：`T1c`（$N=2$ 任意耦合三态无雪崩全周期禁行）

- **检索结果**：在 OpenAlex、arXiv 及所有滞回子学派文献中，**未见任何工作研究过 $N=2$ 等间距有序三态（$S_i=\{-1,0,+1\}$，一般四阈值）在放开任意非互易耦合 $C_{12}C_{21}<0$ 时的无雪崩多周期禁行**。
- **物理与组合对比价值**：
  - 二态（$q=2$）$N=2$ 仅 $2^2=4$ 态，非互易无雪崩禁行较简单；但二态非互易 $N=3$（仅 $2^3=8$ 态）已有 4 类无雪崩 $T=2$ 与 1 类 $T=3$（Meulblok & van Hecke 2026, Table SI & Fig. S1）。
  - `T1c` 证明 $N=2$ 有序三态虽拥有 **$3^2 = 9 > 8$ 个全局状态**且允许任意非互易耦合，但在严格正裕量无雪崩动力学下对所有 $T \in \{2,\dots,9\}$ 均为 **0 解**（6,737 组精确有理数 Farkas 证书）。配合 `T1b`（$N=2, q=4$ 非互易 + 非单调阈值 + 雪崩产生 $T=2$），完整勾勒出 $N=2$ 禁行定理在“耦合符号”与“雪崩/态数”两个维度上的锐利边界。

### 4.2 轨道 4：2025 年 1 月 – 2026 年 11 月最新期刊与预印本滚动核查清单

本轮对 OpenAlex（至 2026-11-29）和 arXiv（按提交时间倒序拉取）及 8 位核心学派带头人（Martin van Hecke、Nathan C. Keim、Joseph D. Paulsen、Chloe W. Lindeman、Muhittin Mungan、Ido Regev、Giuseppe Puglisi、Lev Truskinovsky）2025–2026 全部产出进行了系统排查。下表列出与本项目最相关的 **16 篇 2025–2026 最新一手文献**（全部已核实 DOI / arXiv ID / 日期 / 摘要）：

| 发表/挂网日期 | 作者 | 题名 | 期刊 / arXiv ID / DOI | 核心内容与查重排除理由 |
| :--- | :--- | :--- | :--- | :--- |
| 2026-11-25 | S. Mohanty, P. Baconnier, H. Schomaker et al. (incl. M. van Hecke group) | *Multimodal motion and behavior switching of multistable ciliary walkers* | *Sci. Adv.* (`10.1126/sciadv.aef7691`) | 多稳态纤毛步行机器人多模态运动切换；不涉及耦合多态滞回子周期谱或禁行定理。 |
| 2026-11 | V. A. Baulin | *Principles of Material Memory* | `arXiv:2611.29774` (`10.48550/arxiv.2611.29774`) | 综述文章，从非对易性、曲率与和乐（holonomy）视角综述材料记忆；无三态 $N=3, T=5$ 或偶周期禁行。 |
| 2026-10-27 | D. Cao, W. Jiang, Y. Zhang | *Kinetic Sectors and Nonequilibrium Dynamics in the $\delta$-Ising Model* | `arXiv:2610.36829` (`10.48550/arxiv.2610.36829`) | 阈值受限的单自旋翻转 $\delta$-Ising 铁磁体动力扇区；非三态滞回子多周期。 |
| 2026-10-09 | A. S. Rajput, A. A. Pahlavan | *Fluidic Hysterons and Memory in Flow Networks* | *Phys. Rev. X* (`10.1103/hh4n-pw7w`) / `arXiv:2607.15122` | 流体网络中的**二态**流体滞回子实现与记忆；无多态禁行或 $T=5$ 构造。 |
| 2026-09-30 | C. W. Lindeman, J. D. Clugston, J. C. Goodrich, M. Sutton | *Training and memory in a randomly driven fractal gel* | `arXiv:2609.40010` (`10.48550/arxiv.2609.40010`) | 随机驱动分形凝胶训练记忆实验；不涉及三态滞回子严格定理。 |
| 2026-08-11 | S. Chatterjee, A. Szulc, I. Regev | *A Dynamical Mechanism for Irreversibility in Cyclically Driven Amorphous Solids* | `arXiv:2608.11073` (`10.48550/arxiv.2608.11073`) | 检验屈服后无定形固体不可逆性是否源自混沌；非耦合三态滞回子定理。 |
| 2026-07-30 | C. M. Meulblok, A. Singh, M. Labousse, M. van Hecke | *Path-Dependency and Emergent Computing under Vectorial Driving* | *Phys. Rev. X* (`10.1103/2pry-2kqq`)；伴随预印本 `arXiv:2607.11179` (2026-07-13) | **二维矢量驱动**与 $pt$-graph；与本文一维标量周期驱动分属不同范式。 |
| 2026-07-27 | F. N. Piñan Basualdo, B. Gorissen | *Dynamically enabled transition pathways in multistable systems* | `arXiv:2607.24070` (`10.48550/arxiv.2607.24070`) | 耗散耦合二态气动滞回子在**动态脉冲驱动**下的路径可达性；非准静态标量循环。 |
| 2026-07-24 | O. T. Ali, F. A. Al Ardat, J. Feider et al. (Paulsen 组) | *Materializing split, mixed, and three-body interactions using rotor-based mechanical hysterons* | `arXiv:2607.21974` (`10.48550/arxiv.2607.21974`) | 转子式**二态**机械滞回子实现分裂/混合/三体耦合；非有序三态线性耦合。 |
| 2026-07-14 | E. A. Bedolla-Montiel, M. Dijkstra | *How Quasicrystals Remember: Hierarchical Memory Under Cyclic Shear* | `arXiv:2607.12674` (`10.48550/arxiv.2607.12674`) | 二维十二重准晶循环剪切分级记忆模拟；无耦合三态周期谱定理。 |
| 2026-07 | Sumedha, B. E. Aldrin | *Glauber Dynamics Phase Transitions in Athermal Random Field Blume–Capel and Blume–Emery–Griffiths Models* | *J. Stat. Phys.* (`10.1007/s10955-026-03731-x`) / `arXiv:2607.16561` | 无内禀滞回（$f_i=r_i$）的自旋-1 RFBC/RFBEG 均值场单周期滞回相变；不涉及 $T\ge 2$ 多周期。 |
| 2026-06-18 | M. H. Teunisse | *Transition graphs of interacting hysterons* (PhD Thesis) | Leiden Univ. Repository (`10.60602/1887-4304702`) | 系统整合二态相互作用滞回子 scaffold、自循环、多周期与受限子模型；不涵盖有序三态滞回子或偶周期禁行。 |
| 2026-05-06 | E. Gutierrez-Prieto, C. M. Meulblok, M. van Hecke, P. M. Reis | *Dynamic drives allow independent control of material bits for targeted memory* | *Sci. Adv.* (`10.1126/sciadv.aec1606`) | 动态速率控制实现二态材料比特单周期独立寻址；非准静态标量驱动。 |
| 2026-04-11 | J. D. Paulsen | *Mechanical hysterons with tunable interactions of general sign* | *Nat. Commun.* 17, 2799 (`10.1038/s41467-026-70913-2`) / `arXiv:2409.07726` | 机械杆-弹簧二态滞回子（有效加权互易耦合，文中模 2 计数仍用 $N=4$）。 |
| 2026-02-13 | B. D. Faulí, L. J. Kwakernaak, M. van Hecke | *Hysteretic slit-snapping and multistability in buckled beams with partial cuts* | *Sci. Adv.* (`10.1126/sciadv.aeb9750`) / `arXiv:2509.07696` | **单个**切缝屈曲梁的三稳态/四稳态实验实现，明确将耦合多单元留作未来工作。 |
| 2026-02-01 | C. M. Meulblok, M. van Hecke | *Transients and multiperiodic responses: a hierarchy of material bits* | *NJP* 28, 025002 (`10.1088/1367-2630/ae45c7`) / `arXiv:2505.09517` | 核心二态基准（严格对称 $N=3 \Rightarrow T_{\max}=1$，$N=4 \Rightarrow T_{\max}=3$）及非有序 4 态 toggleron；无三态 $N=3, T=5$，无反演偶周期禁行。 |

### 4.3 Lean 4 形式化与精确 Farkas 证书在滞回子领域的查重结论

- 经 OpenAlex 与 arXiv 检索（`hysteron/hysterons` + `Lean / formalization / Farkas / certificate`）：**零命中**。
- 现有滞回子多周期搜索文献（如 Teunisse & van Hecke 2025; Meulblok & van Hecke 2026）采用标准浮点/线性规划数值求解器判断可实现性，**尚未有任何工作将（1）Lean 4 零 `sorry` 机器认证定理证明（覆盖非光滑不连续雪崩 `T1a` 与精确整数见证 `T2a/T2b/T2c`）以及（2）零依赖持久化精确有理数 Farkas/Gordan 不可行证书包（覆盖全参数空间穷举 `T1c` 与 `T3 Full`）引入软物质滞回子或凝聚态多周期记忆理论**。这构成了本文极具辨识度的方法学加分项。

---

## 五、PRL 投稿引言与 Related Work 引用防线建议

### 5.1 必须主动引用的经典与前沿文献清单（防审稿人反感矩阵）

| 审稿人潜在背景 | 必须主动引用的文献 | 在正文中的精准定位与差异化话术 |
| :--- | :--- | :--- |
| **数学动力系统 / 单调系统审稿人** | De Mottoni & Schiaffino (1981); Hale & Somolinos (1983); H. L. Smith (1986, 1995, 1998); Dancer & Hess (1991); Takáč (1992, *PAMS* & *JDE*) | 主动肯定二维连续单调周期 ODE 禁止次谐波与三维起解锁次谐波的经典维度规律；立即指出**一般二维离散单调映射允许 $T=2$**，从而凸显 `T1a` 通过符号单侧场 + 单坐标稳定屏障 + 二维象限不可穿越障碍填补非光滑离散雪崩滞回空白的真实数学深度。 |
| **统计物理 / 滞回算子审稿人** | Middleton (1992); Sethna et al. (1993); Krasnosel'skii & Pokrovskii (1989); Brokate & Sprekels (1996) | 明确指出铁磁 No-Passing 定理（$C_{ij}\ge 0$）对任意 $N$ 保证 RPM 与 $T=1$，但对反铁磁竞争耦合（$C_{ij}<0$）完全失效；`T1a` 首次将 $N=2$ 的 $T=1$ 普适禁行推广至反铁磁竞争与非单调多态阈值的离散雪崩体系。 |
| **非线性动力学 / 等变分岔审稿人** | Swift & Wiesenfeld (1984, *PRL* 52, 705); Deutsch & Narayan (2003, *PRL*); Deutsch, Mai & Narayan (2005, *PRE*) | 主动区分 Swift–Wiesenfeld 的**局部对称轨倍周期抑制**（对称破缺后仍产生非对称 $T=2, 4, \dots$）与本文 `T3 Full` 的**全局无雪崩全偶周期禁行**（对称与非对称偶周期均严格为 0，且完整刻画 $T \in \{1, 3, 5\}$ 全局周期谱）。 |
| **滞回子 / 软物质超材料审稿人** | Keim & Paulsen (2021); van Hecke (2021); Lindeman & Nagel (2021, 2025); Teunisse & van Hecke (2025, 2026); Shohat & van Hecke (2025); Baconnier et al. (2025); Meulblok & van Hecke (2026); Paulsen (2026); Faulí et al. (2026) | 以 Lindeman & Nagel (2025) 的多态滞回子开放问题开篇立题；以 Meulblok & van Hecke (2026) 的二态严格对称无雪崩基准（$N=3: T_{\max}=1$; $N=4: T_{\max}=3$）及 Faulí et al. (2026) 的单三稳态切缝梁实验作为核心参照与实验锚点；清晰区分有序线性三态滞回子与非有序 4 态 *toggleron* / 二维矢量驱动三势阱。 |
| **铁弹 / 应变玻璃审稿人** | Puglisi & Truskinovsky (2000, 2002, 2005); Vasseur & Lookman (2010); Sumedha & Aldrin (2026) | 界定有序三态双旗形（$-1 \leftrightarrow 0 \leftrightarrow +1$，纯超弹性 $r_i>0$）与无内禀滞回的自旋-1 RFBC/RFBEG 模型的本质区别；强调零偏置（$b=0$）与点缺陷局域随机场（$b\neq 0$）对偶周期开关（$T=2$ 禁行 vs 解锁）的物理调控意义。 |

### 5.2 本文三大原创支柱的精准界定（PRL 叙事定稿建议）

1. **支柱一（普适维数下界 — `T1a` + `T1c` + `T1b`）**：回答 Lindeman & Nagel (2025) 开放问题——对于线性耦合有序多态滞回子，多周期门槛不由总状态数 $q^N$ 决定，而是由相互作用自由度数 $N \ge 3$ 决定。`T1a`（Lean 4 零 `sorry`）在任意 $q_1, q_2 \ge 2$、非单调阈值与任意终止雪崩下锁死全部同号/单向/解耦 $N=2$ 体系（$T=1$）；`T1c`（6,737 精确 Farkas 证书）进一步证明 $N=2$ 有序三态即便放开任意非互易耦合在无雪崩下仍全面锁死 $T=1$，而 `T1b` 展示同时放开非互易耦合、$q=4$ 与雪崩即可突破。
2. **支柱二（严格对称破界与超弹性反超 — `T2a` + `T2b` + `T2c`）**：在严格保守对称耦合（$C=C^T$）下，有序三态在 $N=3$ 即可打破二态 $N \ge 4$ 门槛；特别是 `T2b`（Lean 4 认证）在**零偏置 $b=0$、纯超弹性 $r_i > 0$（孤立单元零场无残余应变）、对称驱动 $[-10, +10]$** 下达到无雪崩 **$T=5$**，不仅打破二态严格对称 $N=3$（$T_{\max}=1$），更以更少单元数直接反超二态严格对称 $N=4$ 的无雪崩上界 $T_{\max}=3$（Meulblok & van Hecke 2026）。
3. **支柱三（全局反演奇偶选择定则与完整周期谱 — `T3 Full`）**：在零偏置 $b=0$、$C=C^T$、对称驱动 $[-U_0, +U_0]$ 下，半周期反演映射 $Q = R \circ F_\uparrow$（$P = Q^2$）配合 60,971 组精确有理数 Farkas 证书严格确立：无雪崩简单 $Q$-路径最大深度为 7，完整可实现最小周期谱为 **$T \in \{1, 3, 5\}$**——**所有对称与非对称偶周期（$T=2, 4, 6, \dots$）全局禁行，而引入点缺陷随机偏置 $b \neq 0$（`T2a`）即可选择性解锁 $T=2$ 偶周期通道**，从而在严格机器可验证的层面上将反演对称性、缺陷偏置场与次谐波奇偶选择直接联系起来。

---

## 附录：本轮核验的核心一手文献 URL 清单

- P. de Mottoni & A. Schiaffino (1981): https://doi.org/10.1007/bf00276900
- J. K. Hale & A. S. Somolinos (1983): https://doi.org/10.1007/bf00276091
- J. W. Swift & K. Wiesenfeld (1984): https://doi.org/10.1103/physrevlett.52.705
- H. L. Smith (1986): https://doi.org/10.1016/0022-0396(86)90086-0
- M. A. Krasnosel'skii & A. V. Pokrovskii (1989): https://doi.org/10.1007/978-3-642-61302-9
- E. N. Dancer & P. Hess (1991): https://doi.org/10.1515/crll.1991.419.125
- A. A. Middleton (1992): https://doi.org/10.1103/physrevlett.68.670
- P. Takáč (1992, *PAMS*): https://doi.org/10.1090/s0002-9939-1992-1098406-9
- P. Takáč (1992, *JDE*): https://doi.org/10.1016/0022-0396(92)90119-8
- J. P. Sethna et al. (1993): https://doi.org/10.1103/physrevlett.70.3347
- A. Visintin (1994): https://doi.org/10.1007/978-3-662-11557-2
- H. L. Smith (1995/2008): https://doi.org/10.1090/surv/041
- M. Brokate & J. Sprekels (1996): https://doi.org/10.1007/978-1-4612-4048-8
- H. L. Smith (1998): https://doi.org/10.1080/10236199708808108
- J. M. Deutsch & O. Narayan (2003): https://doi.org/10.1103/physrevlett.91.200601
- J. M. Deutsch, T. Mai & O. Narayan (2005): https://doi.org/10.1103/physreve.71.026120
- M. W. Hirsch & H. L. Smith (2005/2006): https://doi.org/10.1016/s1874-5725(05)80006-9
- N. C. Keim & J. D. Paulsen (2021): https://arxiv.org/abs/2101.01240
- M. van Hecke (2021): https://doi.org/10.1103/physreve.104.054608
- C. W. Lindeman & S. R. Nagel (2025): https://doi.org/10.1088/1367-2630/adf7ce (https://arxiv.org/abs/2403.01679)
- M. H. Teunisse & M. van Hecke (2025): https://doi.org/10.1098/rsos.250753 (https://arxiv.org/abs/2404.11344)
- D. Shohat & M. van Hecke (2025): https://doi.org/10.1103/physrevlett.134.188201 (https://arxiv.org/abs/2409.07804)
- P. Baconnier, M. H. Teunisse & M. van Hecke (2025): https://doi.org/10.1103/x1b1-rynn (https://arxiv.org/abs/2412.12658)
- L. Jin & M. van Hecke (2025): https://doi.org/10.1103/yzw2-wxw1
- C. Grussler (2026): https://doi.org/10.1137/25m1772022 (https://arxiv.org/abs/2503.23520)
- K. Tong, C. Grussler & M. S. Chong (2025, 2026): https://arxiv.org/abs/2504.05941 ; https://arxiv.org/abs/2603.15393
- C. M. Meulblok & M. van Hecke (2026, *NJP*): https://doi.org/10.1088/1367-2630/ae45c7 (https://arxiv.org/abs/2505.09517)
- B. D. Faulí, L. J. Kwakernaak & M. van Hecke (2026): https://doi.org/10.1126/sciadv.aeb9750 (https://arxiv.org/abs/2509.07696)
- M. H. Teunisse & M. van Hecke (2026, *NJP*): https://doi.org/10.1088/1367-2630/ae5841 (https://arxiv.org/abs/2512.15449)
- J. D. Paulsen (2026): https://doi.org/10.1038/s41467-026-70913-2 (https://arxiv.org/abs/2409.07726)
- E. Gutierrez-Prieto, C. M. Meulblok, M. van Hecke & P. M. Reis (2026): https://doi.org/10.1126/sciadv.aec1606
- M. H. Teunisse (2026, Leiden PhD Thesis): https://doi.org/10.60602/1887-4304702
- Sumedha & B. E. Aldrin (2026): https://doi.org/10.1007/s10955-026-03731-x (https://arxiv.org/abs/2607.16561)
- C. M. Meulblok et al. (2026, *PRX*): https://doi.org/10.1103/2pry-2kqq ; https://arxiv.org/abs/2607.11179
- E. A. Bedolla-Montiel & M. Dijkstra (2026): https://arxiv.org/abs/2607.12674
- A. S. Rajput & A. A. Pahlavan (2026): https://doi.org/10.1103/hh4n-pw7w (https://arxiv.org/abs/2607.15122)
- O. T. Ali et al. (2026): https://arxiv.org/abs/2607.21974
- F. N. Piñan Basualdo & B. Gorissen (2026): https://arxiv.org/abs/2607.24070
- S. Chatterjee, A. Szulc & I. Regev (2026): https://arxiv.org/abs/2608.11073
- C. W. Lindeman et al. (2026): https://arxiv.org/abs/2609.40010
- D. Cao, W. Jiang & Y. Zhang (2026): https://arxiv.org/abs/2610.36829
- V. A. Baulin (2026): https://arxiv.org/abs/2611.29774
