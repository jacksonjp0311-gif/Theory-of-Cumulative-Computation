from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
p=Path(__file__).parent
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='PaperTitle',fontName='Helvetica-Bold',fontSize=26,leading=30,textColor=HexColor('#142A40'),spaceAfter=10))
styles.add(ParagraphStyle(name='PaperSub',fontName='Helvetica',fontSize=14,leading=18,textColor=HexColor('#227A88'),spaceAfter=15))
styles.add(ParagraphStyle(name='Section',fontName='Helvetica-Bold',fontSize=13,leading=17,textColor=HexColor('#142A40'),spaceBefore=14,spaceAfter=7,keepWithNext=True))
styles.add(ParagraphStyle(name='PaperBody',fontName='Helvetica',fontSize=10,leading=15,spaceAfter=8))
story=[]
for line in (p/'whitepaper.md').read_text(encoding='utf-8-sig').splitlines():
    if not line: continue
    tag,text=('PaperTitle',line[2:]) if line.startswith('# ') else ('PaperSub',line[3:]) if line.startswith('## ') else ('Section',line[4:]) if line.startswith('### ') else ('PaperBody',line)
    story.append(Paragraph(escape(text),styles[tag]))
def page(c,d):
    c.setStrokeColor(HexColor('#227A88')); c.line(48,45,564,45)
    c.setFont('Helvetica',8); c.setFillColor(HexColor('#536775'))
    c.drawString(48,31,'CUMULATIVE COMPUTATION  |  Research draft v0.1.0')
    c.drawRightString(564,31,str(d.page))
SimpleDocTemplate(str(p/'whitepaper.pdf'),pagesize=letter,rightMargin=48,leftMargin=48,topMargin=48,bottomMargin=60,title='The Theory of Cumulative Computation',author='James Paul Jackson').build(story,onFirstPage=page,onLaterPages=page)
