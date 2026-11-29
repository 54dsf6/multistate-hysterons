# P1-3 专项查新独立复核与投稿交接

- 日期：2026-11-29
- 输入：`novelty_audit_p1_3.md`；第四轮审计、`audit4/CLAIM_STATUS.md`、T1a v3.1、T2b 原始整数见证（此前交付物）
- 目的：对抗式查新，检查等价定理、非滞回子术语、近期预印本、结论措辞及可替代模型；不是重复数学证书审计。
- 检索方式：公开网页搜索（两种搜索策略）、arXiv 摘要/HTML、APS、IOP、Springer、AIMS、OpenAlex 公开索引条目等。优先一手原文；无法访问全文的来源明确降级。未直接批量调用 OpenAlex/arXiv API，未覆盖付费数据库全部记录，不能确认全球优先权。

## 1. 决策表

| Claim | 本轮新颖性评级 | 决策 |
|---|---|---|
| T1a | B+（局部重叠，物理模型桥接有价值） | 保留；不能宣称二维几何禁行机制首次出现，明确泛型条件 |
| T1c | A（未见直接重复） | 保留；任意耦合、等间距三态、一般四阈值、严格正裕量、单次上下扫 |
| T2b | A（具体三单元构造未见直接重复） | 保留；新增六二态精确编码，不能宣称超出二态表达能力 |
| T3 Full | A（未见直接重复；主打） | 保留；强调特定模型的完整最小周期谱而非普适反演奇偶定律 |
| T1b | OPEN（证据不足） | 不作为已完成的 sharpness 结果；待原始精确见证 |
| Lean/Farkas 方法 | B（方法透明性加分） | 非独立物理创新；不宣称首次使用形式化或精确证书 |

A 仅表示本次检索未发现直接重复，不是确证无人研究。建议 PRL 首投，但不是录用保证；不需要把所有剩余扩展研究作为投稿前置条件。

## 2. T1a：经典平面离散排序定理是重要近邻

### 2.1 原报告遗漏

原报告已识别 de Mottoni–Schiaffino (1981)、Smith (1986, 1998)，但将数学贡献描述成连续流禁行定理的首次离散对应物，不准确。经典平面竞争/合作**离散映射**理论已证明带额外排序性质的收敛定理。一般平面保序映射可交换反链上的两点，故单纯保序不足；但这并不意味着已有离散理论没有更强的禁行结论。

核查来源：
- H. L. Smith, *Planar competitive and cooperative difference equations*, JDEA 3, 335–357, DOI https://doi.org/10.1080/10236199708808108 （出版页/索引可核实；正文访问返回 403，本轮未通读）。
- *Dynamics of a two-dimensional system of rational difference equations of Leslie–Gower type* (2011), Definition 1, Theorem 1, https://doi.org/10.1186/1687-1847-2011-29 （公开 HTML 原文，明确陈述并追溯 Smith 的一般离散定理）。对于 SE 保序的竞争映射，(O+) 表示 T(x) <=_NE T(y) 蕴含 x <=_NE y；满足此条件的有界轨道收敛至不动点。(O-) 则允许固定点或二周期。
- H. L. Smith, *Periodic Solutions of Periodic Competitive and Cooperative Systems*, https://doi.org/10.1137/0517091 （摘要明确涉及保持定向的平面合作离散映射）。
- de Mottoni & Schiaffino, https://doi.org/10.1007/BF00276900；Smith 1986, https://doi.org/10.1016/0022-0396(86)90086-0 （原报告提供 DOI，本轮未逐页通读）。

### 2.2 精确关系（本轮独立推导）

T1a 的不变序经符号坐标变换为平面标准乘积序，横向序为反转第二坐标的序。周期轨道是前者的反链，因此是后者的严格全序。有限联合单坐标事件迹和稳定屏障排除横向排序反转。于是 P 在周期轨道上的限制为有限全序的保序置换，只能恒等。

这与经典离散平面排序/定向理论密切同源。可在周期轨道限制上解释成相应的反向排序条件；**不宣称整个 Poincare 映射满足经典全域 (O+)**：P 可能多对一，且不同输入的输出可能共享坐标。不能无证明直接套用全域定理。T1a 的具体价值是从有序相邻跃迁、同号耦合、泛型事件分离与任意终止的确定性无记忆雪崩推出所需的不穿越性质；不是发现此前未知的平面排序定理。

