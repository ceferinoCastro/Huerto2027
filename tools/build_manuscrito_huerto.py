from pathlib import Path
from datetime import date
from PIL import Image, ImageOps, ImageDraw, ImageFont

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path('/Users/ceferinocastrocastro/Huerto2027')
OUT = ROOT / 'output' / 'manuscrito_articulo'
ASSETS = OUT / 'assets'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS.mkdir(parents=True, exist_ok=True)

DOCX_PATH = OUT / 'Borrador_Articulo_Huerto_Vivo_Escolar.docx'
PHOTO_PATH = Path('/Users/ceferinocastrocastro/Downloads/WhatsApp Image 2026-11-06 at 14.17.46 (1).jpeg')

GREEN = '#315C4A'
GREEN2 = '#6F8F7E'
SAND = '#D7C3A3'
COPPER = '#A85D38'
INK = '#222222'
LIGHT = '#F2F4F1'


def save_architecture():
    canvas = Image.new('RGB', (2200, 1120), 'white')
    d = ImageDraw.Draw(canvas)
    font_path = '/System/Library/Fonts/Supplemental/Arial.ttf'
    bold_path = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
    fb = ImageFont.truetype(bold_path, 30)
    ft = ImageFont.truetype(font_path, 25)
    fs = ImageFont.truetype(font_path, 22)
    title_font = ImageFont.truetype(bold_path, 39)
    boxes = [
        (60, 275, 430, 300, 'CAPA FÍSICA', 'ATMOS 14 · TEROS 12/21\nHI981420 · medición manual', GREEN),
        (585, 275, 410, 300, 'ADQUISICIÓN', 'Dataloggers y archivos\nControl de identidad y tiempo', GREEN2),
        (1110, 275, 410, 300, 'SERVICIOS', 'API FastAPI\nNormalización y validación', COPPER),
        (1635, 275, 430, 300, 'PERSISTENCIA', 'MongoDB\nLecturas, campañas e historial', GREEN),
        (390, 710, 540, 260, 'INTERFAZ EDUCATIVA', 'Aire · planta · suelo · raíces · agua\nÚltimo valor e históricos', GREEN),
        (1270, 710, 540, 260, 'INTERFAZ ADMINISTRATIVA', 'Sensores · Hanna · plantas\nCampañas y carteles', COPPER),
    ]
    for x, y, w, h, title, text, color in boxes:
        d.rounded_rectangle((x, y, x+w, y+h), radius=18, outline=color, width=5, fill='white')
        d.text((x+28, y+28), title, font=fb, fill=color)
        d.multiline_text((x+28, y+95), text, font=ft, fill=INK, spacing=14)
    def arrow(a, b):
        d.line((a, b), fill='#6B6B6B', width=6)
        bx, by = b
        if abs(bx-a[0]) > abs(by-a[1]):
            pts = [(bx,by),(bx-22,by-13),(bx-22,by+13)]
        else:
            pts = [(bx,by),(bx-13,by-22),(bx+13,by-22)]
        d.polygon(pts, fill='#6B6B6B')
    for a,b in [((490,425),(585,425)),((995,425),(1110,425)),((1520,425),(1635,425)),
                ((790,575),(690,710)),((1315,575),(1410,710)),((1850,575),(1650,710))]:
        arrow(a,b)
    title = 'Flujo de observación y consulta'
    tw = d.textbbox((0,0), title, font=title_font)[2]
    d.text(((2200-tw)/2, 80), title, font=title_font, fill=INK)
    note = 'La arquitectura separa adquisición, persistencia y presentación para conservar procedencia y trazabilidad.'
    nw = d.textbbox((0,0), note, font=fs)[2]
    d.text(((2200-nw)/2, 1050), note, font=fs, fill='#555555')
    path = ASSETS / 'figura_arquitectura.png'
    canvas.save(path, optimize=True)
    return path


def save_phases():
    canvas = Image.new('RGB', (2240, 880), 'white')
    d = ImageDraw.Draw(canvas)
    font_path = '/System/Library/Fonts/Supplemental/Arial.ttf'
    bold_path = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
    fb = ImageFont.truetype(bold_path, 28)
    ft = ImageFont.truetype(font_path, 24)
    fn = ImageFont.truetype(bold_path, 30)
    xs = [180, 610, 1040, 1470, 1900]
    titles = ['1. Contexto', '2. Prototipado', '3. Validación', '4. Pilotaje', '5. Transferencia']
    texts = [
        'Problema territorial\ny requisitos',
        'Sensores, comunicación,\ndatos e interfaces',
        'Huayquique:\npruebas integradas',
        'Cinco escuelas:\ninstalación y ajuste',
        'Puesta en marcha,\nmanuales y capacitación',
    ]
    colors = [GREEN, GREEN2, COPPER, GREEN, COPPER]
    d.line((180, 430, 1900, 430), fill='#A0A0A0', width=6)
    for i, (x, t, s, c) in enumerate(zip(xs, titles, texts, colors)):
        d.ellipse((x-42,388,x+42,472), fill=c)
        nb = d.textbbox((0,0), str(i+1), font=fn)
        d.text((x-(nb[2]-nb[0])/2, 430-(nb[3]-nb[1])/2-3), str(i+1), font=fn, fill='white')
        tb = d.textbbox((0,0), t, font=fb)
        d.text((x-(tb[2]-tb[0])/2, 165), t, font=fb, fill=c)
        lines = s.split('\n')
        yy = 230
        for line in lines:
            bb = d.textbbox((0,0), line, font=ft)
            d.text((x-(bb[2]-bb[0])/2, yy), line, font=ft, fill=INK)
            yy += 35
    note = 'Iteración documentada: requisitos → construcción → prueba → despliegue → uso'
    bb = d.textbbox((0,0), note, font=ft)
    d.text(((2240-(bb[2]-bb[0]))/2, 690), note, font=ft, fill='#555555')
    path = ASSETS / 'figura_fases.png'
    canvas.save(path, optimize=True)
    return path


