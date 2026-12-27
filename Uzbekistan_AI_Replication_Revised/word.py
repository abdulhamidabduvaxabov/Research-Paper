from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
d=Document('draft.docx');s=d.sections[0];s.left_margin=s.right_margin=Inches(.95);s.top_margin=s.bottom_margin=Inches(.9)
ps=d.paragraphs
for p in ps[2:5]:ps[0]._p.addprevious(p._p)
k=j=t=e=0
for i,p in enumerate(ps):
 fmt=p.paragraph_format;fmt.space_before=Pt(0);fmt.space_after=Pt(6);fmt.line_spacing=1.12
 size=11
 if i in (19,78,108):fmt.page_break_before=True
 if 97<=i<=118:size=10;fmt.keep_together=True
 if p.style.name=='Heading 1':
  k+=1;j=0
  if k<10:p.text=str(k)+'   '+p.text
  if k in [2,3,4,5,6,7,8,10,11]:fmt.page_break_before=True
  size=15;fmt.space_before=Pt(6)
 if p.style.name=='Heading 2':
  j+=1;p.text=f'{k}.{j}   '+p.text;size=12
 if p.style.name=='Table Caption':
  t+=1;p._p.insert(1,p.add_run(f'Table {t}.  ')._r);fmt.keep_with_next=True;p.alignment=1
 if i in (0,2,3,4):p.alignment=1;size={2:19,3:13,4:11,0:12}[i]
 if p.text.startswith('Notes:'):size=9;fmt.space_before=Pt(4)
 if not p.text and 'm:oMath' in p._p.xml:
  e+=1;p.alignment=1;p.add_run(f'     ({e})')
 for r in p.runs:
  r.font.name='Times New Roman';r.font.size=Pt(size);r.font.color.rgb=RGBColor(0,0,0)
  if i==2 or p.style.name.startswith('Heading'):r.bold=True
for idx,table in enumerate(d.tables):
 widths=[[2.95,1.1,.85,.95,.75],[2,1.5,1.9,1.2],[2.0,1.0,1,1.3,1.3],[4.1,1.25,1.25],[.8,2.2,1.1,1.1,1.4],[2.1,1.6,1.2,1.7]][idx]
 table.autofit=False
 for col,w in zip(table.columns,widths):col.width=Inches(w)
 for i,row in enumerate(table.rows):
  for m,cell in enumerate(row.cells):
   cell.width=Inches(widths[m]);b=OxmlElement('w:tcBorders')
   for edge in ['top','bottom']:
    a=OxmlElement('w:'+edge);a.set(qn('w:val'),'single' if (edge=='top' and (i==0 or (i==[7,3,6,6,0,6][idx]))) or (edge=='bottom' and i in [[1,7],[0,3],[0,7],[0,8],[0,5],[0,6]][idx]) else 'nil');a.set(qn('w:sz'),'6');b.append(a)
   cell._tc.get_or_add_tcPr().append(b)
   for p in cell.paragraphs:
    p.alignment=2 if m else 0;p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2)
    for r in p.runs:r.font.name='Times New Roman';r.font.size=Pt(10)
p=s.footer.paragraphs[0];p.alignment=1;f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),'PAGE');p._p.append(f)
assert e==7 and t==6
d.core_properties.title='The Gap Between AI Exposure and Reported Workplace Use: Evidence from Uzbekistan'
d.save('Uzbekistan_AI_Exposure_Revised.docx')
