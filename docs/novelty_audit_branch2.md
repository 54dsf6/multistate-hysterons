# 耦合滞回子（二态 vs 三态铁弹/应变玻璃）多周期与禁行定理：一手文献深度查重报告

> **检索范围与方法**：系统检索 arXiv（`cond-mat.soft` / `cond-mat.dis-nn` / `cond-mat.mtrl-sci` / `cond-mat.stat-mech`）与 OpenAlex 期刊库（PRL、PRX、PRE、Sci. Adv.、PNAS、Nat. Commun.、JMPS、RSOS、NJP、ARCMP，覆盖至 2026 年 11 月），并下载解析了 **13 篇核心一手文献全文（LaTeX 源码或 HTML 全文）** 进行逐式核对，覆盖任务书指定的全部 6 个学派。

---

## 一、逐条判定总表（Claim 1–4）

> 判定等级定义：
> - **`[A]` 未见报道（强创新）**
> - **`[B]` 部分重叠但关键缺口明确（可精准差异化）**
> - **`[C]` 已被明确证明或发表（需放弃或改道）**

| 命题 | 判定等级 | 核心结论与查重摘要 | 最接近的 1–3 篇一手文献（作者、年份、期刊/arXiv ID、精确位置） |
| :--- | :---: | :--- | :--- |
| **Claim 1**<br>$N=2$ 多态（$q\ge 3$）线性耦合滞回子标量驱动禁行 $T \ge 2$ | **`[A]`** | **真实研究空白（极强创新）**。文献已确认二态 $N=2$ 禁行 $T\ge 2$，但**从未**研究或证明线性耦合三态/$q$-态滞回子在标量循环驱动下的最小多周期单元数。Lindeman & Nagel (NJP 2025) 明确将多态滞回子列为未决开放问题；文献中仅有的少单元多态循环（Toggleron、二维三势阱）均跳出了“标量线性耦合三态滞回子”前提。 | 1. **C. W. Lindeman & S. R. Nagel** (2025), *NJP* 27 / `arXiv:2403.01679`, Conclusions 前段落（明确提出 multi-state hysterons 是否可区分于相互作用二态滞回子为开放问题）<br>2. **C. M. Meulblok & M. van Hecke** (2026), *NJP* 28, 025002 / `arXiv:2505.09517`（4 态非单调机械单元 toggleron 在 $N=1$ 即可 $T=2$，本质等价于 3 个二态滞回子）<br>3. **C. W. Lindeman, V. F. Hagh, C. I. Ip & S. R. Nagel** (2023), *PRL* 130, 197201 / `arXiv:2210.13341`, Fig. 5 (`three_wells`)（二维 4 弹簧单节点三势阱，多边界驱动下仅单周期 $T=1$ 遍历 $A\to B\to C\to A$） |
| **Claim 2**<br>三态严格对称耦合（$C=C^T$）在 $N=3$ 打破二态对称 $N\ge 4$ 门槛（$T=2, 3$） | **`[A]`** | **真实研究空白（极强创新）**。未见任何文献在严格对称线性耦合 $C=C^T$（保守能量泛函 $\Phi$、等权 $\alpha_i\equiv 1$）的三态/铁弹/超弹性滞回子中于 $N=3$ 构造出 $T=2$ 或 $T=3$ 轨道，更无“奥氏体母相 $0$ 态充当门控暂存位”机制。Faulí 等 (Sci. Adv. 2026) 仅实现了单个三稳态切缝梁，将耦合列为未来工作。 | 1. **B. D. Faulí, L. J. Kwakernaak & M. van Hecke** (2026), *Sci. Adv.* (`10.1126/sciadv.aeb9750`) / `arXiv:2509.07696`, Discussion（单切缝梁三稳态/四稳态，尚未研究耦合多周期）<br>2. **D. Shohat & M. van Hecke** (2025), *PRL* 134, 188201 / `arXiv:2409.07804`, Fig. 4a & Eq. (5)（被动二维三角节点 $n=3$ 二态弹簧实现 $T=2$，但依赖非对称加权耦合与几何非线性，非严格对称 $C=C^T$）<br>3. **Sumedha & B. E. Aldrin** (2026), *J. Stat. Phys.* / `arXiv:2607.16561` 及 *PRE* 113, 034131 (2026)（无内禀滞回的均值场自旋-1 RFBC/RFBEG 模型，仅研究单周期滞回环与无穿越违背，不涉及 $T\ge 2$） |
| **Claim 3**<br>零偏置场 $b_i = 0$（反演对称）的禁行约束与应变玻璃点缺陷绑定 | **`[A]`** | **未见报道（若主分支严格成立，物理锚点极硬）**。应变玻璃文献（任晓兵、王栋、Lookman、Vasseur 等）虽强调点缺陷局域随机场破坏长程铁弹有序，但从未研究过反演对称（$s\to -s, U\to -U$）对离散滞回子多周期轨道的禁行约束。注意：二态对照中非对称 $N=3$（$T=3$）与对称自旋 $N=5$（$T=3$）均可在零偏置下存在，故若三态对称 $N=3$ 被 $b_i=0$ 锁死，将形成极具冲击力的对比！ | 1. **N. C. Keim & J. D. Paulsen** (2021), *Sci. Adv.* 7, eabg7685 / `arXiv:2101.01240`, Eq. (3) & Eq. (5)（对照参考：二态非对称 $N=3$ $T=3$ 与 $N=5$ 对称反铁磁自旋 $T=3$ 均具有 $H_i^+=-H_i^-$ 反演对称，而 $N=4$ 对称 $T=2$ 破缺反演对称）<br>2. **R. Vasseur & T. Lookman** (2010), *PRB* 81, 094107（应变玻璃自旋-1 铁弹随机场模型，无循环多周期分析）<br>3. **J. M. Deutsch & O. Narayan** (2003), *PRL* 91, 200601 / `cond-mat/0301083`（3D EA 自旋玻璃零随机场多周期，最小 $N=5$） |
| **Claim 4.1**<br>二态严格对称 $C=C^T$ 下 $N=3$ 禁行 $T\ge 2$ 的一手出处 | **`[B/C]`** | **已有经验验证与无雪崩穷举，但“含任意雪崩的完全数学证明”仍空缺**。Keim & Paulsen (2021) 为 $10^8$ 采样的经验结论；Meulblok & van Hecke (NJP 2026, Table SI) 已对全部单步无雪崩基本多周期轨道用 LP 穷举证实 $N=3$ 对称耦合为 **0**，但**未覆盖含多步雪崩的 $t$-graph**，亦无形式化证明。 | 1. **N. C. Keim & J. D. Paulsen** (2021), *Sci. Adv.* 7, eabg7685 / `arXiv:2101.01240`, Fig. 4 & Sec. "Minimal number of hysterons"（首次经验报道，$10^8$ 样本未见 $T>1$）<br>2. **C. M. Meulblok & M. van Hecke** (2026), *NJP* 28, 025002 / `arXiv:2505.09517`, SI Sec. I.2, Eq. (S1) & Table SI（穷举全部无雪崩基本轨道 + LP 确认 $N=3, c_{ij}=c_{ji}$ 时 $T=2,3$ 均为 0） |
| **Claim 4.2**<br>二态加权互易 $C=D^{-1}J$（$J=J^T, \alpha_i>0$）在 $N=3$ 产生 $T=2$ | **`[B]`** | **重大避坑发现 + 精准理论缺口**。所有抽象滞回子理论文献（Keim & Paulsen 2021、van Hecke 2021、Teunisse & van Hecke 2025、Meulblok & van Hecke 2026）**均未区分 $C=C^T$ 与 $C=D^{-1}J$**，一律将“reciprocal/symmetric”等同于 $C=C^T$。但物理网络论文 **Shohat & van Hecke (PRL 2025, Eq. 5 & Fig. 4a)** 与 **Paulsen (Nat. Commun. 2026, Eq. 6)** 的被动保守弹簧系统**本质上正是正对角可对称化矩阵 $D_L^{-1} S D_R$**，且 Shohat & van Hecke 已在被动 $n=3$ 二态弹簧网络中实现 $T=2$！但二者均未从抽象矩阵代数上指出“保守能量/无自循环”与“$N=3$ 禁行”的解耦机制。 | 1. **D. Shohat & M. van Hecke** (2025), *PRL* 134, 188201 / `arXiv:2409.07804`, Eq. (5) & Fig. 4a（导出 $c_{ij}^\pm \approx z_i g_j \cos\varphi_{ij}/\cos\theta_i$，并在 $n=3$ 被动三角节点实现 $T=2$）<br>2. **J. D. Paulsen** (2026), *Nat. Commun.* (`10.1038/s41467-026-70913-2`) / `arXiv:2409.07726`, Eq. (6)（被动杆-弹簧导出 $J_{ij} = g_{ij}\frac{k_{ij}}{k_i}\frac{\ell^2}{L}(\theta_j^+ - \theta_j^-)$，文中直接称其为 "non-reciprocal"，模 2 计数仍用 $N=4$）<br>3. **P. Baconnier, M. H. Teunisse & M. van Hecke** (2025), *PRL* (`10.1103/x1b1-rynn`) / `arXiv:2412.12658`（被动能量系统禁止动态自循环，但未建立 $C=C^T$ vs $C=D^{-1}J$ 的 $N=3$ 多周期分级） |
| **Claim 4.3**<br>二态严格对称 $C=C^T$ 下 $N=4$ 的最大周期 $T_{\max}^{\text{sym}}(4)$ | **`[C]`** | **已被发表（无雪崩轨道层面），切勿作为核心亮点**。Meulblok & van Hecke (NJP 2026, Table SI) 已完整发表 $N=4$ 严格对称（$c_{ij}=c_{ji}$）基本轨道计数：**$T=2$ 有 62 个，$T=3$ 有 6 个，$T=4, 5$ 为 0**。仅在“含雪崩轨道是否也严格受限于 $T\le 3$”上留有技术性严密化空间。 | 1. **C. M. Meulblok & M. van Hecke** (2026), *NJP* 28, 025002 / `arXiv:2505.09517`, SI Table SI（明确给出 $N=4, c_{ij}=c_{ji}$ 下 $T=2: 62,\ T=3: 6,\ T=4: 0,\ T=5: 0$；对比非对称可达 $T=5$） |

