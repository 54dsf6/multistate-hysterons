# PRL 初稿独立审查及修订交接

- 审查对象：`prl_main.pdf`（2026-11-29，8 页，4 幅主图，39 条参考文献）
- 审查定位：投稿前科学审计 + PRL 编辑视角；Major Revision before Submission。
- 结论：保留核心周期谱定理与五周期见证；本稿不宜直接投稿。重点是收紧新增物理主张、修正图示并压缩叙事，而不是继续无目的扩张定理。
- 本轮独立计算：Eq. (4) 的五周期及每圈观测量、七个低场稳定态的映射、饱和制备路径、二维/三维弹性核指定构型与固定五周期路径的最大裕量 LP。未收到本稿配套 Supplemental Material S1–S7、TeX、图表源数据、新增 disorder 脚本、Lean 工程和证书版本，故不声称重新审计了这些材料。此前证书复核不能自动替代当前版本审计。

## 1. 结论总览

| ID | 优先级 | 页/位置 | 结论 |
|---|---|---|---|
| R01 | P0 | p1 abstract, pp6–7 Fig4 | continuum elastic realization 过度宣称：仅弹性核参数匹配，非连续动力学实现 |
| R02 | P0 | p3 Eq4 后 | “Every macroscopic observable” 错误；仅所列观测量可证明最小周期5 |
| R03 | P0 | p3 global attractor | 7 个稳定态均入环，但其中一个瞬态存在零裕量；不得宣称全盆严格正裕量 |
| R04 | P0 | p7 saturation | 正饱和路径须明确降到 -10；2D 参数和尺度需独立展示 |
| R05 | P0 | p3 Fig1c | biased N=3 的柱高2 与 ceiling 纵轴冲突；已知无约束偏置的上界未知且至少5 |
| R06 | P0 | p4 Fig2a,c | open subcycle 的 signed area 不是普通闭合面积；频谱适用域须限定 |
| R07 | P0 | p5 bias witness | 未隔离偏置效应；均值偏置等价于驱动中心偏移，不等价于零均值随机场 |
| R08 | P0 | p7 disorder | 概率来自有限采样，不是解析保证；需样本数、种子、判据、置信区间和完整参数化 |
| R09 | P0 | p4–5 binary embedding | 结构观测量可区别具体物理实现，但不保证可区别所有六二态模型 |
| R10 | P0 | 全文 | PRL 长度与叙事：核心约七页，需按 APS 3750 word-equivalent 规范计算、压缩 |
| R11 | P1 | p5 Fig3 | log 轴零值及 Q/P 标签、计数解释需调整 |
| R12 | P1 | pp2,5–6 | 计算证书、泛型条件、四阈值子类、Lean 覆盖范围及 (O+) 精确区分 |
| R13 | P1 | p7 | 物理实验可观测性、相位同步、热力学物理单位和条件 |
| R14 | P0 | 投稿材料 | 补真实作者信息、数据可用性、AI 实质使用披露与 PRL 100-word justification |

## 2. 独立数值复核（Eq. 4）

使用原稿整数 r=(7,1,1), f=(10,9,4), C12=-14, C13=-13, C23=-9, U∈[-10,10], b=0。独立 Python Fraction 事件驱动算法，不调用主分支验证器。对每个相邻单步计算外场阈值、竞争者和新状态稳定性；对分段常数 S 与母相分数积分。周期轨道的16次事件无雪崩、端点及事件后严格稳定。以下 n 从1起：

| n | low state before | low state after | A=∫(Sdown-Sup)dU | mean fA | W=Σ U ΔS | Qdiss=Σ(f-r)/2 | ΔEint=W-Qdiss |
|---|---|---|---:|---:|---:|---:|---:|
|1|(1,-1,-1)|(0,-1,0)|13|23/120|13|6|7|
|2|(0,-1,0)|(-1,0,1)|10|9/20|0|7|-7|
|3|(-1,0,1)|(-1,1,-1)|5|19/120|15|7|8|
|4|(-1,1,-1)|(0,0,-1)|5|3/8|5|17/2|-7/2|
|5|(0,0,-1)|(1,-1,-1)|1|41/120|1|11/2|-9/2|