def save_photo():
    im = Image.open(PHOTO_PATH)
    im = ImageOps.exif_transpose(im).convert('RGB')
    # La fotografía seleccionada no contiene rostros ni personas identificables.
    max_w = 1800
    if im.width > max_w:
        h = int(im.height * max_w / im.width)
        im = im.resize((max_w, h), Image.Resampling.LANCZOS)
    path = ASSETS / 'figura_medicion_masa.jpg'
    im.save(path, quality=92, optimize=True)
    return path


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tc_pr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=80, start=100, bottom=80, end=100):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn(f'w:{m}'))
        if node is None:
            node = OxmlElement(f'w:{m}')
            tcMar.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')


def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader')
    tblHeader.set(qn('w:val'), 'true')
    trPr.append(tblHeader)


def set_keep_with_next(paragraph, keep=True):
    pPr = paragraph._p.get_or_add_pPr()
    node = pPr.find(qn('w:keepNext'))
    if keep and node is None:
        node = OxmlElement('w:keepNext')
        pPr.append(node)
    elif not keep and node is not None:
        pPr.remove(node)


def set_keep_lines(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    if pPr.find(qn('w:keepLines')) is None:
        pPr.append(OxmlElement('w:keepLines'))


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run('Página ')
    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve'); instrText.text = 'PAGE'
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1); run._r.append(instrText); run._r.append(fldChar2)


def set_font(run, name='Times New Roman', size=11, bold=None, italic=None, color=None):
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn('w:ascii'), name)
    run._element.get_or_add_rPr().rFonts.set(qn('w:hAnsi'), name)
    run._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'), name)
    run.font.size = Pt(size)
    if bold is not None: run.bold = bold
    if italic is not None: run.italic = italic
    if color: run.font.color.rgb = RGBColor.from_string(color)


def add_text(doc, text='', bold=False, italic=False, align=None, first_line=True, space_after=5, keep=False):
    p = doc.add_paragraph()
    if align is not None: p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(space_after)
    if first_line:
        p.paragraph_format.first_line_indent = Cm(0.7)
    r = p.add_run(text)
    set_font(r, size=10.5, bold=bold, italic=italic)
    if keep: set_keep_lines(p)
    return p


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f'Heading {level}')
    p.paragraph_format.space_before = Pt(10 if level == 1 else 7)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_font(r, size=12.5 if level == 1 else 11.2, bold=True, color='1F1F1F')
    return p


def add_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_font(r, size=9, italic=True, color='444444')
    return p


def add_table(doc, headers, rows, widths=None, font_size=8.4):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for i, h in enumerate(headers):
        c = hdr.cells[i]
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        set_cell_shading(c, 'E6ECE8')
        set_cell_margins(c)
        if widths: c.width = Cm(widths[i])
        p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_after = Pt(0)
        rr = p.add_run(h); set_font(rr, size=font_size, bold=True, color='24483A')
    for ridx, row in enumerate(rows):
        cells = table.add_row().cells
        for i, val in enumerate(row):
            c = cells[i]
            set_cell_margins(c)
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            if ridx % 2 == 1: set_cell_shading(c, 'F7F8F7')
            if widths: c.width = Cm(widths[i])
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            rr = p.add_run(str(val)); set_font(rr, size=font_size)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)
    return table


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.left_indent = Cm(0.7)
        p.paragraph_format.first_line_indent = Cm(-0.35)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.35
        r = p.add_run(item); set_font(r, size=10.2)