---

## 二、核心学派 6 大方向核查实录与一手细节

1. **Martin van Hecke 组（AMOLF / Leiden）**：
   - **van Hecke (PRE 2021, `arXiv:2107.06556`)**：将互易耦合 $c_{ij}=c_{ji}$ 明确留作开放问题（Sec. Discussion）。
   - **Teunisse & van Hecke (RSOS 2025, `arXiv:2404.11344`)**：建立通用 $t$-graph 的 scaffold、偏序与 LP 可实现性框架；明确将对称/互易约束（Sec. 4, line 634）留待专文研究。
   - **Teunisse & van Hecke (NJP 2026, `arXiv:2512.15449`)**：研究大小 span 极限与 $n$ 滞回子向 $2n$ 自旋的映射，不涉及三态滞回子。
   - **Shohat & van Hecke (PRL 2025, `arXiv:2409.07804`)**：**必引且必须精准区分！** Eq. (5) 导出二维弹簧网络的有效耦合 $c_{ij}^\pm \approx z_i g_j \cos\varphi_{ij}/\cos\theta_i$，并在 Fig. 4a 用 $n=3$ 被动弹簧实现了 $T=2$。
   - **Baconnier, Teunisse & van Hecke (PRL 2025, `arXiv:2412.12658`)**：证明动态自循环源于能量注入，被动/对称交互可禁止自循环；但其“对称/互易”框架未给出 $C=C^T$ 与 $C=D^{-1}J$ 在多周期最小 $N$ 上的代数分界。
   - **Meulblok & van Hecke (NJP 2026, `arXiv:2505.09517`)**：**最关键一手基准！** 主文提出 4 态机械单元 *toggleron*；补充材料 Table SI 用 LP 穷举给出了二态 $N=3, 4$ 严格对称 vs 非对称的无雪崩基本轨道精确总数（直接覆盖 Claim 4.1 经验/无雪崩部分与 Claim 4.3）。
   - **Faulí, Kwakernaak & van Hecke (Sci. Adv. 2026, `arXiv:2509.07696`)**：实验实现**单个**三稳态/四稳态切缝屈曲梁，明确指出耦合多单元为未来方向（完美佐证 Claim 1 & 2 的实验可行性与理论空白）。
   - **Meulblok & van Hecke (PRX 2026 / `arXiv:2607.11179`)**：研究二维矢量驱动与 $pt$-graph，非一维标量驱动。