总 A=W=Qdiss=34，ΔEint 总和为0。正文数字一致。fA 比值 (9/20)/(19/120)=54/19≈2.842；面积比13；热耗散比 (17/2)/(11/2)=17/11≈1.545。Qdiss 是离散等温率无关模型的不可逆耗散能，实际瞬态量热信号还可能包含潜热、可逆热弹项、热传递等；不能直接等同于实验温变或总热流。逐圈 Qdiss 变化直接来自不同跃迁路径/滞回损耗，不能直接说它本身是可逆能量交换。W 与 Qdiss 的差值才是储能变化。

### R02 绝对化观测量表述

p3 “Every macroscopic observable exhibits exact minimal period 5” 不成立。常数观测量、总能量跨整超周期平均、对态不敏感的观测量可以是 T=1。应改为 “The listed cycle-resolved observables have minimal period five.” 所列四类量可用最小周期逐一断言。T=5 为素数，只要一个周期内不恒定就有最小周期5。

### R03 全局吸引子与瞬态零裕量

独立枚举 U=-10 的七个严格稳定态，映射：

```
(-1,-1,1) -> (-1,0,1)  [非严格正裕量瞬态]
(-1,0,0)  -> (-1,1,-1)
(-1,0,1)  -> (-1,1,-1)
(-1,1,-1) -> (0,0,-1)
(0,-1,0)  -> (-1,0,1)
(0,0,-1)  -> (1,-1,-1)
(1,-1,-1) -> (0,-1,0)
```

其中 (-1,-1,1) 上扫 U=-8 触发单元1 后到 (0,-1,1)，此刻 h3=1=r3，单元3向下裕量为0。右侧单侧场 U=-8+ε 下稳定，故在该语义下可继续，不发生额外跃迁；到 U=8 单元2上翻，再卸载 U=3 单元1下翻进入环。结论：固定整数参数的 global attractor 和 max transient 1 成立（在单侧语义下），但不是全部7个态的严格正裕量无雪崩轨道。五周期本身仍严格稳健。必须单列 transient trace，不能从周期见证的裕量推断全局吸引盆具有同样开邻域。若要声称稳健全局吸引性，另证允许扰动范围内所有稳定态及可能的瞬态雪崩均入环。

### R04 饱和路径

负饱和 (−1,−1,−1), U<−34 上扫至 −10：U=-34,-17 连续两次单元1上翻，终态 (1,-1,-1)，严格正裕量。
正饱和 (+1,+1,+1), U>34 下扫：U=34,17 单元1下翻；至 +10 的终态是 (-1,1,1)，继续至 -10 时 U=-3,-8 单元3下翻，终态 (-1,1,-1)。正文须写明正饱和是降至 U=-10 而不是 +10。2D 见证的数值驱动幅度、饱和场与单位尺度需另列，不能直接套用 Eq.4 的 ±34。

## 3. 弹性相互作用与物理实现（R01）

p6 Eq.(5): C/A0=-(dx^4-6dx²dy²+dy^4)/(dx²+dy²)^3。点 (0,0),(-4,1),(3,1) 的三个耦合经 Fraction 计算为 (-161/4913,-7/250,-1/49)，与正文一致。归一化 |C12|=1，C13=-4913/5750，C23=-4913/7889。独立生成 Eq.(4) 的同一五周期16事件轨道全部严格线性不等式（包括 r>0、f-r>0、端点、事件顺序、竞争、落点稳定），固定 C，最大化最小裕量，LP 得 0.07722297≈7.72%；可将阈值有理化后精确验算 min=7079622191/91677674550>0。三维指定点和 ν=1/3，按正文公式计算归一化 C13≈-0.75059794,C23≈-0.60177800，同样 LP 得 min margin≈0.04960665≈4.96%。三维 r^-3 常含根式，若称 exact 应提供代数数/区间证书，而非浮点即可。未复核38个晶格构型的总数及“最稳健”排名；需要晶格搜索范围、平移/转动/重标记约化、网格尺度、优化目标。图4(b) 说明是指定事件拓扑投影还是全部五周期轨道多面体的并集；不要未经证明称全体是单一 polytope。margin 须说明所含不等式及统一归一化。

