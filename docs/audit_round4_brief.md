# Round 4 独立对抗式审计任务书（P1-1 Lean 4 形式化 + P1-2 精确有理数 Farkas 证书包与 `T3 Full` 全周期谱）

- **审计轮次**：Round 4（承接 `docs/audit_round3_T1a_v3_T3.md` 的 P0 冻结结论）
- **打包文件**：`audit_round4_package.zip`
- **审计原则**：默认主分支结论**未经采信**；重点寻找对称约化漏洞、模型规范与代码/Lean 接口错位、隐藏假设、证书覆盖缺口或越界表述。

---

## 一、本轮新增待审计核心成果

1. **P1-1 Lean 4 形式化证明工程（`lean/`）**：
   - `lean/MultistateHysterons/Basic.lean`：`LinOrdCommRing K`、符号单侧场 `W = (U*, dir)`、有限偏序周期反链与全序不动点定理；
   - `lean/MultistateHysterons/Lyapunov.lean`：`MODEL_SPEC.md` v1.2 §3 加权互易能量 $\Phi_2(s;U)$ 单步严格下降（上/下）与无动态自环/单射终止性；
   - `lean/MultistateHysterons/Lemma4a_1D.lean`：1D 非单调阈值任意 $q$-态方向锁定、唯一单调目标、任意部分松弛单调跳跃不变性及 $T=1$；
   - `lean/MultistateHysterons/BranchA_2D.lean`：2D 对偶偏序 $\le_\sigma / \le_{-\sigma}$、符号场 $W$ 稳定屏障不变性（`Lemma 1`）、反链对偶（`Lemma 2`）、二维象限不可穿越（`Lemma 3`）及 `theorem1a_branchA`；
   - `lean/MultistateHysterons/BranchBC_2D.lean`：`Branch B`（单向 + `G-cross` 交错不变性）、`Branch C`（解耦同时触发交错）及统一主定理 `theorem1a_universal_nogo`；
   - `lean/MultistateHysterons/Witnesses.lean`：纯内核 `decide`（无 `native_decide`）验证 `T2b`（16 步 $T=5$）、`T2a`（原版与对称驱动 `[-130,+130]`）、`T2c`（24 步 $T=3$）及零裕量回归反例拒收；
   - `lean/CheckAxioms.lean` 与 `reports/lean_build.log`。

2. **P1-2 持久化精确有理数 Farkas 证书包与 `T3 (Full)` 全周期谱定理（`certificates/`）**：
   - `certificates/q4/`（`T3 Q4`，17,427 个唯一系统，4,386 Farkas + 11,247 反向行 + 1,794 SAT 整数解）；
   - `certificates/n2_tristate/`（`T1c`：$N=2$ 任意耦合 $C_{12}, C_{21} \in \mathbb{R}$、一般四阈值三态、全部 $T=2\dots 9$，6,737 个唯一系统）；
   - `certificates/t3_full/`（`T3 Full`：$b=0, N=3, C=C^T$、对称驱动 $[-U_0,+U_0]$、铁弹三态无雪崩全深度枚举，60,971 个唯一系统，22,627 Farkas + 18,331 反向行 + 20,013 SAT 整数解，结论：最大简单 $Q$-路径深度 = 7，可行 $Q \in \{1,2,3,5\} \implies T \in \{1,3,5\}$，全部偶周期禁行且 $T_{\max} = 5$）；
   - 零外部依赖标准库重放验证器：`scripts/verify_certificates.py`。

---

## 二、一键独立复现命令（解压后在包根目录执行）

```bash
# 1. 基线边界回归测试 + 全部 JSON 见证精确 Fraction 验算（仅需 Python 3 标准库 + numpy）
python3 tests/test_audit_boundary_cases.py
python3 scripts/verify_witness.py witnesses/*.json

# 2. 零外部依赖（纯 Python 标准库）逐条验证全部 3 套精确有理数 Farkas 证书并重放完整枚举树
python3 scripts/verify_certificates.py q4 n2_tristate t3_full

# 3. Lean 4 干净构建 + 零 sorry/axiom/native_decide 扫描 + 公理审计（需 Lean 4.36.0 / elan）
grep -rnE '\b(sorry|axiom|native_decide|admit)\b' lean/MultistateHysterons lean/MultistateHysterons.lean
(cd lean && lake clean && lake build && lake env lean CheckAxioms.lean)
```

