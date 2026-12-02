# 耦合有序多态滞回元（Coupled Ordered Multistate Hysterons）— 可复现研究与交互演示仓库

<p align="center">
  <a href="README.md">English</a> | <strong>简体中文</strong> | <a href="https://54dsf6.github.io/multistate-hysterons/">在线交互演示（GitHub Pages）</a>
</p>

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.24764536"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24764536.svg" alt="DOI: 10.5281/zenodo.24764536"></a>
</p>

本仓库包含论文《**Geometric Constraints and Exact Subharmonic Period Selection in Coupled Ordered Multistate Hysterons**》配套的全部开源代码、零依赖交互式物理图解网页、精确有理数证书档案（三套共 85,135 个线性不等式系统）、Lean 4.36.0 形式化证明（24 条内核审计定理）以及 REVTeX 4.2 论文与补充材料源文件。

---

## 一、核心研究亮点（一分钟速览）

1. **三单元精确奇周期选择律（Theorem 1）**：
   - 在无偏置（$`b = 0`$）、严格对称耦合（$`C = C^T`$）、对称来回单扫 $`[-U_0, +U_0]`$、严格正裕量无雪崩条件下，三个有序三态铁弹单元（$`S_i = \{-1, 0, +1\}`$）的极小庞加莱周期谱**精确等于** $`T \in \{1, 3, 5\}`$。
   - 不仅以 $`N = 3`$ 个物理单元突破了严格对称二态网络 $`N = 4`$ 的无雪崩上限（$`T_{\max} = 3`$），还排除了包括**非自对偶成对轨道**在内的全部偶数周期（$`T = 2, 4, 6, \dots`$）与所有 $`T \ge 7`$。
   - 在零场无残余应变的**纯超弹性子类**（$`r_i > 0`$）中，我们构造出精确整数见证同时实现 $`T = 3`$ 与 $`T = 5`$，证明纯超弹性子类的极小周期谱同样严格为 $`T \in \{1, 3, 5\}`$。
2. **二单元维度壁垒（Theorem 2 & `T1c`）**：
   - 尽管两个三态单元已拥有 $`3^2 = 9`$ 个构型（多于三个二态单元的 $`2^3 = 8`$ 个），但基于二维差值平面 $`(\Delta_1, \Delta_2)`$ 的**象限不交叉障碍与稳定态壁垒（Stable Barrier）**，任何同号耦合（$`C_{12}C_{21} > 0`$）、单向或解耦的任意有序多态二单元系统（$`q_1, q_2 \ge 2`$，不要求阈值单调，允许确定性终止雪崩）均严格锁定在 $`T = 1`$。
   - 进一步地，针对均匀间距三态二单元在**任意实数有向耦合（含非互易耦合）**下的无雪崩单扫，精确有理数证书（6,737 个线性系统）排除了全部 $`T \in \{2, \dots, 9\}`$。
3. **精确六二进制嵌入**：
   - 纯超弹性 $`T = 5`$ 见证（`T2b`）通过 $`s_i = x_i + y_i - 1`$ 可逐事件精确嵌入到 $`N = 6`$ 严格对称二态滞回元网络中（0 雪崩、16 次单比特翻转、非法态 $`(0,1)`$ 恒不稳定），确立 $`T_{\max}^{\mathrm{bin}}(N = 6, C = C^T) \ge 5`$，并清晰区分物理单元数 $`N`$ 与内部二进制自由度数 $`2N`$。
4. **理想化弹性核相容性与可测宏观信号**：
   - 离散模型耦合比例落入理想化 **2D Saint-Venant**（$`-\cos(4\theta)/r^2`$，晶格三角形裕量 $`7.72\%`$）与 **3D 各向同性 Eshelby**（$`\nu = 1/3`$，80-bit 精确有理数区间证明裕量 $`\ge 4.95\%`$）铁弹偶极核的 $`T = 5`$ 开放可行多面体内部。
   - 周期平均奥氏体占比 $`\langle f_A \rangle_n`$（$`2.84\times`$）、有符号分支面积 $`\mathcal{A}_n`$（$`13:1`$）与单圈等温耗散 $`Q_{\mathrm{diss},n}`$（$`1.55\times`$）提供清晰可测的 5 周期调制，且强场唯一饱和复位（$`|U| > 37`$）可消除系综退相干。

---

## 二、零依赖交互式物理演示网页

直接用浏览器打开本地 [`docs/index.html`](docs/index.html)，或访问已部署的 GitHub Pages 在线地址：  
👉 **https://54dsf6.github.io/multistate-hysterons/**

网页内置亮/暗色主题切换与 4 个交互实验室标签页：
1. **① 单开关动画**：拖动局域场 $`h`$，直观对比纯超弹性（$`r > 0`$，记忆合金眼镜架双旗形滞回）与普通铁弹性（$`r < 0`$，零场残余形变）。
2. **② 3 单元精确 $`T = 5`$ 逐事件交互器**：逐步回放主文精确整数见证 `T2b` 的全部 5 圈、16 次翻转，实时查看各单元局域场 $`h_i = U + \sum_{j \neq i} C_{ij} s_j`$、稳定窗与滞回曲线 $`S(U)`$。
3. **③ 2 单元平面禁行图（Theorem 2）**：动画演示为何单步翻转禁止斜穿原点且必定落入绿区壁垒锁死。
4. **④ 3 单元奇周期选择律（Theorem 1）**：对比 $`P = Q^2`$ 自对偶奇周期与经 60,971 套 Farkas/Gordan 精确证书证伪的成对偶周期。