2. **Nathan C. Keim & Joseph D. Paulsen 组**：
   - **Keim & Paulsen (Sci. Adv. 2021, `arXiv:2101.01240`)**：采用 $s_i \in \{-1,+1\}$、严格对称 $J_{ij}=J_{ji}$、等外场权重；通过 $10^8$ 次采样经验得出 $N=3$ 对称无多周期（未给数学证明），并给出 $N=4$ 对称 $T=2$ 与 $N=3$ 非对称 $T=3$ 的多胞体切比雪夫中心。
   - **Paulsen & Keim (ARCMP 2025, `arXiv:2405.08158`)**：权威综述，完全未涉及三态滞回子或加权互易 $C=D^{-1}J$ 的 $N=3$ 门槛。
   - **Lindeman, Jalowiec & Keim (Sci. Adv. 2025, `arXiv:2306.07177`)**：研究非对称驱动下的二态 $N=2$ 滞回门锁（hysteron latch），需非互易挫败耦合 $J_{12} < J_{21} < 0$。
   - **Paulsen (Nat. Commun. 2026, `arXiv:2409.07726`)** & **Ali et al. (2026, `arXiv:2607.21974`)**：用被动刚性杆与线性弹簧实现可调符号的机械滞回子；Eq. (6) 导出 $J_{ij} = g_{ij}(k_{ij}/k_i)(\ell^2/L)(\theta_j^+ - \theta_j^-)$，实质为加权互易矩阵，但文中直接称之为 "non-reciprocal"，且模 2 计数仍用 $N=4$。

