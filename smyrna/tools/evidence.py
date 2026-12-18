"""Build the accompanying study sheets from the unmodified e-rara PDF given as argv[1]."""
import sys,csv,hashlib,io
import fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as met
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from check import read,root
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()==read('references')[-1]['sha256']
book=fitz.open(src)
out=fitz.open()
for k,f in [('ser','Serif'),('body','Sans'),('bold','Sans-Bold')]:
 met.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVu'+f+'.ttf'))
ink='#202E2A';red='#8F3E2A';gray='#595C56';line='#C7C4B6'
doi='https://doi.org/10.3931/e-rara-142672'
u='https://www.e-rara.ch/zut/download/pdf/31188756#page='
def block(x,y,txt,font='body',size=10,w=510,color=ink,ld=1.42):
 c.setFont(font,size);c.setFillColor(HexColor(color))
 for t in simpleSplit(txt,font,size,w):
  c.drawString(x,842-y,t);y+=size*ld
 return y
def link(x,y,t,target):
 block(x,y,t,'bold',8.5,505,red)
 c.linkURL(target,(x,842-y-3,x+met.stringWidth(t,'bold',8.5),842-y+10),relative=0)
def start(n,tag,title):
 global c,buf
 buf=io.BytesIO();c=canvas.Canvas(buf,pagesize=(595,842))
 c.setFillColor(HexColor('#FBFAF5'));c.rect(0,0,595,842,fill=1,stroke=0)
 c.setStrokeColor(HexColor(red));c.setLineWidth(2);c.line(40,812,555,812)
 block(40,51,'THE SMYRNA MANUSCRIPTS     /     '+tag,'bold',8.7,480,red)
 block(526,51,'%02d / 07'%n,'bold',8,60,red)
 block(40,86,title,'ser',23,520)
 c.setStrokeColor(HexColor(line));c.setLineWidth(.7);c.line(40,65,555,65)
 block(40,796,'Josef Strzygowski · Der Bilderkreis des griechischen Physiologus … · Leipzig, 1899','body',8.3,510,gray)
 link(40,812,'ETH-Bibliothek Zürich  /  Rar 44134  /  doi.org/10.3931/e-rara-142672  /  Public Domain Mark',doi)
def end(scan=None):
 c.save()
 with fitz.open('pdf',buf.getvalue()) as overlay:out.insert_pdf(overlay)
 if scan:out[-1].show_pdf_page(fitz.Rect(40,153,555,766),book,scan-1)
start(1,'EVIDENCE   ·   16 DECEMBER 2026','The two visitors before Joshua')
r=next(r for r in read('bologna') if r['handle'].endswith('/74081'))
block(40,108,'A-01   /   Photograph 74081   /   Proposed location 228v   /   Open identification','bold',10,520,red)
c.drawImage(str(root/'images'/(r['uuid']+'.jpg')),40,379,515,341,preserveAspectRatio=True)
link(40,483,'Bologna · AMS Historica · Fondazione Federico Zeri · 20.500.14008/74081',r['url'])
link(40,500,'Constantinopolitan workshop · Contributor “Eisle, Robert” · Unedited preview · CC BY-NC 4.0',r['license'])
y=531
for q,t in [('What the photograph shows','Two visitors approach a seated leader with soldiers behind him. One kneels. The text above spans the transition from Joshua 9 to 10. The Bologna record supplies no scene title or description.'),('Why 228v is a candidate','In the table on the next page, row 27 places the submission of the Gibeonites at Smyrna 228v. On page 120, Strzygowski counts four visitors in the two preceding scenes and two at the submission. The count fits the photograph.'),('Checking the two Vatican copies','Both show the meeting near Joshua 10. Text wraps beside the picture in each. Their framing, poses and line breaks differ from 74081. The subject fits, but direct confirmation still requires a labelled Smyrna print. No mount number is visible. The appeal in Joshua 10.6 remains an alternative.')]:
 block(40,y,q,'bold',11);y=block(40,y+17,t,'body',10.2,510)+12
assert y<763,y
link(40,759,'Vatican Greek 746, part 2 · 452v','https://digi.vatlib.it/view/MSS_Vat.gr.746.pt.2/0550')
link(304,759,'Vatican Greek 747 · 224v','https://digi.vatlib.it/view/MSS_Vat.gr.747/0381')
end()
sheets=[
(133,'A-01   /   JOSHUA','Where the Gibeonites appear','Read rows 25–27 under Sm. The visitors approach and meet Joshua on 228r. Their submission is listed on 228v. The last rows carry the word verloren, meaning lost.','Table on p. 118'),
(135,'A-01   /   JOSHUA','Counting the visitors','In the middle of the page, look for “In den Darstellungen 25 und 26”. The discussion ends with two Gibeonites bowing in scene 27. The detail also occurs in parallel manuscripts.','Discussion on p. 120'),
(224,'A-01   /   TWO COMPARISONS','Two photographs with folio labels','Compare the ark and the surrounding figures with Bologna 74009. The lower scene corresponds to 74016. The printed captions give 158r and 163v, agreeing with the proposed verse links.','Plate XL'),
(18,'B-08   /   PAGINATION','How page 163 became 161','Read the top of column XV. The manuscript number 163 corresponds to corrected page 161. The final column ends at 192, consistent with the 96 leaves catalogued in 1877.','Pagination table on p. 3'),
(71,'B-08   /   THE PRINTED READING','A seventh line in print','Find “S. 161 (163 Vs.)” and the three lines below the description. The last begins ἄγει κυβερνὸν Χριστὸν. The editor questions the ending. The photograph on the next page omits this line.','Transcription on p. 56'),
(194,'B-08   /   PHOTOGRAPH AND EDITION','What the photograph preserves','Four lines appear above the Virgin and two below. DBBE 26922 marks a gap. The critical text in DBBE 7396 includes the last verse after Rhoby (2018), pp. 406–407. Its exact spelling is unresolved.','Plate XXV')]
for i,(scan,tag,title,t,l) in enumerate(sheets,2):
 start(i,tag,title)
 assert block(40,108,t,'body',9.4,512,ink,1.3)<148
 link(40,145,l+'   /   Original scan '+str(scan),u+str(scan))
 if i==7:
  link(280,145,'DBBE 26922','https://dbbe.ugent.be/occurrences/26922')
  link(401,145,'DBBE 7396','https://dbbe.ugent.be/types/7396')
 end(scan)
out.set_metadata({'title':'Smyrna · The two visitors before Joshua and six pages of evidence'})
out.save(root.parent/'Smyrna-evidence.pdf',garbage=4,deflate=True)
