from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from pathlib import Path
import re
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.left_margin=sec.right_margin=Inches(.86)
sec.top_margin=Inches(.73);sec.bottom_margin=Inches(.73)
sec.footer_distance=Inches(.35)
width=488
def xml(name,**kw):
    x=OxmlElement('w:'+name)
    for k,v in kw.items():x.set(qn('w:'+k),str(v))
    return x
def font(x,size=11,bold=False,col='191E23',latin='Calibri',cn='Microsoft YaHei',italic=False):
    x.font.name=latin;x.font.size=Pt(size);x.font.bold=bold;x.font.color.rgb=RGBColor.from_string(col)
    x.font.italic=italic;x.font.underline=False
    pr=x._element.get_or_add_rPr();f=pr.find(qn('w:rFonts'))
    for k in list(f.attrib.keys()):
        if 'theme' in k.lower():del f.attrib[k]
    for k,v in [('eastAsia',cn),('ascii',latin),('hAnsi',latin),('cs',latin)]:f.set(qn('w:'+k),v)
    for nm in ('spacing','kern'):
        el=pr.find(qn('w:'+nm))
        if el is not None:pr.remove(el)
    return x
def fmt(p,leading=17.6,before=0,after=4,keep=False):
    f=p.paragraph_format;f.space_before=Pt(before);f.space_after=Pt(after);f.line_spacing=Pt(leading)
    f.keep_with_next=keep;f.widow_control=True
    pr=p._element.get_or_add_pPr()
    for nm in ('pBdr','contextualSpacing'):
        el=pr.find(qn('w:'+nm))
        if el is not None:pr.remove(el)
    pr.append(xml('snapToGrid',val='0'))
    pr.append(xml('autoSpaceDE',val='0'));pr.append(xml('autoSpaceDN',val='0'))
for n,s,l in [('Normal',11,18),('Title',23,32),('Heading 1',19,28),('Heading 2',14,22),('Heading 3',12,19),('Footer',9,14)]:
    st=doc.styles[n];font(st,s,n not in ('Normal','Footer'),'000000');fmt(st,l)
    if n!='Normal':st.base_style=doc.styles['Normal']
def addtxt(p,txt,size=11,col='1B2228',bold=False):
    for m in re.split(r'(\*\*.*?\*\*|~[^~]+~)',txt):
        if not m:continue
        if m.startswith('**'):font(p.add_run(m[2:-2]),size,True,'000000')
        elif m.startswith('~'):font(p.add_run(m[1:-1]),size-0.8,False,'163955','Consolas')
        else:font(p.add_run(m),size,bold,col)
    return p
def para(t,b=0,a=4,size=11,l=17.5,keep=False):
    p=doc.add_paragraph();fmt(p,l,b,a,keep);addtxt(p,t,size);return p
def head(t,level=2):
    st={0:'Title',1:'Heading 1',2:'Heading 2'}[level]
    size=[23,19,14][level]
    p=doc.add_paragraph(style=st)
    fmt(p,[32,28,22][level],0 if level<2 else 8, [1,7,4][level],True)
    if level==1:p.paragraph_format.page_break_before=True
    font(p.add_run(t),size,True,'000000')
    return p
def small(t,b=0,a=3):
    p=doc.add_paragraph();fmt(p,15,b,a);addtxt(p,t,10,'344655');return p
def grid(data,widths,body=10.5,leading=16.5,vpad=4):
    table=doc.add_table(rows=len(data),cols=len(data[0]))
    table.autofit=False;table.alignment=WD_TABLE_ALIGNMENT.CENTER
    pr=table._tbl.tblPr;tw=pr.find(qn('w:tblW'));tw.set(qn('w:w'),str(round(width*20)));tw.set(qn('w:type'),'dxa')
    border=xml('tblBorders')
    for e in ('top','bottom','left','right','insideH','insideV'):border.append(xml(e,val='single',sz='5',space=0,color='D9D9D9'))
    pr.append(border)
    pad=xml('tblCellMar')
    for side,num in [('top',vpad),('bottom',vpad),('left',7),('right',7)]:pad.append(xml(side,w=int(num*20),type='dxa'))
    pr.append(pad)
    for j,w in enumerate(widths):table.columns[j].width=Pt(w)
    for i,line in enumerate(data):
        row=table.rows[i];rprop=row._tr.get_or_add_trPr();rprop.append(xml("cantSplit"))
        if not i:rprop.append(xml("tblHeader"))
        for j,val in enumerate(line):
            c=table.cell(i,j);c.width=Pt(widths[j]);c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            tc=c._tc.get_or_add_tcPr();tc.append(xml('shd',val='clear',fill='254765' if not i else ('FFFFFF' if i%2 else 'F3F6F8')))
            p=c.paragraphs[0];fmt(p,leading if i else 16,0,0)
            p.alignment=WD_ALIGN_PARAGRAPH.LEFT
            if not i:font(p.add_run(val),10.5,True,'FFFFFF')
            else:addtxt(p,val,body,'151D24',j==0)
    return table