3. **Muhittin Mungan / Ido Regev / Asaf Szulc / M. Mert Terzi 组**：
   - **Terzi & Mungan (PRE 2020)** & **Ferrari, Mungan & Terzi (AIHP D 2022)**：聚焦经典 Preisach 模型（无相互作用）的图组合结构与 RPM。
   - **Szulc, Mungan & Regev (JCP 2022, `arXiv:2111.14155`)**：提出 iPreisach 模型 $\Gamma_i^\pm = \gamma_i^\pm + \sum_{j\neq i} s_j \epsilon_j A_{ij}^\pm$（虽 $A^\pm$ 对称，但含权重 $\epsilon_j$ 且允许 $A^+\neq A^-$ 以及 $\Gamma_i^+<\Gamma_i^-$ 时的“暂时冻结态”），其 $N=3$ 的 $T=2$ 构造依赖上述非对称/不等权机制，非严格对称幅宽不变模型。

4. **Chloe W. Lindeman & Sidney R. Nagel 组**：
   - **Lindeman & Nagel (Sci. Adv. 2021, `arXiv:2101.01632`)**：采用状态依赖随机偏移 $\Delta_{i,\text{top}}^{nn}$（非对称对偶耦合），通过有向图排除二态 $N=2$ 的 $T=2$。
   - **Lindeman, Hagh, Ip & Nagel (PRL 2023, `arXiv:2210.13341`)**：探讨驱动速率与能量竞争；Fig. 5 给出单个二维 4 弹簧三势阱模型（多边界操控，单周期 $T=1$ 遍历 $A\to B\to C\to A$）。
   - **Lindeman & Nagel (NJP 2025, `arXiv:2403.01679`)**：在模拟颗粒堆积中发现双稳态重排之间存在第三局域极小值，并**白纸黑字将“多态滞回子是否可与相互作用二态滞回子区分”列为开放问题**——是本文引言绝佳的权威立题背书！

