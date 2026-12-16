# AI 节省的工时如何在岗位与休闲之间分配

检索日期为 2026 年 12 月 16 日。对照稿件为 [Leisure, Unemployment, and Artificial Intelligence](../../paper/ai_labor.tex)，重点是命题 3。下文区分已核对的模型内容与根据公开摘要所作的初步判断。

## 最接近的研究

| 研究 | 已有结果或机制 | 与本稿的交集及区别 |
| --- | --- | --- |
| Yu-Fu Chen 与 Michael Funke（2004），[Working Time and Employment Under Uncertainty](https://doi.org/10.2202/1558-3708.1150) | [工作论文全文](https://www.ifo.de/DocDL/732.pdf)式（21）至（22）设定劳动服务与工资函数，随后讨论招聘和解雇阈值及对应的工时阈值。企业面对随机需求、用工调整成本和加班溢价。 | 方法上最接近。BB 式框架中允许调整工时已有先例。他们给定资本存量。本稿允许按当期价格购买 AI 服务，研究这一价格如何改变保留岗位的价值和边界上的工时。 |
| Jian Sheng Wang（2026），[AI, Automation Taxes, and the Redistribution of Working Hours](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7315438) | 同一企业同时选择自动化率和工时制度，分析产品需求外部性、自动化税与周薪不变的缩时安排。 | 选题最接近。不能将同时内生化自动化与工时作为首创。仅核对到 SSRN 公开摘要，尚不能排除正文包含相近的边界结果。 |
| Wei Jiang、Junyoung Park、Rachel (Jiqiu) Xiao 与 Shen Zhang（2025），[AI and the Extended Workday](https://www.nber.org/papers/w33536) | [论文正文](https://faculty.marshall.usc.edu/Gerard-Hoberg/CETAFE/papers/paper7.pdf)第 2 节和附录 A 研究劳动生产率、监督和激励契约。时间日记中，AI 暴露度较高与工作时间较长、闲暇较少相关。 | 工时上升已有理论解释。本稿在替代效应占优时也能得到局部工时回升，且预测它伴随岗位减少。仅观察工时不足以区分机制。 |
| 白军飞、朱秋博、罗丽（2026），[人工智能的自学习能力、就业冲击与法定工作时间](https://cem.cau.edu.cn/art/2026/8/28/art_56854_1134434.html) | 作者单位刊载的提要显示，论文将 AI 自学习引入任务模型，研究有计划地缩短法定工作时间能否缓解就业冲击。 | 同样研究用缩时保就业。该文侧重法定工时政策，本稿问企业在没有政策要求时会主动缩时到什么程度。 |
| Ping Wang 与 Tsz-Nga Wong（2026），[Artificial Intelligence and Technological Unemployment](https://ideas.repec.org/a/eee/moneco/v158y2026ics0304393226000206.html) | [工作论文](https://www.nber.org/papers/w33867)与期刊摘要显示，AI 从员工处学习，工资重谈失败可导致岗位分离，劳动搜寻模型刻画失业。 | 为题目中的失业提供参照。本稿只解出一家企业的岗位调整。要从岗位消失推到失业率，还要说明被解雇者的再就业过程。 |

另一个重要先例是 Robert A. Hart 的[工时与就业调整综述](https://wol.iza.org/articles/hours-vs-employment-in-response-to-demand-shocks/long)图 1b。负需求冲击后，企业可能先缩时，随后减员、人均工时恢复。这是一场冲击发生后的时间路径。本稿固定冲击前人数和当期需求，比较不同幅度的永久 AI 降价在冲击当期的影响。两种图形相似，横轴含义不同。

## 论文可以主张到哪里

1. **命题 1 是基准。** 技术替代与产品需求扩张的权衡已有大量讨论，可参照 [Bessen 的 AI and Jobs](https://www.nber.org/papers/w24235)。本稿用 CES 形式给出明确的弹性判据。
2. **命题 2 提供求解框架。** 应直接对照 Chen 与 Funke，说明当新增投入可以随时购买时，为什么其价格会改变企业为未来需求回升保留员工的价值。
3. **命题 3 最值得突出。** 当人力与 AI 的替代弹性高于产品需求弹性，且沿正则解分支从不调整区跨入解雇区时，人均工时在解雇边界达到局部最低点。边界前，AI 降价使在岗者缩时。边界后，进一步降价使岗位数下降，留任者工时边际回升。在本轮可核对的材料中未发现相同的比较静态结论。需要继续核对 Wang 全文，以及其他可变投入降价能否产生相同结果。

## 数量含义与可检验预测

- **同一 AI 价格下的两种用工安排。** 稿件基准例中，初始为 100 人、每周 40 小时。在 \(q=1\) 时，若保留全部岗位，周工时为 36.83 小时。允许自由决定是否支付解雇成本时，企业保留 86.08 个等价岗位，周工时为 38.18 小时。按原工时核算，消失的岗位占减少的总工时约 78%。这是模型算例，不能解读为现实失业率。
- **不同 AI 价格下的最优安排。** 在解雇区从 \(q=1.25\) 到 \(q=0.80\)，留任者周工时由 38.12 增至 38.24 小时，约增加 7 分钟，仍低于原来的 40 小时。算例中更显著的现象是减员吸收了大部分工时节省。
- **经验区分。** 可同时观察企业实际 AI 使用成本、需求、主动解雇、自然离职、招聘与同一批留任者的排班。仅凭净人数下降无法判断是否触发解雇，横截面平均工时还会受人员构成变化影响。缩短排班能否增加实际闲暇，也需要时间利用数据验证。

检索覆盖中英文期刊页面、NBER、CESifo、RePEc、SSRN、arXiv 和高校公开资料，关键词包括 AI、automation、hours per worker、work sharing、hiring and firing thresholds、technological unemployment、人工智能、就业冲击和法定工时。未公开稿件与未取得全文的研究仍可能影响创新性判断。