---

## 三、仓库目录结构

| 路径 | 说明 |
|---|---|
| `docs/index.html` | 零外部依赖 4 标签页独立交互演示网页（支持本地双击与 GitHub Pages） |
| `manuscript/prl_main.tex`, `prl_main.pdf` | APS REVTeX 4.2 主文源码与编译 PDF（8 页：核心正文 + 参考文献 + End Matter） |
| `manuscript/supplemental.tex`, `supplemental.pdf` | 自包含补充材料源码与 PDF（22 页：S1–S7、Table S1–S5、Fig. S1） |
| `manuscript/references.bib` | 40 篇 `longbibliography` 参考文献 BibTeX 库 |
| `figures/fig1..fig4.{pdf,png}`, `figS1_*.{pdf,png}` | 出版级矢量配图与 300 DPI 位图（由 `scripts/generate_prl_figures.py` 生成） |
| `certificates/{q4,n2_tristate,t3_full}/` | 三套持久化 gzip JSONL 精确有理数证书包（合计 85,135 个线性系统）及 SHA-256 清单 |
| `witnesses/*.json` | 7 组有效精确整数/有理数见证 + 1 组零裕量负对照（`Q1`/`Q2` 零事件见证在 Lean 中核验） |
| `lean/` | Lean 4.36.0 / Lake 项目：形式化 Theorem 2 有限事件迹/序理论核心、Lyapunov 能量单调下降及全部 8 组三态整数见证（`CheckAxioms.lean`：24 条审计定理，0 `sorry`，仅依赖标准核心公理） |
| `scripts/` | 零依赖标准库验证器（`verify_witness.py`、`verify_certificates.py`）、弹性核/宏观观测量分析脚本、矢量绘图与 APS 篇幅审计脚本 |
| `tests/` | 回归与负面测试套件：六二进制嵌入、边界反例、唯一饱和界、3D Eshelby 80-bit 精确区间证明与 7 类恶意证书篡改测试 |
| `reports/` | 完整可复现验收报告与数据（`p3_final_acceptance.log`、`prl_length_audit.log`、`c3_disorder_summary.csv`、`lean_build.log`、`SHA256SUMS.txt`） |
| `MODEL_SPEC.md`, `CLAIM_STATUS.md`, `docs/` | 冻结数学模型契约、命题总账与历次独立审计档案 |
| `LICENSE` | 代码、Lean 证明、证书与交互网页采用 MIT 协议开源（手稿正文与配图保留作者版权） |

---

## 四、环境依赖与一键复现

- **零依赖精确验证**（`verify_witness.py`、`verify_certificates.py`、`tests/*.py`）：仅需 Python `>= 3.9` 标准库（无需 `numpy`/`scipy`）。
- **Lean 4 形式化验证**：Lean `4.36.0` / Lake `5.0.0`（零 `Mathlib` 依赖）。
- **物理分析与矢量绘图**：Python 3 + `numpy`、`scipy`、`matplotlib`（推荐使用 `uv run --with numpy --with scipy --with matplotlib ...`）。
- **LaTeX 编译**：TeX Live / TinyTeX（含 `revtex4-2`、`bibtex`、`texcount`、`pdfinfo`）。

```bash
# 1. 精确有理数见证、六二进制嵌入、唯一饱和界、3D 80-bit 区间证明与 7 类篡改测试（正常与 -O 双模式）
python3 scripts/verify_witness.py witnesses/*.json
python3 tests/test_t2b_6binary_embedding.py
python3 tests/test_audit_boundary_cases.py
python3 tests/test_p3_audit_regressions.py
python3 -O tests/test_p3_audit_regressions.py

# 2. 全量重放三套精确有理数证书包（85,135 个线性不等式系统）
python3 scripts/verify_certificates.py q4 n2_tristate t3_full
python3 -O scripts/verify_certificates.py q4 n2_tristate t3_full

# 3. Lean 4.36.0 构建与 24 条定理公理核查
cd lean && lake build && lake env lean CheckAxioms.lean && cd ..

# 4. 重新生成 5 张矢量图、编译 PDF 并校验全部 18 项 SHA-256
uv run --with numpy --with scipy --with matplotlib python3 scripts/generate_prl_figures.py
shasum -a 256 -c reports/SHA256SUMS.txt
```

---

## 五、引用与开源协议

- 永久归档 DOI：[`10.5281/zenodo.24764536`](https://doi.org/10.5281/zenodo.24764536)

```bibtex
@software{Chen2026MultistateHysterons,
  author    = {Taoxu Chen},
  title     = {Coupled Ordered Multistate Hysterons: Exact Subharmonic Period Selection, Lean 4 Formalization, Rational Certificates, and Interactive Explorer},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24764536},
  url       = {https://doi.org/10.5281/zenodo.24764536}
}
```

- 本仓库中的所有源代码（`scripts/`、`tests/`、`lean/`、`docs/index.html`）、精确见证与有理数证书档案均按 [MIT License](LICENSE) 开源。
- `manuscript/` 与 `figures/` 中的论文手稿文字与成品 PDF 保留作者版权；欢迎通过上述 DOI 引用。