5. **铁弹链与三稳态力学滞回理论（Puglisi–Truskinovsky & 应变玻璃/BEG 学派）**：
   - **Puglisi & Truskinovsky (JMPS 2000, 2002, 2005 及 2018–2026 后续工作)**：关注非凸双稳态/多稳态弹簧链的准静态相变、率无关塑性与 RPM，未涉及耦合三态滞回子的多周期轨道与最小 $N$ 禁行定理。
   - **任晓兵（Xiaobing Ren）/ 王栋 / Lookman / Saxena / Shenoy / Vasseur**：应变玻璃中点缺陷随机场诱导纳米铁弹畴、窄滞回超弹性与历史老化记忆已有大量研究，但未接入离散滞回子 $t$-graph 多周期理论。
   - **Aldrin, Khaleque & Sumedha (PRE 2022; PRE 2026; `arXiv:2607.16561`)**：研究非热随机场自旋-1 Blume–Capel（RFBC）与 Blume–Emery–Griffiths（RFBEG）模型的单周期滞回环（含双滞回环）、RPM 与排斥双二次耦合下的无穿越违背；**完全无单胞内禀滞回阈值 $f_i > r_i$，亦不研究 $T \ge 2$ 多周期或小 $N$ 界限**。

6. **其他近邻工作（Muhaxheri & Santangelo, PRE 2024 & NJP 2025 `arXiv:2508.08174`）**：
   - 通过突变理论（catastrophe theory）和充气气球网络设计二态滞回子，不涉及三态滞回子禁行定理或 $N=3$ 严格对称破界。

---

## 三、定义对齐检查（防止审稿人质疑口径不一致）

