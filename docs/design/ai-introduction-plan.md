# Leisure, Unemployment, and Artificial Intelligence

[论文主稿](../../paper/ai_labor.tex) · [第二轮大修说明](ai-second-revision.md) · [书目](../../paper/ai_labor.bib)

## 逐段修订进度

第 1 段由 Keynes 引出当代对技术性失业的担忧，第 2 段提出问题，给出企业层面可分析的工时门槛。第 3 段解释保留一名员工的价值。下一段讨论按量采购 AI 服务如何改变这一价值。38 小时对照保留在主要结果之后。

### 第 1 段　从 Keynes 到当代对 AI 失业的担忧

In his celebrated essay *Economic Possibilities for Our Grandchildren*, Keynes (1930) envisioned a future in which technological progress would allow us to enjoy a fifteen-hour workweek. He also warned of technological unemployment if labor-saving innovations outpaced the discovery of new uses for labor. Nearly a century later, advances in artificial intelligence (AI) have revived this concern in both academia and industry.[^risk] In May 2025, Dario Amodei, CEO of Anthropic, warned that AI could push the unemployment rate to between 10 and 20 percent within five years (VandeHei and Allen, 2025). In a model of labor market search, Wang and Wong (2026) show how AI can raise both productivity and unemployment when firms replace workers after wage renegotiations fail.

[^risk]: Frank et al. (2019) review the debate over whether AI will cause widespread technological unemployment. In a 2021 survey covering 38 European countries, respondents tended to expect AI and automation to eliminate more jobs than they would create (Granulo, Raff, and Fuchs, 2026).