分支 A 必须明确 G-turn/G-sep；分支 B 必须明确 G-turn/G-cross；分支 C 为解耦及 G-turn。所有分支保留 D 与连续有限分段单调驱动。不可用泛型结果覆盖全部退化参数，也不可改成任意非互易耦合禁行。正耦合的传统 No-Passing/RPM 已有大量工作；反铁磁双单元在同一驱动下的混合偏序保持不等同于传统不同驱动间的 No-Passing。

补充经典文献：
- Sethna et al. (1993), https://doi.org/10.1103/PhysRevLett.70.3347，铁磁随机场模型。
- *Return to Return Point Memory*, PRL 92, 227203 (2004), https://doi.org/10.1103/PhysRevLett.92.227203，反铁磁链、特定自旋交换动力学及映射；说明“反铁磁完全不可能有任何 No-Passing/RPM”过强。
- *Generalizing multiple memories from a single drive: The hysteron latch*, https://arxiv.org/abs/2306.07177；两个受挫二态滞回子破坏 RPM 并存储不同幅值记忆，不等于固定周期驱动的多周期稳态。

### 2.3 另一项遗漏：一般二维梯度系统已有任意滞回图构造

D. Rachinskii, *Realization of Arbitrary Hysteresis by a Low-dimensional Gradient Flow*, https://arxiv.org/abs/1506.03842 ; https://doi.org/10.3934/dcdsb.2016.21.227 (2016)。摘要明确说明任意 admissible graph 可由二维梯度流实现。其势能和状态转移结构不受本文固定符号双线性局域场及相邻单元跃迁约束，不直接反驳 T1a。它明确警示：不能把 T1a 写成所有二维保守、多稳态系统的普适维数下界。若要讨论连续实现，应补读该文构造及其 admissible graph 定义。

## 3. T3 Full：本轮最强原创候选

模型完整限定：N=3，s_i∈{-1,0,+1}，-f_i<r_i<f_i，b=0，C=C^T，单次 -U0→+U0→-U0，严格正裕量无雪崩。Q=R F_up，P=Q²；全参数可实现的最小 Q 周期集合为 {1,2,3,5}，P 最小周期集合为 {1,3,5}（依据第四轮独立证书审计）。不包含退化轨道、一般雪崩或多转折周期协议。

### 3.1 经典反演对称性只能提供部分限制

- Swift & Wiesenfeld (1984), *Suppression of Period Doubling in Symmetric Systems*, PRL 52, 705–708, https://doi.org/10.1103/PhysRevLett.52.705（APS 题名/元数据，本轮未获得全部正文；结合既有报告，局部对称周期轨倍周期限制与全局离散周期谱不是同一命题）。不要说所有非对称轨必须由 pitchfork 后的倍周期级联生成。
- Deutsch & Narayan (2003), https://arxiv.org/abs/cond-mat/0301083，受挫 Ising 自旋玻璃的次谐波；Deutsch, Mai & Narayan (2005), https://arxiv.org/html/cond-mat/0408158，摘要、§II 和结论明确区分标量 Ising 自旋/外场反演与 LLG 动力学的反演破缺；不应把任何自旋反演等变性说成首次发现。
- Meulblok & van Hecke, https://arxiv.org/html/2505.09517，Supplement I.2–I.3，二态基本轨道与 toggleron，未找到三态零偏置完整周期谱；他们实验已实现奇周期，不能宣称首次发现奇周期材料响应。

本轮独立推导：设 O 是 P 的最小 T 周期轨道，P=Q²，Q 与 P 交换。Q(O) 也是 P 的 T 周期轨道。如果 Q(O)=O，则 Q 在 O 上等于 P 的某个幂 P^j（因为它与 T 循环交换），故 2j≡1 mod T，T 必为奇数。如果 T 偶，则 Q(O) 必为不同的伴侣轨道，且 Q²(O)=O；两条 P 轨道组成一个长度 2T 的 Q 环。反演等变性自身不能排除这种成对轨道（四状态 Q=(0123) 即给出两个二周期 P 轨道）。奇 T 也可以来自 Q 的 2T 环。对本模型的新增贡献是精确证书排除了所有能产生偶 T 的 Q 环，并排除了所有大于 5 的 P 周期。原报告用 P(s)=-s 区分对称/非对称轨道不妥：R 将低场稳定集映到高场稳定集；应使用 Q(O)=O。

### 3.2 数据和适用范围修正