这些结果是 continuum-derived kernel 的离散点偶极模型，而不是连续相场、连续多势阱过阻尼或实际实验。abstract 的 “continuum elastic realizations” 和正文 “real elastic kernels” 建议改为 “discrete realizations with continuum-derived elastic interactions” 或 “compatibility with idealized elastic kernels”。应清楚注明 cos(4θ)/r² 是特定 square-to-rectangle 情形的远场角向形式、近似条件、符号与参考坐标；一般弹性常数、各向异性、3D 真实应变变体与边界条件不自动满足。原稿 p7 已有假设，必须在首次主张附近而非仅末尾保留。

参考核对：Shenoy 等，Scaled free energies, power-law potentials, strain pseudospins, and quasiuniversality for first-order structural transitions, https://doi.org/10.1103/PhysRevB.82.144103；Ferroelastic Dynamics and Strain Compatibility, https://arxiv.org/abs/cond-mat/0211425 。这些支持兼容性产生各向异性长程相互作用，不支持当前论文已经连续动力学实现五周期。

若进一步增强物理：从 V_i(ε) 三势阱 + −ΣJij εiεj − UΣ εi 建立连续准静态模型，验证局域稳定分支、耦合导致阈值漂移、全部16次切换、对驱动步长和弛豫精度的收敛、周期吸引盆以及开放参数邻域。找不到连续模型则诚实保留离散核匹配，不必承诺实现。不能把离散全周期谱直接外推到连续模型。

## 4. 其它科学与图表问题

