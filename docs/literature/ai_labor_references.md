# AI 降价、工时与就业：逐段引文清单

*Leisure, Unemployment, and Artificial Intelligence* · 2026-12-20 · [主稿](../../paper/ai_labor.tex) · [可筛选的 Excel 版](ai_labor_references.xlsx)

**169 篇中，145 篇为新增候选，24 篇原稿已引。** 新增候选包括 125 篇期刊论文、15 篇 NBER 和 5 篇 SSRN 工作论文。优先级 A 的 42 篇新增候选中，先读下面的 16 篇。

如只看新增的经济学五刊或 UTD24 论文，在 Excel 的“文献总表”筛选“新增候选”和“经济学五刊或 UTD24”，共 79 篇。另有 46 篇新增领域期刊论文，单独列出，方便按选刊标准取舍。

[16 篇优先读](#quick) · [25 个引用位置](#map) · [参数与依据](#params) · [完整清单](#full) · [筛选与版本说明](#method)

**先补哪几篇。** [R001](#r001) 给出就业下降与工时增加并存的例子。[R046](#r046) 解释繁忙时为何更愿意把任务交给 AI，[R065](#r065) 给出降价反而增加就业的情形。[R081](#r081) 可用于构造反事实排班，[R117](#r117) 帮助区分离职和失业。

**最容易误引的地方。** 忙时更常把任务交给 AI，只能为机制提供动机。净替代为正要求把降价带来的销量扩张扣掉；净替代随负荷增大还要再比较不同负荷。现有候选没有直接识别后一条件。

**建议保留为本稿结果。** 给定人数时两家企业都排 38 小时，并不意味着未来多留一个员工的价值相同。把排班变化和人员变化放在同一模型中解释，比单独主张“AI 会让人工作更久”更有辨识度。

**保岗成本比较可以少用一个条件。** 在本文其余条件下，固定需求过程、初始状态和保岗下限，处处净替代为正就足以给出保岗成本的排序，无需假定越忙时净替代越强。为匹配 38 小时而改变需求的对照不满足这个前提。

<a id="quick"></a>

## 第一轮：16 篇原稿还没有引用的论文

点击编号查看该文的引用理由和证据边界。刊名或工作论文编号链接至原始记录。

|论文|来源|建议位置|具体用途|
|---|---|---|---|
|[R001 Giuntella et al. (2025)](#r001)|[EJ](https://doi.org/10.1093/ej/ueae086)|引言第 85–91 行|先给出就业下降、继续工作者工时上升同时出现的例子，再提出需要哪类企业数据才能检验工时反转。|
|[R002 Dillon et al. (2025)](#r002)|[NBER 33795](https://www.nber.org/papers/w33795)|引言第 75–81 行|区分节约任务时间、缩短在岗时间和缩短合同工时。|
|[R024 Bick et al. (2022)](#r024)|[QJE](https://doi.org/10.1093/qje/qjac005)|假设 1 之前|解释为何以 40 小时为标准周，并给短周成本的敏感性分析提供动机。|
|[R082 Anderson (1993)](#r082)|[QJE](https://doi.org/10.2307/2118458)|第 180 行，逐人调整成本|为 H、F 的比例成分补一条制度证据。|
|[R085 Hamermesh (1989)](#r085)|[AER](https://www.nber.org/papers/w2572)|紧接上项|把整批调整列为有实证基础的替代设定；两种机制都可能产生不调整期。|
|[R083 Booth et al. (2002)](#r083)|[JOLE](https://doi.org/10.1086/338217)|第 178–184 行，离职率|解释 δ 为什么同时影响招聘和解雇门槛。|
|[R084 Mercan & Schoefer (2020)](#r084)|[AER: Insights](https://doi.org/10.1257/aeri.20190023)|第 392–414 行，招聘流量|把减少补员与减少新增岗位分开。|
|[R044 Demirer et al. (2025)](#r044)|[NBER 34608](https://www.nber.org/papers/w34608)|第 145 行，q=v/B|说明同等能力的服务价格与单位调用标价有别。|
|[R046 Lian et al. (2026)](#r046)|[SSRN 7427738](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7427738)|第 289–317 行，核心机制|说明为什么忙时更愿意先让 AI 尝试。只把它当作机制动机。|
|[R065 Adachi et al. (2024)](#r065)|[JOLE](https://doi.org/10.1086/723205)|第 199–223 行，需求扩张|给出设备变便宜而就业增加的证据，解释为什么需要比较两种弹性。|
|[R051 Aum & Shin (2024)](#r051)|[NBER 32591](https://www.nber.org/papers/w32591)|第 578–580 行，参数|给出与基准方向可能不同的弹性参照，明确 σ=4 属于情景设定。|
|[R081 Caballero et al. (1997)](#r081)|[AER](https://www.nber.org/papers/w5042)|第 796 行，调整前的排班|用人均工时推断人数缺口有先例，采用后必须允许映射改变。|
|[R136 Giroud & Mueller (2017)](#r136)|[QJE](https://doi.org/10.1093/qje/qjw035)|第 416–432 行，订单对照|加入一个金融上的竞争解释：需求下降时，企业杠杆也会放大裁员。|
|[R117 Brinkmann et al. (2024)](#r117)|[NBER 33112](https://www.nber.org/papers/w33112)|第 474–509、800 行，承诺期限|德国短工时补贴到期后，额外离职几乎都来自跳槽。把保住原岗位与避免失业分开。|
|[R153 Saez et al. (2026)](#r153)|[AEJ: Applied](https://doi.org/10.1257/app.20250414)|第 788–798 行，实证设计|借鉴同岗工时与岗位分离的分解；不要把保护政策当作 AI 价格实验。|
|[R151 Bessen et al. (2025)](#r151)|[REStat](https://doi.org/10.1162/rest_a_01284)|第 788–802 行，员工追踪|先固定采用前的雇员队列，再追踪工时、离职和再就业。|

<a id="map"></a>

## 25 个引用位置：假设、命题、定量和识别

行号对应 3beda78 版主稿。每行给一组备选，按实际写入的句子挑一两篇即可。编号旁的“已引”表示原稿已有该文。

|主稿行|需要说明的内容|备选文献|写法与限制|
|---|---|---|---|
|[75–109](../../paper/ai_labor.tex#L75-L109)|为什么节约时间未必增加闲暇|[R002](#r002)、[R003](#r003)（已引）、[R004](#r004)（已引）、[R034](#r034)（已引）|把任务时长、工作时间、登记工时与闲暇分开。实验中的邮件用时和日记中的工作日长度回答不同问题，不能拿它们直接检验同一个周工时系数。|
|[83–107](../../paper/ai_labor.tex#L83-L107)|人数下降与留任者周工时上升|[R001](#r001)、[R068](#r068)、[R151](#r151)、[R153](#r153)|先说明两件事能同时发生，再指出继续就业不保证仍在同一企业。工时在解雇门槛达到最小值是本文预测。|
|[99–109](../../paper/ai_labor.tex#L99-L109)|相对既有 AI 和工时理论的新意|[R007](#r007)（已引）、[R063](#r063)（已引）、[R064](#r064)、[R006](#r006)（已引）|用决策变量划清差异：本文给定服务价格与继承人数，企业选择工时、购买量和调整时点。比较同一条件工时下的两种冲击，是更具体的贡献。|
|[117–132](../../paper/ai_labor.tex#L117-L132)|共同排班与连续人数：L=Nh|[R026](#r026)、[R027](#r027)、[R037](#r037)、[R041](#r041)、[R043](#r043)|合同和团队安排能约束个人工时。共同排班适合岗位相近、可轮换的员工组；连续人数是大团队近似。不能直接外推到仅有数人的关键岗位。|
|[121–132](../../paper/ai_labor.tex#L121-L132)|每岗经常性成本 C(0)=k>0|[R018](#r018)（已引）、[R019](#r019)（已引）、[R135](#r135)|每多留一名员工都要支付部分与工时无关的支出。把经常性福利与招聘培训等一次性开支分开。福利支出有证据，零工时下能否全部保留取决于合同。|
|[123–132、554–580、737–784](../../paper/ai_labor.tex#L123-L132)|C(1)=C′(1)=1，标准周 40 小时|[R024](#r024)、[R020](#r020)（已引）、[R023](#r023)、[R025](#r025)、[R022](#r022)|C(1)=1 选定成本单位。把标准周放在 C(h)/h 最低点要求 C′(1)=C(1)。40 小时的集中现象支持参照周，不能识别成本函数的最低点。|
|[123–132、737–784](../../paper/ai_labor.tex#L123-L132)|加班更贵与 C″(h)>0|[R021](#r021)、[R029](#r029)、[R020](#r020)（已引）、[R030](#r030)、[R031](#r031)|区分支付加班溢价与长时间工作使生产率下降。法定溢价可能带来折点，处处光滑和严格凸是便于求解的近似。|
|[134–141、168–172](../../paper/ai_labor.tex#L134-L141)|等弹性需求、随机订单、确定性生产率趋势|[R080](#r080)（已引）、[R105](#r105)、[R149](#r149)、[R150](#r150)|BB 是模型先例。需求几何布朗运动、固定弹性、技术趋势与恒定波动率仍是建模限制。r>max(0,g) 用来保证基准现值有限，由模型说明。|
|[143–164、1129–1151](../../paper/ai_labor.tex#L143-L164)|辅助工具提高 A，独立服务进入 S=BK|[R005](#r005)（已引）、[R014](#r014)、[R015](#r015)、[R047](#r047)、[R060](#r060)|先说明哪一步能在无人介入时交付，再讨论纯 AI 端点。给坐席建议与独立办结请求不同。若必须人工复核，宜把生产单元缩到可自动处理的子任务。|
|[143–151、578](../../paper/ai_labor.tex#L143-L151)|有效价格 q=v/B 与随用随买|[R044](#r044)、[R045](#r045)、[R053](#r053)|推理报价、同等能力价格与按需购买可以分别讨论。部署、排队、人工接手和切换的成本可能使服务无法即时调整。|
|[145–164、293–308](../../paper/ai_labor.tex#L145-L164)|CES、单位成本对偶与条件需求|[R048](#r048)、[R049](#r049)、[R055](#r055)|分别给函数形式和利用成本导数恢复投入需求的先例。两个纯投入极限、全局凹性及端点收敛要由本稿说明。|
|[199–223、293–314](../../paper/ai_labor.tex#L199-L223)|净替代为正：a(x)=(σ_loc−ε)s>0|[R050](#r050)（已引）、[R063](#r063)（已引）、[R065](#r065)、[R066](#r066)|销售扩大可能抵消节省的人时。CES 内点的充分比较是 σ>ε；一般技术要逐点比较。只观察到 AI 用量上升或劳动份额下降还不够。|
|[289–358、956–993](../../paper/ai_labor.tex#L289-L358)|忙时净替代更强，工时在边界反转|[R046](#r046)、[R053](#r053)、[R035](#r035)、[R098](#r098)|队列越忙，先试 AI 越有吸引力。这只解释一个渠道。须在固定产品和任务口径下，扣除销量反应，再比较净替代弹性。全局严格递增是充分条件，第 344–350 行给出局部判据。|
|[174–184](../../paper/ai_labor.tex#L174-L184)|招聘解雇按人收费 H、F|[R080](#r080)（已引）、[R082](#r082)、[R087](#r087)、[R121](#r121)、[R085](#r085)|比例成分有理论和制度先例，也有整批跳调的证据。F 取企业净支出，不能直接取社会成本。(r+δ)F<k 源自等到自然流失的成本上界。|
|[176–184、392–414](../../paper/ai_labor.tex#L176-L184)|外生流失 δ、补缺与新增岗位|[R083](#r083)、[R084](#r084)、[R096](#r096)、[R095](#r095)、[R098](#r098)|用入职、主动离职和雇主解雇三种流量解释人数变化。固定离职率是基准；若高负荷导致离职增加，等待的价值也会变化。|
|[231–282、816–947](../../paper/ai_labor.tex#L231-L282)|不调整区间、两条边界与不确定性|[R080](#r080)（已引）、[R104](#r104)、[R105](#r105)、[R081](#r081)、[R086](#r086)|先交代有成本可逆决策为何产生等待区间。边界存在、唯一性和比较静态来自本文证明。观察到人员暂时不动，无法唯一识别调整成本形式。|
|[360–414、788–798](../../paper/ai_labor.tex#L360-L414)|把节省的人时分给缩时和减员|[R001](#r001)、[R151](#r151)、[R153](#r153)、[R038](#r038)、[R154](#r154)|先固定基期人员名单，再区分同岗工时和人员进出。总人时分解是恒等关系；解释留任者的因果变化还要处理样本选择。|
|[416–432、655–691](../../paper/ai_labor.tex#L416-L432)|同为 38 小时，AI 降价与订单减少|[R149](#r149)、[R150](#r150)、[R136](#r136)、[R067](#r067)|匹配的是继承人数不变时的反事实工时 h_R，不是事后工时。当前边际回报相同来自 m_R=h_RC′(h_R)−C(h_R)。还应区分销量、价格、产品创新和杠杆。|
|[435–474](../../paper/ai_labor.tex#L435-L474)|推迟解雇的即时成本|[R116](#r116)（已引）、[R121](#r121)、[R120](#r120)|通知期、岗位保险和遣散费归宿解释为何有人愿意付费推迟调整。即时损失率是企业的机会成本，不是通知期的福利收益。|
|[474–511、691–735](../../paper/ai_labor.tex#L474-L511)|固定人数、允许扩张的下限和承诺期限|[R114](#r114)（已引）、[R115](#r115)（已引）、[R118](#r118)、[R117](#r117)、[R112](#r112)|写清是否补足自然流失、能否扩招、到期后是否可自由调整。短工时补贴是相关制度，不直接识别企业接受承诺所需的最小补偿。|
|[485–509、994–1053](../../paper/ai_labor.tex#L485-L509)|为何保岗成本排序只需 a(x)>0|[R106](#r106)（已引）、[R107](#r107)（已引）、[R110](#r110)、[R111](#r111)|同一初始状态、同一需求过程、同一下限下比较两个价格。论证用边际收益排序和路径比较，无需忙时替代更强。不要把这一结论套到为匹配 h_R 而改变需求的实验。|
|[550–580、737–784、1101–1128](../../paper/ai_labor.tex#L550-L580)|基准 σ=4、ε=2.5、k=0.5 与成本曲率|[R051](#r051)、[R052](#r052)、[R086](#r086)、[R019](#r019)（已引）|软件和设备的替代弹性可作量级参照，不能直接移植给 AI。把基准写成机制演示，分别报告替代弱于需求、两者相等和替代强于需求时的结果或理论方向。|
|[101–109、691–735](../../paper/ai_labor.tex#L101-L109)|企业估值、刚性支出及资本结构|[R133](#r133)（已引）、[R135](#r135)、[R134](#r134)（已引）、[R136](#r136)、[R120](#r120)|解释招聘摩擦与固定支出如何影响现金流。事件收益还包含新产品、销售和折现率变化，不能解释为裁员节省额。|
|[786–798](../../paper/ai_labor.tex#L786-L798)|怎样识别降价、预测 h_R 并处理选择|[R044](#r044)、[R081](#r081)、[R155](#r155)、[R163](#r163)、[R165](#r165)|用事前任务暴露和供应商降价构造处理，检查价格变化是否同时改变质量或需求。只看人数稳定期会选样，样本外预测并不能消除内生性。|
|[788–802](../../paper/ai_labor.tex#L788-L802)|公司、办公室、员工与失业四种口径|[R009](#r009)（已引）、[R010](#r010)（已引）、[R167](#r167)、[R117](#r117)、[R152](#r152)|区分内部转岗、跳槽、退出劳动市场和进入失业。先报告雇主发起的岗位分离，再用人员去向和再就业时长讨论失业。|

<a id="params"></a>

## 参数表：哪些有文献来源，哪些是本稿设定

对照[主稿第 554–580 行](../../paper/ai_labor.tex#L554-L580)和[参数表](../../paper/tables/parameters.tex)。历史基准的归属按原稿标注，未经本次逐页复核。编号为相关文献，不代表该文估计了左列数值。

|参数或单位|性质|相关文献|可以据此说明|不能据此推断|
|---|---|---|---|---|
|μ=0.60、r=0.15；ε=2.5|历史基准与推算|[R080](#r080)|主稿第 563 行把收入弹性 μ 和年贴现率 r 归于 Bentolila 与 Bertola 的表 1。由逆需求式算出 ε=1/(1−μ)=2.5。|应回查原文第 395 页确认单位。ε 不是另一次估计，r 也不代表当代 AI 企业的融资成本。|
|H=0.083|历史基准与量纲|[R080](#r080)、[R087](#r087)、[R086](#r086)|原稿沿用一个月标准用工成本，用年成本计为 1/12。瑞士熟练工的平均招聘支出约为 10 至 17 周工资，可作另一组参照。|岗位、福利与适应期的计费范围不同。企业的平均招聘成本不能直接替代模型中多招一人的成本。|
|标准周 40 小时；p=2、c=1、k=0.5|事实动机与函数选择|[R024](#r024)、[R019](#r019)、[R020](#r020)|40 小时的集中、按人支付的保险和加班溢价各有证据。由本文的成本函数算得 k=c(1−1/p)=0.5。|这三类证据都不能识别 50% 的固定成本占比，也不能推出二次成本。短周边际报酬接近零取决于设定。|
|σ=4 与 ε=2.5|演示替代占优的情形|[R051](#r051)、[R052](#r052)、[R065](#r065)|取 4 使 CES 基准中 σ>ε。韩国微观研究估得软件与劳动的替代弹性约 1.6、设备约 0.6；日本机器人降价有就业扩张的例子。|这些论文不能估出 AI 的 σ。可用 σ=ε 和 σ<ε 展示机制的适用范围；一般技术还须按负荷检查局部弹性。|
|F=0.05|企业净成本情景|[R082](#r082)、[R121](#r121)、[R086](#r086)|按人计费的制度、支付能否由工资合同抵消及企业调查，分别提供成本结构、归宿和测量的依据。|0.05 以标准年用工成本为单位。它不是由遣散费的法定天数直接换算而来，也不等于社会损失。|
|δ=0.02|外生自然流失情景|[R083](#r083)、[R096](#r096)、[R098](#r098)|用离职影响补员和解雇门槛的研究说明为何引入 δ。报告企业数据时，应分别观察主动离职、雇主解雇和补员。|固定年流失强度 0.02 是基准假定。不要用全部离岗率校准，尤其要避免重复计入模型已经内生选择的解雇。|
|ν=0.10；θ_z=θ_a=0|需求风险与趋势情景|[R080](#r080)、[R105](#r105)|随机需求和调整摩擦有理论先例。两个漂移设为零是为了单独改变 AI 服务价格；需求仍有随机波动。|年波动率 0.10 是本稿选值。公司股票回报的波动率不能直接替代需求冲击的波动率。|
|q=v/B；q=1|价格定义与单位选择|[R044](#r044)|区分每单位购买价与同等能力服务的价格。主稿选择 AI 单位，使 q=1 时无摩擦企业在两类投入上的支出相同。|支出相等来自单位选择，市场价格数据不能验证这一归一化。使用供应商报价需要同时控制质量和计费单位。|

<a id="full"></a>

## 全部候选，按主题排列

A：主文优先。B：补充机制、方法或讨论。C：特定对照。标题链接到 DOI、NBER 或 SSRN。主稿行号链接到首个建议位置。

- [01　生成式 AI、工时与就业事实](#section1)：17 篇，新增 7 篇
- [02　排班、每岗成本与加班](#section2)：26 篇，新增 22 篇
- [03　AI 服务、成本对偶与替代弹性](#section3)：19 篇，新增 18 篇
- [04　自动化、销量扩张与任务重组](#section4)：17 篇，新增 16 篇
- [05　人员调整成本、离职与补员](#section5)：24 篇，新增 23 篇
- [06　动态决策、期权与比较静态](#section6)：10 篇，新增 8 篇
- [07　缩时保岗、承诺与就业保险](#section7)：19 篇，新增 16 篇
- [08　劳动金融、企业价值与风险](#section8)：16 篇，新增 14 篇
- [09　识别、测量与离职后的去向](#section9)：21 篇，新增 21 篇

<a id="section1"></a>

### 01　生成式 AI、工时与就业事实

<a id="r001"></a>

#### R001 · A · 留任工时·事实 ｜ Giuntella et al. (2025)

Giuntella, Lu & Wang (2025). **[How do Workers Adjust to Robots? Evidence from China](https://doi.org/10.1093/ej/ueae086)**. *The Economic Journal 135(666)*.

- **位置**：[85–91,107,788–800](../../paper/ai_labor.tex#L85-L91) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：中国家庭面板数据中，工业机器人暴露提高一个标准差与就业概率下降、继续工作者工时增加约 8% 同时出现。放在引言转入核心预测之前，说明为什么要把人数和留任者工时放在一起看。
- **证据边界**：继续工作不保证留在原雇主；家庭层面的机器人暴露也不是企业 AI 价格冲击。不能据此宣称已经验证工时反转。
- **版本**：按 2025 年 2 月卷期；2024 年先行上线。

<a id="r002"></a>

#### R002 · A · 省时去向·实验 ｜ Dillon et al. (2025)

Dillon, Jaffe, Immorlica & Stanton (2025). **[Shifting Work Patterns with Generative AI](https://www.nber.org/papers/w33795)**. *NBER Working Paper 33795 修订 2025-11*.

- **位置**：[75–81,107,360–382,798](../../paper/ai_labor.tex#L75-L81) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：在 66 家企业随机提供生成式 AI 工具。实验后半段，处理组中实际使用工具的人每周少花约两小时处理邮件，常规工时外工作也减少。用来区分任务用时与合同工时。
- **证据边界**：两小时是使用者的邮件时间差，不是全体受试者工作周缩短两小时，实验也没有识别裁员边界。
- **版本**：[AEA](https://www.aeaweb.org/articles?id=10.1257/aeri.20250275) 列为 AER: Insights 待刊。此处只计 NBER 版一次。

<a id="r003"></a>

#### R003 · A · 登记工时·事实 ｜ Humlum & Vestergaard (2025)

Humlum & Vestergaard (2025). **[Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI](https://www.nber.org/papers/w33777)**. *NBER Working Paper 33777 修订 2026-03*.

- **位置**：[107,788–798](../../paper/ai_labor.tex#L107) · 原稿已引：`HV` · NBER 工作论文 · NBER 摘要。
- **引用理由**：丹麦采用调查与行政记录显示，任务组织已变，但早期登记工时和收入没有相应的大幅变化。说明观测不到平均工时变化仍可能存在任务再分配。
- **证据边界**：不能把接近零的均值解释为企业恰好处于模型的两条边界之间。

<a id="r004"></a>

#### R004 · A · 工时延长·竞争解释 ｜ Jiang et al. (2025)

Jiang, Park, Xiao & Zhang (2025). **[AI and the Extended Workday: Productivity, Contracting Efficiency, and Distribution of Rents](https://www.nber.org/papers/w33536)**. *NBER Working Paper 33536*.

- **位置**：[85–89,107,798–802](../../paper/ai_labor.tex#L85-L89) · 原稿已引：`JPXZ` · NBER 工作论文 · NBER 摘要。
- **引用理由**：时间日记把职业 AI 暴露与更长工作日、更少闲暇联系起来。用其生产互补和监督机制说明，工时变长有多种原因。
- **证据边界**：本文的区别性预测还要求跟踪岗位数、总人时与同一批留任者；单独的工时正相关不够。

<a id="r005"></a>

#### R005 · A · 辅助还是独立生产·事实 ｜ Brynjolfsson et al. (2025)

Brynjolfsson, Li & Raymond (2025). **[Generative AI at Work](https://doi.org/10.1093/qje/qjae044)**. *The Quarterly Journal of Economics 140(2)*.

- **位置**：[81,143–151,1129–1151](../../paper/ai_labor.tex#L81) · 原稿已引：`BLR` · 经济学五刊 · Crossref 摘要。
- **引用理由**：客服助手向人工坐席提供建议，改善单位时间处理量，经验较少的员工尤其受益。可作为提高人工效率的例子，再引出能独立执行任务的 AI。
- **证据边界**：坐席可以改写或忽略建议。该场景无法证明没有人工时仍可生产，也无法校准替代弹性。

<a id="r006"></a>

#### R006 · A · 替代与重配·机制 ｜ Hampole et al. (2025)

Hampole, Papanikolaou, Schmidt & Seegmiller (2025). **[Artificial Intelligence and the Labor Market](https://www.nber.org/papers/w33509)**. *NBER Working Paper 33509 修订 2025-09*.

- **位置**：[103,151–164,792](../../paper/ai_labor.tex#L103) · 原稿已引：`HPSS` · NBER 工作论文 · NBER 摘要。
- **引用理由**：作者把职位内任务的平均 AI 暴露和暴露集中度分开。少数任务受影响时，员工可把时间移到其他任务。用于说明企业净用工反应为何小于受影响任务的直接省工量。
- **证据边界**：任务内重配不是本文的需求扩张，也不等于高负荷时净替代更强。

<a id="r007"></a>

#### R007 · A · AI 与工时制度·邻近理论 ｜ Wang, Jian Sheng (2026)

Wang, Jian Sheng (2026). **[AI, Automation Taxes, and the Redistribution of Working Hours: Joint Correction on Two Margins](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7315438)**. *SSRN 7315438*.

- **位置**：[101–107,289–321](../../paper/ai_labor.tex#L101-L107) · 原稿已引：`JSW` · SSRN 工作论文 · SSRN 登记摘要。
- **引用理由**：同一企业同时选择自动化程度与工时制度，二者通过产品需求外部性联系。界定新意时应直接比较决策变量和反馈渠道。
- **证据边界**：不要声称首次联合研究 AI 和工时。本稿考察给定采用价格、继承人数和调整成本下的两条动态边界。

<a id="r008"></a>

#### R008 · A · 招聘流量·事实 ｜ Acemoglu et al. (2022)

Acemoglu, Autor, Hazell & Restrepo (2022). **[Artificial Intelligence and Jobs: Evidence from Online Vacancies](https://doi.org/10.1086/718327)**. *Journal of Labor Economics 40(S1)*.

- **位置**：[392–414,792](../../paper/ai_labor.tex#L392-L414) · 原稿已引：`AAHR` · 领域期刊 · OpenAlex 摘要。
- **引用理由**：更受 AI 影响的美国经营单位减少非 AI 岗位招聘广告，而职业或行业就业增长的关系不明显。放在“少招人也能缩编”之后。
- **证据边界**：空缺不是实际入职，更不是解雇；要配合离职原因和补员记录。

<a id="r009"></a>

#### R009 · B · 审计办公室·事实 ｜ Law & Shen (2025)

Law & Shen (2025). **[How Does Artificial Intelligence Shape Audit Firms?](https://doi.org/10.1287/mnsc.2022.04040)**. *Management Science 71(5)*.

- **位置**：[792–794](../../paper/ai_labor.tex#L792-L794) · 原稿已引：`LS` · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：本地办公室首次招聘 AI 员工后，审计人员数相对尚未招聘的办公室增加。与下一篇并列，显示组织内部的地理配置可能掩盖总部层面的变化。
- **证据边界**：首次招聘 AI 人才是采用代理指标，不能当作所有业务同时面对统一价格。

<a id="r010"></a>

#### R010 · B · 审计公司·事实 ｜ Fedyk et al. (2022)

Fedyk, Hodson, Khimich & Fedyk (2022). **[Is artificial intelligence improving the audit process?](https://doi.org/10.1007/s11142-022-09697-x)**. *Review of Accounting Studies 27(3)*.

- **位置**：[792–794](../../paper/ai_labor.tex#L792-L794) · 原稿已引：`FHKF` · 领域期刊 · Crossref 摘要。
- **引用理由**：在审计公司层面，AI 投资伴随质量改善，审计人力下降在若干年后才显现。用来区分即时调整和后续不补员。
- **证据边界**：与办公室研究的总体、人群和时间窗不同；员工存量变化不能直接分解成辞退与自然离开。

<a id="r011"></a>

#### R011 · B · 平台就业·事实 ｜ Hui et al. (2024)

Hui, Reshef & Zhou (2024). **[The Short-Term Effects of Generative Artificial Intelligence on Employment: Evidence from an Online Labor Market](https://doi.org/10.1287/orsc.2023.18441)**. *Organization Science 35(6)*.

- **位置**：[105,392–414](../../paper/ai_labor.tex#L105) · 原稿已引：`HRZ` · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：比较生成式工具推出前后，受影响程度不同的自由职业者所获项目和收入。说明人力需求可在短期内收缩。
- **证据边界**：平台项目终止比正式雇佣调整容易，不提供本稿 H 或 F 的量级。

<a id="r012"></a>

#### R012 · B · 使用强度·测量 ｜ Bick et al. (2026)

Bick, Blandin & Deming (2026). **[The Rapid Adoption of Generative AI](https://doi.org/10.1287/mnsc.2025.02523)**. *Management Science 72(10)*.

- **位置**：[75–81,143,786–790](../../paper/ai_labor.tex#L75-L81) · 新增候选 · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：美国代表性调查区分用过、最近一周使用、每天使用和受辅助的工作时间。实证可分别构造采用时点与使用强度。
- **证据边界**：受辅助的时间比例既不是可节省比例，也不是按边际价格计算的 AI 成本份额。

<a id="r013"></a>

#### R013 · B · 实际采用·测量 ｜ Bick et al. (2026)

Bick, Blandin, Deming & Schumacher (2026). **[What Work Does Generative AI Do?](https://www.nber.org/papers/w35677)**. *NBER Working Paper 35677*.

- **位置**：[143–164,786–798](../../paper/ai_labor.tex#L143-L164) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：将生成式 AI 的实际使用匹配到职业和任务，显示暴露分数只解释部分使用差异。可支持收集企业真实调用记录。
- **证据边界**：任务覆盖广不代表同一任务上所有员工都使用，更不能据此恢复有效价格 q。

<a id="r014"></a>

#### R014 · B · 分析单元·测量 ｜ Bonney et al. (2026)

Bonney, Breaux, Dinlersoz, Foster, Haltiwanger & Pande (2026). **[The Microstructure of AI Diffusion: Evidence from Firms, Business Functions, and Worker Tasks](https://www.nber.org/papers/w35141)**. *NBER Working Paper 35141*.

- **位置**：[119,143–164,794](../../paper/ai_labor.tex#L119) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：美国企业调查在公司、业务职能和员工任务三个层面记录 AI 使用。支持把模型企业解释成采用范围相对一致的业务单元。
- **证据边界**：公司采用指示变量可能只反映少数职能，不足以把全公司员工当成可互换的一组。

<a id="r015"></a>

#### R015 · B · 任务与终端产出·事实 ｜ Demirer et al. (2026)

Demirer, Musolff & Yang (2026). **[Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools](https://www.nber.org/papers/w35275)**. *NBER Working Paper 35275 修订 2026-09*.

- **位置**：[143–151,798,1129–1151](../../paper/ai_labor.tex#L143-L151) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：软件开发数据区分提交、项目和最终发布；AI 带来的活动增长到最终发布环节明显衰减。支持同时观测中间任务和交付量。
- **证据边界**：提交量不是可售产出；这种衰减也可能来自流程瓶颈，而非需求弹性。

<a id="r016"></a>

#### R016 · B · 技术性失业·理论 ｜ Wang & Wong (2026)

Wang & Wong (2026). **[Artificial intelligence and technological unemployment](https://doi.org/10.1016/j.jmoneco.2026.103905)**. *Journal of Monetary Economics 158*.

- **位置**：[75,109,800](../../paper/ai_labor.tex#L75) · 原稿已引：`WW` · 领域期刊 · [同题 NBER 版摘要](https://www.nber.org/papers/w33867)。
- **引用理由**：把 AI 引发的岗位变化放进带摩擦的劳动力市场。用来交代从本企业裁员到总体失业之间还缺少求职与匹配环节。
- **证据边界**：本文只有雇主一侧，不能直接把岗位削减比例报告为失业率变化。

<a id="r017"></a>

#### R017 · B · 替代型技术·测量 ｜ Kogan et al. (2023)

Kogan, Papanikolaou, Schmidt & Seegmiller (2023). **[Technology and Labor Displacement: Evidence from Linking Patents with Worker-Level Data](https://www.nber.org/papers/w31846)**. *NBER Working Paper 31846 修订 2025-11*.

- **位置**：[103,164,800](../../paper/ai_labor.tex#L103) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：用专利和工作任务文本区分节省劳动与增强劳动的技术，并追踪工人收入。可借鉴其分类来区分 q 下降与生产率 A 上升。
- **证据边界**：文本暴露没有分别识别结构参数 A 和 B；收入损失还受转岗影响。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section2"></a>

### 02　排班、每岗成本与加班

<a id="r018"></a>

#### R018 · A · 准固定劳动·理论 ｜ Oi (1962)

Oi (1962). **[Labor as a Quasi-Fixed Factor](https://doi.org/10.1086/258715)**. *Journal of Political Economy 70(6)*.

- **位置**：[101,119–132,180](../../paper/ai_labor.tex#L101) · 原稿已引：`Oi` · 经济学五刊 · 书目核对 · 待复核原文。
- **引用理由**：雇佣关系伴随不按当期工时同比变化的成本。可用于引出为什么企业分别决定岗位数 N 和每人的周工时 h。
- **证据边界**：准固定成本包括招聘和培训等一次性支出；不能把这些支出再次计入每期 k。

<a id="r019"></a>

#### R019 · A · 岗位固定支出·事实 ｜ Cutler & Madrian (1998)

Cutler & Madrian (1998). **[Labor Market Responses to Rising Health Insurance Costs: Evidence on Hours Worked](https://doi.org/10.2307/2556102)**. *The RAND Journal of Economics 29(3)*.

- **位置**：[121–132,578–580](../../paper/ai_labor.tex#L121-L132) · 原稿已引：`CM` · 领域期刊 · [同题 NBER 版摘要](https://www.nber.org/papers/w5525)。
- **引用理由**：雇主医疗保险变贵时，企业可让已参保者工作更久来摊薄按人支出。这是给定薪酬制度下 k 大于零的直接动机。
- **证据边界**：保险费只覆盖部分支出和员工，不能由此推出固定成分占标准周总成本的一半。

<a id="r020"></a>

#### R020 · A · 加班溢价·事实 ｜ Hamermesh & Trejo (2000)

Hamermesh & Trejo (2000). **[The Demand for Hours of Labor: Direct Evidence from California](https://doi.org/10.1162/003465300558614)**. *Review of Economics and Statistics 82(1)*.

- **位置**：[123–132,556–580](../../paper/ai_labor.tex#L123-L132) · 原稿已引：`HT` · 领域期刊 · OpenAlex 摘要。
- **引用理由**：利用加州将每日加班溢价扩大至男性的制度变化，发现日加班减少。放在“额外一小时可能更贵”之后。
- **证据边界**：政策形成折点，不是处处二阶可微的严格凸函数，也不能识别 p=2。

<a id="r021"></a>

#### R021 · A · 常规与加班·理论 ｜ Madeira (2014)

Madeira (2014). **[Overtime Labor, Employment Frictions, and the New Keynesian Phillips Curve](https://doi.org/10.1162/rest_a_00457)**. *Review of Economics and Statistics 96(4)*.

- **位置**：[123–132,231–252](../../paper/ai_labor.tex#L123-L132) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：区分常规工时、加班和就业摩擦，说明短期调节产出时为什么应看最后一小时的边际成本。适合引到 w=C′(h)。
- **证据边界**：宏观定价模型的加班成本不同于本稿从零工时起就连续上升的 C′。

<a id="r022"></a>

#### R022 · A · 短期固定工资·事实 ｜ Grigsby et al. (2021)

Grigsby, Hurst & Yildirmaz (2021). **[Aggregate Nominal Wage Adjustments: New Evidence from Administrative Payroll Data](https://doi.org/10.1257/aer.20190318)**. *American Economic Review 111(2)*.

- **位置**：[123,182,737–784](../../paper/ai_labor.tex#L123) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：工资单数据区分基本工资与其他报酬。用基本工资短期黏性解释为何先研究工资重新谈判前的排班选择。
- **证据边界**：基本工资不变不等于总报酬不变，更不保证整条 C(h) 对永久技术变化始终不变。

<a id="r023"></a>

#### R023 · A · 薪资调整·反例 ｜ Quach (2026)

Quach (2026). **[The Labor Market Effects of Expanding Overtime Coverage](https://www.nber.org/papers/w35433)**. *NBER Working Paper 35433*.

- **位置**：[123–132,737–784](../../paper/ai_labor.tex#L123-L132) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：美国加班覆盖门槛变化后，部分企业将工资提至豁免线以上，而非多雇人来减少人均工时。可直接限定固定工资表的适用期。
- **证据边界**：研究对象是受门槛影响的固定薪资制员工，不是任意连续加班成本的估计。

<a id="r024"></a>

#### R024 · A · 标准周与短周·事实 ｜ Bick et al. (2022)

Bick, Blandin & Rogerson (2022). **[Hours and Wages](https://doi.org/10.1093/qje/qjac005)**. *The Quarterly Journal of Economics 137(3)*.

- **位置**：[119–132,556–580,737–784](../../paper/ai_labor.tex#L119-L132) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：通常周工时集中在 40 小时。作者的模型估计表明，工时比 40 小时多或少都伴随工资损失。可据此解释为何以 40 小时为参照，也应考察短周的成本。
- **证据边界**：这是跨劳动者的报酬分布和劳动供给模型，不说明同一企业的 C(h)/h 必然恰在 40 小时最小。

<a id="r025"></a>

#### R025 · A · 规避加班费·反例 ｜ Cohen et al. (2026)

Cohen, Gurun & Ozel (2026). **[Too Many Managers: The Strategic Use of Titles to Avoid Overtime Payments](https://doi.org/10.1093/rfs/hhag016)**. *Review of Financial Studies 在线发表*.

- **位置**：[123–132,737–784](../../paper/ai_labor.tex#L123-L132) · 新增候选 · 金融三刊 · UTD24 · Crossref 摘要。
- **引用理由**：美国加班豁免阈值附近，企业会策略性地给工作冠以管理职称。可在固定成本表的适用范围后说明，制度长期运行时职位分类本身也可能调整。
- **证据边界**：规避使法定加班费率和企业实际支付的边际成本分离，不能据此拟合平滑曲率。
- **版本**：已有期刊 DOI，卷期待更新。

<a id="r026"></a>

#### R026 · B · 岗位工时约束·事实 ｜ Altonji & Paxson (1988)

Altonji & Paxson (1988). **[Labor Supply Preferences, Hours Constraints, and Hours-Wage Trade-offs](https://doi.org/10.1086/298183)**. *Journal of Labor Economics 6(2)*.

- **位置**：[119,802](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：研究劳动者偏好、岗位的工时限制与工资工时权衡。用来说明实际工时并非每个雇员自由选择的最优工时。
- **证据边界**：能支持排班约束，不能代替“换工作时的工时变动更大”这一特定统计量的出处。

<a id="r027"></a>

#### R027 · B · 企业提供的工时·机制 ｜ Chetty et al. (2011)

Chetty, Friedman, Olsen & Pistaferri (2011). **[Adjustment Costs, Firm Responses, and Micro vs. Macro Labor Supply Elasticities: Evidence from Danish Tax Records](https://doi.org/10.1093/qje/qjr013)**. *The Quarterly Journal of Economics 126(2)*.

- **位置**：[119–123,802](../../paper/ai_labor.tex#L119-L123) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：税制折点处的聚集和企业响应说明，员工可选工时取决于雇主提供的工作组合。适合解释短期内排班由企业决定。
- **证据边界**：它研究劳动供给与企业互动；本文的共同排班没有让工人重新选择岗位。

<a id="r028"></a>

#### R028 · B · 工时需求·估计 ｜ Rossana (1983)

Rossana (1983). **[Some Empirical Estimates of the Demand for Hours in U.S. Manufacturing Industries](https://doi.org/10.2307/1935924)**. *Review of Economics and Statistics 65(4)*.

- **位置**：[119,136,231–252,798](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：从企业优化出发估计制造业工时需求，区分按订单与按库存生产。对应“为什么必须把订单与当期产出分开记录”。
- **证据边界**：能够跨期积累库存的行业还可用库存平滑冲击；基准服务企业没有这一选择。

<a id="r029"></a>

#### R029 · B · 制度异质性·事实 ｜ Trejo (1993)

Trejo (1993). **[Overtime Pay, Overtime Hours, and Labor Unions](https://doi.org/10.1086/298296)**. *Journal of Labor Economics 11(2)*.

- **位置**：[123,580](../../paper/ai_labor.tex#L123) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：工会覆盖与加班溢价发生率、加班时数相关。用于解释为什么不同劳动合同需要不同的边际工时成本。
- **证据边界**：工会与合同选择有内生性，不能把组间差异当作共同曲率。

<a id="r030"></a>

#### R030 · B · 疲劳·反例 ｜ Pencavel (2015)

Pencavel (2015). **[The Productivity of Working Hours](https://doi.org/10.1111/ecoj.12166)**. *The Economic Journal 125(589)*.

- **位置**：[119,145–151,737–784](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：长工时下增加一小时带来的产出可能下降。适合指出为何 L=Nh 的线性有效工时只是一种基准。
- **证据边界**：证据在生产端。工资成本凸和疲劳导致的产出凹可以产生类似选择，经济含义不同。

<a id="r031"></a>

#### R031 · B · 团队工时·反例 ｜ Shangguan et al. (2025)

Shangguan, DeVaro & Owan (2025). **[Productivity and Working Hours Within Teams of Knowledge Workers](https://doi.org/10.1111/iere.12769)**. *International Economic Review 66(4)*.

- **位置**：[119,360–382,788–798](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：日本建筑设计团队的工时高度集中于少数成员。实证可检查周工时变化是否集中在关键岗位，而非所有留任者同幅变化。
- **证据边界**：团队平均工时不能证明共同排班；组内重配需要保留员工身份。

<a id="r032"></a>

#### R032 · B · 每周天数·测量 ｜ Hamermesh & Biddle (2024)

Hamermesh & Biddle (2024). **[Adjusting Labor Along the Intensive Margins](https://www.nber.org/papers/w32752)**. *NBER Working Paper 32752*.

- **位置**：[119,360–382,798–802](../../paper/ai_labor.tex#L119) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：将周工时变化拆成每周工作天数和每天小时数，且两者贡献因行业而异。解释为什么同样节省两小时未必带来同等连续闲暇。
- **证据边界**：一周变短不保证多出完整休息日，模型只给总时长。

<a id="r033"></a>

#### R033 · B · 实际工时·测量 ｜ Burda et al. (2013)

Burda, Hamermesh & Stewart (2013). **[Cyclical Variation in Labor Hours and Productivity Using the ATUS](https://doi.org/10.1257/aer.103.3.99)**. *American Economic Review 103(3)*.

- **位置**：[788–802](../../paper/ai_labor.tex#L788-L802) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：用美国时间利用调查研究周期性工时与生产率。为正文建议并列收集工资单、实际劳动时间和时间日记提供先例。
- **证据边界**：宏观周期与个人时间日记不能单独识别本企业的边际排班反应；此文为 AER 会刊短文。

<a id="r034"></a>

#### R034 · B · 闲暇·测量 ｜ Aguiar et al. (2013)

Aguiar, Hurst & Karabarbounis (2013). **[Time Use During the Great Recession](https://doi.org/10.1257/aer.103.5.1664)**. *American Economic Review 103(5)*.

- **位置**：[360–382,802](../../paper/ai_labor.tex#L360-L382) · 原稿已引：`AHK` · 经济学五刊 · Crossref 摘要。
- **引用理由**：衰退期间减少的市场劳动时间分散到家庭生产、闲暇等用途。支持把模型的时间节省解释为可重新分配的时间。
- **证据边界**：节省的工时不能一比一换成闲暇或福利；失业者与留任者要分开核算。

<a id="r035"></a>

#### R035 · B · 负荷与处理速度·反例 ｜ KC & Terwiesch (2009)

KC & Terwiesch (2009). **[Impact of Workload on Service Time and Patient Safety: An Econometric Analysis of Hospital Operations](https://doi.org/10.1287/mnsc.1090.1037)**. *Management Science 55(9)*.

- **位置**：[119,289–314,798](../../paper/ai_labor.tex#L119) · 新增候选 · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：医疗服务中，短期高负荷使员工加快处理，持续过载却可能减速。提示用相同接单量比较 AI 前后时还要观察服务速度与质量。
- **证据边界**：没有 AI 价格变化，不能据此给 a 的斜率定号。

<a id="r036"></a>

#### R036 · B · 努力强度·竞争解释 ｜ Lazear et al. (2016)

Lazear, Shaw & Stanton (2016). **[Making Do with Less: Working Harder during Recessions](https://doi.org/10.1086/682406)**. *Journal of Labor Economics 34(S1)*.

- **位置**：[119,291,788–798](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：衰退期间员工可能更努力地工作。可用来提醒读者，留任者每小时产出上升未必来自技术，也可能与裁员压力相关。
- **证据边界**：同样的排班可以对应不同努力水平；本稿没有内生努力。

<a id="r037"></a>

#### R037 · B · 工人可替代性·事实 ｜ Goldin & Katz (2016)

Goldin & Katz (2016). **[A Most Egalitarian Profession: Pharmacy and the Evolution of a Family-Friendly Occupation](https://doi.org/10.1086/685505)**. *Journal of Labor Economics 34(3)*.

- **位置**：[119,123–132,737–784](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：美国药剂师的组织变化提高了不同从业者之间的可替代性，使较短工时与职业回报更容易兼容。可为选取标准化团队提供动机。
- **证据边界**：员工彼此能接班与 AI 能替代员工是不同的替代关系。

<a id="r038"></a>

#### R038 · B · 班内净工时·实验 ｜ Bloom et al. (2015)

Bloom, Liang, Roberts & Ying (2015). **[Does Working from Home Work? Evidence from a Chinese Experiment](https://doi.org/10.1093/qje/qju032)**. *The Quarterly Journal of Economics 130(1)*.

- **位置**：[119,360–382,798](../../paper/ai_labor.tex#L119) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：中国呼叫中心的居家办公实验把绩效变化拆成每班实际工作分钟与每分钟完成量。适合给本文的分钟级工时检验设计记录口径。
- **证据边界**：实验处理是办公地点，不是自动化；不能把休息时间、在岗时间与计薪时间混为一谈。

<a id="r039"></a>

#### R039 · C · 时间偏好·福利 ｜ Mas & Pallais (2017)

Mas & Pallais (2017). **[Valuing Alternative Work Arrangements](https://doi.org/10.1257/aer.20161500)**. *American Economic Review 107(12)*.

- **位置**：[109,802](../../paper/ai_labor.tex#L109) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：用求职选择估计不同工作安排的价值，说明排班的可预测性和决定权本身有价值。
- **证据边界**：不能把平均支付意愿直接乘以本文节省的分钟数。

<a id="r040"></a>

#### R040 · C · 非线性报酬·机制 ｜ Goldin (2014)

Goldin (2014). **[A Grand Gender Convergence: Its Last Chapter](https://doi.org/10.1257/aer.104.4.1091)**. *American Economic Review 104(4)*.

- **位置**：[119–132,737–784](../../paper/ai_labor.tex#L119-L132) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：在需要特定时段出勤、客户连续性强的职业中，长工时可能得到非线性奖励。可解释为何要按职业考察成本曲率。
- **证据边界**：个人收入对工时的斜率并非企业对同一员工增加工时的净成本。

<a id="r041"></a>

#### R041 · C · 不可分劳动·理论对照 ｜ Rogerson (1988)

Rogerson (1988). **[Indivisible labor, lotteries and equilibrium](https://doi.org/10.1016/0304-3932%2888%2990042-6)**. *Journal of Monetary Economics 21(1)*.

- **位置**：[119,176–182,360–382](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · [普林斯顿大学摘要](https://collaborate.princeton.edu/en/publications/indivisible-labor-lotteries-and-equilibrium/)。
- **引用理由**：个体劳动选择不可分，最优配置引入就业和消费的彩票。加总后个体劳动供给的跳跃可以消失，可用来解释为什么个体离散决策和连续总就业并不矛盾。
- **证据边界**：该文讨论劳动供给与配置；把企业员工数连续化仍是本文的大团队近似。

<a id="r042"></a>

#### R042 · C · 短期用工·历史依据 ｜ Rosen (1968)

Rosen (1968). **[Short-Run Employment Variation on Class-I Railroads in the U.S., 1947-1963](https://doi.org/10.2307/1909520)**. *Econometrica 36(3/4)*.

- **位置**：[101,119,231–252](../../paper/ai_labor.tex#L101) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：美国铁路的短期用工变化是企业如何分配劳动投入的早期行业研究。适合写工时与雇佣决策的文献沿革。
- **证据边界**：制度和技术背景特殊，不能直接移植现代服务业的成本参数。

<a id="r043"></a>

#### R043 · C · 人数主导·理论对照 ｜ Hansen (1985)

Hansen (1985). **[Indivisible labor and the business cycle](https://doi.org/10.1016/0304-3932%2885%2990039-x)**. *Journal of Monetary Economics 16(3)*.

- **位置**：[119,360–382,788](../../paper/ai_labor.tex#L119) · 新增候选 · 领域期刊 · [期刊原文首页](https://img1.wsimg.com/blobby/go/40a88601-49a9-4a38-b77b-c915a77fafa5/downloads/1985_JME_Hansen_BasicRBCModel.pdf?ver=1698630838038)。
- **引用理由**：劳动不可分的基准模型里，总工时的波动全部来自就业人数。可用来说明只看总工时会遗漏什么：本文还允许每人的排班随 AI 价格变化。
- **证据边界**：这是总量模型的基准，不提供每人标准周固定或可连续排班的经验检验。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section3"></a>

### 03　AI 服务、成本对偶与替代弹性

<a id="r044"></a>

#### R044 · A · 有效价格·市场数据 ｜ Demirer et al. (2025)

Demirer, Fradkin, Tadelis & Peng (2025). **[The Emerging Market for Intelligence: Pricing, Supply, and Demand for LLMs](https://www.nber.org/papers/w34608)**. *NBER Working Paper 34608*.

- **位置**：[81,143–145,164,578](../../paper/ai_labor.tex#L81) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：OpenRouter 与 Azure 调用数据记录了推理价格下降、同等能力层内仍有价差。支持分开记录标价 v 与每单位服务的有效能力 B，再构造 q=v/B。
- **证据边界**：平台估计的是模型调用需求，对应的弹性既不是客户对企业产品的需求弹性 ε，也不是人机替代弹性 σ。

<a id="r045"></a>

#### R045 · A · 按需购买·类比 ｜ DeStefano et al. (2025)

DeStefano, Kneller & Timmis (2025). **[Cloud Computing and Firm Growth](https://doi.org/10.1162/rest_a_01393)**. *Review of Economics and Statistics 107(6)*.

- **位置**：[143–145,164,176–182](../../paper/ai_labor.tex#L143-L145) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：云计算让企业把一部分固定 IT 投资改为按需付费。可以解释为什么基准模型让企业即时调整服务流量，却为改变人员存量付费。
- **证据边界**：云服务是合同形式的类比；部署、合规和迁移成本仍可能使 AI 采购也有摩擦。

<a id="r046"></a>

#### R046 · A · 负荷与分流·邻近理论 ｜ Lian et al. (2026)

Lian, Liu, Liu & Sun (2026). **[Learning to Route between AI and Humans under Congestion](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7427738)**. *SSRN 7427738*.

- **位置**：[81,289–317,798](../../paper/ai_labor.tex#L81) · 新增候选 · SSRN 工作论文 · SSRN 登记摘要。
- **引用理由**：在人类队列更忙时，最优路由可以接受更低的 AI 成功概率，先尝试 AI。适合在提出高负荷下替代更强的条件前，给出可理解的微观机制。
- **证据边界**：队列积压、分流门槛与扣除销售扩张后的净替代弹性是三个不同的量。该文没有证明 a(x) 严格递增。

<a id="r047"></a>

#### R047 · A · 独立接单·邻近理论 ｜ Li & Hua (2026)

Li & Hua (2026). **[Artificial Intelligence Adoption in Call Centers: Implications for Service Efficiency and Customer Experience](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7564982)**. *SSRN 7564982*.

- **位置**：[81,143–151,289–314](../../paper/ai_labor.tex#L81) · 新增候选 · SSRN 工作论文 · SSRN 登记摘要。
- **引用理由**：呼叫中心模型同时选择人手和人工、AI 之间的请求分配。可用于说明自动处理与缩编为何能同时发生，并提醒读者留意转交给人工的复杂工单。
- **证据边界**：这是排队模型，不是保险平台的现场实验。人工等待时间也不是留任者的周工时。

<a id="r048"></a>

#### R048 · A · CES 原型·理论 ｜ Arrow et al. (1961)

Arrow, Chenery, Minhas & Solow (1961). **[Capital-Labor Substitution and Economic Efficiency](https://doi.org/10.2307/1927286)**. *Review of Economics and Statistics 43(3)*.

- **位置**：[145–155,199–223](../../paper/ai_labor.tex#L145-L155) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：在首次给出 G 和 ρ 的关系处交代常替代弹性函数的来源；随后区分技术上的替代与销售扩张。
- **证据边界**：函数形式有经典出处，σ>1、尤其 σ>ε 仍是本稿为特定生产单元选择的区域。

<a id="r049"></a>

#### R049 · A · 成本对偶·方法 ｜ Diewert (1971)

Diewert (1971). **[An Application of the Shephard Duality Theorem: A Generalized Leontief Production Function](https://doi.org/10.1086/259764)**. *Journal of Political Economy 79(3)*.

- **位置**：[158–164,293–308](../../paper/ai_labor.tex#L158-L164) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：从单位成本函数刻画技术，利用价格导数恢复条件要素需求。接在使用 Shephard 引理求 P_w 处，比泛引自动化论文更准确。
- **证据边界**：这是对偶理论的应用先例。两个单一投入极限与局部一致收敛是本文额外约束。

<a id="r050"></a>

#### R050 · A · 替代与需求·理论先例 ｜ Kapetaniou & Pissarides (2025)

Kapetaniou & Pissarides (2025). **[Productive Robots and Industrial Employment: The Role of National Innovation Systems](https://doi.org/10.1111/iere.12738)**. *International Economic Review 66(1)*.

- **位置**：[199–223,289–317](../../paper/ai_labor.tex#L199-L223) · 原稿已引：`KP` · 领域期刊 · Crossref 摘要。
- **引用理由**：原稿已指向该文命题 2。先比较工业机器人价格对行业人时的作用，再说明本稿如何把无摩擦目标映射到有招聘、解雇成本的企业。
- **证据边界**：它是弹性比较的先例，不是两条边界的比较静态。正式引用命题编号前按期刊版复核。

<a id="r051"></a>

#### R051 · A · 替代弹性·量级对照 ｜ Aum & Shin (2024)

Aum & Shin (2024). **[Is Software Eating the World?](https://www.nber.org/papers/w32591)**. *NBER Working Paper 32591*.

- **位置**：[151–164,578–580,1101–1128](../../paper/ai_labor.tex#L151-L164) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：韩国微观数据把软件和设备分开，估计软件与劳动的替代弹性约 1.6，设备约 0.6。可说明混合资本估计为何不适合直接代入 AI。
- **证据边界**：即使机械代入 1.6，也低于本文 ε=2.5。它不能为 σ=4 背书，更不能证明净替代为正。

<a id="r052"></a>

#### R052 · A · 弹性层级·方法 ｜ Oberfield & Raval (2021)

Oberfield & Raval (2021). **[Micro Data and Macro Technology](https://doi.org/10.3982/ecta12807)**. *Econometrica 89(2)*.

- **位置**：[151–164,578–580](../../paper/ai_labor.tex#L151-L164) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：将总量替代弹性分成厂内替代和跨厂重配。说明本稿要的是同一生产单元在边际价格上的局部弹性。
- **证据边界**：行业资本劳动弹性通常含重配成分，不能当作单个岗位群的 AI 替代弹性。

<a id="r053"></a>

#### R053 · B · 认知负担·反例 ｜ Legros & de Véricourt (2025)

Legros & de Véricourt (2025). **[Human-AI Interaction in Congested Service Systems: When It Improves Performance, and When It Doesn't](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5401875)**. *SSRN 5401875*.

- **位置**：[143,291,798](../../paper/ai_labor.tex#L143) · 新增候选 · SSRN 工作论文 · SSRN 登记摘要。
- **引用理由**：讨论繁忙时人工如何权衡判断准确度与认知投入，以及辅助信息如何改变拥堵。用来限定“忙时使用更多 AI”与“忙时净省人力”的区别。
- **证据边界**：AI 提供信息而非独立完成每个任务；服务质量和拥堵可能同时变化。

<a id="r054"></a>

#### R054 · B · 升级至人工·机制 ｜ Feldman et al. (2026)

Feldman, Segev & Sekar (2026). **[Pricing Human-AI Services: The Role of Observability and Congestion](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6849501)**. *SSRN 6849501*.

- **位置**：[143–151,798](../../paper/ai_labor.tex#L143-L151) · 新增候选 · SSRN 工作论文 · SSRN 登记摘要。
- **引用理由**：即时但不完美的 AI 与可靠但有等待的人工组成两层服务。用它说明实际统计应记录首次解决、升级和返工，而非只数调用。
- **证据边界**：研究服务商面向消费者的定价；本文的 q 是购入投入的价格，方向不同。

<a id="r055"></a>

#### R055 · B · 可变替代·方法 ｜ Christensen et al. (1973)

Christensen, Jorgenson & Lau (1973). **[Transcendental Logarithmic Production Frontiers](https://doi.org/10.2307/1927992)**. *Review of Economics and Statistics 55(1)*.

- **位置**：[158–164,293–314,956–993](../../paper/ai_labor.tex#L158-L164) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：灵活函数形式允许局部替代关系变化。可给放松 CES、实证估计 σ_loc 随投入比变化提供背景。
- **证据边界**：常用局部近似未必全局凹，也未必满足本文两个端点；不把附录反例归给该文。

<a id="r056"></a>

#### R056 · B · 链式任务·理论对照 ｜ Demirer et al. (2026)

Demirer, Horton, Immorlica, Lucier & Shahidi (2026). **[Chaining Tasks, Redefining Work: A Theory of AI Automation](https://www.nber.org/papers/w34859)**. *NBER Working Paper 34859 修订 2026-09*.

- **位置**：[143–164,956–993,1129–1151](../../paper/ai_labor.tex#L143-L164) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：人工执行、辅助执行和连续自动化可在同一生产流程中并存。适合说明模型适用于可独立购买服务的环节，而非整条流程。
- **证据边界**：串联的必要步骤可能构成瓶颈，AI 单独完成部分步骤不保证能生产最终产品。

<a id="r057"></a>

#### R057 · B · 质量互补·理论对照 ｜ Gans & Goldfarb (2026)

Gans & Goldfarb (2026). **[O-Ring Automation](https://www.nber.org/papers/w34639)**. *NBER Working Paper 34639*.

- **位置**：[151–164,956–993](../../paper/ai_labor.tex#L151-L164) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：质量相乘时，自动化一个任务会改变工人分配给其余任务的时间。可作为恒定替代之外的组织机制。
- **证据边界**：互补任务模型不是本文反例的特例，也没有保证净替代弹性具有某个方向的斜率。

<a id="r058"></a>

#### R058 · B · 预测与决策·机制 ｜ Agrawal et al. (2019)

Agrawal, Gans & Goldfarb (2019). **[Artificial Intelligence: The Ambiguous Labor Market Impact of Automating Prediction](https://doi.org/10.1257/jep.33.2.31)**. *Journal of Economic Perspectives 33(2)*.

- **位置**：[103,143–151,1129–1151](../../paper/ai_labor.tex#L103) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：区分可被自动化的预测和与预测互补的判断，解释为什么同一种 AI 有时节省人工，有时提高人工价值。
- **证据边界**：技术分类不等于实证上分别识别 A、B；不能由“自动化预测”推断净减员。

<a id="r059"></a>

#### R059 · B · 组织互补·事实 ｜ Bresnahan et al. (2002)

Bresnahan, Brynjolfsson & Hitt (2002). **[Information Technology, Workplace Organization, and the Demand for Skilled Labor: Firm-Level Evidence](https://doi.org/10.1162/003355302753399526)**. *The Quarterly Journal of Economics 117(1)*.

- **位置**：[143–164,1129–1151](../../paper/ai_labor.tex#L143-L164) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：企业信息技术、组织调整和技能需求的互补关系为附录同时改变生产率和投入组合提供动机。
- **证据边界**：历史 IT 投资不是按次购买的生成式 AI，组织重构本身也可能有滞后。

<a id="r060"></a>

#### R060 · B · 例行任务与升级·理论 ｜ Garicano (2000)

Garicano (2000). **[Hierarchies and the Organization of Knowledge in Production](https://doi.org/10.1086/317671)**. *Journal of Political Economy 108(5)*.

- **位置**：[143–151,289–314](../../paper/ai_labor.tex#L143-L151) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：按问题难度和知识划分一线处理与专家升级，为把可独立交付的例行问题界定为生产单元提供理论依据。
- **证据边界**：专家处理的剩余问题可能更难。平均人工服务时间增加未必说明同一任务的劳动需求增加。

<a id="r061"></a>

#### R061 · C · 资本价格·类比 ｜ Karabarbounis & Neiman (2014)

Karabarbounis & Neiman (2014). **[The Global Decline of the Labor Share](https://doi.org/10.1093/qje/qjt032)**. *The Quarterly Journal of Economics 129(1)*.

- **位置**：[151,199–223,578–580](../../paper/ai_labor.tex#L151) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：用投资品相对价格下降解释劳动份额变化，可以引出“相对价格冲击如何改变投入份额”这一更早的问题。
- **证据边界**：劳动收入份额、总人时和留任者工时可能异向；该文不是对本稿价格阈值的估计。

<a id="r062"></a>

#### R062 · C · 必要任务·理论基础 ｜ Kremer (1993)

Kremer (1993). **[The O-Ring Theory of Economic Development](https://doi.org/10.2307/2118400)**. *The Quarterly Journal of Economics 108(3)*.

- **位置**：[151–164,956–993](../../paper/ai_labor.tex#L151-L164) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：O-ring 生产把某一环节失误的损失传给全流程。可用于界定何种生产单元不适合假设两种投入各自都能单独生产。
- **证据边界**：是互补性基准，不是对企业 AI 投入的实证研究。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section4"></a>

### 04　自动化、销量扩张与任务重组

<a id="r063"></a>

#### R063 · A · 替代、新任务·框架 ｜ Acemoglu & Restrepo (2019)

Acemoglu & Restrepo (2019). **[Automation and New Tasks: How Technology Displaces and Reinstates Labor](https://doi.org/10.1257/jep.33.2.3)**. *Journal of Economic Perspectives 33(2)*.

- **位置**：[103,143–164,792](../../paper/ai_labor.tex#L103) · 原稿已引：`AR` · 领域期刊 · Crossref 摘要。
- **引用理由**：把机器接手旧任务与人类创造新任务区分开。可以明确本文固定任务范围，只考察给定技术下的投入替代和销售扩张。
- **证据边界**：产品卖得更多与出现新的劳动密集型任务不同；本文的规模效应不宜称为新任务效应。

<a id="r064"></a>

#### R064 · A · 自动化边界·理论 ｜ Acemoglu & Restrepo (2018)

Acemoglu & Restrepo (2018). **[The Race between Man and Machine: Implications of Technology for Growth, Factor Shares, and Employment](https://doi.org/10.1257/aer.20160696)**. *American Economic Review 108(6)*.

- **位置**：[103,151–164,800](../../paper/ai_labor.tex#L103) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：让机器和劳动可执行的任务集合内生变化。适合说明为什么即使短期企业净省工，长期就业也未必按照同一方向变化。
- **证据边界**：本稿固定可行技术、永久降低一个服务价格，没有内生技术创新路径。

<a id="r065"></a>

#### R065 · A · 降价与规模·反向事实 ｜ Adachi et al. (2024)

Adachi, Kawaguchi & Saito (2024). **[Robots and Employment: Evidence from Japan, 1978–2017](https://doi.org/10.1086/723205)**. *Journal of Labor Economics 42(2)*.

- **位置**：[103,199–223,416–432](../../paper/ai_labor.tex#L103) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：日本数据按机器人用途识别价格变化，降价通过生产率和生产规模扩张增加就业。是引出“替代必须超过销售扩张”最直接的反向案例之一。
- **证据边界**：行业就业上升既没有否定给定销量的替代，也不识别留任者工时或本稿的参数。

<a id="r066"></a>

#### R066 · A · 采用选择与销量·事实 ｜ Koch et al. (2021)

Koch, Manuylov & Smolka (2021). **[Robots and Firms](https://doi.org/10.1093/ej/ueab009)**. *The Economic Journal 131(638)*.

- **位置**：[103,416–432,786–798](../../paper/ai_labor.tex#L103) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：西班牙面板显示，采用机器人前生产率较高的企业更可能采用，采用后产出明显扩张。提示实证同时看采用前状态、销售与用工。
- **证据边界**：采用企业与未采用企业的简单差异不能识别外生降价；也要考虑竞争对手的市场份额损失。

<a id="r067"></a>

#### R067 · A · 产品创新·竞争解释 ｜ Babina et al. (2024)

Babina, Fedyk, He & Hodson (2024). **[Artificial intelligence, firm growth, and product innovation](https://doi.org/10.1016/j.jfineco.2023.103745)**. *Journal of Financial Economics 151*.

- **位置**：[103,416–432,792](../../paper/ai_labor.tex#L103) · 新增候选 · 金融三刊 · UTD24 · OpenAlex 摘要。
- **引用理由**：企业 AI 投资与产品创新、销售和就业增长相联系。可用来说明引入新品会改变需求条件，使销量增长不再仅来自边际成本下降。
- **证据边界**：人力资本构造的 AI 投资指标不是服务流价格。不能用销售扩大单独排除需求冲击。

<a id="r068"></a>

#### R068 · A · 老员工与新进入者·事实 ｜ Dauth et al. (2021)

Dauth, Findeisen, Suedekum & Woessner (2021). **[The Adjustment of Labor Markets to Robots](https://doi.org/10.1093/jeea/jvab012)**. *Journal of the European Economic Association 19(6)*.

- **位置**：[392–414,792–800](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：德国雇主雇员记录显示，原厂员工可转任新任务，冲击更多由新进入者承担。可为跟踪同一员工及分解招聘端提供依据。
- **证据边界**：转岗留任不等于生产单元不变；也不能据此断言留任者工时减少。

<a id="r069"></a>

#### R069 · B · 厂内与厂外·事实 ｜ Acemoglu et al. (2023)

Acemoglu, Koster & Ozgen (2023). **[Robots and Workers: Evidence from the Netherlands](https://www.nber.org/papers/w31009)**. *NBER Working Paper 31009*.

- **位置**：[392–432,788–800](../../paper/ai_labor.tex#L392-L432) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：荷兰采用企业的增加值和总工时可上升，同时同行竞争者和直接受影响的工人境况恶化。用于解释为什么同一项技术有多种统计结果。
- **证据边界**：企业总工时不能代替受影响者的平均工时。要把人员构成变化从工时变化中剔除。

<a id="r070"></a>

#### R070 · B · 本地劳动力市场·事实 ｜ Acemoglu & Restrepo (2020)

Acemoglu & Restrepo (2020). **[Robots and Jobs: Evidence from US Labor Markets](https://doi.org/10.1086/705716)**. *Journal of Political Economy 128(6)*.

- **位置**：[103,800–802](../../paper/ai_labor.tex#L103) · 新增候选 · 经济学五刊 · Topsight 摘要。
- **引用理由**：美国通勤区机器人暴露与就业和工资下降相关。与企业扩张证据并列，划清直接雇主与本地总体的分析单位。
- **证据边界**：通勤区结果包含跨企业溢出与行业重配，不能拿来校准企业的辞退边界。

<a id="r071"></a>

#### R071 · B · 产出价格与生产率·事实 ｜ Graetz & Michaels (2018)

Graetz & Michaels (2018). **[Robots at Work](https://doi.org/10.1162/rest_a_00754)**. *Review of Economics and Statistics 100(5)*.

- **位置**：[103,416–432](../../paper/ai_labor.tex#L103) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：跨国行业数据把机器人使用与生产率提高、产出价格下降联系起来。用于说明为什么销售渠道需要价格与实物数量共同验证。
- **证据边界**：行业就业总量变化不显著仍可伴随技能结构变化；该证据没有给出本稿的需求曲线。

<a id="r072"></a>

#### R072 · B · 岗位构成·事实 ｜ Dixon et al. (2021)

Dixon, Hong & Wu (2021). **[The Robot Revolution: Managerial and Employment Consequences for Firms](https://doi.org/10.1287/mnsc.2020.3812)**. *Management Science 67(9)*.

- **位置**：[119,792–798](../../paper/ai_labor.tex#L119) · 新增候选 · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：机器人投资与企业总人数增加、管理人员减少同时出现。可以解释为何要在同类岗位群里测人均工时，并单列管理层变化。
- **证据边界**：不同人员组的绝对变化方向可能不同。合并后的均值不能检验共同排班模型。

<a id="r073"></a>

#### R073 · B · 任务划分·基础 ｜ Autor et al. (2003)

Autor, Levy & Murnane (2003). **[The Skill Content of Recent Technological Change: An Empirical Exploration](https://doi.org/10.1162/003355303322552801)**. *The Quarterly Journal of Economics 118(4)*.

- **位置**：[103,119,143–151](../../paper/ai_labor.tex#L103) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：按常规性和工作内容区分计算机可替代与可增强的任务。可用于设计把同类任务归入同一生产单元的规则。
- **证据边界**：早期计算机的常规任务边界不等同于生成式 AI 的能力边界。

<a id="r074"></a>

#### R074 · B · 新工作·测量 ｜ Autor et al. (2024)

Autor, Chin, Salomons & Seegmiller (2024). **[New Frontiers: The Origins and Content of New Work, 1940–2018](https://doi.org/10.1093/qje/qjae008)**. *The Quarterly Journal of Economics 139(3)*.

- **位置**：[103,792–800](../../paper/ai_labor.tex#L103) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：新职业名称与技术创新的长期匹配提供了区别新工作与既有岗位补员的方法。可用于界定长窗口里哪些招聘超出模型。
- **证据边界**：新岗位名称未必代表净增人数；长期职业产生也不是当期对原岗位的招聘控制。

<a id="r075"></a>

#### R075 · B · 群体差异·事实 ｜ Acemoglu & Restrepo (2022)

Acemoglu & Restrepo (2022). **[Tasks, Automation, and the Rise in U.S. Wage Inequality](https://doi.org/10.3982/ecta19815)**. *Econometrica 90(5)*.

- **位置**：[119,151,800](../../paper/ai_labor.tex#L119) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：不同群体在被自动化任务上的专门化不同，工资损失也不同。可用于解释为何实证应按冲击前工作内容而非事后工资分组。
- **证据边界**：本文同质劳动、既定工资表的结果不包括一般均衡工资分配。

<a id="r076"></a>

#### R076 · B · 租金与选择·理论 ｜ Acemoglu & Restrepo (2026)

Acemoglu & Restrepo (2026). **[Automation and Rent Dissipation: Implications for Wages, Inequality, and Productivity](https://doi.org/10.1093/qje/qjag006)**. *The Quarterly Journal of Economics 141(2)*.

- **位置**：[123,164,800](../../paper/ai_labor.tex#L123) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：自动化可能优先瞄准工资超过外部机会较多的任务。用于说明高薪岗位率先自动化还有劳动租金渠道。
- **证据边界**：租金不等于加班的边际成本；租金消散机制不能证明本文净替代随负荷上升。

<a id="r077"></a>

#### R077 · B · 任务外购·理论类比 ｜ Grossman & Rossi-Hansberg (2008)

Grossman & Rossi-Hansberg (2008). **[Trading Tasks: A Simple Theory of Offshoring](https://doi.org/10.1257/aer.98.5.1978)**. *American Economic Review 98(5)*.

- **位置**：[103,143,199–223](../../paper/ai_labor.tex#L103) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：任务离岸成本下降有类似生产率上升的效果，可能使原本最易被替代的要素受益。可作按次外购任务的经济学类比。
- **证据边界**：外包涉及跨国要素价格，本文没有这些均衡反馈。

<a id="r078"></a>

#### R078 · C · 市场份额·理论对照 ｜ Melitz (2003)

Melitz (2003). **[The Impact of Trade on Intra-Industry Reallocations and Aggregate Industry Productivity](https://doi.org/10.1111/1468-0262.00467)**. *Econometrica 71(6)*.

- **位置**：[136–143,416–432](../../paper/ai_labor.tex#L136-L143) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：在恒定替代偏好下，异质企业会因竞争和选择发生市场份额重配。用于说明给定企业需求时忽略了哪些反应。
- **证据边界**：企业面对的需求弹性不能从该文直接取值；本文没有自由进入和退出。

<a id="r079"></a>

#### R079 · C · 裁员外部性·政策对照 ｜ Hemenway Falk & Tsoukalas (2026)

Hemenway Falk & Tsoukalas (2026). **[The AI Layoff Trap](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6448898)**. *SSRN 6448898*.

- **位置**：[109,435–485,800](../../paper/ai_labor.tex#L109) · 新增候选 · SSRN 工作论文 · SSRN 登记摘要。
- **引用理由**：企业裁员会削弱其他企业需求的模型可解释为什么社会规划者与单家企业对保岗的评价不同。
- **证据边界**：该文有总需求反馈。本文的承诺成本是企业利润差，不能读成社会最优的补贴或自动化税。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section5"></a>

### 05　人员调整成本、离职与补员

<a id="r080"></a>

#### R080 · A · 基准模型·理论 ｜ Bentolila & Bertola (1990)

Bentolila & Bertola (1990). **[Firing Costs and Labour Demand: How Bad is Eurosclerosis?](https://doi.org/10.2307/2298020)**. *Review of Economic Studies 57(3)*.

- **位置**：[83,136,174–184,254–282,394,1152](../../paper/ai_labor.tex#L83) · 原稿已引：`BB` · 经济学五刊 · Topsight 摘要。
- **引用理由**：弹性需求、随机状态、自然离职、按人招聘和辞退成本以及双边调整规则可直接追溯到 BB。引出本文新增的排班和即时 AI 采购选择。
- **证据边界**：原模型没有本文的工时反转。闲置时只剩 k，故有限辞退边界条件要重新写成 (r+δ)F<k。

<a id="r081"></a>

#### R081 · A · 目标缺口·估计 ｜ Caballero et al. (1997)

Caballero, Engel & Haltiwanger (1997). **[Aggregate Employment Dynamics: Building from Microeconomic Evidence](https://www.nber.org/papers/w5042)**. *American Economic Review 87(1), 115–137*.

- **位置**：[101,231–252,392–414,786–798](../../paper/ai_labor.tex#L101) · 新增候选 · 经济学五刊 · NBER 摘要及发表记录。
- **引用理由**：用厂级就业人数与人均工时的短期替代来构造实际和目标就业缺口。可用于解释为什么采用前工时有助于判断一家企业离调整边界有多远。
- **证据边界**：采用改变了工时与用工缺口的映射。不能把采用前的回归系数直接沿用到采用后。
- **版本**：链接指向 NBER 的 Published Versions，书目按 AER 版。

<a id="r082"></a>

#### R082 · A · 比例成本·事实 ｜ Anderson (1993)

Anderson (1993). **[Linear Adjustment Costs and Seasonal Labor Demand: Evidence from Retail Trade Firms](https://doi.org/10.2307/2118458)**. *The Quarterly Journal of Economics 108(4)*.

- **位置**：[180,392–414,1101–1128](../../paper/ai_labor.tex#L180) · 新增候选 · 经济学五刊 · Topsight 摘要。
- **引用理由**：零售企业的失业保险制度带来按单位计的调整成本，并削弱就业对季节性需求的反应。适合为选择比例成本而非只设整批固定成本提供依据。
- **证据边界**：对应特定制度中的边际调整成本，不能证明每次招聘和裁员总成本都严格线性。

<a id="r083"></a>

#### R083 · A · 自然流失·理论 ｜ Booth et al. (2002)

Booth, Chen & Zoega (2002). **[Hiring and Firing: A Tale of Two Thresholds](https://doi.org/10.1086/338217)**. *Journal of Labor Economics 20(2)*.

- **位置**：[178–184,254–282,394](../../paper/ai_labor.tex#L178-L184) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：分析正的招聘、解雇成本下，离职率怎样改变雇佣和解雇决策。可说明 δ 是影响两个阈值的经济参数，不仅是人数的机械衰减率。
- **证据边界**：其离职效应依赖两种调整成本的比值，不能直接推出本稿降价时边界的排序。

<a id="r084"></a>

#### R084 · A · 替补招聘·机制 ｜ Mercan & Schoefer (2020)

Mercan & Schoefer (2020). **[Jobs and Matches: Quits, Replacement Hiring, and Vacancy Chains](https://doi.org/10.1257/aeri.20190023)**. *American Economic Review: Insights 2(1)*.

- **位置**：[178–180,392–414,792](../../paper/ai_labor.tex#L178-L180) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：把空缺中的补缺与新增区分开，并追踪离职引发的空缺链。直接支持报告“少补离职者”而非只报净就业变化。
- **证据边界**：一次离职未必触发一次补员。本模型区间内部可以完全不补，现实中的匹配链更复杂。

<a id="r085"></a>

#### R085 · A · 整批调整·反例 ｜ Hamermesh (1989)

Hamermesh (1989). **[Labor Demand and the Structure of Adjustment Costs](https://www.nber.org/papers/w2572)**. *American Economic Review 79(4), 674–689*.

- **位置**：[180,254–282,786–798](../../paper/ai_labor.tex#L180) · 新增候选 · 经济学五刊 · NBER 摘要及发表记录。
- **引用理由**：厂级月度数据中，需求小幅变化时可能不动人员，较大变化后一次跳调。可用来比较固定启动成本与本文按人调整至最近边界的区别。
- **证据边界**：都能生成一段不调整期；观察到停顿不能单独证明线性成本。这里引用 AER 期刊版。
- **版本**：链接指向 NBER 的 Published Versions，书目按 AER 版。

<a id="r086"></a>

#### R086 · A · 成本测量·事实 ｜ Dibiasi et al. (2025)

Dibiasi, Mikosch & Sarferaz (2025). **[Uncertainty Shocks, Adjustment Costs, and Firm Beliefs: Evidence from a Representative Survey](https://doi.org/10.1257/mac.20220318)**. *American Economic Journal: Macroeconomics 17(3)*.

- **位置**：[180–184,550–580,737–784](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：代表性调查直接询问多类劳动和资本调整成本，显示行业和投入类型之间差异明显。适合解释为什么要分别改变 H、F 和不确定性。
- **证据边界**：调查中的成本定义、时间单位和工人类型需要转换。不能把平均数直接当作标准周工资倍数。

<a id="r087"></a>

#### R087 · B · 熟练工招聘·测量 ｜ Blatter et al. (2012)

Blatter, Muehlemann & Schenker (2012). **[The costs of hiring skilled workers](https://doi.org/10.1016/j.euroecorev.2011.08.001)**. *European Economic Review 56(1)*.

- **位置**：[121,180,554–580](../../paper/ai_labor.tex#L121) · 新增候选 · 领域期刊 · [RePEc 摘要](https://ideas.repec.org/a/eee/eecrev/v56y2012i1p20-35.html)。
- **引用理由**：瑞士企业调查把招聘和适应期支出都算入成本。按企业规模分组，平均招聘成本相当于 10 至 17 周工资，可给 H 提供量级参照。
- **证据边界**：边际成本随招聘人数上升。该文支持填补空缺有成本，不能用来证明每多招一人的成本恒定，也不能直接移植到其他国家和岗位。

<a id="r088"></a>

#### R088 · B · 招聘流程·事实 ｜ Barron et al. (1985)

Barron, Bishop & Dunkelberg (1985). **[Employer Search: The Interviewing and Hiring of New Employees](https://doi.org/10.2307/1928433)**. *Review of Economics and Statistics 67(1)*.

- **位置**：[121,180](../../paper/ai_labor.tex#L121) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：雇主筛选、面试和录用会占用管理者时间。可在解释 H 的构成时加入这一项，而不只计算外付中介费。
- **证据边界**：搜寻持续时间与货币成本是两种摩擦；本文对招聘收费，但允许立即完成。

<a id="r089"></a>

#### R089 · B · 异质解雇成本·反例 ｜ Pfann (2006)

Pfann (2006). **[Downsizing and Heterogeneous Firing Costs](https://doi.org/10.1162/rest.2006.88.1.158)**. *Review of Economics and Statistics 88(1)*.

- **位置**：[180,360–382,788–798](../../paper/ai_labor.tex#L180) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：结合荷兰企业大规模重组，允许员工生产率和辞退成本不同。可用于说明为什么需要识别留任者构成而不能只看平均数。
- **证据边界**：破产重组不代表日常小幅调整；它挑战统一 F，不能当作统一 F 的估值。

<a id="r090"></a>

#### R090 · B · 监管与调整·事实 ｜ Adhvaryu et al. (2013)

Adhvaryu, Chari & Sharma (2013). **[Firing Costs and Flexibility: Evidence from Firms' Employment Responses to Shocks in India](https://doi.org/10.1162/rest_a_00305)**. *Review of Economics and Statistics 95(3)*.

- **位置**：[180,416–432,1101–1128](../../paper/ai_labor.tex#L180) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：利用印度降雨诱发的本地需求变化研究解雇限制如何改变企业用工反应。可作为用外生订单波动验证调整摩擦的先例。
- **证据边界**：制度差异不是单一现金遣散费；其需求冲击也不同于本文永久投入降价。

<a id="r091"></a>

#### R091 · B · 不调整时长·事实 ｜ Varejão & Portugal (2007)

Varejão & Portugal (2007). **[Employment Dynamics and the Structure of Labor Adjustment Costs](https://doi.org/10.1086/509825)**. *Journal of Labor Economics 25(1)*.

- **位置**：[180,254–282,392–414](../../paper/ai_labor.tex#L180) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：调整概率随上次调整以来的时间和员工合同结构而异。建议检查采用后不调整期的长度和调整幅度。
- **证据边界**：持续时间相关性不唯一指向某种成本函数，也可能反映未观测的需求状态。

<a id="r092"></a>

#### R092 · B · 多投入动态需求·方法 ｜ Shapiro (1986)

Shapiro (1986). **[The Dynamic Demand for Capital and Labor](https://doi.org/10.2307/1885695)**. *The Quarterly Journal of Economics 101(3)*.

- **位置**：[101,143–145,174–182](../../paper/ai_labor.tex#L101) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：动态要素需求允许资本和劳动不同步调整。可用来交代把 AI 服务当成即时可变、人员当成缓慢调整的投入这一取舍。
- **证据边界**：联合动态模型允许其他摩擦，不为 AI 采购无安装成本提供直接证据。

<a id="r093"></a>

#### R093 · B · 临时工替代·事实 ｜ Autor (2003)

Autor (2003). **[Outsourcing at Will: The Contribution of Unjust Dismissal Doctrine to the Growth of Employment Outsourcing](https://doi.org/10.1086/344122)**. *Journal of Labor Economics 21(1)*.

- **位置**：[101,143–145,180](../../paper/ai_labor.tex#L101) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：解雇保护推动企业将部分用工转向外包。可类比永久雇佣变贵时，企业增加灵活投入的可能性。
- **证据边界**：外包劳动也涉及雇主和合同，不能将估计的外包反应原样移作 AI 弹性。

<a id="r094"></a>

#### R094 · B · 临时用工合同·理论 ｜ Milner & Pinker (2001)

Milner & Pinker (2001). **[Contingent Labor Contracting Under Demand and Supply Uncertainty](https://doi.org/10.1287/mnsc.47.8.1046.10233)**. *Management Science 47(8)*.

- **位置**：[101,143–145,231–252](../../paper/ai_labor.tex#L101) · 新增候选 · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：在不确定需求与临时劳动力供给下，常设人力和可调用合同联合决定。可用于说明即时服务的可得性为什么重要。
- **证据边界**：临时工供给可能不足。这里没有 AI 配额或预约，故其合同结论不能直接转用。

<a id="r095"></a>

#### R095 · B · 空缺与实际入职·测量 ｜ Davis et al. (2013)

Davis, Faberman & Haltiwanger (2013). **[The Establishment-Level Behavior of Vacancies and Hiring](https://doi.org/10.1093/qje/qjt002)**. *The Quarterly Journal of Economics 128(2)*.

- **位置**：[392–414,792](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：经营单位不仅能改变空缺数，也能改变每个空缺的招募力度。可用来论证招聘广告须与实际入职和填补率配套。
- **证据边界**：少发布空缺不能单独证明当期入职同比减少，更不能证明发生解雇。

<a id="r096"></a>

#### R096 · B · 工人流量·测量 ｜ Davis et al. (2012)

Davis, Faberman & Haltiwanger (2012). **[Labor market flows in the cross section and over time](https://doi.org/10.1016/j.jmoneco.2011.10.001)**. *Journal of Monetary Economics 59(1)*.

- **位置**：[178–180,392–414,792](../../paper/ai_labor.tex#L178-L180) · 新增候选 · 领域期刊 · [RePEc 摘要](https://ideas.repec.org/a/eee/moneco/v59y2012i1p1-18.html)。
- **引用理由**：入职、主动离职和解雇与经营单位的就业增长率都呈非线性关系。建议按采用 AI 前的扩张或收缩状态分别报告三类流量。
- **证据边界**：现实离职率会随状态变化。固定 δ 适合作为分解基准，不是经验恒等式。

<a id="r097"></a>

#### R097 · B · 岗位总流量·测量 ｜ Davis & Haltiwanger (1992)

Davis & Haltiwanger (1992). **[Gross Job Creation, Gross Job Destruction, and Employment Reallocation](https://doi.org/10.2307/2118365)**. *The Quarterly Journal of Economics 107(3)*.

- **位置**：[392–414,788–800](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：把岗位创造与消失分开，解释为何净就业几乎不变也能伴随大规模调整。适合在讨论后续调整量之前引用。
- **证据边界**：岗位创造、消失按经营单位净变化构造，与个人的入职、辞退流量不同。

<a id="r098"></a>

#### R098 · B · 离职内生·反例 ｜ Liu et al. (2026)

Liu, KC, Staats & Fundora (2026). **[Frontiers in Operations: Operational Overload: The Impact of Workload on High-Skilled Workforce Attrition](https://doi.org/10.1287/msom.2025.0037)**. *Manufacturing & Service Operations Management 28(5)*.

- **位置**：[119,178–180,788–798](../../paper/ai_labor.tex#L119) · 新增候选 · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：重症护理排班显示，当班责任和累积负荷与主动离职的关系不同，后者可呈 U 形。可提出检验：高负荷留任者是否更容易随后离职。
- **证据边界**：单一医疗系统的相关性不能给全体工人 δ 的导数定号。

<a id="r099"></a>

#### R099 · B · 就业保护·理论 ｜ Bertola (1990)

Bertola (1990). **[Job security, employment and wages](https://doi.org/10.1016/0014-2921%2890%2990066-8)**. *European Economic Review 34(4)*.

- **位置**：[180–184,1101–1128](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 领域期刊 · 书目核对 · 待复核原文。
- **引用理由**：若讨论就业保护下工资与用工如何共同调整，优先回查这篇理论文献。可借此说明为什么本稿改变 F 时要明确工资合同保持不变。
- **证据边界**：目前只核到发表记录。本文只改变企业成本，不建立工资谈判均衡；具体比较静态应核对原文后再引。

<a id="r100"></a>

#### R100 · B · 岗位周转与福利·对照 ｜ Hopenhayn & Rogerson (1993)

Hopenhayn & Rogerson (1993). **[Job Turnover and Policy Evaluation: A General Equilibrium Analysis](https://doi.org/10.1086/261909)**. *Journal of Political Economy 101(5)*.

- **位置**：[180,435–485,800](../../paper/ai_labor.tex#L180) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：在企业进入退出和资源重配中评价劳动调整政策。可作为从单家企业保岗成本走向社会评价还需哪些机制的说明。
- **证据边界**：单家企业利润损失不包含劳动力移向其他企业的收益。

<a id="r101"></a>

#### R101 · B · 囤工·竞争解释 ｜ Burnside et al. (1993)

Burnside, Eichenbaum & Rebelo (1993). **[Labor Hoarding and the Business Cycle](https://doi.org/10.1086/261875)**. *Journal of Political Economy 101(2)*.

- **位置**：[184,416–432,435–474](../../paper/ai_labor.tex#L184) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：需求暂时偏弱时，企业可保留人员并降低使用强度。与采用后“缩时不裁员”的现象对照，说明必须区分暂时性冲击和永久技术变化。
- **证据边界**：本稿通过工时与灵活投入调节，而囤工研究也可能通过不可观测的努力调节。

<a id="r102"></a>

#### R102 · B · 前瞻用工·理论 ｜ Sargent (1978)

Sargent (1978). **[Estimation of Dynamic Labor Demand Schedules under Rational Expectations](https://doi.org/10.1086/260726)**. *Journal of Political Economy 86(6)*.

- **位置**：[136–143,174–184,254–282](../../paper/ai_labor.tex#L136-L143) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：理性预期的动态劳动需求把当前选择与未来需求路径联系起来。可用于解释为何相同当期工时不必对应相同的人数调整。
- **证据边界**：动态需求的一般先例，不能替代本文比例调整成本的自由边界推导。

<a id="r103"></a>

#### R103 · C · 灵活资源·理论 ｜ Van Mieghem (1998)

Van Mieghem (1998). **[Investment Strategies for Flexible Resources](https://doi.org/10.1287/mnsc.44.8.1071)**. *Management Science 44(8)*.

- **位置**：[101,143–151](../../paper/ai_labor.tex#L101) · 新增候选 · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：研究不确定需求下为多用途资源付费的价值。可作为在不同状态调整投入组合的运营管理背景。
- **证据边界**：可跨用途的容量投资与随时按次购买是不同的灵活性。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section6"></a>

### 06　动态决策、期权与比较静态

<a id="r104"></a>

#### R104 · A · 有成本的可逆性·理论 ｜ Abel & Eberly (1996)

Abel & Eberly (1996). **[Optimal Investment with Costly Reversibility](https://doi.org/10.2307/2297794)**. *Review of Economic Studies 63(4)*.

- **位置**：[174–184,254–282,816–864](../../paper/ai_labor.tex#L174-L184) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：买入与卖出价格不同产生投资与撤资两条界线。适合说明为什么边际岗位价值在内部浮动，触碰干预值才改变存量。
- **证据边界**：资本买卖的边界不等于招聘与解雇的工时阈值。后者需把最优工时和 AI 代入边际利润再求。

<a id="r105"></a>

#### R105 · A · 不确定性与等待·理论和事实 ｜ Bloom (2009)

Bloom (2009). **[The Impact of Uncertainty Shocks](https://doi.org/10.3982/ecta6248)**. *Econometrica 77(3)*.

- **位置**：[136,254–282,394,1152](../../paper/ai_labor.tex#L136) · 新增候选 · 经济学五刊 · Topsight 摘要。
- **引用理由**：企业在有调整摩擦时会因不确定性而推迟招聘与投资。可解释当期排班相同的企业为何对未来的人员选择不同。
- **证据边界**：不确定性冲击改变未来分布，不是投入降价。也不能由区间变宽单独推出总调整量下降。

<a id="r106"></a>

#### R106 · A · 排序·方法 ｜ Topkis (1978)

Topkis (1978). **[Minimizing a Submodular Function on a Lattice](https://doi.org/10.1287/opre.26.2.305)**. *Operations Research 26(2)*.

- **位置**：[485–509,996–1028](../../paper/ai_labor.tex#L485-L509) · 原稿已引：`Topkis` · 管理与运作 · UTD24 · Crossref 摘要。
- **引用理由**：解释证明中为什么要构造两条人员路径逐点的最大值与最小值，以比较维持下限的边际损失。
- **证据边界**：原理给出排序思路。本稿须另证拼接路径可行、调整成本可比，且保岗下限不是禁止一切解雇。

<a id="r107"></a>

#### R107 · A · 调整成本与单调性·方法 ｜ Dekel et al. (2025)

Dekel, Quah & Sinander (2025). **[Comparative Statics With Adjustment Costs and the Le Chatelier Principle](https://doi.org/10.3982/ecta22841)**. *Econometrica 93(2)*.

- **位置**：[317–358,485–509,996–1028](../../paper/ai_labor.tex#L317-L358) · 原稿已引：`DQS` · 经济学五刊 · Crossref 摘要。
- **引用理由**：研究调整成本下哪些单调比较静态仍成立。用于界定本文比较“延长整条路径限制的增量损失”与通常比较最优行动的差异。
- **证据边界**：普通单调性不能给出两条界线各自的严格导数排序，也不自动证明承诺损失的增量排序。

<a id="r108"></a>

#### R108 · B · 迟滞·理论 ｜ Dixit (1989)

Dixit (1989). **[Entry and Exit Decisions under Uncertainty](https://doi.org/10.1086/261619)**. *Journal of Political Economy 97(3)*.

- **位置**：[176–184,254–282](../../paper/ai_labor.tex#L176-L184) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：进入与退出各有成本时，即使当前状态相同，历史决策不同也会带来不同动作。适合解释岗位调整为何不发生在单一收支相抵点。
- **证据边界**：企业进入退出是离散选择；本文连续调整并且可以部分缩编。

<a id="r109"></a>

#### R109 · B · 冲击响应·类比 ｜ Bloom et al. (2007)

Bloom, Bond & Van Reenen (2007). **[Uncertainty and Investment Dynamics](https://doi.org/10.1111/j.1467-937x.2007.00426.x)**. *Review of Economic Studies 74(2)*.

- **位置**：[254–282,416–432,1152](../../paper/ai_labor.tex#L254-L282) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：不确定性较大时，企业投资对需求的短期反应较弱。可为按环境分组、区分当期响应和后续调整的设计提供先例。
- **证据边界**：研究对象是资本。不能直接移用其估计来给招聘反应或需求波动率赋值。

<a id="r110"></a>

#### R110 · B · 单交叉·方法 ｜ Milgrom & Shannon (1994)

Milgrom & Shannon (1994). **[Monotone Comparative Statics](https://doi.org/10.2307/2951479)**. *Econometrica 62(1)*.

- **位置**：[289–321,485–509](../../paper/ai_labor.tex#L289-L321) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：为解释边际收益排序、最优选择单调性及两者所需条件提供标准语言。适合证明后的方法说明。
- **证据边界**：只有满足相应序条件才能援引；本文还要给出严格性和边界移动的幅度。

<a id="r111"></a>

#### R111 · B · 包络·方法 ｜ Milgrom & Segal (2002)

Milgrom & Segal (2002). **[Envelope Theorems for Arbitrary Choice Sets](https://doi.org/10.1111/1468-0262.00296)**. *Econometrica 70(2)*.

- **位置**：[231–252,816–834,996–1028](../../paper/ai_labor.tex#L231-L252) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：需要解释最优化后的利润如何对状态或投入价格求边际变化时，可交代包络结论对选择集合和可微性的要求。
- **证据边界**：静态包络不能替代随机控制验证，也不能在未证明正则性时跨越调整点求导。

<a id="r112"></a>

#### R112 · B · 扩张与收缩期权·理论 ｜ Abel et al. (1996)

Abel, Dixit, Eberly & Pindyck (1996). **[Options, the Value of Capital, and Investment](https://doi.org/10.2307/2946671)**. *The Quarterly Journal of Economics 111(3)*.

- **位置**：[174–184,254–282,439–474](../../paper/ai_labor.tex#L174-L184) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：分别分析未来增加和减少资本投入的选择权。适合解释为什么冻结全部人事变动通常比只要求人数不低于下限更贵。
- **证据边界**：这里只提供期权价值的直觉；两种保岗协议的正式不等式来自本稿可行集的包含关系。

<a id="r113"></a>

#### R113 · C · 不确定性下排序·方法 ｜ Athey (2002)

Athey (2002). **[Monotone Comparative Statics under Uncertainty](https://doi.org/10.1162/003355302753399481)**. *The Quarterly Journal of Economics 117(1)*.

- **位置**：[485–509,996–1028](../../paper/ai_labor.tex#L485-L509) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：若推广到不同需求分布，讨论何种单交叉性在取期望后仍保留。
- **证据边界**：本文耦合同一冲击路径进行比较，不必为了现有证明额外假定分布之间有似然比排序。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section7"></a>

### 07　缩时保岗、承诺与就业保险

<a id="r114"></a>

#### R114 · A · 缩时保岗·事实 ｜ Giupponi & Landais (2023)

Giupponi & Landais (2023). **[Subsidizing Labour Hoarding in Recessions: The Employment and Welfare Effects of Short-time Work](https://doi.org/10.1093/restud/rdac069)**. *Review of Economic Studies 90(4)*.

- **位置**：[109,416–437,474–509,691](../../paper/ai_labor.tex#L109) · 原稿已引：`GL` · 经济学五刊 · Crossref 摘要。
- **引用理由**：意大利短工时补贴减少工时并保住一部分就业，冲击持续性影响再配置的价值。可据此从暂时订单损失过渡到永久技术变化。
- **证据边界**：补贴资格带来的实际变化不等于让一家企业自愿承诺保岗 T 年所需的最小补偿。

<a id="r115"></a>

#### R115 · A · 缩时补偿·理论 ｜ Burdett & Wright (1989)

Burdett & Wright (1989). **[Unemployment Insurance and Short-Time Compensation: The Effects on Layoffs, Hours per Worker, and Wages](https://doi.org/10.1086/261664)**. *Journal of Political Economy 97(6)*.

- **位置**：[109,435–441,655–691](../../paper/ai_labor.tex#L109) · 原稿已引：`BW` · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：研究短工时补偿和失业保险如何共同影响解雇、人均工时和工资。适合作为“减工时能否替代裁员”的理论起点。
- **证据边界**：本稿不内生保险费率和工资，保岗协议改变的是可行路径。

<a id="r116"></a>

#### R116 · A · 延迟解雇·事实 ｜ Cederlöf et al. (2025)

Cederlöf, Fredriksson, Nekoei & Seim (2025). **[Mandatory Notice of Layoff, Job Search, and Efficiency](https://doi.org/10.1093/qje/qjae029)**. *The Quarterly Journal of Economics 140(1)*.

- **位置**：[109,439–474,691](../../paper/ai_labor.tex#L109) · 原稿已引：`Notice` · 经济学五刊 · Crossref 摘要。
- **引用理由**：强制预告期让员工提前搜寻工作，同时会影响现岗位的生产。用于解释推迟调整有实际成本，且雇主与工人的评价可能不同。
- **证据边界**：预告后劳动者知道自己会离开；本稿有期限的人员下限不指定哪位员工离职，也不要求期末裁员。

<a id="r117"></a>

#### R117 · A · 期限与退出去向·事实 ｜ Brinkmann et al. (2024)

Brinkmann, Jäger, Kuhn, Saidi & Wolter (2024). **[Short-Time Work Extensions](https://www.nber.org/papers/w33112)**. *NBER Working Paper 33112 修订 2025-12*.

- **位置**：[474–509,691–735,800](../../paper/ai_labor.tex#L474-L509) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：德国短工时补贴到期后，新增的离职几乎都来自员工直接跳槽。延长补贴期限的改革也未显示能防止失业。适合讨论承诺期限、保住原岗位和避免失业的区别。
- **证据边界**：离开原雇主不等于进入失业。补贴到期和企业解除人数下限也是不同的处理。

<a id="r118"></a>

#### R118 · A · 政策额外性·事实 ｜ Cahuc et al. (2026)

Cahuc, Kramarz, Nevoux & Vieira (2026). **[The Heterogeneous Impact of Short-Time Work: From Saved Jobs to Windfall Effects](https://doi.org/10.1093/jeea/jvag052)**. *Journal of the European Economic Association 在线发表*.

- **位置**：[416–437,655–735](../../paper/ai_labor.tex#L416-L437) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：短工时计划在销售受重创企业更能保岗，但也给本来不会裁员的企业带来收益。可引出两家都打算缩到 38 小时却面临不同裁员选择的例子。
- **证据边界**：销售受损分组不是 AI 价格分组；财政每保一岗的成本与单个企业的利润损失不同。
- **版本**：已有期刊 DOI，卷期待更新。

<a id="r119"></a>

#### R119 · A · 法定缩周·事实 ｜ Carry et al. (2026)

Carry, Montialoux, Nimier-David, Roulet & Roussille (2026). **[The Effects of a Shorter Workweek on Employment, Output, and Productivity](https://www.nber.org/papers/w35917)**. *NBER Working Paper 35917 修订 2026-11*.

- **位置**：[123,655–691,737–784](../../paper/ai_labor.tex#L123) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：法国从 39 缩到 35 小时，同时减免雇主税。研究拆开两项变化，说明合并后就业不变可以掩盖相反的效果。
- **证据边界**：保持月薪的法定缩周会改变成本表；本文 38 小时是企业在给定人数下自选的排班。

<a id="r120"></a>

#### R120 · A · 公司提供就业保险·事实 ｜ Ellul et al. (2018)

Ellul, Pagano & Schivardi (2018). **[Employment and Wage Insurance within Firms: Worldwide Evidence](https://doi.org/10.1093/rfs/hhx104)**. *Review of Financial Studies 31(4)*.

- **位置**：[109,474–509,691–735](../../paper/ai_labor.tex#L109) · 新增候选 · 金融三刊 · UTD24 · OpenAlex 摘要。
- **引用理由**：跨国数据考察企业对冲击下就业和工资的保险。可在引入承诺价值前说明企业为何可能承担一段时间的用工风险。
- **证据边界**：平滑就业的历史行为不是可执行的刚性保岗协议，尤其不能等同于补足全部自然离职。

<a id="r121"></a>

#### R121 · A · 遣散费归宿·理论 ｜ Lazear (1990)

Lazear (1990). **[Job Security Provisions and Employment](https://doi.org/10.2307/2937895)**. *The Quarterly Journal of Economics 105(3)*.

- **位置**：[180–184,435–441,1101–1128](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：解雇支付如果能通过合同调整转嫁，与真正耗费资源的解雇成本有不同影响。应交代 F 是给定工资下雇主面临的净边际支出。
- **证据边界**：不能把法定补偿额机械当成社会损失，也不能忽略事前工资可调的情形。

<a id="r122"></a>

#### R122 · B · 避免或推迟·事实 ｜ Kopp & Siegenthaler (2021)

Kopp & Siegenthaler (2021). **[Short-Time Work and Unemployment in and after the Great Recession](https://doi.org/10.1093/jeea/jvab003)**. *Journal of the European Economic Association 19(4)*.

- **位置**：[392–414,474–485,800](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：瑞士对比短工时申请获准和被拒的经营单位，区分真正避免裁员与仅推迟裁员。可用于解释为什么观察期要跨过承诺到期日。
- **证据边界**：结论依赖特定审批制度和衰退背景，永久省工技术下是否补裁仍需另测。

<a id="r123"></a>

#### R123 · B · 配置损失·理论对照 ｜ Cooper et al. (2017)

Cooper, Meyer & Schott (2017). **[The Employment and Output Effects of Short-Time Work in Germany](https://www.nber.org/papers/w23688)**. *NBER Working Paper 23688*.

- **位置**：[435–437,691–735,800](../../paper/ai_labor.tex#L435-L437) · 新增候选 · NBER 工作论文 · NBER 摘要。
- **引用理由**：用德国数据估计多工人企业的搜寻模型，展示保住就业与降低市场配置效率可能并存。
- **证据边界**：本文不模拟空缺填补率或企业间流动，不能从企业估值直接推算总产出损失。

<a id="r124"></a>

#### R124 · B · 预防性储蓄·福利 ｜ Dengler et al. (2026)

Dengler, Gehrke & Zessner-Spitzenberg (2026). **[Short-Time Work and Precautionary Savings](https://doi.org/10.1093/ej/ueaf083)**. *The Economic Journal 136(675)*.

- **位置**：[691–735,800–802](../../paper/ai_labor.tex#L691-L735) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：短工时计划改变失业风险，也可能改变家庭预防性储蓄和总需求。适合说明为什么私人保岗成本不是充分的福利指标。
- **证据边界**：这条家庭反馈在给定产品需求的模型中被排除。

<a id="r125"></a>

#### R125 · B · 标准与实际工时·事实 ｜ Hunt (1999)

Hunt (1999). **[Has Work-Sharing Worked in Germany?](https://doi.org/10.1162/003355399555963)**. *The Quarterly Journal of Economics 114(1)*.

- **位置**：[119–132,655–691](../../paper/ai_labor.tex#L119-L132) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：德国集体协议的缩时经验可用于讨论，合同标准工时变化如何传到真实工时、工资和就业。
- **证据边界**：集体谈判常同时改变报酬；不能把制度前后之差视为沿固定 C 移动。

<a id="r126"></a>

#### R126 · B · 法定减时·事实 ｜ Crépon & Kramarz (2002)

Crépon & Kramarz (2002). **[Employed 40 Hours or Not Employed 39: Lessons from the 1982 Mandatory Reduction of the Workweek](https://doi.org/10.1086/342807)**. *Journal of Political Economy 110(6)*.

- **位置**：[123,655–691,788](../../paper/ai_labor.tex#L123) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：法国 1982 年改革使原先不同工时的工人受影响不同。可为按冲击前工时分组、跟踪当事人的就业去向提供设计先例。
- **证据边界**：该政策改变工资与工作时限，和 AI 改变投入选择的经济实验不同。

<a id="r127"></a>

#### R127 · B · 缩周对照组·识别 ｜ Chemin & Wasmer (2009)

Chemin & Wasmer (2009). **[Using Alsace‐Moselle Local Laws to Build a Difference‐in‐Differences Estimation Strategy of the Employment Effects of the 35‐Hour Workweek Regulation in France](https://doi.org/10.1086/605426)**. *Journal of Labor Economics 27(4)*.

- **位置**：[655–691,786–798](../../paper/ai_labor.tex#L655-L691) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：利用法国地区劳动法规差异识别 35 小时制的就业影响，提示需要制度上确实少受影响的对照组。
- **证据边界**：用于识别设计，不能把法规导致的工时差异当作投入价格变化。

<a id="r128"></a>

#### R128 · B · 保岗单价·测量 ｜ Autor et al. (2022)

Autor, Cho, Crane, Goldar, Lutz, Montes, Peterman, Ratner, Villar & Yildirmaz (2022). **[The $800 Billion Paycheck Protection Program: Where Did the Money Go and Why Did It Go There?](https://doi.org/10.1257/jep.36.2.55)**. *Journal of Economic Perspectives 36(2)*.

- **位置**：[691–735](../../paper/ai_labor.tex#L691-L735) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：讨论美国薪资保护计划中补贴最终流向以及每个保留就业年耗费多少。可帮助区分每个原始岗位、每个实际保住的岗位和每个岗位年。
- **证据边界**：分母不同的金额不可直接比较；转移给企业的款项也并非全部是资源损失。

<a id="r129"></a>

#### R129 · B · 补贴错配·事实 ｜ Granja et al. (2022)

Granja, Makridis, Yannelis & Zwick (2022). **[Did the paycheck protection program hit the target?](https://doi.org/10.1016/j.jfineco.2022.05.006)**. *Journal of Financial Economics 145(3)*.

- **位置**：[691–735](../../paper/ai_labor.tex#L691-L735) · 新增候选 · 金融三刊 · UTD24 · [RePEc 摘要](https://ideas.repec.org/a/eee/jfinec/v145y2022i3p725-761.html)。
- **引用理由**：美国薪资保护计划中，银行影响资金流向，部分贷款最初流入受冲击较轻的地区。可用于区分企业要求的最低补偿与政策实际发放的金额。
- **证据边界**：融资中介和项目参与会产生选择；本稿没有补贴发放机制。

<a id="r130"></a>

#### R130 · B · 企业内保险·事实 ｜ Guiso et al. (2005)

Guiso, Pistaferri & Schivardi (2005). **[Insurance within the Firm](https://doi.org/10.1086/432136)**. *Journal of Political Economy 113(5)*.

- **位置**：[437,474–509,800](../../paper/ai_labor.tex#L437) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：企业对暂时和持久冲击提供的收入保险不同。可以支持把冲击持续性作为比较保岗价值时必报的信息。
- **证据边界**：收入保险与就业保险有别；工资更稳定并不保证人数不变。

<a id="r131"></a>

#### R131 · B · 隐性契约·理论 ｜ Azariadis (1975)

Azariadis (1975). **[Implicit Contracts and Underemployment Equilibria](https://doi.org/10.1086/260388)**. *Journal of Political Economy 83(6)*.

- **位置**：[123,435–485](../../paper/ai_labor.tex#L123) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：通过企业与员工间的风险分担解释工资稳定和不充分就业。适合说明为什么存在事前接受保岗约束的可能性。
- **证据边界**：本稿比较给定约束的事后价值，没有求解事前最优契约。

<a id="r132"></a>

#### R132 · B · 解雇与再就业·机制 ｜ Kugler & Saint‐Paul (2004)

Kugler & Saint‐Paul (2004). **[How Do Firing Costs Affect Worker Flows in a World with Adverse Selection?](https://doi.org/10.1086/383107)**. *Journal of Labor Economics 22(3)*.

- **位置**：[178–184,392–414,800](../../paper/ai_labor.tex#L178-L184) · 新增候选 · 领域期刊 · Topsight 摘要。
- **引用理由**：有逆向选择时，解雇成本会影响企业如何看待失业求职者，进而改变人员流动。可用于说明统计失业风险还需要再就业一侧。
- **证据边界**：本文没有雇主根据工人经历进行筛选，不能预测失业持续时间。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section8"></a>

### 08　劳动金融、企业价值与风险

<a id="r133"></a>

#### R133 · A · 贴现率·直接反例 ｜ Belo et al. (2023)

Belo, Donangelo, Lin & Luo (2023). **[What Drives Firms’ Hiring Decisions? An Asset Pricing Perspective](https://doi.org/10.1093/rfs/hhad012)**. *Review of Financial Studies 36(9)*.

- **位置**：[182,435–485,691](../../paper/ai_labor.tex#L182) · 原稿已引：`BDLL` · 金融三刊 · UTD24 · Crossref 摘要。
- **引用理由**：招聘率的时间变动很大一部分与贴现率和短期预期现金流有关。在固定 r 处引用，说明本文有意隔离投入价格变动，不把所有招聘变化都归于技术。
- **证据边界**：它恰恰说明贴现率会变，不能作为 r 恒定的经验支持；跨期估值还应做贴现率敏感性分析。

<a id="r134"></a>

#### R134 · A · AI 与企业价值·事实 ｜ Eisfeldt et al. (2026)

Eisfeldt, Schubert, Zhang & Taska (2026). **[Generative AI and Firm Values](https://doi.org/10.1111/jofi.70089)**. *The Journal of Finance 81(6)*.

- **位置**：[103,182,435,796](../../paper/ai_labor.tex#L103) · 原稿已引：`ESZT` · 金融三刊 · UTD24 · Crossref 摘要。
- **引用理由**：区分员工任务暴露与产品暴露，研究生成式 AI 消息引起的股票市场重估。可以支持分开构造劳动成本端与产品需求端的暴露指标。
- **证据边界**：公告收益包含市场预期、数据资产和其他渠道。不能直接等同于本稿的保岗利润差。

<a id="r135"></a>

#### R135 · A · 劳动杠杆·机制 ｜ Donangelo et al. (2019)

Donangelo, Gourio, Kehrig & Palacios (2019). **[The cross-section of labor leverage and equity returns](https://doi.org/10.1016/j.jfineco.2018.10.016)**. *Journal of Financial Economics 132(2)*.

- **位置**：[121–132,182–184,691](../../paper/ai_labor.tex#L121-L132) · 新增候选 · 金融三刊 · UTD24 · [RePEc 摘要](https://ideas.repec.org/a/eee/jfinec/v132y2019i2p497-518.html)。
- **引用理由**：劳动份额较高的企业，营业利润对经济冲击更敏感，预期股票收益也更高。可用来解释即使工时能调整，按人支付的固定开支仍有估值含义。
- **证据边界**：财务报表里的劳动杠杆不等于 k；一部分刚性会来自工资合同和人员调整摩擦。

<a id="r136"></a>

#### R136 · A · 需求与杠杆·竞争解释 ｜ Giroud & Mueller (2017)

Giroud & Mueller (2017). **[Firm Leverage, Consumer Demand, and Employment Losses During the Great Recession](https://doi.org/10.1093/qje/qjw035)**. *The Quarterly Journal of Economics 132(1)*.

- **位置**：[416–432,655–691,796](../../paper/ai_labor.tex#L416-L432) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：衰退中，高杠杆企业的经营单位面对消费需求下降时就业损失更大。适合在比较同样缩时的两家企业时列为重要的额外差异。
- **证据边界**：保持初始工时相同并没有控制负债；更强的裁员反应不能仅凭工时归给 AI。

<a id="r137"></a>

#### R137 · B · 解雇成本与债务·事实 ｜ Serfling (2016)

Serfling (2016). **[Firing Costs and Capital Structure Decisions](https://doi.org/10.1111/jofi.12403)**. *The Journal of Finance 71(5)*.

- **位置**：[180–184,691,1101–1128](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 金融三刊 · UTD24 · Crossref 摘要。
- **引用理由**：美国提高解雇成本的法律变化后，企业降低债务比率。可说明解雇成本会改变企业承担其他固定支付的能力。
- **证据边界**：杠杆是模型外的调整渠道，政策变动与本稿单独提高 F 的反事实不等价。

<a id="r138"></a>

#### R138 · B · 就业保护与融资·事实 ｜ Simintzi et al. (2015)

Simintzi, Vig & Volpin (2015). **[Labor Protection and Leverage](https://doi.org/10.1093/rfs/hhu053)**. *Review of Financial Studies 28(2)*.

- **位置**：[180–184,691](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 金融三刊 · UTD24 · Topsight 摘要。
- **引用理由**：利用多国就业保护变化研究杠杆反应。与美国证据并用，解释为什么跨国比较保岗成本时还要看初始财务承诺。
- **证据边界**：不同国家的保护改革同时改变多项约束，不能按一个统一的 F 排序。

<a id="r139"></a>

#### R139 · B · 风险管理·事实 ｜ Qiu (2019)

Qiu (2019). **[Labor Adjustment Costs and Risk Management](https://doi.org/10.1017/s0022109018000960)**. *Journal of Financial and Quantitative Analysis 54(3)*.

- **位置**：[180–184,691–735](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：当劳动难以调整时，企业更有动机平滑内部资金。适合说明能够对冲和不能对冲的雇主为何可能对同一人员承诺估值不同。
- **证据边界**：文中的风险管理工具并非 AI 替代品，不能从对冲比例推出保岗成本。

<a id="r140"></a>

#### R140 · B · 现金缓冲·事实 ｜ Ghaly et al. (2017)

Ghaly, Dang & Stathopoulos (2017). **[Cash Holdings and Labor Heterogeneity: The Role of Skilled Labor](https://doi.org/10.1093/rfs/hhx045)**. *Review of Financial Studies 30(10)*.

- **位置**：[180–184,691,737–784](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 金融三刊 · UTD24 · Topsight 摘要。
- **引用理由**：依赖熟练员工的企业持有更多预防性现金。可用来讨论调整成本与企业流动性共同决定其承受短期保岗支出的能力。
- **证据边界**：高现金也可能是预期摩擦的结果，实证不能把它当作随机分配的企业特征。

<a id="r141"></a>

#### R141 · B · 技能异质性·事实 ｜ Belo et al. (2017)

Belo, Li, Lin & Zhao (2017). **[Labor-Force Heterogeneity and Asset Prices: The Importance of Skilled Labor](https://doi.org/10.1093/rfs/hhx070)**. *Review of Financial Studies 30(10)*.

- **位置**：[119,180–184,737–784](../../paper/ai_labor.tex#L119) · 新增候选 · 金融三刊 · UTD24 · Topsight 摘要。
- **引用理由**：招聘率与预期股票收益的关系随行业技能依赖而变。可据此提出分技能组报告人员调整与估值的稳健性分析。
- **证据边界**：技能差异不只改变招聘成本，也会改变可被 AI 处理的任务集合。

<a id="r142"></a>

#### R142 · B · 招聘与估值·理论 ｜ Belo et al. (2014)

Belo, Lin & Bazdresch (2014). **[Labor Hiring, Investment, and Stock Return Predictability in the Cross Section](https://doi.org/10.1086/674549)**. *Journal of Political Economy 122(1)*.

- **位置**：[180–184,392–414](../../paper/ai_labor.tex#L180-L184) · 新增候选 · 经济学五刊 · Topsight 摘要。
- **引用理由**：在有劳动调整成本的投资模型中解释招聘率与未来股票收益的关系。用来说明能观察到的招聘行为包含对未来状态的预期。
- **证据边界**：股票收益上的预测关系不是招聘费用的直接估计。

<a id="r143"></a>

#### R143 · B · 信贷供给·竞争解释 ｜ Chodorow-Reich (2014)

Chodorow-Reich (2014). **[The Employment Effects of Credit Market Disruptions: Firm-level Evidence from the 2008–9 Financial Crisis](https://doi.org/10.1093/qje/qjt031)**. *The Quarterly Journal of Economics 129(1)*.

- **位置**：[416–432,786–798](../../paper/ai_labor.tex#L416-L432) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：企业与受冲击银行的关系会影响用工。检验技术降价时可检查同期再融资、授信和银行冲击，防止将信贷紧缩误认为省工。
- **证据边界**：与需求下滑一样，融资紧缩不能由单一就业序列区分。

<a id="r144"></a>

#### R144 · B · 工人失业成本·机制 ｜ Agrawal & Matsa (2013)

Agrawal & Matsa (2013). **[Labor unemployment risk and corporate financing decisions](https://doi.org/10.1016/j.jfineco.2012.11.006)**. *Journal of Financial Economics 108(2)*.

- **位置**：[435,691–735,800](../../paper/ai_labor.tex#L435) · 新增候选 · 金融三刊 · UTD24 · [RePEc 摘要](https://ideas.repec.org/a/eee/jfinec/v108y2013i2p449-470.html)。
- **引用理由**：美国各州提高失业保险待遇后，公司杠杆率上升，劳动密集型企业的反应尤其明显。可在讨论保岗承诺时说明员工的失业风险如何影响企业融资。
- **证据边界**：本文未内生资本结构和工资补偿，雇主愿收多少不能直接推出员工愿付多少。

<a id="r145"></a>

#### R145 · B · 工资刚性·理论 ｜ Favilukis & Lin (2016)

Favilukis & Lin (2016). **[Wage Rigidity: A Quantitative Solution to Several Asset Pricing Puzzles](https://doi.org/10.1093/rfs/hhv041)**. *Review of Financial Studies 29(1)*.

- **位置**：[123,182,435–485](../../paper/ai_labor.tex#L123) · 新增候选 · 金融三刊 · UTD24 · OpenAlex 摘要。
- **引用理由**：把工资刚性与权益现金流风险联系起来，可说明固定报酬表在企业价值分析中为什么重要。
- **证据边界**：该文的工资过程不为 C′′ 的符号或数值提供微观估计。

<a id="r146"></a>

#### R146 · B · 竞争与股东价值·理论 ｜ Knesl (2023)

Knesl (2023). **[Automation and the displacement of labor by capital: Asset pricing theory and empirical evidence](https://doi.org/10.1016/j.jfineco.2022.11.003)**. *Journal of Financial Economics 147(2)*.

- **位置**：[103,416–432,691](../../paper/ai_labor.tex#L103) · 新增候选 · 金融三刊 · UTD24 · Topsight 摘要。
- **引用理由**：自动化可能带来先采用的竞争优势，竞争扩散又侵蚀利润。可界定为何企业层面的降本机会与长期股票估值反应可能异向。
- **证据边界**：本文固定竞争环境，不能由此推断 AI 行业整体股票回报。

<a id="r147"></a>

#### R147 · B · 临时合同与融资·机制 ｜ Caggese & Cuñat (2008)

Caggese & Cuñat (2008). **[Financing Constraints and Fixed-term Employment Contracts](https://doi.org/10.1111/j.1468-0297.2008.02200.x)**. *The Economic Journal 118(533)*.

- **位置**：[101,180–184,691](../../paper/ai_labor.tex#L101) · 新增候选 · 领域期刊 · OpenAlex 摘要。
- **引用理由**：融资约束会改变永久和定期合同的选择。可用来提出一个替代解释：财务紧张的企业可能先压缩临时用工。
- **证据边界**：临时合同到期不续签与提前辞退不同，需要分开记录才能正确计量 F 和 δ。

<a id="r148"></a>

#### R148 · C · 工人可流动性·理论 ｜ Donangelo (2014)

Donangelo (2014). **[Labor Mobility: Implications for Asset Pricing](https://doi.org/10.1111/jofi.12141)**. *The Journal of Finance 69(3)*.

- **位置**：[178–184,800](../../paper/ai_labor.tex#L178-L184) · 新增候选 · 金融三刊 · UTD24 · Crossref 摘要。
- **引用理由**：工人可在行业之间追逐更好的机会，这会改变原企业资本的风险。可用于说明为什么外部机会可能让自然流失率与技术冲击同步变化。
- **证据边界**：劳动流动性衡量潜在选择，并非本稿的实际离职强度。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="section9"></a>

### 09　识别、测量与离职后的去向

<a id="r149"></a>

#### R149 · A · 实物量与营收·测量 ｜ Foster et al. (2008)

Foster, Haltiwanger & Syverson (2008). **[Reallocation, Firm Turnover, and Efficiency: Selection on Productivity or Profitability?](https://doi.org/10.1257/aer.98.1.394)**. *American Economic Review 98(1)*.

- **位置**：[136–143,416–432,796](../../paper/ai_labor.tex#L136-L143) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：在同时观察厂级价格和实物数量的数据中，收入生产率与实物生产率的排序可以不同。直接支持在两类冲击的实证对照中记录售价和交付量。
- **证据边界**：名义销售额是价格和数量的乘积，不能代替实物销量检验降价扩大产出。

<a id="r150"></a>

#### R150 · A · 成本传导·反例 ｜ De Loecker et al. (2016)

De Loecker, Goldberg, Khandelwal & Pavcnik (2016). **[Prices, Markups, and Trade Reform](https://doi.org/10.3982/ecta11042)**. *Econometrica 84(2)*.

- **位置**：[136–143,416–432,796](../../paper/ai_labor.tex#L136-L143) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：贸易改革中投入成本下降可以部分体现为加价率变化。可在引入恒定需求弹性和固定加价率后，说明现实中何时传导会弱于模型。
- **证据边界**：贸易改革不是 AI 冲击；引用目的是限定完全传导，不是替 ε=2.5 提供校准。

<a id="r151"></a>

#### R151 · A · 关联雇主与工人·事实 ｜ Bessen et al. (2025)

Bessen, Goos, Salomons & van den Berge (2025). **[What Happens to Workers at Firms that Automate?](https://doi.org/10.1162/rest_a_01284)**. *Review of Economics and Statistics 107(1)*.

- **位置**：[360–382,392–414,788–802](../../paper/ai_labor.tex#L360-L382) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：荷兰自动化支出和工人记录显示，原有员工离开原企业的概率上升。可借鉴其事前固定员工队列的想法，分别追踪留任、离开、再就业和工资。
- **证据边界**：该文的分离不都是雇主裁员。需要离职原因才能构造本稿的 J。

<a id="r152"></a>

#### R152 · A · 失业流量·方法 ｜ Shimer (2012)

Shimer (2012). **[Reassessing the ins and outs of unemployment](https://doi.org/10.1016/j.red.2012.02.001)**. *Review of Economic Dynamics 15(2)*.

- **位置**：[788–802](../../paper/ai_labor.tex#L788-L802) · 新增候选 · 领域期刊 · [同题 NBER 版摘要](https://www.nber.org/papers/w13421)。
- **引用理由**：把失业的变动拆成进入失业和离开失业两部分。直接支持原雇主减员、进入失业及失业持续时间必须分别衡量。
- **证据边界**：本文没有再就业率，无法从企业辞退流量推出失业存量。

<a id="r153"></a>

#### R153 · A · 同岗工时与岗位分离·事实 ｜ Saez et al. (2026)

Saez, Schoefer & Seim (2026). **[Deadwood Labor? The Effects of Eliminating Employment Protection for Older Workers](https://doi.org/10.1257/app.20250414)**. *American Economic Journal: Applied Economics 18(4)*.

- **位置**：[180,360–382,788–798,1101](../../paper/ai_labor.tex#L180) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：瑞典老年就业保护在年龄门槛处取消，岗位分离与继续在岗者工时缩短同时出现。研究分别观察两种变化，适合作为本文分解的实证先例。
- **证据边界**：改变解雇保护与降低 AI 价格是不同冲击，二者对留任工时的方向不要求相同。

<a id="r154"></a>

#### R154 · A · 留任选择·方法 ｜ Lee (2009)

Lee (2009). **[Training, Wages, and Sample Selection: Estimating Sharp Bounds on Treatment Effects](https://doi.org/10.1111/j.1467-937x.2009.00536.x)**. *Review of Economic Studies 76(3)*.

- **位置**：[360–382,788–798](../../paper/ai_labor.tex#L360-L382) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：两组留任率不同时，留任者工时之差可能来自样本选择。若处理近似随机且对留任有单调影响，可用修剪界限评估始终留任者的工时效应。
- **证据边界**：本文的工时会反转，不意味着留任选择单调。若多类企业既有增员又有减员，须另证选择假设。

<a id="r155"></a>

#### R155 · A · 稳定人数样本·方法 ｜ Heckman (1979)

Heckman (1979). **[Sample Selection Bias as a Specification Error](https://doi.org/10.2307/1912352)**. *Econometrica 47(1)*.

- **位置**：[796–798](../../paper/ai_labor.tex#L796-L798) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：仅用人数稳定的企业估计条件工时 h_R，等于按企业是否调整人员选择样本。应说明调整规则如何与未观测订单和工时共同变化。
- **证据边界**：引用选择模型不等于解决内生性。参数化修正需要额外分布或排除假设，留出验证样本也无法自动消除偏差。

<a id="r156"></a>

#### R156 · B · 技术与其他冲击·先例 ｜ Galí (1999)

Galí (1999). **[Technology, Employment, and the Business Cycle: Do Technology Shocks Explain Aggregate Fluctuations?](https://doi.org/10.1257/aer.89.1.249)**. *American Economic Review 89(1)*.

- **位置**：[416–432,786–798](../../paper/ai_labor.tex#L416-L432) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：宏观技术冲击与非技术冲击对应不同的工时和生产率联动。可帮助说明为什么只看采用前后工时一项无法判断冲击来源。
- **证据边界**：宏观长期限制识别的技术变化不同于供应商宣布的价格变化。

<a id="r157"></a>

#### R157 · B · 利用率·先例 ｜ Basu et al. (2006)

Basu, Fernald & Kimball (2006). **[Are Technology Improvements Contractionary?](https://doi.org/10.1257/aer.96.5.1418)**. *American Economic Review 96(5)*.

- **位置**：[416–432,786–798,1129–1151](../../paper/ai_labor.tex#L416-L432) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：校正要素利用率后，技术进步发生时投入可先降，产出反应可能滞后。支持观察多期并记录设备使用和劳动强度。
- **证据边界**：总量技术变化不能识别本稿中共同效率 A 与有效 AI 价格 q 的独立影响。

<a id="r158"></a>

#### R158 · B · 多源数据·测量 ｜ Forsythe et al. (2020)

Forsythe, Kahn, Lange & Wiczer (2020). **[Labor demand in the time of COVID-19: Evidence from vacancy postings and UI claims](https://doi.org/10.1016/j.jpubeco.2020.104238)**. *Journal of Public Economics 189*.

- **位置**：[392–414,788–798](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 领域期刊 · [RePEc 摘要](https://ideas.repec.org/a/eee/pubeco/v189y2020ics004727272030102x.html)。
- **引用理由**：将岗位广告与失业保险申领并列，示范怎样分别观察招聘需求与失业流入。可作为拿不到企业解雇记录时的数据补充方案。
- **证据边界**：申领并非所有解雇，两个总量序列也不能确认同一企业是否辞退同一批人。

<a id="r159"></a>

#### R159 · B · 冲击时点·竞争解释 ｜ Jaimovich & Siu (2020)

Jaimovich & Siu (2020). **[Job Polarization and Jobless Recoveries](https://doi.org/10.1162/rest_a_00875)**. *Review of Economics and Statistics 102(1)*.

- **位置**：[392–414,796–802](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：常规职业的就业损失集中在经济下行期，产出恢复不意味着这些岗位同时回来。可解释为何要分离采用、衰退和复苏窗口。
- **证据边界**：周期性集中的岗位消失并不直接识别技术采用的因果效应。

<a id="r160"></a>

#### R160 · B · 失业后收入·事实 ｜ Schmieder et al. (2023)

Schmieder, von Wachter & Heining (2023). **[The Costs of Job Displacement over the Business Cycle and Its Sources: Evidence from Germany](https://doi.org/10.1257/aer.20200252)**. *American Economic Review 113(5)*.

- **位置**：[800–802](../../paper/ai_labor.tex#L800-L802) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：德国行政记录显示，被挤出岗位后的收入损失持久，并在衰退中更大。可说明同等数量的岗位削减对工人的代价可能不同。
- **证据边界**：这是工人收入的现值损失问题，不等于企业延迟裁员的成本。

<a id="r161"></a>

#### R161 · B · 岗位安全阶梯·理论 ｜ Jarosch (2023)

Jarosch (2023). **[Searching for Job Security and the Consequences of Job Loss](https://doi.org/10.3982/ecta14008)**. *Econometrica 91(3)*.

- **位置**：[800–802](../../paper/ai_labor.tex#L800-L802) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：工人在失业后可能回到稳定性较差的岗位，日后再次失业。可用于讨论为何一次离开会影响长期风险。
- **证据边界**：本文不能跟踪转岗后的雇主质量；不能把后续风险归入企业的自然流失参数。

<a id="r162"></a>

#### R162 · B · 份额识别·方法 ｜ Goldsmith-Pinkham et al. (2020)

Goldsmith-Pinkham, Sorkin & Swift (2020). **[Bartik Instruments: What, When, Why, and How](https://doi.org/10.1257/aer.20181047)**. *American Economic Review 110(8)*.

- **位置**：[796–798](../../paper/ai_labor.tex#L796-L798) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：若将冲击前任务份额乘以共同供应商降价，关键横截面变化来自份额。应解释高暴露企业为何没有不同的潜在工时趋势。
- **证据边界**：预先确定不等于外生，单一共同冲击尤其不能靠增加企业数来替代识别论证。

<a id="r163"></a>

#### R163 · B · 冲击识别·方法 ｜ Borusyak et al. (2022)

Borusyak, Hull & Jaravel (2022). **[Quasi-Experimental Shift-Share Research Designs](https://doi.org/10.1093/restud/rdab030)**. *Review of Economic Studies 89(1)*.

- **位置**：[796–798](../../paper/ai_labor.tex#L796-L798) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：若有许多不同供应商或功能的价格冲击，可从冲击层面论证准随机性，检查集中度与相关性并据此推断。
- **证据边界**：同一次全平台降价拆成很多任务，不会自动产生许多独立冲击。

<a id="r164"></a>

#### R164 · B · 分期处理·方法 ｜ Callaway & Sant’Anna (2021)

Callaway & Sant’Anna (2021). **[Difference-in-Differences with multiple time periods](https://doi.org/10.1016/j.jeconom.2020.12.001)**. *Journal of Econometrics 225(2)*.

- **位置**：[796–798](../../paper/ai_labor.tex#L796-L798) · 新增候选 · 领域期刊 · [RePEc 摘要](https://ideas.repec.org/a/eee/econom/v225y2021i2p200-230.html)。
- **引用理由**：若接入或合同续约分批发生，可用组别与时期处理效应构造清楚的比较组，再按采用前负荷汇总。
- **证据边界**：共同降价、连续暴露不自动满足分期二元处理设定；实际采用日期还可能内生。

<a id="r165"></a>

#### R165 · B · 动态异质性·方法 ｜ Sun & Abraham (2021)

Sun & Abraham (2021). **[Estimating dynamic treatment effects in event studies with heterogeneous treatment effects](https://doi.org/10.1016/j.jeconom.2020.09.006)**. *Journal of Econometrics 225(2)*.

- **位置**：[392–414,796–798](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 领域期刊 · [RePEc 摘要](https://ideas.repec.org/a/eee/econom/v225y2021i2p175-199.html)。
- **引用理由**：初始减员和后续低调整可能方向相反。分批采用时可按队列估计各期效应，避免传统事件研究的不同相对期互相混入。
- **证据边界**：估计量不能解决处理时点内生，也不恢复没有离职原因数据时的裁员流量。

<a id="r166"></a>

#### R166 · B · 对手定价·事实 ｜ Amiti et al. (2019)

Amiti, Itskhoki & Konings (2019). **[International Shocks, Variable Markups, and Domestic Prices](https://doi.org/10.1093/restud/rdz005)**. *Review of Economic Studies 86(6)*.

- **位置**：[136,416–432,796](../../paper/ai_labor.tex#L136) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：比利时企业的价格同时回应自身成本和竞争者定价。可用于提醒，若同行同步获得更便宜的 AI，实际价格传导不一定与单厂模型相同。
- **证据边界**：须区分自身边际成本效应和对手价格变化，不能把该文的价格响应系数当作本稿 ε。

<a id="r167"></a>

#### R167 · B · 内部调配·事实 ｜ Giroud & Mueller (2019)

Giroud & Mueller (2019). **[Firms’ Internal Networks and Local Economic Shocks](https://doi.org/10.1257/aer.20170346)**. *American Economic Review 109(10)*.

- **位置**：[119,416–432,794–796](../../paper/ai_labor.tex#L119) · 新增候选 · 经济学五刊 · Crossref 摘要。
- **引用理由**：一家企业内部不同地区的经营单位会相互传递局部冲击。对比分公司时应追踪内部转岗，并考虑同一母公司的对照组是否也间接受影响。
- **证据边界**：其他办公室不是天然的未处理对照；跨单位调动不是离开雇主。

<a id="r168"></a>

#### R168 · B · 岗位创造与毁灭·理论 ｜ Mortensen & Pissarides (1994)

Mortensen & Pissarides (1994). **[Job Creation and Job Destruction in the Theory of Unemployment](https://doi.org/10.2307/2297896)**. *Review of Economic Studies 61(3)*.

- **位置**：[392–414,792–802](../../paper/ai_labor.tex#L392-L414) · 新增候选 · 经济学五刊 · OpenAlex 摘要。
- **引用理由**：搜寻匹配中，岗位创造和毁灭是两条不同的流量。可用来说明若要由企业招聘和辞退推进到总量失业，必须再加匹配过程。
- **证据边界**：企业可即时雇到人的设定省略了匹配时间，本文不是搜寻均衡。

<a id="r169"></a>

#### R169 · C · 再就业后损失·理论 ｜ Krolikowski (2017)

Krolikowski (2017). **[Job Ladders and Earnings of Displaced Workers](https://doi.org/10.1257/mac.20140064)**. *American Economic Journal: Macroeconomics 9(2)*.

- **位置**：[800–802](../../paper/ai_labor.tex#L800-L802) · 新增候选 · 领域期刊 · Crossref 摘要。
- **引用理由**：以岗位阶梯和新入职者较高的离职风险解释持久收入损失。适合补充再就业本身并不代表损失消失。
- **证据边界**：该模型在工人一侧追踪工龄和流动，本文没有这些状态。

[回到引用位置](#map) · [回到主题目录](#full)

<a id="method"></a>

## 筛选与版本说明

- **研究对象**：Leisure, Unemployment, and Artificial Intelligence。行号按项目版本 3beda78 的 paper/ai_labor.tex；是否已引按正文命令与 paper/ai_labor.bib 中的引文键核对。
- **范围**：共 169 篇：期刊 145，NBER 18，SSRN 6。新增候选 145 篇，其中 125 篇期刊、15 篇 NBER、5 篇 SSRN；其余 24 篇是已引文献，列出可继续使用的位置。
- **优先级**：A 直接关系到主文假设、核心比较或鉴别，有 42 篇新增；B 用于扩展、讨论或经验设计；C 只在需要具体对照时引用。优先级衡量与稿件的关系，不是期刊排名。
- **期刊分组**：经济学五刊 68 篇；金融三刊 15 篇、管理与运作 9 篇，这两组刊物列入 UTD24。其余 53 篇按领域声誉及与 JBF 相近或更高的标准筛选，属选刊判断，不声称入选 FT50 或存在统一的跨学科排名。Excel 的“收录口径”可单选“经济学五刊或 UTD24”（92 篇，新增 79 篇），再按需加入“工作论文”（24 篇，新增 20 篇）。其余标为“领域期刊”。
- **相邻学科**：管理、运作及会计论文仅用于服务分流、岗位组织或审计业的就业证据等具体问题。Excel 可按刊名排除。FT50 的现行名单本次未能独立核定，未按 FT50 打标签。
- **工作论文**：只收 NBER 或 SSRN。对应期刊版能确认时优先期刊，不把同一篇的预印本另计。年份用期刊卷期年或工作论文登记年。NBER 如有修订日期另列。工作论文状态会变化，投稿前应再查。
- **特殊版本**：R002 按 NBER 33795 列一次，AEA 标为 American Economic Review: Insights 待刊。R081、R085 按 AER 期刊版列，链接指向 NBER 所列的正式发表记录。R001 按 2025 年卷期列，2024 年已上线。
- **检索与核对**：从原稿、文末书目和项目文献笔记出发，用 Zotero、Topsight 查找相关研究，再核对 Crossref、OpenAlex、RePEc、NBER、SSRN 登记信息和部分期刊网页。检索覆盖三个 Topsight 库；例如补查 labor leverage 时，Topsight 工作论文库未返回结果。
- **怎样使用证据**：“引用理由”把论文结论与本稿中的用途放在一起，后者是写作建议。核对依据标明可回查的摘要来源；只核对书目的条目标为待复核。167 篇可核到摘要或原文片段，其中部分为同题工作论文的摘要；2 篇只核到书目。没有逐篇核查全文，引用具体表号、识别假设或估计量之前应回到正式版本。
- **哪些没有计入**：原稿的 47 个引文键中有 23 个不在本表，原因包括新闻、技术说明、书籍章节、跨学科期刊、非指定工作论文系列或期刊门槛难以确认。文献表中的遗漏不构成删引建议，尤其要保留证明实际依赖的数学出处。
- **例子**：原稿 NZ、Liao 的发表载体在本次经济金融筛选范围外；BC 对应 CESifo 版本。AP、Hamermesh 虽有 NBER 编号，NBER 记录已列出后续出版物，未按未发表论文重复纳入。
- **覆盖限制**：本表是按稿件逐段筛选的候选库，不是穷尽性检索。工作论文不等于同行评议证据，理论动机、数学充分条件和参数校准也不能互相替代。

**只有书目信息、引用前先回查原文的 2 篇**：[R018 Oi (1962)](#r018)、[R099 Bertola (1990)](#r099)。

**核对入口**：[UT Dallas 期刊清单](https://jsom.utdallas.edu/the-utd-top-100-business-school-research-rankings/list-of-journals) · [Dillon 等的 AEA 记录](https://www.aeaweb.org/articles?id=10.1257/aeri.20250275) · [项目原书目](../../paper/ai_labor.bib)