60,971 是 T3 Full 包的**不等式系统数**，其中 20,013 SAT 整数见证、22,627 非负有理 Farkas/Gordan 证书、18,331 互反行直接矛盾。不能称为 60,971 份 Farkas 证书。T1c 6,737 系统同理：510 SAT、118 Farkas/Gordan、6,109 互反行。上一轮已独立重放；本轮没有再次执行全部证书。

深度 7 是规范化周期环搜索树最大可行前缀顶点数，不是任意简单开放 Q 路径的普适上界。论文应删除“最大简单路径深度”的无条件描述。

T2a 有对称驱动、非零偏置见证 b=(-50,-50,-70)，其来源是原非对称驱动见证平移。这证明破坏中心反演的某些参数允许二周期，不证明随机场、局域非均匀性、缺陷或非零均值分别是必要条件；尤其不能把 T2b 和 T2a 的不同耦合/阈值/驱动误写为仅改变 b 的受控比较。零均值随机偏置问题保持 OPEN。

## 4. T1c / T2b：二态对照与精确编码风险

### 4.1 已有文献精确比对

- Meulblok & van Hecke, *Transients and multiperiodic responses: a hierarchy of material bits*, arXiv:2505.09517 (2025-05-14), NJP 28, 025002 (2026), https://doi.org/10.1088/1367-2630/ae45c7。Supplement I.2 明确：二态 N=2 无基本多周期，N=3 一般非对称有 4 类 T=2、1 类 T=3；严格对称 N=3 无基本多周期，N=4 有 62 类 T=2、6 类 T=3。基本轨道不含雪崩（I.3）。非对称列/总数并非互斥类别的简单相加；不要重造表格。对 N=4 最大周期的使用依赖原枚举完备性，不外推至一般雪崩。
- Keim & Paulsen (2021), https://arxiv.org/html/2101.01240，Minimal number of hysterons 章节明确是经验性数值观察；不是普适证明。正文关于受挫耦合的重要性是统计发现与机制线索，不等于对任意多态符号图证明。
- Lindeman & Nagel (2025), *Minimal cyclic behavior in sheared amorphous solids*, https://arxiv.org/html/2403.01679，Results and Discussion 最末段明确提出：多态滞回子能否与相互作用二态滞回子区分，以及在剪切无定形体系的作用。这个问题比本文周期谱宽，不宜宣称已经完整解决。其引文 [36] 是 Hagh, Lindeman, Ip & Nagel, PRL 130, 197201 (2023), https://arxiv.org/html/2210.13341；研究有限速率、三势阱/多维路径，非本文有序相邻线性标量模型。
- Faulí, Kwakernaak & van Hecke, https://arxiv.org/html/2509.07696 (2025-09-09), 三稳态、四稳态切缝梁与可编程跳变；未见相同三单元五周期模型。可以用来说明实验上制造多态单元的可行性，而非已经实现本模型。
- Teunisse & van Hecke, https://arxiv.org/abs/2404.11344 ; https://doi.org/10.1098/rsos.250753，t-graph、设计不等式和可实现性框架均已有，不能宣称 LP 轨道设计为原创。

### 4.2 本轮新增独立计算：T2b 可以精确嵌入六个普通二态滞回子

令 s_i=x_i+y_i-1，合法状态 00→10→11，对应 -1,0,1。设同组二态之间不耦合，组间每个二态的双向耦合都等于 C_ij；令 a_x=-r_i+sum_j C_ij-b_i，d_x=-f_i+sum_j C_ij-b_i，a_y=f_i+sum_j C_ij-b_i，d_y=r_i+sum_j C_ij-b_i。这样标准二态局域场 U+sum K_ij z_j 与三态阈值条件完全对应。对于 T2b r_i>0，非法 01 要稳定必须同时满足 h_i<-r_i 与 h_i>r_i，不可能。对稳健无雪崩的原始轨道，各次触发顺序保持，额外竞争阈值亦严格分离。

对原 T2b 整数参数实际进行标准六二态逐事件扫描，计算结果如下（整数精确算术，不使用浮点或原验证器）：

```text
bit order: x1,y1,x2,y2,x3,y3
K_ij = C[i//2,j//2] (intra-pair zero)
a = [-34,-17,-24,-14,-23,-18]
d = [-37,-20,-32,-22,-26,-21]
initial: (1,1,0,0,0,0)
P^1: (1,0,0,0,1,0) -> (0,-1,0)
P^2: (0,0,1,0,1,1) -> (-1,0,1)
P^3: (0,0,1,1,0,0) -> (-1,1,-1)
P^4: (1,0,1,0,0,0) -> (0,0,-1)
P^5: (1,1,0,0,0,0) -> (1,-1,-1)
PASS: 16 elementary events; all post-event stable; all endpoint stable; unique triggers; strict interior monotonic event fields; no illegal 01 encountered.
```

