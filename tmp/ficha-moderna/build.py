from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as C
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pypdf import PdfReader
for n,f in [('R','Arial.ttf'),('B','Arial Bold.ttf')]:pdfmetrics.registerFont(TTFont(n,'/System/Library/Fonts/Supplemental/'+f))
W,H=612,792
G='#08663E'; L='#80B83D'; O='#FA9F19'; B='#916039'; I='#243D30'; P='#F5F7EF'; white='#FFFFFF'
c=canvas.Canvas('output/pdf/Ficha_Smart_Village_Moderna.pdf',pagesize=(W,H))
c.setTitle('Smart Village Intercultural | Huerto Vivo Escolar');c.setAuthor('LabAncestral · Universidad Arturo Prat')
def rect(x,y,w,h,col,r=0):
 c.setFillColor(C(col));c.setStrokeColor(C(col))
 if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
 else:c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def t(s,x,y,w,size=10,col=I,b=False,lead=None):
 p=Paragraph(s,ParagraphStyle('s',fontName='B' if b else 'R',fontSize=size,leading=lead or size*1.32,textColor=C(col)));_,h=p.wrap(w,800);p.drawOn(c,x,H-y-h);return h

def img(p,x,y,w,h):c.drawImage(p,x,H-y-h,w,h,preserveAspectRatio=True,anchor='c',mask='auto')
def head(n):
 rect(0,0,W,H,white);rect(0,0,612,6,L)
 img('tmp/ficha-moderna/logo.png',32,22,45,40)
 t('LABANCESTRAL',88,24,290,13,G,True);t('Ciencia y saberes desde el territorio',88,44,290,8.5)
 t('HUERTO VIVO ESCOLAR',404,26,176,8,G,True);t('TARAPACÁ · CHILE',404,43,176,8,B)
 rect(32,76,548,1,'#DFE8DC')
 t('LabAncestral · Universidad Arturo Prat | Financiamiento ANID',32,768,500,7.5)
 t('0'+str(n),558,765,22,10,G,True)
def link(x,y,w=520,col=G):
 t('<link href="https://labancestral.cl/huerto2027/"><u>labancestral.cl/huerto2027/</u></link>',x,y,w,11,col,True)
head(1)
t('INNOVACIÓN EDUCATIVA CON IDENTIDAD TERRITORIAL',32,94,548,8.5,B,True)
t('Smart Village<br/>Intercultural',30,116,552,37,G,True,39)
rect(32,207,43,5,O)
t('Huerto Vivo Escolar',32,227,548,20,G,True)
t('La escuela rural como semilla de innovación territorial.',32,256,548,11)
# Full original image, without crop.
img('/Users/ceferinocastrocastro/.codex/.chatgpt-projects/g-p-6a932fa8d1c0819197929829fc3f3985/output/imagegen/huerto-papa-normal.png',32,279,548,310)
rect(32,596,548,86,G)
t('APRENDER A CULTIVAR. APRENDER A CUIDAR EL AGUA.',47,608,518,10,white,True)
t('Colchane · Camiña · Huara · La Tirana · Pica',47,630,518,12,white,True)
t('Cinco establecimientos escolares · Piloto inicial en Huayquique',47,652,518,9,'#DDEBCF')
t('Ilustración conceptual. Los valores mostrados no acreditan resultados del proyecto.',32,691,548,7.5)
t('EXPLORA EL PROYECTO',32,719,265,8,B,True);link(32,734,290)
img('tmp/ficha-moderna/unap.png',350,715,87,43);img('tmp/ficha-moderna/anid.png',465,711,115,49)
c.showPage()
head(2)
t('DEL APRENDIZAJE A LA PROYECCIÓN TERRITORIAL',32,95,548,8.5,B,True)
t('Tecnología que crece<br/>con el territorio.',32,116,548,29,G,True,32)
t('Frente a la escasez hídrica, el huerto vincula el cuidado del agua con la educación situada. Estudiantes y docentes observan, miden y experimentan, en diálogo con la agricultura sostenible y el conocimiento ancestral andino.',32,195,548,10.5)
t('01 / IMPLEMENTACIÓN Y DESARROLLO REPORTADOS',32,267,548,9,G,True)
cards=[('Riego tecnificado','Huertos escolares para explorar el cultivo, las condiciones del suelo y el uso eficiente del agua.'),('Sensores e IoT','Monitoreo ambiental para observar variables del huerto y relacionarlas con el crecimiento de las plantas.'),('Plataforma digital','Un entorno interactivo para educación básica que apoya la observación y la interpretación de datos.'),('Saberes y educación situada','Indagación y experimentación junto a docentes, especialistas y comunidades, integrando saberes andinos.')]
for i,(a,b) in enumerate(cards):
 x=32+(i%2)*280;y=294+(i//2)*110
 rect(x,y,268,98,P,10);rect(x+14,y+16,5,19,L if i%2==0 else O,2)
 t(a,x+30,y+15,224,12,G,True);t(b,x+14,y+44,240,9.5)
rect(32,520,548,61,'#E8F0DE',10)
t('EN DESARROLLO',46,531,142,8.5,G,True)
t('Tras el prototipo, el piloto y el despliegue territorial, se avanza hacia la evaluación de usabilidad y pertinencia pedagógica y cultural.',190,530,373,9.5)
t('02 / VISIÓN FUTURA',32,602,548,9,B,True)
t('Escuela → Familias → Agricultura → Comunidad',32,625,548,16,G,True)
t('Se proyecta extender los aprendizajes y las capacidades tecnológicas del huerto al entorno comunitario. La escuela rural sería el núcleo de una red local de innovación, con participación territorial y diálogo de saberes.',32,656,548,10)
t('La extensión comunitaria es una proyección. No se atribuyen ahorros hídricos ni impactos cuantificados.',32,708,548,8,B)
link(32,735,548)
c.save()
r=PdfReader('output/pdf/Ficha_Smart_Village_Moderna.pdf');assert len(r.pages)==2
for p in r.pages:assert any(a.get_object().get('/A',{}).get('/URI')=='https://labancestral.cl/huerto2027/' for a in p.get('/Annots',[]))
print('PDF: 2 páginas y enlaces verificados')
