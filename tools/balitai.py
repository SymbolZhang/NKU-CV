"""An original front-elevation vignette for a 60 mm wide letterhead."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "images"
c = canvas.Canvas(str(root/"balitai.pdf"),pagesize=(180,57),invariant=1)
c.setTitle("Balitai | Nankai University Main Building")
c.setAuthor("NKU CV")
c.scale(.15,.15)
c.translate(600,0)
c.setLineJoin(1)
c.setLineCap(1)
def shade(n):
    return HexColor("#"+"".join("%02X"%round(255-(255-k)*n/100) for k in (128,35,88)))
def rule(x,y,X,Y,t=58,w=2.0):
    c.setStrokeColor(shade(t));c.setLineWidth(w);c.line(x,y,X,Y)
def box(x,y,X,Y,bg=0,edge=50,w=1.7):
    c.setLineWidth(w)
    if bg!=None:c.setFillColor(shade(bg))
    if edge!=None:c.setStrokeColor(shade(edge))
    c.rect(x,y,X-x,Y-y,fill=int(bg!=None),stroke=int(edge!=None))
def band(d,y,t=5,sh=60):
    box(-d,y,d,y+t,12,sh)
    rule(-d+4,y-3,d-4,y-3,sh*.9,2.2)
def lights(x,y,w=10,h=13,shade=48):
    box(x-w/2,y,x+w/2,y+h,shade,None)
    if w>=10:
        rule(x,y,x,y+h,7,1.3)
        rule(x-w/2,y+h*.68,x+w/2,y+h*.68,7,1.2)
def arm(a,b,roof,rows,cols,tone):
    box(a,1,b,roof,4,tone)
    dx=(b-a)/cols
    dy=(roof-16)/rows
    for j in range(cols):
        x=a+dx*(j+.5)
        box(x-dx*.36,5,x+dx*.36,roof-7,10,None)
        for k in range(rows):
            lights(x,9+k*dy,dx*.56,dy*.66,tone*.89)
        if j:
            rule(a+j*dx,3,a+j*dx,roof-6,tone*.5,1.9)
    box(a,roof-3,b+4,roof+2,10,tone)
    rule(a,roof-7,b,roof-7,tone,1.7)
    rule(a,5,b,5,tone*.84,2.1)
    rule(a,dy+6,b,dy+6,tone*.8,1.7)
    rule(a,roof-13,b,roof-13,tone*.75,1.4)
for s in [-1,1]:
    c.saveState()
    c.scale(s,1)
    arm(443,584,95,4,7,27)
    arm(408,463,112,4,3,33)
    arm(193,409,133,5,11,39)
    arm(59,196,157,6,7,52)
    box(161,1,198,154,4,53)
    for i in range(6):
        lights(174,8+i*23,9,15,46)
        lights(185,8+i*23,9,15,46)
        rule(162,5+i*23,198,5+i*23,42,1.7)
    box(158,154,202,160,9,61)
    rule(159,150,199,150,51)
    c.restoreState()
# Stepped massing and upper lantern of the main tower
box(-76,151,76,178,9,64)
band(80,178,4,66)
box(-35,185,35,278,6,65)
box(-19,189,19,270,16,58)
for j in (-12,0,12):
    for k in range(7):
        lights(j,192+11*k,7,8,69)
band(40,279,5,70)
rule(-34,273,34,273,50)
box(-23,284,23,320,7,69)
for j in (-14,0,14):
    lights(j,290,8,23,70)
band(26,321,5,73)
rule(0,327,0,367,77,2.2)
c.setFillColor(shade(75))
c.circle(0,369,3.4,stroke=0,fill=1)
# The middle section has a recessed top floor, vertical piers and a portico.
box(-60,153,60,186,8,62)
band(65,187,5,69)
for x in range(-42,43,21):
    lights(x,162,14,15,60)
box(-61,9,61,153,9,66)
for x in range(-44,45,22):
    box(x-8,47,x+8,149,19,None)
    for k in range(4):
        lights(x,55+k*24,13,16,65)
    box(x-7,10,x+7,42,63,None)
    rule(x,10,x,42,9,1.2)
    rule(x-7,33,x+7,33,9,1.4)
for x in range(-55,56,22):
    box(x-3.5,10,x+3.5,154,1,58,1.4)
band(63,155,5,66)
band(72,47,5,74)
for x in [-58,-34,34,58]:
    box(x-4,10,x+4,44,0,65)
for i in range(4):
    box(-79+i*3,1+i*2.6,79-i*3,3.6+i*2.6,6,60,1.3)
rule(-599,1,599,1,63,2)
c.showPage()
c.save()