| 核心概念 | 本任务书定义 | 文献主流定义与差异 | 写作对齐建议 |
| :--- | :--- | :--- | :--- |
| **二态严格对称 vs 加权互易** | 严格区分三层：<br>1. 严格对称 $C=C^T$<br>2. 加权互易 $C=D^{-1}J\ (J=J^T, D>0)$<br>3. 非互易 $C\neq C^T$ | 几乎全部滞回子文献把 "symmetric / reciprocal" 狭义定义为 $C=C^T$（$c_{ij}=c_{ji}$ 或 $J_{ij}=J_{ji}$），并把 Paulsen (2026) 的 $J_{ij} \propto (k_{ij}/k_i)\Delta\theta_j$ 与 Shohat & van Hecke (2025) 的 $c_{ij}\propto z_i g_j\cos\varphi_{ij}/\cos\theta_i$ 笼统称为 "non-reciprocal" 或 "asymmetric"，**忽略了它们仍具备正对角可对称性（保守 Lyapunov 能量泛函、无自循环）**！ | 在论文中专门引入这三层精确分类，直接点出文献中把“$C=C^T$（等权互易）”与“保守能量/被动性（$C=D^{-1}J$）”混为一谈的盲区！注意：在 $s_i\in\{0,1\}$ 与 $s_i\in\{-1,+1\}$ 之间换元会缩放常数项但不改变 $C$ 的对称性，但引入异质外场耦合 $\alpha_i$ 或异质相变应变 $\Delta\varepsilon_j$ 会把 $C=C^T$ 变为 $D_L^{-1} J D_R$（等价于 $D^{-1} \tilde{J}$）。 |
| **三态滞回子（Tristable / 3-state Hysteron）** | $s_i\in\{-1,0,+1\}$，单调四阈值（对称特例为 $\pm f_i, \pm r_i$），**仅允许邻态跃迁 $0\leftrightarrow\pm 1$**（禁止跨越 $0$ 直接 $-1\leftrightarrow +1$），线性标量耦合 $h_i = U + b_i + \sum_j C_{ij} s_j$ | 1. **Lindeman et al. (PRL 2023)** 的三态滞回子是二维非单调三势阱，允许 $A\to B\to C\to A$ 循环跳变；<br>2. **Meulblok & van Hecke (NJP 2026)** 的 toggleron 是四态单元（$l_0,l_1,r_0,r_1$）；<br>3. **Faulí et al. (Sci. Adv. 2026)** 的三稳态切缝梁是单向压缩下的屈曲-折断三稳态（非对称 $\pm 1$ 剪切变体）；<br>4. **RFBC/RFBEG** 是无内禀滞回的自旋-1（$f_i = r_i$ 退化极限，且允许单步 $-1\leftrightarrow +1$ 翻转）。 | 论文中务必清晰命名并界定为 **linearly coupled, ordered 3-state (ferroelastic / double-flag) hysterons**，并明确说明为何“有序三态（$-1 \leftrightarrow 0 \leftrightarrow +1$）”与“非单调三势阱/四态 toggleron”属于不同数学类别：前者单胞严格满足 RPM，所有非平凡记忆与多周期均纯粹源于**耦合**！ |
| **“无雪崩基本轨道” vs “一般 $t$-graph”** | Claim 2 构造完全无雪崩（avalanche-free），动力学规则无关；Claim 1 禁行定理需明确是否包含雪崩。 | **Meulblok & van Hecke (NJP 2026, Table SI)** 仅穷举了单步无雪崩基本轨道（fundamental orbits）；**Keim & Paulsen (2021)** 使用“最大过冲优先（furthest-past-threshold）”雪崩规则采样。 | 若在 Claim 1（$N=2$ 三态禁行）中同时覆盖**任意雪崩（或在严格对称/一般耦合下证明所有良定义 $t$-graph 均无 $T\ge 2$）**，其数学含金量将显著高于仅限无雪崩的枚举！ |

---

## 四、最值得主分支优先攻坚的 2 个 PRL 级切入点建议

综合查重结果，**请果断放弃将 Claim 4.3（二态对称 $N=4$ 的 $T=3$）作为主卖点**（已被 Meulblok & van Hecke NJP 2026 Table SI 发表），也不要把 Claim 4.2（加权互易 $N=3$）包装成“首次在被动弹性体实现 $N=3, T=2$”（已有 Shohat & van Hecke PRL 2025 Fig. 4a）。

最安全、最硬核、且最容易形成一篇结构完整且具 **AI + 求解器 + Lean 4 形式化证明**特色的 PRL 论文的 **2 个优先切入点**如下：