def mono(lines):
    p=doc.add_paragraph();fmt(p,15.3,0,5)
    for i,t in enumerate(lines):
        r=font(p.add_run(t),10.2,False,'153B58','Consolas')
        if i<len(lines)-1:r.add_break()
def footer():
    p=sec.footer.paragraphs[0];fmt(p,14,0,0)
    p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    font(p.add_run('论文交接任务书      /      '),9,False,'485863')
    r=font(p.add_run(),9,True,'283C50');r._r.append(xml('fldChar',fldCharType='begin'))
    q=xml('instrText');q.set(qn('xml:space'),'preserve');q.text=' PAGE ';r._r.append(q)
    r._r.append(xml('fldChar',fldCharType='separate'));font(p.add_run('1'),9,True,'283C50')
    p.add_run()._r.append(xml('fldChar',fldCharType='end'))
doc.core_properties.title='AI 与劳动需求论文交接任务书'
doc.core_properties.subject='Leisure, Unemployment, and Artificial Intelligence'
doc.core_properties.author='AI Labor Model 课题组'
doc.core_properties.comments=''

head('AI 与劳动需求论文交接任务书',0)
p=doc.add_paragraph();fmt(p,18,0,10)
font(p.add_run('Leisure, Unemployment, and Artificial Intelligence'),12,False,'000000','Cambria',italic=True)
font(p.add_run('       交接版本  32d0d00'),9.5,False,'42596C')
para('**本轮只完善现稿和项目文件。** 请始终从企业的选择出发。人工智能可以节省总工时，为什么企业会裁减岗位，而不让每个人都少工作一点？沿用劳动者一侧的外生设定，不扩展模型或另做实证。')
para('**从主稿开始。** 先读 ~paper/ai_labor.pdf~，在 ~paper/ai_labor.tex~ 和同目录的 ~ai_labor.bib~ 上修改。先按末页步骤复现原稿，再核算、补证和改写，最后重建整篇论文。')
head('逐段改写英文')
para('**先用自己的话讲清机制。** 合上原稿，讲清企业的选择、代价和结论成立的条件。再逐段改写摘要、正文、证明、附录和图表说明。删掉重复设问、空泛评价和只预告下文的句子。')
para('**引言只提一次核心问题。** 从凯恩斯对技术性失业的担忧，过渡到全员缩时的可能性，再说明多留一名员工的价值。结果段先交代比较对象和数量级，再解释原因。')
para('例如，比较表 4 中价格为 1.25 和 1 的两行，可以直接写出总工时与人均工时的不同走向。',a=2)
p=doc.add_paragraph();fmt(p,16.5,0,5);p.paragraph_format.left_indent=Pt(13)
font(p.add_run('At the lower AI price, the firm uses fewer hours of human labor overall, but each remaining employee works about four minutes longer per week.'),11.5,False,'182A3B','Cambria',italic=True)
para('**区分岗位和失业、缩时和闲暇。** 减员使员工面临失业风险，实际失业取决于再就业。缩时给闲暇留下空间，员工如何使用这段时间仍需另外观察。')
head('逐条补足假设的依据')
para('以 ~docs/design/ai-references.md~ 为线索逐篇查原文。优先补直接支持假设的期刊论文，在设定出现处解释依据。技术性假设要交代用途和适用范围。',a=6)
grid([
 ['核查位置','需要回答的问题'],
 ['第 2 节  岗位成本','哪些费用会随撤岗消失？加班溢价能否支持短工时区间也严格凸？区分经验依据、归一化和求解条件。'],
 ['第 3 至 4 节  AI 服务','区分辅助员工与独立完成任务。按量收费能支持什么？另行解释容量、部署成本和永久价格冲击的处理。'],
 ['第 5 至 6 节  保岗与参数','区分缩时补贴与企业保岗承诺。核对表 1 的来源和单位，分清沿用文献的参数与本稿的示例值。']
],[144,344],10.5,16.3,4)
small('引文核对表逐条列出稿件位置、原文页码或表号、支持范围和建议改法。单列未核实或证据相反的条目。',6,0)