[凯恩斯原文](https://www.economicsnetwork.ac.uk/archive/keynes_persuasion/Economic_Possibilities_for_our_Grandchildren.htm)同时提到缩短工时和技术性失业。由后者进入今天的讨论，正文用 [Amodei 的访谈](https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic)和 [Wang 和 Wong 的搜寻模型](https://doi.org/10.1016/j.jmoneco.2026.103905)分别呈现业界警告和学术解释。脚注用 [Frank 等（2019）](https://doi.org/10.1073/pnas.1900949116)概括技术性失业之争，用 [Granulo、Raff 和 Fuchs（2026）](https://doi.org/10.1073/pnas.2523508123)说明公众对岗位净减少的预期。失业保险记录的研究放在第 4.7 节，与地区就业和被解雇者的再就业相区分。

### 第 2 段　为什么不能让每个人都少工作一点

Even if no new uses are found for the labor AI saves, why should anyone lose a job when everyone could work a little less? We develop a dynamic theory of labor demand to study the limits of work sharing. We characterize the shortest workweek a firm is willing to offer before it begins to cut jobs and show how this threshold changes as AI becomes cheaper.

第二段只设问一次。沿用 Keynes 关于劳动新用途的表述，暂时排除新任务吸收劳动的渠道，追问企业如何分配剩余的工作。用企业开始裁员前愿意提供的最短工作周界定分享工作的限度。实际失业取决于再就业，缩时后的时间用途留在模型之外。

### 第 3 段　保留员工的价值

This threshold depends on the value of retaining one more employee. Shortening the workweek saves on hourly pay, but the firm may still pay the same health insurance premium for each employee. Eliminating a position saves that expense as well. Yet the firm may have to pay severance today and recruit and train a replacement if demand recovers. The value of retaining a worker on a short schedule today thus depends on how costly it would be to meet a surge in orders without that worker tomorrow.

本段的任务是解释企业为什么既有裁员动机，也有留人动机。正式排版时衔接 Oi、Hamermesh、Cutler and Madrian 和 Bentolila and Bertola 的相关讨论。下一段引入按量购买的 AI 服务如何改变未来用工价值。

## 引言的整体顺序

以企业的员工边际价值贯穿全文。目标约 1,500–1,800 个英文单词，约 4–5 页。段落编号是写作安排，正式稿只保留 Related Literature 小标题。

| 段落 | 主要任务 | 具体安排 |
|---|---|---|
| 1–2 | 技术性失业与分享工作的限度 | 首段交代两种前景和当代对失业的担忧。第二段追问即使没有新的劳动用途，为什么不能让全员缩时，并将问题落到企业开始裁员的工时门槛上 |
| 3–4 | 企业为何保留或撤销岗位 | 先说明持续岗位费用、解雇与重新招聘成本。再写按需采购 AI 服务，API 按 token 计费是例子。AI 能独立承接任务，在繁忙时替代昂贵的额外工时，影响今天留人的价值 |
| 5–6 | 连续时间模型 | 以 BB 为基准，交代随机需求、自然流失和人员调整成本。引入内生工时与 AI 服务流量。允许销量扩张，限定净替代占优。用工作负荷、岗位边际价值及招聘解雇边界串联，详细方程留在正文 |
| 7–8 | 分享工作的限度 | 主讲命题 3 和推论 1。相同初始状态下比较不同永久价格，恰好触边时仍然全员在岗。工时最低点与标准起点下合计缩时峰值重合。说明忙时净替代更强的条件和非 CES 反例 |
| 9–10 | AI 与订单减少的区别 | 以命题 4–5 的 38 小时比较检验机制。全员工时与当期边际经营利润相同，动态决策可以不同。区分当期利润与岗位的动态价值，避免把全部就业差额解释为未来留人价值 |
| 11–12 | 分享工作的企业代价 | 回扣 Keynes。区分静态平分、重新优化、短期延迟和有期限的岗位下限。命题 6–7 允许扩张，比较同一承诺有无 AI 的增量及延长期限的额外成本。说明净替代为正即可给出成本排序 |
| 13 | 可检验预测 | 初始工作负荷与裁员门槛、总工时与个人工时的不同方向、初始减员与后续主动调整流量。强调可观测对象与识别条件 |
| 14–17 | 相关文献及文章安排 | 依次讨论自动化与就业、动态用工及工时边界、AI 与工作时间、缩时保岗。每组交代已知结论、待解问题及本文推进，末尾简述章节 |

引言优先保留两组数值。一组是全员条件周工时均为 38 小时的对照。另一组是基准价格下约 14% 的初始岗位削减与约 0.86%–0.87% 的一年保岗增量成本，后者以初始年度用工成本为分母。其余敏感性实验留在正文和附录。

## 正文主线

引言提出企业为何在全员可以缩时的情况下仍会裁员。正文按 **Model Setup → Model Solution → Quantitative Analysis** 展开，贯穿三节的是多保留一名员工的价值。

| 主稿位置 | 这一节要回答的问题 | 结果如何进入下一步 |
|---|---|---|
| 第 2 节 Model Setup | 企业在订单不确定时能调整什么，调整要付出什么代价？ | 交代岗位成本、需求、生产技术和意外获得 AI 服务的时点，以给定初始人数和需求的企业价值最大化问题收束 |
| 第 3 节 Model Solution | 什么情况下企业宁可裁员，也不再继续缩短全员工时？ | 从无摩擦目标、给定人数的投入选择推到岗位当期边际收益 $m$ 和动态边际价值 $D$。由招聘与解雇边界推出最低工时、工时分解和后续调整，再比较订单减少和 AI 采用，最后给保岗承诺定价 |
| 第 4 节 Quantitative Analysis | 工时和人数各变多少，哪些变化能在数据中区分？ | 明确参数来源和示例性质。先固定初始需求看临界价格与工时分解，再用全员每周 38 小时的条件匹配两家企业，保岗估值时恢复相同需求过程。最后讨论成本和初始负荷的影响及识别所需的数据 |

第 3 节保留解释机制所需的加权平均公式和分段用工规则。命题 3、推论 1 与命题 4 的证明分别见附录 A.4、A.5 和 A.7。数值结果与相应命题、图表的对应关系见[主稿阅读指引](ai-second-revision.md#先读哪几处)。

## 结构参考

[Bolton, Wang, and Yang（2019，JF）](https://nengwang-economics.com/publications/papers/Bolton_Wang_Yang_JF_2019.pdf#page=8) 在第 I–III 节依次给出模型、无摩擦基准和存在承诺约束时的解，第 V 节展开定量分析。[同一作者组（2019，JET）](https://nengwang-economics.com/publications/papers/Bolton_Wang_Yang_JET_2019.pdf#page=6) 在第 2–4 节从模型和基准解推进到外部融资有成本时的决策，第 5 节先列参数再解释各区间的决策。本文将基准与有摩擦的解放在同一节，方便直接比较两种情形下企业如何分配工时。引言仍借鉴 [Bolton, Chen, and Wang（2011）](https://nengwang-economics.com/research/papers/Bolton_Chen_Wang_JF_2011.pdf) 用边际价值解释联合决策的写法。