---

## 三、重点对抗式审计攻击清单（请逐项审查！）

1. **`T3 (Full)` 对称约化与剪枝完备性（最高优先级）**：
   - 核查 `scripts/solve_b0_all_Q_high.py` / `scripts/export_t3_full_certificates.py` / `scripts/verify_certificates.py` 中的无损 $(Z_k \times S_3)$ 最小顶点约化条件：
     - `s0[0] <= s0[1] <= s0[2]`，且环上其余所有顶点 `nxt` 满足 `nxt > s0` 与 `tuple(sorted(nxt)) >= s0`。
     - **请严格反证尝试**：是否存在任何合法简单 $Q$-环 $C = (v_0, \dots, v_{k-1})$（$k \ge 3$），其任意 $S_3$ 置换和 $Z_k$ 轮换都无法落入上述搜索空间？特别检查含 `(0,0,0)` 的环、含两个以上相同排序重集（例如 `(-1,0,1)` 与 `(1,0,-1)` 处于同一 $S_3$ 轨道）的环！
   - 核查 `on-demand` 成对边兼容剪枝（`base | edges[pe][2] | rs`）是否严格构成完整环不等式组的子集；核查是否遗漏 `k = 1, 2` 之外的任意环长或任意上扫路径（`gen_up3`）。
   - 核查 `verify_certificates.py` 与 `export_t3_full_certificates.py` 是否存在共同的编码盲区（建议独立重写一份极简 `T3 Full` 不等式生成器对 `T2b`/`T2c` 及随机样本做交叉核对）。

2. **`T1c` 证书包参数域与覆盖范围**：
   - 核查 `n2_tristate` 证书包确实未施加 $C_{12} > 0, C_{21} < 0$ 符号限制（覆盖任意 $C_{12}, C_{21} \in \mathbb{R}$），并核查将 $b_1, b_2$ 吸收进一般四阈值 $(d_{i,0}, a_{i,0}, d_{i,1}, a_{i,1})$ 的等价性及等间距 $S_i = \{-1, 0, +1\}$ 假设边界。

3. **Lean 4 形式化与 `MODEL_SPEC.md` v1.2 / `T1a v3.1` 的语义忠实度（防止“空洞公理化/弱化接口”）**：
   - 逐项核查 `BranchA_2D.lean` 中 `theorem1a_branchA` 的假设（`hMono`, `hTrace`）与 `proofs/theorem_n2_reciprocal_nogo_v3.md` §3（`Proposition 0`, `Corollary 1`, `Lemmas 1–3`）的对应关系：明确指出哪些桥接层已经完全形式化（`Lemma 1`、`jointTrace_preserves_leSigma`、`single_step_no_QI_to_QIII`、`quadrant_crossing_obstruction`、`Lemma 2`、`Lemma 4a(1)-(4)`、`branchB_interleaving_invariance_up`、`Lyapunov` 精确单步下降），哪些连续时间分段单调驱动到有限事件迹的桥接层目前以结构化前提（`SameSignRegime`）抽象给出，并在论文表述中给出诚实准确的 Lean 形式化覆盖声明！
   - 核查 `Witnesses.lean` 中 `runUpSweepAux` / `runDnSweepAux` / `verifyRobustOrbit` 的每一项不等式（端点稳定、事件单调、竞争间隔、切换后无雪崩严格正裕量、最小周期去重）是否与 `MODEL_SPEC.md` v1.2 §4.2 及 `scripts/verify_witness.py` 完全一致，是否存在 `fuel = 8` 边界隐患或算术溢出（`Int` 无溢出）。

4. **账本表述审查（`CLAIM_STATUS.md`）**：
   - 检查是否仍有越界表述（例如是否将 `T3 Full` 误推到一般雪崩或零裕量退化轨道，或对 $\sum b_i = 0$ 作出未经证明的断定）。