- R05 (Fig1c, p3)：纵轴 Achievable fundamental Tmax，biased 栏画到2且标 T≥2，但正文承认 unrestricted-b ceiling≥5（若 b≠0 严格非零，由稳健 T5 的开邻域也可得）。读者会误以为偏置把最大周期降到2。建议改为存在性矩阵（列 T=1,2,3,4,5,≥6；标 proven allowed / forbidden / open），或分开 ceiling 与 existence。二态基准可保留。图题注明 N=2 any-C 仅等间距三态、一般四阈值、单次上/下扫、严格正裕量；T1a 是另一条任意 q 的泛型定理，不混用。
- R06 (Fig2)：每个 drive cycle 的状态未闭合，A_n=∫(Sdown−Sup)dU 是带符号分支面积，可视为用固定 U 的竖直线闭合后的几何量，而非该圈耗散。W_n=∫ U dS（开路径，不用 ∮，或者明确 ∮ 指驱动而非状态）=A_n+Umin(Send−Sstart)。用 signed branch-area integral，修改图注/正文中 enclosed mechanical hysteresis loop area。5圈总和才相等。图2(c) f0/2 缺失仅适用于稳态驱动周期同步采样的奇周期序列，有限样本窗会泄漏，混合簇/雪崩/噪声/驱动失配不受定理限制；图中标明 DFT 样本数（5的整数倍）、归一化、重复超周期、去均值；不应把 f0/2 absence 当独立于模型条件的材料鉴别依据。图2(a) 纵向 offset 需标注间距或给共享原始坐标的 inset。
- R07 (p5 bias): b=(-50,-50,-70), mean=-170/3，nonzero mean 等价于外场中心移动。和 T5 用不同 r,f,C,amplitude，且 r2<0；并未构成仅改变 b 从 0 到非零的受控切换实验。可以宣称 existential: allowing inversion-breaking biases permits T=2。不能说缺陷随机场必要、任意偏置开启偶周期或纯超弹性零均值偏置已经开启。建议给同一组 r,f,C,U0 的 b=0 与 b≠0 对照和参数路径（非必须）；明确 b 平移自由度；零均值与全超弹性 T2 可作为后续。
- R08 (Fig4c)：Gaussian disorder 有无限尾部，有限采样100%不是数学概率1。写 observed survival fraction (n/N)；明确样本量、seed、每参数扰动尺度、保持 r/f/threshold 合法性、对称性保持条件、初态是否重新稳定/重置、严格裕量/T判据、瞬态最大周期判定、Wilson/binomial 区间。区分保持原事件拓扑 vs 仅仍为T5；含非互易的扰动不能沿用互易能量耗散公式。解析开邻域与 Monte Carlo 必须分开。相位平均 M^-1/2 是独立、同幅、均匀随机相位下 RMS 的统计结论；25% bias 必须定义是同步子群比例还是相位分布，并说明是否除以 M、A1 的含义。
- R09 (p4–5)：Eq4 六二态编码保留 S，且在合法编码上 fA=(1/3)Σ(x_i−y_i)，所以单凭 fA 数学时间序列也不能普遍排除某个二态网络；真实结构敏感的衍射、物理元件计数可区分具体实现，非一般动力学不可辨识性结论。保留 exact embedding，详细矩阵和阈值移到 SM。对于一般 r<0 时非法 (0,1) 是否可能稳定、嵌入是否保持所有动态，不要扩展 Eq4 证明。
- R11 (Fig3)：图3a 对数轴 y=0 不存在，叉号绘于 y=1 应写“symbol at floor denotes zero, not plotted logarithm”或用 symlog/分表，避免视觉假数据。3b 用固定高度允许/禁止标记，148/26 是可行闭合路径组合而非概率、轨道数或独立参数区域；Q=1,2→P=1 要画清。3c 标注 Q edge 对应 up sweep 后 R，不等于真实完整 cycle 的单步状态跃迁；箭头多翻转要标记顺序。
- R12：Theorem 1 的 Q=L→L 定义需注明在给定参数下非稳健/雪崩态可能使严格正裕量 F_up 成为部分映射；对于所审计的稳健闭合轨道或已定义确定性映射上的轨道，P=Q² 成立。不把反演等变写成所有任意调度必然成立。Theorem 2 的 generic 必须明确 G-sep/G-cross/G-turn、D；“arbitrary terminating avalanches”指固定确定性无隐藏状态规则，不是任意非确定性映射。一般四阈值是否需要中间态非空窗口需与 T1c 实际 LP base rows 对齐；仅当前主文无法核实。60,971 和 6,737 是不同不等式系统数，不是所有都为 Farkas；跨包85,135不是唯一总系统。保留正文对 Lean 的 finite-trace core 限定，核查最新稳定域 subtype 定理而非依赖旧审计。O+ 是逆保序性，若使用非单射作为反例需给定义并严谨推导；与经典平面理论近邻关系简述，完整讨论移至 SM/End Matter。
- R13：S=Σsi 代表等权无量纲转变应变，真实总应变还包括弹性背景；fA 是等体积三单元比例，XRD 中的相分数还受织构、散射权重、取样体积影响。热耗散应提供物理能量尺度/单位，不等同于可直接测得的绝热温降。不要保证实际 NiTi 可观测，给受控三元机械超材料或纳米团簇作为目标实验。T=3 可有恒定端点 S，说明需完整周期波形、其它观测量。零偏置禁止偶周期只限 N=3、严格对称、中心对称单次循环、严格正裕量无雪崩。

## 5. PRL 编辑与叙事（R10、R14）

APS 现行 PRL Authors 页面规定 core 3750 words，约4个期刊页面，允许另加最多2页 End Matter；按 APS length guide 计入正文、图注、公式和图表折算，排除摘要/参考文献等。原 PDF 第1–7页是核心正文（第7页已开始参考文献），第8页参考文献。粗略 PDF 抽取 body 约5千 token-like whitespace words（含公式、图中文字和断行，不是官方字数），摘要约237 whitespace words。正文显然需要正式长度核算和大幅压缩；不要简单以 PDF 页数或旧“4页绝对限制”判断。使用 TeX wordcount + 图表公式折算，目标≤3750（建议留100–200字余量）。官方：https://journals.aps.org/prl/authors ; https://journals.aps.org/authors/length-guide 。同页要求数据可用性声明、实质 AI 使用披露、投稿时100-word justification。真实作者/单位/通讯作者不得用占位符；确认作者对证明、程序、文献和稿件承担责任。

