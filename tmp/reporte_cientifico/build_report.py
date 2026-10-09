from pathlib import Path
import re
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

root=Path('/Users/ceferinocastrocastro/Huerto2027')
source=root/'output/reporte_cientifico/Reporte_Huerto2027_Smart_Village_Ancestral.md'
doc=Document()
sec=doc.sections[0]
sec.page_height=Cm(29.7); sec.page_width=Cm(21)
sec.top_margin=Cm(2.1); sec.bottom_margin=Cm(2)
sec.left_margin=Cm(2.3); sec.right_margin=Cm(2.3)
normal=doc.styles['Normal']; normal.font.name='Calibri'; normal.font.size=Pt(11)
normal.paragraph_format.space_after=Pt(7)
normal.paragraph_format.line_spacing=1.12
for element in doc.styles.element.iter():
    for child in list(element):
        if child.tag == qn('w:pBdr'):
            element.remove(child)
for name,size in [('Title',25),('Heading 1',16),('Heading 2',12)]:
    st=doc.styles[name]; st.font.name='Calibri'; st.font.size=Pt(size)
    st.font.color.rgb=RGBColor.from_string('000000')
    st.paragraph_format.space_before=Pt(14); st.paragraph_format.space_after=Pt(8)
    st.paragraph_format.keep_with_next=True
for line in source.read_text().splitlines():
    if not line.strip(): continue
    if line.startswith('# '): doc.add_paragraph(line[2:], 'Title')
    elif line.startswith('## '):
        p=doc.add_paragraph(line[3:], 'Heading 1')
        if line == '## Referencias verificadas': p.paragraph_format.page_break_before=True
    elif line.startswith('### '): doc.add_paragraph(line[4:], 'Heading 2')
    elif line.startswith('- '): doc.add_paragraph(line[2:], 'List Bullet')
    elif re.match(r'^\d+\. ',line): doc.add_paragraph(re.sub(r'^\d+\. ','',line), 'List Number')
    else: doc.add_paragraph(line)
footer=sec.footer.paragraphs[0]; footer.alignment=2
run=footer.add_run(); run.font.size=Pt(9)
field=OxmlElement('w:fldSimple'); field.set(qn('w:instr'),'PAGE'); run._r.addnext(field)
doc.core_properties.title='Huerto2027 como infraestructura para una Smart Village ancestral'
doc.core_properties.subject='Reporte técnico y científico para el desarrollo de una publicación'
doc.core_properties.author=''
out=source.with_suffix('.docx');doc.save(out)
print(out)
print('Palabras',len(source.read_text().split()))