这不是文献重复证据，而是模型等价性审查。具体三态五周期仍可能原创；但是该轨道不超出普通二态网络表达能力，三态的物理单元数与二态内部开关数不能混为一谈。三态对称模型是结构化的二态网络子族（上述正逆阈值对称关系和块耦合）；T3 的精确周期谱可理解为此特定结构的周期选择。对于一般非单调 q 态及任意雪崩，不声称这种编码自动等价。建议作为正文/补充材料的主动对照，并把 Lindeman & Nagel 的开放问题表述为提供受控案例，而非完全解答。

## 5. 新近预印本复核及补充文献

| 来源（链接） | 本轮核查层级 | 结论 |
|---|---|---|
| Baulin, Principles of Material Memory, https://arxiv.org/abs/2611.29774 (2026-11-22) | 摘要、元数据 | 曲率、holonomy、三振幅偏置选择，不见本模型周期谱；未逐页排除 |
| Cao et al., https://arxiv.org/abs/2610.36829 (2026-10-27) | 摘要、元数据 | delta-Ising 铁磁 Markov 动力扇区及反演性质，不同动力学 |
| Lindeman et al., https://arxiv.org/abs/2609.40010 (2026-09-30) | 摘要、元数据 | 分形凝胶随机驱动记忆，非三态精确谱；原报告作者列表不完整（另有 Harden, Leheny） |
| Sumedha & Aldrin, https://arxiv.org/abs/2607.16561 (2026-07-18；v2 09-14) | 摘要、元数据 | 完全图 RFBC/RFBEG Glauber 相图、双滞回环；与独立阈值有限三单元不同 |
| Ali et al., https://arxiv.org/abs/2607.21974 (2026-07-24) | 摘要、元数据 | 状态依赖、混合符号和三体耦合，不能直接用于线性场谱 |
| Piñan Basualdo & Gorissen, https://arxiv.org/abs/2607.24070 | 摘要、元数据 | 动态驱动与耗散耦合 |
| Muhaxheri, Antonetti & Santangelo, *A catastrophic approach to designing interacting hysterons*, NJP 27 125004 (2025-12-16), https://doi.org/10.1088/1367-2630/ae26c1 | 公开期刊正文，引言、§4–5 | 原报告滚动清单遗漏。梯度系统、fold/cusp、连续滞回子 t-graph；对连续模型工作极有价值，不是本模型完整谱 |
| Rachinskii, *Bifurcation of relative periodic solutions in symmetric systems with hysteretic constitutive relations*, https://doi.org/10.3934/mine.2025004 (2025) | 摘要 | 等变连续滞回本构与相对周期解，未见同模型 |
| Yasuda, Korpas & Raney, *Transition Waves and Formation of Domain Walls in Multistable Mechanical Metamaterials*, Phys. Rev. Applied 13, 054067 (2020), https://doi.org/10.1103/PhysRevApplied.13.054067 | APS 摘要 | 耦合三稳态机械单元并非新概念；研究传播波和畴壁，不是标量准静态周期谱 |

其他预印本来源补充搜索返回 Research Square 上 Rachinskii 等 Lennard–Jones 滞回研究（https://arxiv.org/abs/2309.09356），未见直接重复。本轮没有逐篇重核原报告全部 16 条滚动记录，也没有检索所有未索引预印本/学位论文；不可称“全网穷尽”。

检索词簇（供复现）：`planar competitive cooperative maps O+ O- subharmonic`；`ordered multistate hysterons multiperiodic subharmonic`；`tristable hysterons coupled memory`；`coupled relays interacting hysteresis operators periodic subharmonic`；`Rachinskii hysteresis low-dimensional gradient flow`；`antiferromagnetic return point memory`；`spin inversion multicycles`；`multistable mechanical metamaterials subharmonic quasistatic`；2025–2026 arXiv 关键词与指定 ID 查询。关键词检索无命中不等于不存在。

## 6. 必须纠正原报告的表述

