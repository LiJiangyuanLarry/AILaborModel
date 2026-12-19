# Leisure, Unemployment, and Artificial Intelligence

[论文主稿](paper/ai_labor.tex)研究 AI 价格下降后，企业如何在减少岗位和缩短工时之间选择。研究动机、模型推导和两轮审稿记录见[研究笔记](docs/design/README.md)。

## 生成论文图表

在仓库根目录使用 [uv](https://docs.astral.sh/uv/) 运行下列命令。Python 版本和依赖见 [pyproject.toml](pyproject.toml) 与 [uv.lock](uv.lock)。

```sh
uv run --locked python scripts/generate_paper.py
```

首次检出仓库或修改模型、参数、图表样式后，运行一次即可。命令会覆盖同名文件。Git 忽略这两类生成物。

- `paper/tables/` 下的 12 份 `.tex` 包含基准参数和各表的数据行。主稿保留标题、列名、注释及引用标签。
- `paper/figures/` 下的 `demand.pdf`、`savings.pdf`、`price.pdf` 和 `firing.pdf` 由 Matplotlib 直接绘制。生成图表只需要 Python 环境。

## 编译论文

先生成图表，再在仓库根目录执行以下命令。编译主稿需要 `latexmk`、pdfLaTeX 和 BibTeX。

```sh
cd paper
latexmk -pdf -halt-on-error -outdir=../.cache/manuscript ai_labor.tex
cd ..
```

编译结果位于 `.cache/manuscript/ai_labor.pdf`。只改正文或书目时，可沿用现有图表。[引文格式说明](docs/design/ai-references.md)列出了三个期刊版本的编译方式。

## 修改模型或实验

| 想做的事 | 从这里入手 |
| --- | --- |
| 调整论文基准和历史参数 | [parameters.py](src/ai_labor/parameters.py) 中的 `Benchmark` 和 `REGIMES` |
| 检查求根和积分 | [numerics.py](src/ai_labor/numerics.py) 中的二分法和 Simpson 权重 |
| 修改生产技术或就业决策 | [technology.py](src/ai_labor/models/technology.py) 和 [adjustment.py](src/ai_labor/models/adjustment.py) |
| 核对保岗成本和非 CES 反例 | [retention.py](src/ai_labor/models/retention.py) 和 [counterexample.py](src/ai_labor/models/counterexample.py) |
| 改动情景、价格网格或经济指标 | [experiments/](src/ai_labor/experiments/) 中的 `adoption`、`comparisons`、`sensitivity`、`commitments` 和 `results` |
| 修改表格精度或图形样式 | [tables.py](src/ai_labor/paper/tables.py) 和 [figures.py](src/ai_labor/paper/figures.py) |
| 增减论文所需的实验和文件 | [build.py](src/ai_labor/paper/build.py) 中的 `collect()` 和 `build()` |

实验函数在内存中返回带字段名的结果。要查看某个算例，可在根目录运行 `uv run --locked python`，输入以下代码。

```python
from ai_labor.experiments.adoption import impact
from ai_labor.parameters import BASE

result = impact(BASE, price=1.0)
print(f"岗位指数 {result.jobs:.2f}，人均周工时 {result.weekly_hours:.2f}")
```

岗位指数以冲击前的 100 为基准。`result.saved` 表示节省的工时占初始工时的百分比，`result.lost` 和 `result.shorter` 分别给出减员和缩时贡献的百分点。

### 复现全部 310 组实验

在同一个 Python 会话里调用下列函数。生成论文时只计算正文和附录用到的情景。

```python
from ai_labor.experiments import historical
from ai_labor.experiments.adoption import adoption_grid

bb = historical.replicate_bb()             # 52 组 BB 原文对照
orders = historical.order_shocks()         # 40 组保底工时
contracts = historical.contract_shocks()   # 64 组合同选择
monitoring = historical.monitoring_shocks()  # 40 组监督机制
jobs = historical.job_shocks()             # 60 组无 AI 就业和工时
adoption = adoption_grid()                 # 54 组 AI 价格实验
```

## 检查代码与结果

```sh
uv run --locked ruff check src scripts tests
uv run --locked ruff format --check src scripts tests
uv run --locked ty check src scripts tests
uv run --locked pyright src scripts tests
uv run --locked pytest -q
```

[测试](tests/)涵盖数值方法、经济模型、实验结论、图表内容和主稿引用。图表测试使用 pytest 临时目录。测试期间无需编译 LaTeX。
