"""Generate true-size sewing pattern test sheets. Run in the output directory."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4,letter
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor

for label,size in [('A4',A4),('Letter',letter)]:
    c=Canvas('check-'+label+'.pdf',pagesize=size,invariant=True)
    c.setTitle('Sewing pattern scale check | '+label)
    c.setAuthor('SheetTuck')
    w,h=size
    def text(y,s,face='Helvetica',pt=12,col='#174b43'):
        c.setFillColor(HexColor(col))
        c.setFont(face,pt)
        c.drawString(20*mm,h-y*mm,s)
    text(21,'SHEETTUCK    /    '+label.upper()+'     /    PRINT TEST','Helvetica-Bold',10,'#a34223')
    text(38,'Is your pattern printing to scale?','Times-Bold',24)
    text(49,'Choose Actual size (100%). Turn off Fit and Shrink.')
    x=20*mm
    y=h-166*mm
    c.setLineWidth(.65)
    c.rect(x,y,100*mm,100*mm,stroke=1,fill=0)
    c.saveState()
    c.translate(29*mm,0)
    text(116,'100 x 100 mm','Helvetica-Bold',14)
    text(123,'Measure center to center.',pt=10)
    c.restoreState()
    def right(d,s,face='Helvetica',pt=12):
        c.saveState()
        c.translate(108*mm,0)
        text(d,s,face,pt)
        c.restoreState()
    right(74,'Write your results','Helvetica-Bold')
    right(89,'Width  ______ mm')
    right(103,'Height ______ mm')
    right(148,'Check both axes.','Helvetica-Bold',11)
    right(156,'Keep your ruler flat.',pt=10)
    y=h-187*mm
    c.line(x,y,x+2*72,y)
    for i in range(3):
        c.line(x+i*72,y-3*mm,x+i*72,y+3*mm)
    text(198,'2 inches  /  50.8 mm','Helvetica-Bold',11)
    text(217,'If the measurements differ','Helvetica-Bold',14)
    text(226,'Check your paper size, PDF viewer and printer driver. Try again.',pt=11)
    text(234,'Measure the original pattern reference before cutting fabric.',pt=11)
    text(254,'SheetTuck    /    sheettuck.comet-mink-8698.chatgpt.site','Helvetica-Bold',10,'#a34223')
    c.showPage()
    c.save()