现稿摘要和引言重复列举 T1a/T1c/T2b/T3/二态编码/Lean/证书数/弹性核/观测量，像项目总账；去掉大部分精确计数，主张应围绕一个问题：为何内部多稳态改变受挫材料的次谐波周期选择？核心 hook: three unbiased reciprocally coupled tristable units can repeat after five cycles, but never after two or four in the robust avalanche-free regime. 不要以“形式化”“数万证书”替代物理解释。周期谱精确枚举证明是优势，仍需承认尚无简明解析机制；Q=R F_up 与 sa+sb≤0 为必要约束，不单独推出{1,3,5}。如可找到高层次分类/短证明更佳，但不将无限扩展作为投稿前置条件。

建议标题：Exact Period Selection in Coupled Tristable Hysterons（若保留双单元主线可用 Geometric Constraints and Period Selection in Multistate Hysterons）。建议正文顺序：引言（简短问题及反直觉结果）→模型（铁弹三态特化及正裕量）→T=5 轨道直观图及可测序参量→半周期反演及完整周期谱、证明完备性概要→双单元维数界（仅结论和简图）→弹性核匹配及局限、预测→结论。T1c 技术细节、一般 q 定义/能量推导、精确编码、证书统计、O+、全部参数/热力学表及鲁棒性细节放 End Matter/SM。留3幅核心图：模型+完整谱；五周期轨道和真实可测量；核匹配/对称破缺。四图也可，只要长度和可读性合格。图中 font 与符号统一，图1b/3c/4a 标签过小，建议按最终双栏印刷尺寸检视。

### 建议摘要（需主分支按证据和实际字数再润色）

Cyclic driving of frustrated materials can generate memory that repeats only after several cycles. We establish exact limits on this behavior for ordered multistate hysterons. Three unbiased, symmetrically coupled tristable units under symmetric scalar driving admit precisely periods one, three, and five among robust avalanche-free orbits. An explicit superelastic cluster attains period five, whereas inversion-breaking biases permit period two. A planar non-crossing theorem excludes multiperiodicity for two same-sign coupled units of arbitrary state multiplicity under generic switching conditions, even with avalanches. Couplings compatible with idealized ferroelastic kernels realize the five-cycle in the discrete model, suggesting experimentally testable strain and dissipation signatures.

注：摘要只保留主线；若使用 'even with avalanches' 必须有 deterministic terminating generic conditions；不可把存在性与泛型禁行混同。未承诺连续动力学实现。

## 6. 下一步任务、验收标准

| Priority | 任务 | 验收/交付 |
|---|---|---|
| P0 | 修正 R01–R09、R14 | 主文逐项修订，无越界声明；Fig1c 不把 T2 存在性作为 ceiling；T5 全盆零裕量明确；正确热力学符号 |
| P0 | 准备本稿 SM 与可复现包 | S1–S7、源代码、输入参数/输出、manifest、证书重放、Lean toolchain/日志、data availability、AI 披露；版本哈希对应正文 |
| P0 | PRL 核心压缩重组 | REVTeX 实际 length guide 核算≤3750 word equivalents；核心发现在摘要/首图突出；End Matter≤2页或依指南 |
| P1 | 审计新物理计算 | 独立3D 代数/区间证书、二维38构型完整枚举范围、全盆鲁棒性、随机扰动和相位统计复现；公开 witness JSON |
| P1 | 准备审稿机制解释 | 解释 Q partner-pair 禁行来自哪些约束；至少给出5周期状态序列与可行性约束，不称单靠反演定理推出谱 |
| P1 | 增强物理可实现性（非必须） | 连续三势阱模型或明确有限尺度弹性近似，独立验证五周期；若无则收紧结论 |
| P1 | 最终引文和格式 | 逐条元数据、原始文献、参考文献编号、arXiv 与 DOI、作者贡献和100词重要性说明；投稿前增量查新 |

## 7. 审计边界

本轮全文及嵌图阅读，实际复算 Eq4 观测量/全盆/复位及两种弹性核路径可行性；没有本稿 SM、源图、完整参数和统计代码，不能验收新增38构型、3D exact 认证、disorder/ensemble 概率或本稿对应 Lean/全部证书。未全面重查39条文献，没有验证真实材料实验或连续模型。PRL 适配是定性判断，不是录用保证。建议核心定理不动，先将现稿改为严格、短、以周期谱为中心的 Letter。