### 切入点一（主轴首选，安全度最高、立意最直击 PRL）：
**“有序三态铁弹滞回子的普适多周期门槛定理：$N=2$ 普适禁行 + 严格对称 $N=3$ 破界（奥氏体中间态门控）+ 响应 Lindeman–Nagel 开放问题”**
- **核心叙事闭环**：
  1. **直击权威开放问题**：以 Lindeman & Nagel (NJP 2025) 提出的开放问题——*“多态滞回子是否本质上区别于相互作用二态滞回子？”*——开篇立题，并对比二态严格对称耦合已知的 $N \ge 4$ 门槛（Keim & Paulsen 2021; Meulblok & van Hecke 2026）。
  2. **第一条硬定理（Claim 1，普适禁行定理）**：严格证明（并可用 Lean 4 形式化！）**任意 $N=2$ 个线性耦合有序三态（乃至一般 $q$-态）滞回子在标量循环驱动下永不产生多周期轨道（$T \ge 2$）**——即便 $3^2 = 9 > 2^3 = 8$，多周期下限仍由相互作用自由度数 $N \ge 3$ 决定，而非状态数 $q^N$。
  3. **第二条硬定理（Claim 2，严格对称破界构造）**：给出精确小整数、完全无雪崩（动力学无关）、具备严格保守弹性能泛函 $\Phi(s;U)$ 的 **$N=3$ 严格对称（$C=C^T$）三态铁弹与纯超弹性双旗形 $T=2, 3$ 严格构造**，揭示**母相奥氏体 $0$ 态充当门控暂存位**的物理机制，直接打破二态严格对称 $N \ge 4$ 门槛。
  4. **顺带厘清二态对称 vs 加权互易（Claim 4.1 & 4.2 作为精准对照小节）**：在文中以一节精炼讨论二态对照——一方面补全二态严格对称 $C=C^T$ 在 $N=3$ 含雪崩情形的严格证明缺口，另一方面揭示**等权对称 $C=C^T$ 与保守加权互易 $C=D^{-1}J$ 的代数分界**，一举统一解释为何 Shohat & van Hecke (PRL 2025) 和 Paulsen (Nat. Commun. 2026) 的被动保守弹簧系统也能呈现有效非对称耦合。

### 切入点二（物理升华加分项，若主分支数值验证通过则必加）：
**“反演对称禁行与应变玻璃点缺陷解锁保守次谐波记忆（Claim 3）”**
- **策略建议**：主分支应**立即验证**“在严格对称 $C=C^T$ 且 $N=3$ 的三态铁弹模型中，当无点缺陷（$b_i \equiv 0$）且对称驱动 $[-U_0, +U_0]$ 时，是否严格禁行所有 $T \ge 2$（或严格禁行 $T=2$）”。
- **为什么极值钱**：
  - 如果 **$b_i = 0$ 严格禁行 $T \ge 2$**（无论 $T=2$ 还是 $T=3$）：这将直接构成整篇 PRL 的“物理皇冠”——**纯铁弹体（$b_i=0$）受 $\mathbb{Z}_2$ 反演对称保护，最小保守次谐波单元数被锁死；掺杂点缺陷诱发的局域随机应力场（$b_i \neq 0$，即应变玻璃的核心微结构特征）破缺局域反演对称，从而在保守弹性体系中把次谐波记忆门槛降至理论极限 $N=3$**！这将使文章同时打通凝聚态（应变玻璃/铁弹马氏体）与软物质/超材料（滞回子计算）两大审稿群体。
  - 如果 **$b_i = 0$ 仅禁行偶数周期（如 $T=2$）而允许反演对称的奇数周期（如 $T=3$）**：这同样是一个非常漂亮的对称性选择定则（symmetry selection rule），可作为 Claim 2 的重要推论写入，依然紧扣点缺陷调控 $T=2$ 与 $T=3$ 奇偶选择的物理故事。

---

## 附录：本次检索使用的数据源、合规声明与一手文献链接

> **合规提示**：本次检索使用了 `literature-search-arxiv` 与 `literature-search-openalex` 工具。请在使用相关元数据与论文内容时留意 arXiv API 使用条款（https://info.arxiv.org/help/api/index.html ）、OpenAlex 使用条款（https://help.openalex.org/ ）以及各篇论文自身的版权/开源协议限制。