head('推导与数值核验',1)
para('**从定义出发独立复推。** 逐式核对正文和四个附录，覆盖全部七个命题和两个推论。记录公式编号、前提、关键步骤和疑点，尤其留意以下环节。',a=7)
grid([
 ['位置','逐项核对'],
 ['第 2 至 4 节\n命题 1 和 2','重算工时分解、静态最优解和弹性。对照附录 A 核查边界条件、边界的存在唯一性与最优性验证。'],
 ['第 4.3 至 4.4 节\n命题 3 和推论 1','从两条矩条件重推严格排序，核对降价方向、两端极限和临界价唯一性。分别证明人均工时最低与合计缩时最大，指出标准工时起点用在哪一步。'],
 ['附录 B\n非 CES 反例','逐条验证技术假设，复算反例。说明为什么净替代为正仍不足以保证工时反转。'],
 ['第 4.5 至 5.1 节\n命题 4 和 5','按全员留任时的工时配对。分别检查均不裁、仅一家裁和两家均裁的情形，核对延迟裁员的瞬时损失率。'],
 ['第 5 节与附录 C\n命题 6 和 7','允许扩招，分别核对自然流失和维持初始人数两种承诺。核查延长期限的严格性、补招成本与无 AI 基准。区分精确值和上下界。'],
 ['第 7 节与附录 A.5\n推论 2','剔除初始裁员和自然流失。分开验证长期均值和共同需求路径下任意后续区间的排序。检查零漂移情形。']
],[122,366],10.5,16,4)
head('用独立计算核对结果')
small('代码位于 src/research/ 下。核读 bb_ai.py、bb_counterexample.py、bb_retention.py 和 paper_ai.py。',0,3)
para('先查无 AI、替代弹性等于需求弹性、临界价两侧和保岗期限趋零的情况。对照附录 D 加密网格、检查残差，用双侧差分核对导数，写明容差依据。')
para('**核对现稿数值。** 用未取整数据复算，再与全文及图表核对。记录偏差，定位首个不一致的步骤。',b=2,a=6)
grid([
 ['定位','应能解释并复算的数值'],
 ['表 2 与图 1','全员留任时均为每周 38 小时。需求冲击组保留全员，AI 组减员约 1.18%，留任者每周约 38.114 小时。'],
 ['表 3 与图 2','AI 价格为 1 时，总工时节省 17.84%，其中岗位减少贡献 13.92 个百分点，留任者缩时贡献 3.92 个百分点。'],
 ['表 6','AI 价格为 1 时，维持初始人数下限一年的增量成本占初始年度用工成本的 0.8591% 至 0.8675%。检查无 AI 基准的扣除方法。']
],[105,383],10.4,16,4)

head('项目补齐与交付',1)
para('**补齐根目录 README。** 目前根说明为空。请写明主稿入口、环境依赖、命令顺序及输出位置。标明 ~outputs/~ 中的早期引言和 ~scripts/~ 中的旧审稿脚本，避免与主稿混用。')
head('从干净副本重建整篇论文')
para('**1  生成数据并运行测试。** 在仓库根目录依次执行。使用 uv 管理 Python 3.12，保留环境版本、测试摘要和失败时的复现步骤。',a=3)
mono(['uv run --no-project --python 3.12 -m src.research.bb_ai','uv run --no-project --python 3.12 -m src.research.paper_ai','uv run --frozen python -m pytest -q'])
para('先更新 ~data/results/bb_ai.csv~ 的 54 组结果，避免第二步混入旧数据。核对 11 份表体、3 份绘图数据及 ~thresholds.tex~。表 1 直接写在主稿中，另核参数。')
para('**2  重编并检查四张图。** 在 ~paper/figures/~ 用 pdfLaTeX 分别编译 demand、savings、price 和 firing。检查数据列、横轴方向、单位、图例、虚线位置与图注。现有回归测试比对源数据，成图仍需逐张检查。')
para('**补一张图表来源清单。** 每张图表列出生成函数、参数、数据文件与列名、排版文件和正文位置。例如，图 2 与图 3 共用 ~price.dat~，其中图 2 叠加 shorter 和 lost 两列。')
para('**让阈值标签随数据更新。** ~savings.tex~ 的竖线位置读取阈值文件，标签 1.289 和 1.177 却是手填的。当前取整一致。请让标签也从同一数值取三位小数，重编后核对两处标记。')
para('**3  编译全文。** 使用新图重建主稿，分别检查 JF、RFS、JFE 的作者、年份、卷页和 DOI。核对编号、交叉引用、图表分页及符号，消除未定义引用和版面溢出。确认最终 PDF 与源文件一致。')
small('具体命令见 docs/design/ 下的 ai-revision.md 第五部分、ai-second-revision.md 和 ai-references.md。',0,5)
head('交回材料和验收标准')
grid([
 ['交回材料','验收标准'],
 ['论文与书目','交回可编译的 TeX、BibTeX、样式文件和最新 PDF，附可逐段查看的修改记录及引文核对表。'],
 ['推导与问题记录','逐项标明已核、已修或待讨论。对影响命题方向、适用条件或关键数值的疑点，先报告位置、证据与影响，保留原稿。'],
 ['复现材料','交齐说明、图表清单、代码和结果。修正计算错误时补回归测试。干净副本可重建，排除本机路径及缓存。']
],[125,363],10.5,16,4.5)
small('对照 docs/design/bb-replication.md 复核 Bentolila 与 Bertola 原表的已知差异，注明是否影响本稿。',6,0)

doc.save('docs/AI论文项目交接任务书.docx')

