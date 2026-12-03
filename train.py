"""A seamless six-second coastal railway loop. Coordinates use 720 design units vertically."""
from math import sin, cos, pi

DURATION = 6
INK = "#153645"
CREAM = "#fff3ce"


def draw(d, width, height, t):
    s = height/720
    W = width/s
    u = t/DURATION
    def box(x,y,w,h,c,r=0):
        d.rounded_rectangle((x*s,y*s,(x+w)*s,(y+h)*s),r*s,c)
    def oval(x,y,a,b,c):
        d.ellipse(((x-a)*s,(y-b)*s,(x+a)*s,(y+b)*s),c)
    def poly(points,c):
        d.polygon([(x*s,y*s) for x,y in points],c)
    def line(points,c,n):
        d.line([(x*s,y*s) for x,y in points],c,max(1,round(n*s)))
    def repeat(period,cycles):
        start = -(u*cycles%1)*period
        return [start+i*period for i in range(-1,int(W/period)+3)]

    box(0,0,W,720,"#ffcf9c")
    oval(.68*W,197,84,84,"#fff1b4")
    for x in repeat(520,1):
        for dx,y,r in [(0,103,21),(37,95,30),(75,109,15),(266,167,12),(289,162,17)]:
            oval(x+dx,y,r,r,CREAM)
        box(x-23,111,123,14,CREAM,7)
        box(x+250,168,72,11,CREAM,6)
    for x in repeat(320,1):
        for j in range(3):
            a,b = x+40*j,205+13*sin(2*pi*u+j)+j*8
            flap = 7*sin(8*pi*u+j)
            line([(a-10,b-flap),(a,b+3),(a+10,b-flap)],INK,2)
    for period,cycles,y,c in [(640,1,285,"#db907a"),(440,2,346,"#77988b"),(300,3,382,"#367e78")]:
        ridge = [(x,y+34*sin(2*pi*(x/period+cycles*u))+14*cos(4*pi*(x/period+cycles*u)))
                 for x in range(0,int(W)+6,5)]
        poly(ridge+[(W+5,500),(0,500)],c)
    box(0,402,W,318,"#65b4ad")
    for x in repeat(210,4):
        for j in range(9):
            box(x+(j*73)%210,415+34*j,20+j*4,3,"#a9d7bd",1)
    for x in repeat(200,8):
        box(x,548,26,180,INK)
        poly([(x-46,555),(x+13,608),(x+72,555)],INK)
        box(x+5,601,5,119,"#30616a")
    box(0,537,W,22,INK)
    box(0,543,W,4,"#bc7460")
    # Camera tracks the locomotive. Its wheels travel one circumference per turn.
    k = min(1,W/480)
    nose = W*.68 + min(60,W*.06)*sin(2*pi*u)
    def car(x,engine):
        def rect(a,b,w,h,c,r=0):
            box(x+a*k,537+b*k,w*k,h*k,c,r*k)
        for a in (55,215):
            X,Y = x+a*k,537-15*k
            oval(X,Y,15*k,15*k,INK)
            oval(X,Y,9*k,9*k,"#89a7a1")
            angle = 2*pi*round(1600/(30*pi*k))*u
            line([(X,Y),(X+8*k*cos(angle),Y+8*k*sin(angle))],INK,3*k)
        rect(-14,-29,277,11,INK)
        rect(0,-140,270,118,"#b33a32",14)
        rect(0,-136,270,80,CREAM,13)
        rect(0,-64,270,12,"#f69b42")
        rect(4,-145,260,12,INK,6)
        for i in range(5):
            a = 12+i*50
            rect(a,-123,42,48,INK,5)
            rect(a+4,-119,34,25,"#49818a",3)
            rect(a+6,-116,4,16,"#a6ddd3",2)
        if engine:
            rect(197,-72,68,45,"#d64d37",6)
            rect(249,-57,24,15,"#fff5bc",7)
            for j in range(3):
                rect(26,-47+j*6,44,3,INK)
        else:
            rect(111,-126,44,100,"#d75b40",4)
            rect(118,-118,30,46,INK,4)
    for i in reversed(range(int(W/(280*k))+2)):
        car(nose-(270+280*i)*k,i==0)
    for x in repeat(690,3):
        base = x+65
        poly([(base-14,735),(base+8,735),(base+28,591),(base+20,550),(base+13,600)],INK)
        for j in range(8):
            a = pi*(1.02+j*.14)+.04*sin(4*pi*u)
            pts = [(base+20+119*cos(a)*v,550+93*sin(a)*v+56*v*v) for v in (0,.3,.6,1)]
            poly(pts+[(pts[2][0],pts[2][1]+14),(pts[1][0],pts[1][1]+12)],INK)
    for x in repeat(120,20):
        oval(x,725,90,40,INK)
        oval(x+43,702,28,39,INK)