**核心一手核查文献清单（均已验证元数据或全文）：**
1. N. C. Keim & J. D. Paulsen, *Multiperiodic orbits from interacting soft spots in cyclically sheared amorphous solids*, Sci. Adv. 7, eabg7685 (2021) — https://arxiv.org/abs/2101.01240
2. C. W. Lindeman & S. R. Nagel, *Multiple memory formation in glassy landscapes*, Sci. Adv. 7, eabg7133 (2021) — https://arxiv.org/abs/2101.01632
3. M. van Hecke, *Profusion of transition pathways for interacting hysterons*, Phys. Rev. E 104, 054608 (2021) — https://arxiv.org/abs/2107.06556
4. A. Szulc, M. Mungan & I. Regev, *Cooperative effects driving the multi-periodic dynamics of cyclically sheared amorphous solids*, J. Chem. Phys. 156, 164506 (2022) — https://arxiv.org/abs/2111.14155
5. C. W. Lindeman, V. F. Hagh, C. I. Ip & S. R. Nagel, *Competition between energy and dynamics in memory formation*, Phys. Rev. Lett. 130, 197201 (2023) — https://arxiv.org/abs/2210.13341
6. L. J. Kwakernaak & M. van Hecke, *Counting and sequential information processing in mechanical metamaterials*, Phys. Rev. Lett. 130, 268204 (2023) — https://arxiv.org/abs/2302.06947
7. C. W. Lindeman, T. R. Jalowiec & N. C. Keim, *Generalizing multiple memories from a single drive: The hysteron latch*, Sci. Adv. 11, eadr5933 (2025) — https://arxiv.org/abs/2306.07177
8. C. W. Lindeman & S. R. Nagel, *Minimal cyclic behavior in sheared amorphous solids*, New J. Phys. 27 (2025) — https://arxiv.org/abs/2403.01679
9. M. H. Teunisse & M. van Hecke, *Transition graphs of interacting hysterons: structure, design, organization and statistics*, R. Soc. Open Sci. 12, 250753 (2025) — https://arxiv.org/abs/2404.11344
10. J. D. Paulsen & N. C. Keim, *Mechanical memories in solids, from disorder to design*, Annu. Rev. Condens. Matter Phys. 16 (2025) — https://arxiv.org/abs/2405.08158
11. J. D. Paulsen, *Mechanical hysterons with tunable interactions of general sign*, Nat. Commun. (2026) — https://arxiv.org/abs/2409.07726 | https://doi.org/10.1038/s41467-026-70913-2
12. D. Shohat & M. van Hecke, *Geometric control and memory in networks of hysteretic elements*, Phys. Rev. Lett. 134, 188201 (2025) — https://arxiv.org/abs/2409.07804
13. P. Baconnier, M. H. Teunisse & M. van Hecke, *Dynamic self-loops in networks of passive and active binary elements*, Phys. Rev. Lett. (2025) — https://arxiv.org/abs/2412.12658 | https://doi.org/10.1103/x1b1-rynn
14. C. M. Meulblok & M. van Hecke, *Transients and multiperiodic responses: a hierarchy of material bits*, New J. Phys. 28, 025002 (2026) — https://arxiv.org/abs/2505.09517 | https://doi.org/10.1088/1367-2630/ae45c7
15. B. D. Faulí, L. J. Kwakernaak & M. van Hecke, *Hysteretic slit-snapping and multistability in buckled beams with partial cuts*, Sci. Adv. (2026) — https://arxiv.org/abs/2509.07696 | https://doi.org/10.1126/sciadv.aeb9750
16. M. H. Teunisse & M. van Hecke, *Interacting hysterons with asymptotically small or large spans*, New J. Phys. (2026) — https://arxiv.org/abs/2512.15449 | https://doi.org/10.1088/1367-2630/ae5841
17. C. M. Meulblok & M. van Hecke, *Vectorial driving of multistable materials: singularities, pt-graphs, and non-generic paths* (2026) — https://arxiv.org/abs/2607.11179
18. Sumedha & B. E. Aldrin, *Glauber dynamics phase transitions in athermal random field Blume-Capel and Blume-Emery-Griffiths models*, J. Stat. Phys. (2026) — https://arxiv.org/abs/2607.16561
19. O. T. Ali, F. A. Al Ardat, J. Feider et al., *Materializing split, mixed, and three-body interactions using rotor-based mechanical hysterons* (2026) — https://arxiv.org/abs/2607.21974
20. J. M. Deutsch & O. Narayan, *Subharmonics and aperiodicity in hysteresis loops*, Phys. Rev. Lett. 91, 200601 (2003) — https://arxiv.org/abs/cond-mat/0301083