| 原报告位置 | 问题 | 修订要求 |
|---|---|---|
| §1、§2.3、§4.3 | T1a 完整物理定理 Lean 零 sorry 内核认证 | 第四轮已发现 hMono/hTrace 桥接未形式化；只称抽象核心已形式化，手工物理定理独立审计通过；构建为项目方报告，非本轮独立编译 |
| §2.3、§5.1 | 首次离散对应物 | 补经典平面离散 (O+) 定理；定位为新的物理模型下对排序障碍的严格推导 |
| §2.2 | 反铁磁 NP/RPM 完全失效 | 限定传统同向铁磁 NP/RPM，不否定特定动力学或变换偏序 |
| §3.1 | P(s)=-s 定义对称 P 轨 | 改用 Q(O)=O；不把 P=Q² 本身当作偶周期全局禁行 |
| §3.1、§5.2 | 最大开放简单 Q 路径深度 7 | 改为规范化环搜索前缀顶点数 7 |
| §1、§4.1、§5.2 | 60,971 或 6,737 个 Farkas 证书 | 分别为混合类型不等式系统计数，按 §3.2 修改 |
| §5.2 | 任意耦合有序多态 N≥3 才能多周期 | T1a 仅同号泛型；T1c 仅双三态正裕量无雪崩；T1b 若成立即否定无条件表述 |
| §4.3、§5.2 | T1b 已建立锐利边界 | 最新可见台账仍无完整精确参数；降级为待证实 |
| §5.2 | T2a 证明局域缺陷随机偏置选择性解锁 | 仅证明有某些反演破缺参数允许 T=2；需要均匀/非均匀、零均值/非零均值区分及受控参数比较 |
| §1、§4.3 | 全网零重复、首次引入 Lean/Farkas | 改为本轮公开检索未见；精确验证为辅助方法，不是核心物理创新 |

## 7. 投稿建议与下一步任务

建议 PRL 叙事按 T3 Full（确切周期谱）→ T2b（达到上界的具体、宏观可观察构造）→ T1a/T1c（解释最小规模边界）组织；也可以用两单元禁行开篇再引出谱。不要以数学定理数量、证书数量或 Lean 为主卖点。

可用标题：*Exact Period Selection in Reciprocal Networks of Ordered Multistate Hysterons*（若主结果限严格对称，摘要须明确），或 *Geometric Constraints and Subharmonic Period Selection in Interacting Multistate Hysterons*。

建议英文核心表述（不是文献引语）：

> For strictly symmetric, inversion-equivariant networks of three ordered three-state hysteretic units under a symmetric scalar up–down drive, we determine the exact set of realizable minimal periods of robust avalanche-free orbits: 1, 3, and 5. An explicit integer construction attains the upper bound even for locally superelastic units. A complementary two-unit no-go theorem derives a planar order obstruction directly from the quasistatic switching dynamics under generic same-sign interactions. The results distinguish the number of physical switching units from the number of binary degrees of freedom.

| 优先级 | 任务 | 验收标准 |
|---|---|---|
| P0 | 修订查新报告、总账、摘要及引言 | 全部 §6 问题修正；限定条件紧邻结论；引用 Smith 离散排序近邻与 Rachinskii 梯度反例边界 |
| P0 | 纳入六二态精确编码对照 | 复现 16 事件、严格正裕量、P 最小周期5；说明物理单元数与二态数不同 |
| P0 | 将 Q 对 P 轨道作用的奇偶判据写入论文 | 自包含证明；区分一般对称性与本模型排除成对偶周期的额外约束 |
| P1 | 连续/机械物理实现 | 参考 catastrophe theory 和三稳态梁；证明或数值严格收敛复现 T5，不把离散谱自动推广至连续模型 |
| P1 | 解析周期选择机制 | 从 Q 环、三角受挫、阈值相容性中提炼简洁证书/结构，明确已证明与猜想 |
| P1 | T1b 与随机偏置边界 | 若用 sharpness，提交原始参数和精确见证；区分统一偏置与非均匀偏置，零均值仍 OPEN |
| P1 | 最终提交前查新 | 复查 arXiv 新提交、引用链、正式出版版、数学原文可用性；保存检索式、日期及阅读层级 |

## 8. 最终结论与局限

本轮没有发现 T3 Full、T1c 或 T2b 的直接等价先行结果；T1a 是经典平面排序机制在明确离散滞回动力学下的新适用域，评价应更克制。六二态嵌入是本次新增的独立模型核验，不是新文献撞车。依旧支持 PRL 首投，最关键的新增工作是解释周期谱选择及物理实现，不建议无限扩张项目。此次没有重新运行上一轮全部精确证书，也没有编译 Lean；部分经典论文仅核查可访问元数据、摘要或引用它们的公开定理，无法声称所有文献全文已审查或全球首创。所有评级均可随新增文献调整。