def build_docx():
    arch = save_architecture()
    phases = save_phases()
    photo = save_photo()

    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.35)
    sec.bottom_margin = Cm(2.25)
    sec.left_margin = Cm(2.6)
    sec.right_margin = Cm(2.4)
    sec.header_distance = Cm(1.0)
    sec.footer_distance = Cm(1.0)

    # Numeración continua de líneas, habitual en manuscritos para revisión por pares.
    sectPr = sec._sectPr
    ln = OxmlElement('w:lnNumType')
    ln.set(qn('w:countBy'), '1')
    ln.set(qn('w:restart'), 'continuous')
    ln.set(qn('w:distance'), '360')
    sectPr.append(ln)

    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Times New Roman'
    normal._element.rPr.rFonts.set(qn('w:ascii'), 'Times New Roman')
    normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    normal.font.size = Pt(10.5)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(5)
    for level in [1, 2, 3]:
        st = styles[f'Heading {level}']
        st.font.name = 'Times New Roman'
        st._element.rPr.rFonts.set(qn('w:ascii'), 'Times New Roman')
        st._element.rPr.rFonts.set(qn('w:hAnsi'), 'Times New Roman')
        st.font.color.rgb = RGBColor(31,31,31)
        st.font.bold = True

    header = sec.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.LEFT
    hr = header.add_run('HUERTO VIVO ESCOLAR  ·  BORRADOR DE MANUSCRITO')
    set_font(hr, name='Arial', size=8, bold=True, color='315C4A')
    add_page_number(sec.footer.paragraphs[0])
    for r in sec.footer.paragraphs[0].runs: set_font(r, name='Arial', size=8, color='555555')

    # Portada
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(44)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run('Huerto Vivo Escolar: diseño, implementación y verificación técnica de una plataforma IoT para huertos escolares en el desierto de Tarapacá')
    set_font(r, size=18, bold=True, color='1F1F1F')

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run('Huerto Vivo Escolar: Design, Implementation and Technical Verification of an IoT Platform for School Gardens in the Tarapacá Desert')
    set_font(r, size=12, italic=True, color='444444')

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run('Artículo de diseño e implementación de sistema · Borrador para revisión interna')
    set_font(r, name='Arial', size=10, bold=True, color='315C4A')
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Fecha de corte de la evidencia: 7 de noviembre de 2026')
    set_font(r, name='Arial', size=9, color='555555')

    doc.add_paragraph().paragraph_format.space_after = Pt(22)
    box = doc.add_table(rows=1, cols=1)
    box.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = box.cell(0,0)
    set_cell_shading(cell, 'EEF2EF')
    set_cell_margins(cell, top=180, bottom=180, start=220, end=220)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(4)
    rr = p.add_run('Alcance del manuscrito')
    set_font(rr, name='Arial', size=10, bold=True, color='315C4A')
    p = cell.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    rr = p.add_run('Describe el artefacto tecnológico, su proceso de desarrollo y el despliegue territorial. No presenta todavía una evaluación causal del aprendizaje estudiantil ni de la utilidad docente; esas preguntas corresponden a la siguiente fase de investigación.')
    set_font(rr, size=9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(18)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Formato editorial aplicado: A4 · márgenes 2,4–2,6 cm · Times New Roman 10,5/11 pt · interlineado 1,5 · numeración continua de líneas · referencias con DOI')
    set_font(r, name='Arial', size=8.5, color='666666')
    doc.add_page_break()

    add_heading(doc, 'Resumen', 1)
    add_text(doc, 'Los huertos escolares instrumentados permiten vincular observaciones ambientales, cultivo y análisis de datos, pero su operación en escuelas rurales exige integrar sensores heterogéneos, conectividad, trazabilidad y una interfaz comprensible. Este trabajo describe el diseño, la implementación y la verificación técnica de Huerto Vivo Escolar, una plataforma de Internet de las Cosas desarrollada para un prototipo en Huayquique y su posterior despliegue en establecimientos de Pica, La Tirana, Huara, Camiña y Colchane, en la Región de Tarapacá, Chile. Se adoptó un estudio de caso de ingeniería orientado por ciencia del diseño, reconstruido en cinco fases: caracterización del contexto; selección y prototipado tecnológico; prueba integrada en Huayquique; pilotaje territorial; y puesta en marcha con materiales y capacitación. La arquitectura combina sensores ambientales y de suelo, registros de calidad de agua y mediciones manuales de plantas con una API FastAPI, persistencia MongoDB y dos interfaces web. El modelo implementado representa once variables educativas agrupadas en aire, planta, suelo, raíces y agua. La revisión del repositorio identificó funciones para consulta histórica, asociaciones de sensores, campañas de cultivo, importación de registros Hanna y trazabilidad de cambios. En una ejecución local de la suite se aprobaron 179 de 184 casos, con cuatro discrepancias y una omisión. Fuentes institucionales y evidencia fotográfica confirman el despliegue del programa y actividades de medición, pero no sustituyen métricas de disponibilidad ni evaluación educativa. La contribución principal es una arquitectura reproducible y un proceso de despliegue adaptado a condiciones de aridez y diversidad territorial. Se concluye que la factibilidad tecnológica está suficientemente documentada para un artículo de sistema, mientras que las afirmaciones sobre aprendizaje, apropiación cultural y utilidad docente requieren una evaluación posterior con profesores y datos operacionales por establecimiento.', first_line=False)
    p = add_text(doc, first_line=False, space_after=8)
    r = p.add_run('Palabras clave: '); set_font(r, size=10, bold=True)
    r = p.add_run('Internet de las Cosas; huerto escolar; escuela rural; agricultura inteligente; educación ambiental; Tarapacá; conocimiento indígena.'); set_font(r, size=10)

    add_heading(doc, 'Abstract', 1)
    add_text(doc, 'Instrumented school gardens can connect environmental observation, cultivation and data analysis; however, operation in rural schools requires the integration of heterogeneous sensors, connectivity, traceability and an understandable interface. This paper describes the design, implementation and technical verification of Huerto Vivo Escolar, an Internet of Things platform developed from a prototype in Huayquique and subsequently deployed in schools located in Pica, La Tirana, Huara, Camiña and Colchane, Tarapacá Region, Chile. A design-science-oriented engineering case study was reconstructed in five phases: context characterization; technology selection and prototyping; integrated testing in Huayquique; territorial piloting; and commissioning with educational materials and training. The architecture combines environmental and soil sensors, water-quality records and manual plant measurements with a FastAPI service, MongoDB persistence and two web interfaces. The implemented model represents eleven educational variables organized into air, plant, soil, roots and water. Repository inspection identified functions for historical queries, sensor associations, crop campaigns, Hanna record import and change traceability. A local test-suite run passed 179 of 184 cases, with four discrepancies and one skipped case. Institutional sources and photographic evidence support the reported territorial deployment and measurement activities, but do not replace availability metrics or educational evaluation. The main contribution is a reproducible architecture and a deployment process adapted to arid and territorially diverse conditions. The technological feasibility is sufficiently documented for a system paper, whereas claims regarding learning, cultural appropriation and teacher usefulness require a subsequent evaluation with teachers and site-level operational data.', first_line=False)
    p = add_text(doc, first_line=False, space_after=8)
    r = p.add_run('Keywords: '); set_font(r, size=10, bold=True)
    r = p.add_run('Internet of Things; school garden; rural school; smart agriculture; environmental education; Tarapacá; Indigenous knowledge.'); set_font(r, size=10)

    add_heading(doc, '1. Introducción', 1)
    add_text(doc, 'La agricultura instrumentada mediante Internet de las Cosas (IoT) combina observación ambiental, redes de comunicación, almacenamiento y servicios de análisis para apoyar decisiones sobre cultivo y agua [1,2]. En contextos escolares, estas capacidades pueden convertir el huerto en una fuente de datos auténticos: los estudiantes observan fenómenos, comparan registros y relacionan variables físicas con el desarrollo vegetal. Sin embargo, la sola disponibilidad de sensores no crea una experiencia educativa. El sistema debe sostener la captura, conservar la procedencia de los datos, traducir magnitudes técnicas a representaciones comprensibles y ajustarse al tiempo y a los objetivos del profesorado.')
    add_text(doc, 'La literatura sobre huertos escolares describe oportunidades para el aprendizaje experiencial, la educación ambiental y la alimentación, pero también advierte heterogeneidad metodológica y resultados no siempre consistentes [3]. Los trabajos que integran redes de sensores en huertos académicos muestran factibilidad para observar parámetros y procesarlos en plataformas en la nube [4]. A su vez, experiencias de IoT en escuelas han identificado posibles avances en interpretación de datos, junto con barreras técnicas, curriculares y de liderazgo que limitan su incorporación sostenida [5]. Estas evidencias justifican distinguir dos preguntas: primero, si la infraestructura tecnológica funciona y puede desplegarse; segundo, si su uso mejora tareas docentes o aprendizajes específicos.')
    add_text(doc, 'Huerto Vivo Escolar se desarrolla en la Región de Tarapacá, caracterizada por aridez, gradientes costa–pampa–quebrada–altiplano y comunidades educativas vinculadas a territorios con presencia de pueblos originarios. La iniciativa LabAncestral presenta el huerto como aula viva del desierto y documenta un primer módulo en Huayquique más instalaciones en La Tirana, Pica, Huara, Camiña y Colchane [6–8]. En este marco, la tecnología no debe representarse como sustituto del conocimiento agrícola local. Su función pertinente es registrar fenómenos, facilitar preguntas y apoyar decisiones definidas con la comunidad. Cuando los datos se relacionan con conocimientos indígenas, su gobernanza debe considerar beneficio colectivo, autoridad para controlar, responsabilidad y ética, de acuerdo con los principios CARE [9].')
    add_text(doc, 'El objetivo de este artículo es describir y analizar el proceso de diseño, implementación, verificación y despliegue territorial de la plataforma IoT Huerto Vivo Escolar. Las preguntas que orientan el estudio son: (i) ¿qué arquitectura permite integrar observaciones ambientales, hídricas y vegetales en una plataforma escolar?, (ii) ¿qué fases y decisiones permitieron pasar del prototipo a cinco establecimientos?, y (iii) ¿qué evidencia técnica está disponible y qué aspectos deben completarse antes de atribuir efectos educativos?')

    add_heading(doc, '2. Contexto y formulación del problema', 1)
    add_heading(doc, '2.1. Desafío territorial y educativo', 2)
    add_text(doc, 'El problema de ingeniería consistió en disponer de un módulo de cultivo observable y de una plataforma capaz de reunir datos producidos por fuentes con diferente temporalidad y modo de acceso. Las variables ambientales y de suelo pueden registrarse automáticamente; la calidad del agua puede incorporarse mediante archivos de un equipo especializado; y el crecimiento de plantas requiere mediciones manuales. Esta heterogeneidad obliga a resolver identidad del sensor, tiempo de observación, unidad, procedencia, validación y asociación con una variable educativa.')
    add_text(doc, 'El problema educativo asociado es diferente: presentar valores no garantiza que profesores y estudiantes puedan formular preguntas, interpretar tendencias o integrarlas a actividades de 3.º y 4.º básico. Por ello, el presente estudio delimita su contribución a la infraestructura y a la visualización inicial. La utilidad pedagógica será objeto de una evaluación posterior centrada primero en profesores, quienes deberán comparar la versión anterior y la actual, priorizar funciones y evaluar una tercera versión derivada de esa retroalimentación.')
    add_heading(doc, '2.2. Posicionamiento como Smart Village ancestral', 2)
    add_text(doc, 'En este proyecto, la expresión Smart Village ancestral se usa como orientación socio-técnica: una infraestructura distribuida que conecta escuelas, universidad, datos ambientales y saberes del territorio. El calificativo ancestral no se atribuye a los sensores ni a la interfaz, sino al propósito de que la tecnología contribuya a la continuidad, valoración y enseñanza de conocimientos agrícolas situados. Esta interpretación exige participación comunitaria, atribución de conocimientos y acuerdos sobre acceso y reutilización de datos; no puede inferirse solo a partir de una instalación tecnológica.')

    add_heading(doc, '3. Materiales y métodos', 1)
    add_heading(doc, '3.1. Diseño del estudio y fuentes de evidencia', 2)
    add_text(doc, 'Se realizó un estudio de caso de ingeniería inspirado en ciencia del diseño, enfoque que genera conocimiento mediante la construcción y evaluación de artefactos [10]. La reconstrucción empleó cuatro fuentes: (a) código y documentación del repositorio con fecha de corte 7 de noviembre de 2026; (b) ejecución local de pruebas automatizadas; (c) antecedentes comunicados por el responsable del proyecto; y (d) fuentes institucionales y registro fotográfico del despliegue. La evidencia fue clasificada como verificada en código/prueba, documentada institucionalmente, aportada por el responsable o pendiente de verificación. Esta separación evita convertir una configuración de software o una actividad fotografiada en prueba de desempeño de toda la red.')

    add_caption(doc, 'Tabla 1. Fases reconstruidas del desarrollo y evidencia utilizada.')
    add_table(doc,
              ['Fase', 'Propósito', 'Actividades principales', 'Evidencia disponible'],
              [
                  ['1. Contexto', 'Delimitar problema y requisitos', 'Aridez, agua, conectividad, diversidad territorial y usos escolares', 'Fuentes institucionales; configuración de localidades; relato del proyecto'],
                  ['2. Prototipado', 'Seleccionar e integrar tecnologías', 'Sensores, comunicaciones, base de datos, API e interfaces', 'Código, modelos, rutas, documentación técnica'],
                  ['3. Validación en Huayquique', 'Probar el sistema integrado', 'Cultivo de lechuga, conexiones, captura, almacenamiento y visualización', 'Sitio configurado; descripción del piloto; faltan bitácoras y métricas'],
                  ['4. Pilotaje territorial', 'Replicar y ajustar en escuelas', 'Montaje, cultivo y pruebas funcionales en cinco establecimientos', 'Fuentes UNAP/LabAncestral; fotografías; fichas por sitio pendientes'],
                  ['5. Transferencia', 'Poner el sistema a disposición', 'Inauguración, material impreso, capacitación e interfaz en línea', 'Noticias institucionales y material visible; actas y evaluaciones pendientes'],
              ], widths=[2.3,3.1,5.5,5.4], font_size=7.8)

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(phases), width=Cm(16.0))
    add_caption(doc, 'Figura 1. Secuencia de desarrollo reconstruida. Las fases representan iteraciones de ingeniería y no un experimento educativo controlado.')

    add_heading(doc, '3.2. Arquitectura tecnológica', 2)
    add_text(doc, 'La solución adopta una arquitectura por capas. La capa física reúne sensores y mediciones manuales; la adquisición representa dataloggers y archivos; la capa de servicios normaliza y expone datos; la persistencia conserva lecturas, configuración e historial; y la presentación separa una interfaz educativa de una interfaz administrativa. El backend está implementado con FastAPI y modelos de validación; MongoDB se utiliza como almacenamiento documental. Las interfaces están construidas con tecnologías web y consultan la API para obtener valores recientes, resúmenes e históricos.')
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(arch), width=Cm(16.2))
    add_caption(doc, 'Figura 2. Arquitectura lógica de Huerto Vivo Escolar reconstruida a partir del repositorio.')

    add_heading(doc, '3.3. Instrumentación y variables', 2)
    add_text(doc, 'El modelo de software contempla sensores Zentra, un equipo multiparámetro Hanna y registros manuales. La presencia de un modelo en el código indica compatibilidad lógica, no confirma por sí misma que el mismo equipo, número de serie o configuración esté instalado en todos los establecimientos. Para una descripción metrológica completa deben incorporarse rangos, exactitud, profundidad, frecuencia, calibración y mantenimiento por sitio.')
    add_caption(doc, 'Tabla 2. Fuentes y variables representadas en la plataforma.')
    add_table(doc,
              ['Fuente', 'Modelo/modalidad', 'Variables en la plataforma', 'Modo de incorporación'],
              [
                  ['Zentra', 'ATMOS 14', 'Temperatura y humedad relativa del aire', 'Lecturas instrumentales'],
                  ['Zentra', 'TEROS 12', 'Temperatura y humedad del suelo', 'Lecturas instrumentales'],
                  ['Zentra', 'TEROS 21', 'Temperatura bajo tierra', 'Lecturas instrumentales'],
                  ['Zentra', 'Modelo por confirmar', 'Humectación foliar', 'Lecturas instrumentales'],
                  ['Hanna', 'HI981420', 'pH, conductividad eléctrica y temperatura del agua', 'Importación de archivo con identificación de equipo'],
                  ['Manual', 'Cinta/balanza/registro', 'Altura de planta y longitud de raíz; masa observable en actividades', 'Ingreso administrativo'],
              ], widths=[2.0,3.0,6.2,5.1], font_size=8.0)

    add_heading(doc, '3.4. Modelo de datos y funciones', 2)
    add_text(doc, 'Las colecciones y modelos distinguen lecturas instrumentales, escuelas, sensores, variables, dataloggers, asociaciones, carteles educativos, registros Hanna, asignaciones de equipos, mediciones de plantas, campañas y rangos esperados. El historial de campañas permite conservar cambios de estado y correcciones. Entre las funciones de la API se identificaron diagnóstico, consulta de última lectura, resúmenes, históricos, administración de asociaciones, importación de registros, cálculo de promedios de plantas y gestión de campañas.')
    add_text(doc, 'Para los archivos Hanna, el software contempla distintas codificaciones y separadores decimales, identificación de metadatos, detección de duplicados y marcas para registros sospechosos. Estas reglas son controles de calidad computacional; no equivalen a calibración metrológica ni a validación agronómica.')

    add_heading(doc, '3.5. Verificación del software', 2)
    add_text(doc, 'Se revisaron trece archivos principales de pruebas automatizadas y un flujo auxiliar de interfaz. El 7 de noviembre de 2026 se ejecutó la suite local. Se registró el número de casos aprobados, fallidos y omitidos. Las pruebas abarcan estructura de interfaces, integración educativa, carteles, asociaciones, campañas, API y administración. Parte de la suite utiliza sustitutos de la base de datos, por lo que el resultado caracteriza el comportamiento local del software y no la disponibilidad de la infraestructura de producción.')

    add_heading(doc, '3.6. Criterios éticos y de gobernanza', 2)
    add_text(doc, 'Este manuscrito no analiza información personal ni evalúa participantes humanos. La fotografía incluida no muestra personas identificables. Antes de publicar registros con estudiantes se requieren autorización institucional, consentimiento de responsables y asentimiento cuando corresponda. Para datos o conocimientos vinculados con comunidades indígenas, se propone complementar la gestión técnica con los principios CARE [9] y con acuerdos territoriales sobre beneficio, autoridad, acceso, atribución y usos futuros. Los principios FAIR pueden orientar metadatos e interoperabilidad, pero no sustituyen la gobernanza comunitaria [11].')

    add_heading(doc, '4. Resultados', 1)
    add_heading(doc, '4.1. Artefacto tecnológico implementado', 2)
    add_text(doc, 'El desarrollo produjo una plataforma funcional con tres componentes principales: servicio de datos, interfaz educativa e interfaz administrativa. La interfaz educativa organiza once claves en cinco dominios comprensibles —aire, planta, suelo, raíces y agua— y contempla ventanas históricas de 24 horas, 7 días y 30 días. La interfaz administrativa permite asociar fuentes a variables, importar mediciones de agua, registrar crecimiento y gestionar campañas. Esta separación reduce la exposición de tareas de configuración a estudiantes y facilita que los datos técnicos se presenten como observaciones del huerto.')
    add_text(doc, 'El diseño conserva la procedencia de las observaciones mediante campos de fuente, modelo y asociación. La separación entre mediciones continuas, archivos de equipos y registros manuales evita mezclar datos de distinta naturaleza. La gestión de campañas agrega contexto temporal y de cultivo, condición necesaria para interpretar un valor ambiental dentro de un ciclo de lechuga u otra especie.')

    add_heading(doc, '4.2. Prototipo y tránsito hacia el despliegue', 2)
    add_text(doc, 'Huayquique actuó como primer entorno de integración: allí se articularon cultivo, sensores, conexiones, transmisión, base de datos y visualización antes de la réplica territorial. El repositorio reconoce Huayquique como localidad y las fuentes institucionales lo describen como primer huerto del programa [6]. No se localizaron bitácoras de aceptación ni series exportadas que permitan informar latencia, completitud o continuidad del piloto. Por tanto, el resultado defendible es la existencia del entorno de prototipado y del flujo implementado, no un porcentaje de disponibilidad.')
    add_text(doc, 'El tránsito hacia escuelas se organizó alrededor de módulos de cultivo protegido, riego, instrumentación y acceso a datos. Las noticias institucionales registran el inicio de instalaciones en Pica, La Tirana y Huara y la extensión a Camiña y Colchane [7,8]. La página del programa identifica un módulo inicial en Huayquique y cinco establecimientos, desde la pampa hasta el altiplano [6].')

    add_caption(doc, 'Tabla 3. Sitios del programa y nivel de evidencia disponible para este borrador.')
    add_table(doc,
              ['Sitio', 'Establecimiento', 'Rol', 'Evidencia disponible', 'Pendiente para versión sometible'],
              [
                  ['Huayquique', 'Huerto laboratorio', 'Prototipo inicial', 'Configuración en software y fuente institucional', 'Bitácora, fechas, inventario, métricas y datos exportados'],
                  ['Pica', 'Colegio Vertiente del Saber', 'Pilotaje escolar', 'Instalación e inauguración documentadas', 'Ficha técnica y continuidad de datos'],
                  ['La Tirana', 'Escuela Básica La Tirana', 'Pilotaje escolar', 'Funcionamiento institucional y registro fotográfico', 'Inventario, fechas y métricas'],
                  ['Huara', 'Liceo de Huara', 'Pilotaje escolar', 'Instalación documentada', 'Ficha técnica y continuidad de datos'],
                  ['Camiña', 'Escuela Camiña', 'Pilotaje escolar', 'Sitio informado por programa', 'Acta, fotografías y validación técnica'],
                  ['Colchane', 'Liceo Técnico Profesional Colchane', 'Pilotaje escolar', 'Sitio informado por programa', 'Acta, fotografías y validación técnica'],
              ], widths=[2.0,3.7,2.5,4.2,4.2], font_size=7.6)

    add_heading(doc, '4.3. Actividades de observación y medición', 2)
    add_text(doc, 'El registro fotográfico muestra lechugas en cama de cultivo, sistema de riego, estanques, sombreo, un mástil de sensor ambiental, sondas, cableado, guías impresas y actividades de medición. Se observan tareas de altura, revisión de raíces, pesaje y registro escrito. Estas imágenes demuestran que el módulo puede sostener actividades prácticas y que existen materiales de apoyo; no permiten inferir por sí solas aprendizaje, frecuencia de uso ni autonomía docente.')
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(photo), width=Cm(9.2))
    add_caption(doc, 'Figura 3. Pesaje de una lechuga como ejemplo de medición manual complementaria a los registros instrumentales. Fotografía del proyecto, 6 de noviembre de 2026; imagen seleccionada sin personas identificables.')

    add_heading(doc, '4.4. Resultado de la verificación automatizada', 2)
    add_caption(doc, 'Tabla 4. Resultado de la ejecución local de pruebas, 7 de noviembre de 2026.')
    add_table(doc,
              ['Resultado', 'Casos', 'Proporción', 'Interpretación'],
              [
                  ['Aprobados', '179', '97,3 %', 'Comportamientos esperados satisfechos en el entorno local'],
                  ['Fallidos', '4', '2,2 %', 'Discrepancias en campaña, observación histórica, expectativa de integración y huella visual'],
                  ['Omitidos', '1', '0,5 %', 'Flujo DOM/HTTP no ejecutado por dependencia faltante'],
                  ['Total', '184', '100 %', 'La suite no constituye una prueba de campo ni de disponibilidad'],
              ], widths=[2.6,1.7,2.1,10.2], font_size=8.2)
    add_text(doc, 'La tasa de aprobación muestra un nivel avanzado de consistencia interna, pero las cuatro discrepancias deben cerrarse antes de declarar una versión estable. También se requieren pruebas de aceptación en dispositivos y navegadores utilizados por las escuelas, auditoría de accesibilidad y observación del servicio con la base de datos real.')

    add_heading(doc, '5. Discusión', 1)
    add_heading(doc, '5.1. Contribución tecnológica', 2)
    add_text(doc, 'Huerto Vivo Escolar comparte con antecedentes de huertos académicos instrumentados la combinación de sensores, plataforma en la nube y potencial para actividades de ciencias [4]. Su aporte específico se encuentra en la integración de tres familias de observaciones —ambientales/suelo, agua y planta— y en el tránsito desde un huerto laboratorio hacia una red escolar distribuida en ambientes contrastantes de Tarapacá. La arquitectura también incorpora campañas e historial, elementos útiles para relacionar los valores con un cultivo y preservar cambios de configuración.')
    add_text(doc, 'La elección de una API y una persistencia documental favorece la incorporación de fuentes heterogéneas. No obstante, la reproducibilidad física todavía es incompleta: faltan lista de materiales, protocolos de comunicación, números de serie, calibraciones, planos, costos y procedimientos de mantenimiento. Una revista de ingeniería aplicada probablemente exigirá estas especificaciones y métricas de desempeño por sitio.')

    add_heading(doc, '5.2. De la visualización a la utilidad educativa', 2)
    add_text(doc, 'La plataforma actual responde principalmente a la pregunta “¿cuál es el estado de la variable?”. Para convertirse en herramienta de enseñanza-aprendizaje debe apoyar preguntas como “¿qué cambió?”, “¿por qué puede haber cambiado?”, “¿qué evidencia respalda la explicación?” y “¿qué decisión sobre el huerto se justifica?”. La experiencia internacional muestra que el IoT puede favorecer la indagación, pero que las restricciones técnicas y curriculares limitan su integración [5]. Por ello, no sería metodológicamente válido afirmar impacto educativo solo porque la interfaz funciona o porque los estudiantes participaron en una actividad.')
    add_text(doc, 'La siguiente iteración debe comenzar con profesores de 3.º y 4.º básico. Una primera evaluación comparará la versión anterior y la actual en tareas auténticas, identificará problemas de accesibilidad y priorizará funciones para una versión 3. La segunda evaluación examinará esa versión 3 con los mismos criterios: utilidad para planificar y conducir actividades, claridad de datos, carga de trabajo, confianza y adecuación curricular. Este diseño corresponde a investigación basada en diseño, donde el artefacto se modifica a partir de evidencia de uso [12].')

    add_heading(doc, '5.3. Tecnología y pueblos originarios', 2)
    add_text(doc, 'El despliegue en territorios con presencia aymara abre una oportunidad para relacionar mediciones contemporáneas con memoria agrícola, prácticas de riego, selección de especies y lectura local del ambiente. Sin embargo, esta relación no puede declararse lograda sin documentar quiénes participaron, qué conocimientos fueron incorporados, cómo se atribuyeron y qué decisiones conservaron las comunidades. La contribución de este primer artículo debe formularse con precisión: la plataforma ofrece una infraestructura potencial para el diálogo de conocimientos; la pertinencia intercultural y la apropiación comunitaria aún deben evaluarse mediante co-diseño y gobernanza de datos.')
    add_text(doc, 'Esta precaución fortalece, y no debilita, el concepto de Smart Village ancestral. Evita reducir lo ancestral a una capa visual o discursiva y sitúa el control, el beneficio colectivo y la responsabilidad como criterios verificables [9]. En futuras versiones, los metadatos podrían incluir procedencia comunitaria, restricciones de acceso, atribución y propósito autorizado, además de las variables técnicas habituales.')

    add_heading(doc, '5.4. Limitaciones', 2)
    add_bullets(doc, [
        'No se dispuso de exportaciones de producción para calcular cobertura, latencia, datos faltantes o continuidad por establecimiento.',
        'La selección de sensores se reconstruyó desde el código; falta confirmar el inventario físico y la configuración exacta de cada sitio.',
        'Las fuentes institucionales y fotografías respaldan el despliegue, pero no sustituyen actas de instalación ni pruebas de aceptación.',
        'La verificación automatizada se ejecutó en un entorno local y presentó cuatro fallas y un caso omitido.',
        'No se evaluó accesibilidad con usuarios ni se realizó una auditoría formal basada en WCAG.',
        'No se midieron aprendizaje, utilidad docente, integración curricular, apropiación cultural o gobernanza comunitaria.',
        'La autoría, contribuciones CRediT, código de financiamiento, permisos institucionales y política pública de datos deben completarse antes del envío editorial.'
    ])

    add_heading(doc, '6. Conclusiones', 1)
    add_text(doc, 'Huerto Vivo Escolar constituye un artefacto tecnológico implementado que integra observaciones ambientales, de suelo, agua y plantas en una plataforma con componentes educativos y administrativos. El proceso avanzó desde un prototipo en Huayquique hacia cinco establecimientos de Tarapacá y dispone de evidencia institucional, fotográfica y de software suficiente para estructurar un artículo de diseño e implementación. La suite local aprobó 179 de 184 casos, resultado que sustenta la madurez funcional del desarrollo, aunque no certifica su operación continua en terreno.')
    add_text(doc, 'La contribución científica más defendible en esta etapa es la arquitectura y el proceso de despliegue en condiciones de aridez y diversidad territorial. La contribución pedagógica debe expresarse como potencial y agenda de evaluación. Del mismo modo, la orientación hacia una Smart Village ancestral requiere documentar participación, atribución y gobernanza, no solo presencia territorial.')
    add_text(doc, 'Antes de someter el manuscrito a una revista se recomienda incorporar un conjunto mínimo de evidencia: ficha técnica por sitio, series de datos representativas, métricas de disponibilidad, lista de materiales, calibraciones, cronología de ajustes, cierre de las pruebas fallidas y documentación de capacitación. Con estos elementos, el artículo podría competir como estudio de sistema IoT aplicado a educación rural; la evaluación con profesores y el desarrollo de la versión 3 deberían constituir una publicación posterior centrada en utilidad educativa.')

    add_heading(doc, 'Declaraciones', 1)
    add_heading(doc, 'Financiamiento', 2)
    add_text(doc, 'La iniciativa forma parte del proyecto LabAncestral “Rescate de Prácticas Ancestrales para impulsar la Ciencia, Tecnología, Conocimiento e Innovación hacia un Desarrollo Agroalimentario Sustentable y Sostenible”, ejecutado por la Universidad Arturo Prat y financiado por la Agencia Nacional de Investigación y Desarrollo de Chile. El código de adjudicación debe incorporarse en la versión sometida [8].', first_line=False)
    add_heading(doc, 'Ética y consentimiento', 2)
    add_text(doc, 'Este estudio técnico no analizó datos personales ni aplicó instrumentos a estudiantes o profesores. La figura fotográfica incluida no contiene personas identificables. Cualquier publicación posterior con participantes deberá contar con revisión ética y consentimientos aplicables.', first_line=False)
    add_heading(doc, 'Disponibilidad de datos y código', 2)
    add_text(doc, 'El análisis se realizó sobre el repositorio local del proyecto. No se dispuso de una exportación anonimizada de datos operacionales ni de un repositorio público verificable. La versión sometida deberá indicar identificador, licencia y condiciones de acceso al código y a los datos reproducibles.', first_line=False)
    add_heading(doc, 'Contribuciones de autoría', 2)
    add_text(doc, 'La lista de autores, afiliaciones y contribuciones según la taxonomía CRediT deberá ser acordada por el equipo antes del envío.', first_line=False)
    add_heading(doc, 'Conflictos de interés', 2)
    add_text(doc, 'La declaración de conflictos de interés deberá ser confirmada individualmente por todos los autores.', first_line=False)

    add_heading(doc, 'Referencias', 1)
    refs = [
        '[1] A. Tzounis, N. Katsoulas, T. Bartzanas y C. Kittas, “Internet of Things in agriculture, recent advances and future challenges”, Biosystems Engineering, vol. 164, pp. 31–48, 2017. https://doi.org/10.1016/j.biosystemseng.2017.09.007',
        '[2] M. Ayaz, M. Ammad-Uddin, Z. Sharif, A. Mansour y E.-H. M. Aggoune, “Internet-of-Things (IoT)-Based Smart Agriculture: Toward Making the Fields Talk”, IEEE Access, vol. 7, pp. 129551–129583, 2019. https://doi.org/10.1109/ACCESS.2019.2932609',
        '[3] D. Blair, “The Child in the Garden: An Evaluative Review of the Benefits of School Gardening”, The Journal of Environmental Education, vol. 40, n.º 2, pp. 15–38, 2009. https://doi.org/10.3200/JOEE.40.2.15-38',
        '[4] P. Lopez-Iturri, M. Celaya-Echarri, L. Azpilicueta, E. Aguirre, J. J. Astrain, J. Villadangos y F. Falcone, “Integration of Autonomous Wireless Sensor Networks in Academic School Gardens”, Sensors, vol. 18, n.º 11, art. 3621, 2018. https://doi.org/10.3390/s18113621',
        '[5] D. J. Davies et al., “The potential of the ‘Internet of Things’ to enhance inquiry in Singapore schools”, Research in Science & Technological Education, vol. 38, n.º 4, pp. 484–506, 2020. https://doi.org/10.1080/02635143.2019.1629896',
        '[6] LabAncestral, “El huerto escolar como aula viva del desierto”, Universidad Arturo Prat, consultado el 7 de noviembre de 2026. https://labancestral.cl/lineas-de-trabajo/huerto-escolar/',
        '[7] Universidad Arturo Prat, “LabAncestral inicia instalación de huertos escolares en Pica, La Tirana, Huara, Camiña y Colchane”, 25 de marzo de 2025. https://www.unap.cl/prontus_unap/site/artic/20250325/pags/20250325145210.html',
        '[8] Universidad Arturo Prat, “Subsecretario de Ciencia y Tecnología destaca instalación de Huertos Escolares en escuelas rurales de El Tamarugal”, 23 de junio de 2025. https://www.unap.cl/prontus_unap/site/artic/20250623/pags/20250623090855.html',
        '[9] S. R. Carroll et al., “The CARE Principles for Indigenous Data Governance”, Data Science Journal, vol. 19, art. 43, 2020. https://doi.org/10.5334/dsj-2020-043',
        '[10] A. R. Hevner, S. T. March, J. Park y S. Ram, “Design Science in Information Systems Research”, MIS Quarterly, vol. 28, n.º 1, pp. 75–105, 2004. https://doi.org/10.2307/25148625',
        '[11] M. D. Wilkinson et al., “The FAIR Guiding Principles for scientific data management and stewardship”, Scientific Data, vol. 3, art. 160018, 2016. https://doi.org/10.1038/sdata.2016.18',
        '[12] F. Wang y M. J. Hannafin, “Design-based research and technology-enhanced learning environments”, Educational Technology Research and Development, vol. 53, pp. 5–23, 2005. https://doi.org/10.1007/BF02504682',
    ]
    for ref in refs:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.65)
        p.paragraph_format.first_line_indent = Cm(-0.65)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(5)
        r = p.add_run(ref); set_font(r, size=9)

    # Propiedades básicas del documento.
    doc.core_properties.title = 'Huerto Vivo Escolar: diseño, implementación y verificación técnica de una plataforma IoT'
    doc.core_properties.subject = 'Borrador de artículo científico'
    doc.core_properties.keywords = 'IoT, huerto escolar, educación rural, Tarapacá, Smart Village ancestral'
    doc.core_properties.comments = 'Borrador generado a partir del inventario de evidencia con fecha de corte 7 de noviembre de 2026.'

    doc.save(DOCX_PATH)
    print(DOCX_PATH)


if __name__ == '__main__':
    build_docx()
