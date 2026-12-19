# 模型假设的依据与引文格式

[主稿](../../paper/ai_labor.tex) · [共享 BibTeX 书目](../../paper/ai_labor.bib) · [JF 和 RFS 样式](../../paper/finance.bst) · [第二轮大修说明](ai-second-revision.md)

## 编辑口径

主稿采用 JF 的文内引用和文末书目格式。三版正文共用同一份模型、证明、图表和书目。正文在假设第一次需要解释时就近引用，区分原模型设定、经验动机和本文的技术性选择。企业当期减少的岗位和留任者缩短的排班仍是核心结果。

| 论文位置 | 文献支持什么 | 本文承担的假设或推导 |
|---|---|---|
| 引言首段脚注 | [Frank 等（2019），PNAS 观点文章](https://doi.org/10.1073/pnas.1900949116)讨论 AI 替代与互补、技术性失业风险和测量困难。[Granulo、Raff 和 Fuchs（2026），研究 1](https://doi.org/10.1073/pnas.2523508123)使用 2021 年覆盖欧洲 38 国的调查，受访者总体倾向于预期 AI 和自动化消灭的岗位多于创造的岗位 | 调查衡量公众预期，不能据此估计实际失业人数 |
| 引言相关文献、第 3.1 节 | [Brynjolfsson 和 Mitchell，Science 政策论坛，第 1533 页](https://doi.org/10.1126/science.aap8062)区分任务替代、价格弹性及互补性 | 用销售扩张解释总劳动需求未必下降。命题 1 的具体弹性条件来自本模型 |
| 引言相关文献 | [Eisfeldt 等，表 XI](https://doi.org/10.1111/jofi.70089)发现 ChatGPT 发布后，生成式 AI 暴露度高的美国上市企业在高暴露职业上的招聘广告和就业人数相对下降 | 职业内人数变化有别于企业净就业变化，也不能推断留任者的排班 |
| 引言相关文献、第 4.7 节 | [Frank、Ahn 和 Moro](https://doi.org/10.1093/pnasnexus/pgaf107)以美国 2010–2020 年的州别、职业组失业保险记录衡量失业风险，组合多项 AI 暴露指标可改善预测。[Kudoh 和 Miyamoto](https://doi.org/10.1016/j.jedc.2025.105069)与 [Wang 和 Wong](https://doi.org/10.1016/j.jmoneco.2026.103905)在搜寻摩擦下研究自动化与失业 | 前者无法识别 AI 导致裁员的因果效应。本文内生决定一家企业撤销的岗位数，失业持续时间和其他企业的招聘在模型之外 |
| 引言相关文献 | [Noy 和 Zhang](https://doi.org/10.1126/science.adh2586)的随机实验中，ChatGPT 使专业写作任务平均用时减少 40%。[Hui、Reshef 和 Zhou](https://doi.org/10.1287/orsc.2023.18441)发现 ChatGPT 发布后，高暴露领域自由职业者在平台新签的合同相对减少 | 两项研究样本不同。任务耗时有别于每周排班，平台新合同减少也不能直接推算现有员工的裁员率 |
| 第 4.7 节 | [Acemoglu 等](https://doi.org/10.1086/718327)发现 AI 暴露度较高的经营场所减少非 AI 类职位的招聘广告，职业或行业层面的就业增长与 AI 暴露度之间未发现显著关系 | 员工离职后不再补招也能导致减员。识别模型的主动解雇需要区分雇主发起的解雇、自愿离职与招聘 |
| 第 4.7 节 | [Fedyk 等，表 10](https://doi.org/10.1007/s11142-022-09697-x)发现审计事务所 AI 员工占比上升与三至四年后会计人员相对减少有关，尤以初级岗位为主。[Law 和 Shen，表 3](https://doi.org/10.1287/mnsc.2022.04040)发现聘用 AI 员工的地方办公室相对尚未聘用者增加审计师人数 | 两项研究的人员范围、观察层级与采用指标不同。仅凭净人数变化无法识别在职员工被解雇的数量 |
| 第 4.7 节 | [Bonfiglioli 等](https://doi.org/10.1093/epolic/eiae059)估计 2000–2020 年 AI 暴露对美国通勤区就业的负向影响 | 地区就业、职业组领取失业保险的风险和一家企业被解雇员工随后失业的概率各有不同的分母与观察范围 |
| 第 2.1、3.5 节 | [Altonji 和 Paxson](https://www.nber.org/papers/w1895) 发现换工作时工时变化更大。[Kurmann、Lalé 和 Ta，图 4](https://www.lebow.drexel.edu/sites/default/files/1588687497-hbdraft0504.pdf) 区分留任者的工时变化和人员流入流出带来的工时变化 | 劳动者偏好和工资谈判外生。用原排班给消失岗位计权，另一项得以衡量留任者少工作的时间 |
| 引言、第 2.1、2.3 节 | 准固定劳动与调整成本见 [Oi](https://doi.org/10.1086/258715) 和 [Hamermesh](https://www.nber.org/papers/w2056)。雇主医保费用与参保人工时见 [Cutler 和 Madrian](https://doi.org/10.2307/2556102) | 可取消的经常性费用进入 $k$，发生在新雇员入职时的培训费进入 $H$。没有把全部非工资成本都计为 $k$ |
| 第 2.1 节，假设 1 | [Hamermesh 和 Trejo](https://doi.org/10.1162/003465300558614) 与 [Trejo](https://doi.org/10.1177/001979390305600310) 对不同加班制度得到的反应不同。[Chen 和 Funke](https://doi.org/10.2202/1558-3708.1150) 允许加班溢价折点 | 严格凸、光滑、边际成本无界是为获得唯一排班和严格比较静态作出的限制。不能由加班证据反推短工时区域的曲率 |
| 第 2.2–2.3、3.3 节 | [Bentolila 和 Bertola，简称 BB](https://doi.org/10.2307/2298020) 第 382–384 页给出恒弹性需求、需求扩散、确定性生产率趋势、比例调整费用和自然离职。第 384–388 页推导反射政策。贴现率变化可能影响企业招聘，见 [Belo 等](https://doi.org/10.1093/rfs/hhad012) | 固定贴现率与需求过程以隔离 AI 价格的作用。将原模型闲置工资替换为 $C(0)$，得到 $(r+\delta)F<k$。一般成本下边界存在唯一性的论证属于本文 |
| 第 2.2 节 | 人工保留最终决定权的辅助型 AI 见 [Brynjolfsson、Li 和 Raymond，第 900–901 页](https://doi.org/10.1093/qje/qjae044)。人手不足时 AI 独立接听销售电话见 [Liao 等](https://doi.org/10.1093/pnasnexus/pgag371)。按用量标价的实例见 [OpenAI 产品公告](https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/) | 固定服务组合，忽略部署费和容量上限。单位有效服务价格 $q$ 没有直接套用 token 报价。未预期、永久变动用于保证起点可比 |
| 第 2.2、3.1 节 | [Brusco 和 Capozza，式 (1)](https://www.ifo.de/DocDL/cesifo1_wp13134.pdf) 在可自动化任务内部使用 CES 聚合。[Kapetaniou 和 Pissarides，命题 2](https://doi.org/10.1111/iere.12738) 已有产品需求与机器人替代弹性的比较 | 本文只描述这一类工作可独立完成的生产单元。命题 1 提供基准，创新重点在岗位有调整成本时的工时反转、阈值和保岗代价 |
| 引言、第 3.3–3.4、3.7 节 | [Piccirilli](https://doi.org/10.1400/176024) 研究工时与人数调整。[Chen 和 Funke](https://doi.org/10.2202/1558-3708.1679) 研究灵活投入和常规员工不调整区间。[Dai 和 Yao，第 6 节](https://doi.org/10.1287/11-SSY046) 是固定价格下双边控制的数学近邻 | 将贡献集中于价格反应的严格排序、一般技术条件、反例和相同全员工时下的比较。Piccirilli 与 Wang 的表述限于可核对的摘要内容 |
| 第 3.8 节 | 意大利短工时计划见 [Giupponi 和 Landais，第 3–5 节](https://doi.org/10.1093/restud/rdac069)。延迟解雇的生产损失见 [Cederlöf 等，第 VI.B 节](https://doi.org/10.1093/qje/qjae029) | 本文估值的对象是企业在永久技术冲击后接受岗位下限的私人成本 |
| 第 3.8.3 节、附录 C | [Topkis](https://doi.org/10.1287/opre.26.2.305) 讨论格上的单调比较静态。[Dekel、Quah 和 Sinander](https://doi.org/10.3982/ECTA22841) 研究有调整成本的动态比较静态 | 本文逐时重排两条用工路径，证明相同需求下岗位下限的增量成本严格随期限上升。严格性依赖需求过程及可行集合 |
| 第 4.1 节、表 1、附录 D | [BB，第 395 页表 1](https://doi.org/10.2307/2298020) 给出 $\mu=0.6$、$r=0.15$、一个月工资的招聘成本 $H=0.083$ 及历史参数组 | $\sigma=4$ 是为了展示替代占优，$c=1,p=2$ 便于核查无 AI 解。基准 $F,\delta,\nu$、零增长和初始 40 小时均为示例。人数按期初就业比例或指数报告。78% 不代表经验平均 |
| 第 3.6、4.3、4.7 节、附录 A | [Andersen 等，例 8.7](https://doi.org/10.1007/978-3-319-23138-9_2) 给出反射过程长期调节率。[Burdzy、Kang 和 Ramanan，引理 3.1](https://doi.org/10.1016/j.spa.2008.03.001) 比较从共同起点累计的调节量。[Aguiar、Hurst 和 Karabarbounis](https://doi.org/10.1257/aer.103.5.1664) 区分市场工时减少后的家庭生产、求职与闲暇 | 推论 2 固定漂移与波动率，另证后续子区间的流量排序。实际失业和闲暇需要外部再就业及时间使用信息 |

## 三版书目

- **JF** 采用作者和年份，三位作者在文中全部列出，四位起用 et al.。书目另起页、双倍行距、无编号，保留完整作者名。题名链接到 DOI 或来源网页。参见 [AFA 编辑政策所链接的 JF 指南，第 2、6–7 页](https://afajof.org/wp-content/uploads/files/policies-and-guidelines/JF_Style_-_February_2017.pdf)。
- **RFS** 采用 Chicago 作者—年份体例。文末作者名缩写，年份以句点分隔，卷号后用冒号接页码。参见 [Oxford 作者指南](https://academic.oup.com/rfs/pages/Instructions_To_Authors) 和 [刊载示例](https://academic.oup.com/rfs/article/37/11/3490/7749383)。
- **JFE** 采用 Elsevier 的 `elsarticle-harv.bst` 作者—年份格式，三位作者起用 et al.，书目显示 DOI 或网址。[JFE 的接收稿说明](https://www.jfinec.com/accepted-paper-instructions) 推荐使用 BibTeX。未能直接读取其链接的 Elsevier 细则全文，JFE 版按发行方提供的通用作者—年份样式编译。

这里只处理引用和书目。JF、RFS 使用项目内的样式实现，JFE 使用 TeX Live 自带样式。三版都保留工作论文的标题页、章节、图表和附录排版。当前 JF、RFS 样式覆盖本稿使用的期刊、工作论文、书章和其他材料。后续增加同一署名同一年份的文献时需要另行处理年份后缀。

## 从仓库根目录编译

已附四张矢量图，只改文字或书目时可以直接运行下列 PowerShell 命令。仅需主稿时将循环中的期刊列表缩为 `'JF'`。三个版本使用各自的作业名，避免切换样式时沿用旧的辅助文件。

```powershell
$out = (New-Item -ItemType Directory -Force -Path outputs/out/references).FullName
Push-Location paper
try {
    foreach ($style in 'JF','RFS','JFE') {
        latexmk -pdf -halt-on-error "-outdir=$out" "-jobname=ai_labor_$style" "-usepretex=\def\refstyle{$style}" ai_labor.tex
        if ($LASTEXITCODE -ne 0) { throw "Compilation failed for $style" }
    }
    Copy-Item -LiteralPath "$out/ai_labor_JF.pdf" -Destination ai_labor.pdf
} finally { Pop-Location }
```
