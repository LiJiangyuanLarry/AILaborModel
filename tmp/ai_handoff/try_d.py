from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt
d=Document()
s=d.styles["Normal"]
s.font.name="Calibri"
s.font.size=Pt(12)
s._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
d.add_paragraph("试读这份文档。完稿交接文件测试 ABC 。岗位工时。")
d.save('tmp/ai_handoff/sample.docx')
