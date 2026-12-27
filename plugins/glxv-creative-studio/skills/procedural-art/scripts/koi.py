"""Duas correntes | Draw two ornamental carp from centerlines, washes and ink."""
import argparse
import os
import tempfile
from functools import lru_cache
from math import cos, sin, pi
from pathlib import Path
import random
import shutil

from PySide6.QtGui import QTransform, QPainterPath
from drawbook import Book, curve, oval, paper

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

tau = pi*2
W,H = 1200,1500
night,deep,leaf,sea,light = "#061A2B","#07283A","#0A4552","#117077","#6DC5AB"
ivory,gold,bronze,sun = "#FFF1CD","#EDB969","#AA6442","#FFE9A0"
scarlet,pink,carmine = "#EF4633","#FF916C","#AC263A"
chalk = "#95DDD0"


def arc(x,y,r,a,b):
    p = QPainterPath()
    p.arcMoveTo(x-r,y-r,2*r,2*r,a)
    p.arcTo(x-r,y-r,2*r,2*r,a,b-a)
    return p


def water(book,rng):
    add = book.add
    book.layer("Lagoon",.75)
    add(curve((0,0),(W,0),(W,H),(0,H),None),(0,0,0,H,night,leaf,night))
    add(oval(600,750,544),(220,251,928,1193,"#164F5C",deep,night),gold,2)
    for r,c,w in [(554,bronze,1.7),(570,gold,.9),(478,sea,1),(486,sea,1),(449,leaf,2)]:
        add(oval(600,750,r),None,c,w,.82,cost=9)
    for i in range(145):
        x,y = rng.uniform(0,W),rng.uniform(0,H)
        if (x-600)**2+(y-750)**2 > 535**2:
            add(oval(x,y,rng.uniform(.5,2.2)),gold,alpha=rng.uniform(.24,.8))
    book.layer("Tidal-lines",1.4)
    for i in range(28):
        a = rng.random()*tau
        x,y = 600+cos(a)*rng.uniform(190,710),750+sin(a)*rng.uniform(360,840)
        r = rng.uniform(29,130)
        for j in range(rng.randrange(4,11)):
            add(arc(x,y,r+j*6.4,a*105+j*3,a*105+112+j*2),None,light if j%4==0 else sea,
                rng.uniform(.64,1.8),rng.uniform(.15,.46))
    for i in range(0,360,3):
        a = i*pi/180
        x,y = 600+562*cos(a),750+562*sin(a)
        if i%15==0:
            add(oval(x,y,3.2),gold)
        else:
            add(curve((x-3*cos(a),y-3*sin(a)),(x+3*cos(a),y+3*sin(a))),None,gold,1.4)
    for x,y in [(600,87),(600,1413)]:
        for r in (13,22,30):
            add(oval(x,y,r),gold if r==13 else None,gold,1)
        for side in (-1,1):
            add(curve((x+side*40,y),(x+side*192,y)),None,gold,1.5)
            add(oval(x+side*200,y,3),gold)


def pair_point(p,turn):
    return (W-p[0],H-p[1]) if turn else p


def smooth(points,closed=False):
    """Catmull-Rom tangents expressed as cubic Béziers."""
    p = QPainterPath()
    p.moveTo(*points[0])
    n = len(points)
    def at(j):
        return points[j%n] if closed else points[min(max(0,j),n-1)]
    for i in range(n if closed else n-1):
        a,b,c,d = (complex(*at(j)) for j in (i-1,i,i+1,i+2))
        e,f = b+(c-a)/6,c-(d-b)/6
        p.cubicTo(e.real,e.imag,f.real,f.imag,c.real,c.imag)
    if closed:
        p.closeSubpath()
    return p


class Carp:
    def __init__(self,book,turn,rng):
        self.b,self.turn,self.rng = book,turn,rng
        self.label = "Celadon" if turn else "Vermilion"
        self.spine = curve((685,784),(836,719,982,456,785,329),(654,244,467,293,345,382))
        self.spine.setCachingEnabled(True)
        self.length = self.spine.length()
        self.line = gold if turn else "#90313A"
        self.bone = sun if turn else ivory
        self.ink = deep if turn else carmine
        self.widths = [(0,19),(.018,46),(.056,70),(.14,98),(.22,114),(.31,125),
                       (.41,128),(.50,121),(.6,104),(.71,79),(.83,51),(.92,34),(1.,32)]
        pts = [self.pos(i/90,1) for i in range(91)]+[self.pos(i/90,-1) for i in reversed(range(91))]
        self.body = smooth(pts,True)
        self.fins = []

    @lru_cache(maxsize=2048)
    def frame(self,u):
        t = self.spine.percentAtLength(min(1,max(0,u))*self.length)
        pt = self.spine.pointAtPercent(t)
        a = -self.spine.angleAtPercent(t)*pi/180
        z = complex(pt.x(),pt.y())
        d = complex(cos(a),sin(a))
        if self.turn:
            z = complex(W,H)-z
            d = -d
        for (a0,r0),(a1,r1) in zip(self.widths,self.widths[1:]):
            if u<=a1:
                return z,d,r0+(r1-r0)*(u-a0)/(a1-a0)
        return z,d,32

    def pos(self,u,v=0):
        z,d,r = self.frame(u)
        p = z+1j*d*v*r
        return p.real,p.imag

    def local(self,u,v=0,side=1):
        z,d,r = self.frame(u)
        p = z+1j*d*v*r
        return QTransform(d.real,d.imag,-d.imag*side,d.real*side,p.real,p.imag)

    def prepare_fins(self):
        for side in (1,-1):
            T = self.local(.215,.68*side,side)
            s = .84 if side==1 else .76
            T.scale(s,s)
            shape = curve((0,0),(-22,123,61,204,216,207),(168,160,208,118,151,70),
                          (111,39,74,47,57,-9),None)
            self.fins.append((T,shape,0))
            T = self.local(.639,.68*side,side)
            T.scale(.70,.46)
            self.fins.append((T,curve((0,0),(19,142,136,120,233,148),(189,82,147,5,46,-18),None),1))
        for side in (1,-1):
            T = self.local(.957,0,side)
            if side==1:
                T.scale(.63,.72)
                path = curve((-15,-9),(54,88,78,201,225,223),(297,233,330,341,388,313),
                             (308,276,394,92,219,65),(136,55,109,-8,19,-33),None)
            else:
                path = curve((-19,-7),(151,40,83,215,278,208),(337,206,342,248,387,229),
                             (312,185,341,73,219,44),(116,21,78,3,6,-21),None)
            self.fins.append((T,path,2 if side==1 else 3))

    def sketch(self):
        add = self.b.add
        start = [self.pos(i/40) for i in range(41)]
        add(smooth(start),None,chalk,2.75,.9,cost=16)
        for u in (.11,.29,.48,.70,.96):
            z,d,r = self.frame(u)
            add(oval(z.real,z.imag,r),None,chalk,1.9,.62,cost=5)
            add(curve(self.pos(u,-1.27),self.pos(u,1.27)),None,chalk,1.3,.54,cost=3)
        for T,path,k in self.fins:
            add(T.map(path),None,ivory,2.35,.82,cost=9)
        add(self.body,None,ivory,3,.86,cost=24)
        for s in (-1,1):
            add(oval(*self.pos(.096,s*.89),13),None,ivory,2.8,.91,cost=4)
        add(smooth([self.pos(.202-.025*v*v,v) for v in [i/10 for i in range(-10,11)]]),
            None,ivory,2,.7,cost=4)

    def outline(self):
        add = self.b.add
        self.b.layer(self.label+"-silhouette",1.2,trace=True)
        for T,path,k in self.fins:
            add(T.map(path),None,gold,3.6,cost=12)
        add(self.body,None,gold,4,cost=34)

    def paint_fins(self):
        add = self.b.add
        self.b.layer(self.label+"-silk",1.7)
        for T,path,k in self.fins:
            fin = T.map(path)
            a,b = T.map(0.,0.),T.map(305.,235.) if k>=2 else T.map(192.,170.)
            colors = (deep,"#198784",light,"#EED087") if self.turn else ("#B82D3A",scarlet,"#FFAF7D",ivory)
            add(fin,(*a,*b,*colors),gold,3,cost=1)
            for j in range(22):
                t = j/21
                if k==0:
                    line = curve((24*t,0),(10+105*t,126-115*t,43+143*t,199-158*t,234,211-100*t))
                elif k==1:
                    line = curve((0,0),(25+54*t,137-139*t,108+42*t,99-69*t,239,149-53*t))
                elif k==2:
                    line = curve((0,7-30*t),(84,114-154*t,91,190-134*t,225+42*t,219-152*t),
                                 (279+85*t,231-144*t,333+19*t,324-57*t,405,320-50*t))
                else:
                    line = curve((0,-20*t),(181-70*t,47-20*t,69+56*t,222-208*t,262,203-140*t),
                                 (307+62*t,194-111*t,334+11*t,238-39*t,397,227-41*t))
                add(T.map(line),None,self.bone if j%3 else self.ink,1.45 if j%3 else 2.6,.66,fin)
            add(fin,None,self.bone,1.6,.8,cost=5)

    def patch(self,u,v,du,dv,c,alpha=1):
        rng = self.rng
        pts = []
        for j in range(21):
            t = tau*j/21
            r = rng.uniform(.76,1.16)
            pts.append(self.pos(u+du*r*cos(t),v+dv*r*sin(t)))
        self.b.add(smooth(pts,True),c,alpha=alpha,clip=self.body)

    def pigment(self):
        add = self.b.add
        self.b.layer(self.label+"-pigment",1.38)
        if self.turn:
            gradient = (201,999,637,1209,"#075263","#103549","#081B32","#122E41")
            shadows = ("#052136",night,sea)
            colors = (gold,"#F49644",bronze,"#FFCA69")
        else:
            gradient = (930,231,626,779,"#FFE4AC","#FFF3D8","#FFE4B8","#FFCF9C")
            shadows = ("#D07D60","#A0383C","#F38558")
            colors = (scarlet,"#ED3934","#FF7641",carmine)
        add(self.body,gradient,night,5)
        for s in (-1,1):
            for j,w in enumerate((.68,.82,.94)):
                pts = [self.pos(i/60,s*(w+.07*sin(i*.31))) for i in range(61)]
                pts.extend(self.pos(i/60,s*1.12) for i in reversed(range(61)))
                add(smooth(pts,True),shadows[j],alpha=.26,clip=self.body)
        lumps = [(.262,.52,.071,.66),(.318,.16,.082,.76),(.355,-.39,.104,.67),
                 (.42,-.70,.065,.55),(.441,.17,.033,.27),(.524,.72,.075,.59),
                 (.557,.33,.064,.64),(.604,-.15,.078,.54),(.66,-.54,.045,.55),
                 (.769,.32,.070,.68),(.794,.74,.042,.47),(.896,-.26,.046,.62),(.928,-.55,.031,.65)]
        for i,(u,v,du,dv) in enumerate(lumps):
            self.patch(u,-v if self.turn else v,du,dv,colors[i%3],.98)
        for _ in range(42):
            u,v = self.rng.uniform(.23,.95),self.rng.uniform(-.89,.89)
            self.patch(u,v,self.rng.uniform(.004,.016),self.rng.uniform(.025,.1),
                       self.rng.choice((colors[0],colors[3],self.bone)),.85)
        self.b.layer(self.label+"-scales",2.28)
        # Alternating rows track local tangent and taper towards the caudal peduncle.
        for row in range(27):
            u = .214+row*.0284
            z,d,r = self.frame(u)
            count = max(3,round(r/16))
            for k in range(-count,count):
                v = (k+.5+.42*(row%2))/count
                a = self.pos(u-.009,v-.62/count)
                b = self.pos(u+.025,v-.50/count)
                c = self.pos(u+.025,v+.50/count)
                e = self.pos(u-.009,v+.62/count)
                random_tint = self.rng.choice([self.ink,self.bone,sea if self.turn else pink])
                add(curve(a,(*b,*c,*e)),random_tint if self.rng.random()<.38 else None,
                    sun if self.turn else "#A55039",1.55,.35 if self.turn else .39,self.body)
                add(curve(self.pos(u+.006,v-.41/count),(*self.pos(u+.017,v),*self.pos(u+.01,v+.37/count))),
                    None,self.bone,1.57,.7,self.body)
        add(self.body,None,gold if self.turn else "#FFC581",3.1)
        # Extend the pigment into the two lobes of the tail.
        T = self.local(.943)
        for s in (-1,1):
            q = self.local(.958,0,s)
            q.scale(.85,.72)
            tail = curve((-4,15),(44,22,65,78,94,108),(71,59,72,25,45,0),(-4,-15),None)
            add(q.map(tail),sea if self.turn else scarlet,alpha=.98)
            for k in range(6):
                add(q.map(curve((-6,1+k*3),(65,13+k*5,57,56+k*6,96,95+k*3))),
                    None,gold if self.turn else ivory,1.6,.67)
        add(T.map(curve((-11,-17),(40,-20,76,-3,90,1),(54,9,27,28,-11,17),None)),
            night if self.turn else scarlet)
        for i in range(6):
            add(T.map(curve((-16,-13+i*5),(33,-18+i*6,47,-5+i*3,86,1))),None,gold,1.55,.85)
        # Raised dorsal ribbon with fine rays.
        pts = [self.pos(.343+i*.012,-.05-.12*sin(i*.14)) for i in range(43)]
        edge = [self.pos(.343+i*.012,-.12-.55*sin(pi*i/42)**.82-.055*cos(i*.65)) for i in range(43)]
        add(smooth(pts+edge[::-1],True),leaf if self.turn else scarlet,gold,2.4,.88)
        for i in range(1,42):
            add(curve(pts[max(i-4,0)],(*self.pos(.343+i*.012,-.20),*edge[i])),
                None,self.bone,1.25,.78)

    def face(self):
        add = self.b.add
        self.b.layer(self.label+"-portrait",1.32)
        T = self.local(.118)
        x,y = T.map(0.,0.)
        add(oval(x,y,46),gold if self.turn else scarlet)
        add(arc(x,y,38,25,146),None,sun if self.turn else pink,3.2,.91)
        add(arc(x,y,52,195,311),None,gold if self.turn else bronze,1.8,.86)
        if self.turn:
            add(oval(x-11,y-7,34),night)
            for i in range(5):
                add(oval(x+self.rng.uniform(-34,3),y+self.rng.uniform(-31,8),1.75),sun)
        for s in (-1,1):
            F = self.local(.099,0,s)
            for i in range(3):
                gill = curve((68+i*3,7+i*14),(122+i*3,57,75+i*5,112,34,95))
                add(F.map(gill),None,self.line if i!=1 else self.bone,3.4 if i==0 else 1.85,
                    .85 if i!=2 else .4,self.body,cost=4)
            add(F.map(curve((-51,37),(-23,49,-42,70,2,83),(34,92,55,54,72,69))),
                None,self.line,2.4,.9,self.body,cost=4)
            for h in range(6):
                add(F.map(oval(8+h*6,56+sin(h*.61)*5,1.75)),self.line)
            for a,b,r1,r2,c in [(0,69,24,17,self.line),(-2,69,19,15,night),(-4,69,14,12,gold),
                                (-6,70,9.5,10,night),(-10,66,4,4,ivory),(0,73,1.8,1.8,ivory)]:
                add(F.map(oval(a,b,r1,r2)),c)
            for x1,y1 in [(-51,28),(-45,34)]:
                add(F.map(oval(x1,y1,3.4,2)),self.line)
            M = self.local(0,0,s)
            add(M.map(curve((8,23),(-20,45,-5,73,-31,101),(-52,115,-64,97,-72,104))),
                None,night,6,.85,cost=4)
            add(M.map(curve((8,23),(-20,45,-5,73,-31,101),(-52,115,-64,97,-72,104))),
                None,gold,3.4,1,cost=8)
            add(M.map(curve((2,20),(-27,32,-17,63,-48,66))),None,ivory,2.6,.95,cost=4)
        M = self.local(0)
        add(M.map(oval(2,0,10,24)),self.ink,gold,2.7)
        add(M.map(curve((1,-21),(-6,-10,10,10,1,22))),None,self.bone,2.5)
        for _ in range(36):
            u = self.rng.uniform(.18,.92)
            add(oval(*self.pos(u,self.rng.uniform(-.75,.75)),self.rng.uniform(.85,2.8)),sun,alpha=.85)


def star(book,x,y,r):
    points = [(x,y-r),(x+r*.18,y-r*.17),(x+r*.74,y),(x+r*.18,y+r*.17),
              (x,y+r),(x-r*.18,y+r*.17),(x-r*.74,y),(x-r*.18,y-r*.17)]
    book.add(curve(*points,None),sun)
    if r>15:
        book.add(oval(x,y,r*.64),None,gold,1.3,.75)


def pad(book,x,y,r,angle,rng):
    T = QTransform().translate(x,y).rotate(angle).scale(r,r*.86)
    outline = [(0,0)]
    for i in range(95):
        a = .23+5.87*i/94
        h = (.965+.024*cos(a*9)+.016*sin(a*21)+rng.uniform(-.016,.016))
        outline.append((h*cos(a),h*sin(a)))
    shape = T.map(curve(*outline,None))
    add = book.add
    add(shape,(x-.6*r,y-r,x+.85*r,y+.9*r,sea,"#0B5660",deep),gold,1.9)
    for j in range(18):
        a = .28+j*.332
        u,v = cos(a),sin(a)
        add(T.map(curve((0,0),(.69*u+.10*v,.69*v-.10*u,u,v))),None,
            light if j%3 else gold,1.3,.72,shape)
        for side in (-1,1):
            add(T.map(curve((u*.5+v*.04,v*.5-u*.04),
                (u*.78+.04*v,v*.78-.04*u,u*.96+side*.15*v,v*.96-side*.15*u))),
                None,light,.95,.5,shape)
    add(oval(x,y,r*.083),gold)
    for _ in range(11):
        a = rng.uniform(0,tau)
        h = rng.uniform(.4,.89)
        add(oval(*T.map(h*cos(a),h*sin(a)),rng.uniform(1,3.7)),light,alpha=.73,clip=shape)


def lotus(book,x,y,r,theta,rng):
    add = book.add
    for ring,(n,size,breadth) in enumerate([(12,1.,.40),(10,.77,.40),(8,.56,.45),(6,.38,.44)]):
        for i in range(n):
            T = QTransform().translate(x,y).rotate(theta+i*360/n+ring*19+rng.uniform(-5,5))
            length = size*r*rng.uniform(.88,1.11)
            T.scale(length*breadth,length)
            a,b = T.map(-.12,.08),T.map(.26,-1.)
            colors = [("#9A2342","#F25465","#FFB086"),("#B41843","#FD6881","#FFDEAB"),
                      ("#DC304C","#FF8B81","#FFF1C5"),("#D93052","#FFA273","#FFE9B6")][ring]
            petal = T.map(curve((0,.12),(-.93,-.14,-.61,-.59,.13,-1.04),
                                (.19,-.77,1.42,-.38,0,.12),None))
            add(petal,(*a,*b,*colors),gold,1.66)
            add(T.map(curve((0,.06),(.14,-.23,.2,-.58,.13,-1.04),
                            (.19,-.77,1.42,-.38,0,.06),None)),ivory,alpha=.24)
            for j in range(-2,3):
                h = .19*j
                add(T.map(curve((h*.1,-.035),(h*.8,-.19,h,-.58,.12+h*.22,-.912+abs(h)*.57))),
                    None,ivory if j>0 else pink,1.17,.73,petal)
    add(oval(x,y,r*.174),carmine,gold,2)
    for i in range(24):
        a = i*tau/24
        b = rng.uniform(.18,.27)
        tip = (x+r*b*cos(a),y+r*b*sin(a))
        add(curve((x,y),tip),None,gold,1.55)
        add(oval(*tip,2.72),sun)
    add(oval(x,y,r*.104),gold)
    for i in range(5):
        a = tau*i/5
        add(oval(x+r*.059*cos(a),y+r*.059*sin(a),r*.018),bronze)


def details(b,rng):
    add = b.add
    b.layer("Ripples",1.62)
    for x,y,r in [(514,544,87),(703,1012,67),(1061,791,33),(131,693,41),(98,137,59),
                  (1070,1320,72),(309,630,35),(928,877,36)]:
        a = rng.randint(0,360)
        for j in range(6):
            add(arc(x,y,r+j*8,a+j*5,a+197+j*12),None,sea if j%3 else light,1.36,.56,cost=4)
        for j in range(6):
            radius = rng.uniform(2.3,16.)
            q = rng.uniform(0,tau)
            d = rng.uniform(.1,.84)*r
            u,v = x+d*cos(q),y+d*sin(q)
            add(oval(u,v,radius),None,light,1.64,.91)
            add(arc(u,v,radius*.77,85,153),None,ivory,1.8,.86)
        star(b,x-r*.88,y-r*.61,14)
    b.layer("Lotus-leaves",1.65)
    for x,y,r,t in [(78,19,118,-14),(204,92,92,116),(35,159,75,61),(309,8,69,144),
                    (1089,239,101,50),(867,115,82,-72),(1042,60,116,-8),(1180,172,74,-68),
                    (67,1241,113,-152),(245,1383,111,10),(84,1440,99,139),(326,1490,73,-76),
                    (1017,1408,78,-14),(1155,1388,123,67),(1115,1511,96,-101)]:
        pad(b,x,y,r,t,rng)
    b.layer("Lotus-blossoms",2.5)
    lotus(b,985,174,136,-11,rng)
    lotus(b,142,1321,158,15,rng)
    lotus(b,1181,1469,69,41,rng)
    b.layer("Petals-and-gold",1.16)
    for x,y,s in [(305,132,31),(245,180,13),(1103,360,23),(1063,395,12),(911,55,17),
                  (74,515,20),(493,483,23),(375,459,14),(326,590,25),(736,962,21),
                  (798,1027,15),(659,1035,12),(1142,914,24),(1080,887,13),
                  (310,1355,19),(380,1393,27),(24,1118,21),(868,1396,22)]:
        T = QTransform().translate(x,y).rotate(rng.uniform(0,360)).scale(s,s)
        a,c = T.map(0.,-.8),T.map(0.,1.)
        petal = T.map(curve((0,1),(-.22,.60,-.98,-.71,-.21,-1),
                            (.02,-.72),(.21,-.98),(.83,-.66,.22,.81,0,1),None))
        add(petal,(*a,*c,ivory,pink,scarlet),gold,1.1)
        add(T.map(curve((0,.94),(-.17,.11,.11,-.45))),None,ivory,1.17)
    for x,y,r in [(401,572,19),(644,955,11),(926,823,16),(223,688,20),(610,697,13),
                  (635,834,8),(1113,548,16),(73,951,11),(849,264,9),(305,1251,18),
                  (461,1417,9),(784,86,9),(1105,1037,17),(65,408,9),(82,468,17)]:
        star(b,x,y,r)
    for _ in range(158):
        a = rng.random()*tau
        r = rng.uniform(113,625)
        x,y = 600+cos(a)*r,750+sin(a)*r
        add(oval(x,y,rng.uniform(.68,2.38)),sun,alpha=rng.uniform(.31,.96))




def draw(seed):
    rng = random.Random(seed)
    b = Book(W,H,night)
    water(b,rng)
    fish = [Carp(b,turn,rng) for turn in [False,True]]
    b.layer("Gesture",3.12,True)
    for f in fish:
        f.prepare_fins()
        f.sketch()
    for f in fish:
        f.outline()
    for f in fish:
        f.paint_fins()
        f.pigment()
        f.face()
    details(b,rng)
    return b


def publish(staged, target):
    """Publish only closed files. Never replace another render's output."""
    if os.name == "nt":
        os.rename(staged, target)
    else:
        os.link(staged, target)


def main():
    p = argparse.ArgumentParser(description=("Duas Correntes | Desenhe duas carpas ornamentais com linhas, aguadas e tinta." if _PT else __doc__))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--seed",type=int,default=334)
    p.add_argument("--width",type=int,default=2400)
    p.add_argument("--video-width",type=int,default=1280)
    p.add_argument("--fps",type=int,default=24)
    p.add_argument("--ffmpeg",default="ffmpeg")
    p.add_argument("--still-only",action="store_true")
    a = p.parse_args()
    if not 160<=a.width<=6400 or not 160<=a.video_width<=3840 or a.video_width%8 or not 4<=a.fps<=120:
        p.error(("Use largura de 160 a 6400, largura de vídeo de 160 a 3840 divisível por 8 e de 4 a 120 fps" if _PT else "Use width 160..6400, video width 160..3840 divisible by 8, fps 4..120"))
    encoder = shutil.which(a.ffmpeg)
    if not a.still_only and not encoder:
        p.error(("Indique um executável confiável com --ffmpeg ou use --still-only" if _PT else "Point --ffmpeg at a trusted FFmpeg executable or use --still-only"))
    a.out.mkdir(exist_ok=True,parents=True)
    base = a.out.resolve()/"Duas-correntes"
    for ext in ([".svg",".png"] if a.still_only else [".svg",".png",".mp4"]):
        if os.path.lexists(base.with_suffix(ext)):
            raise FileExistsError("Use a new folder for Duas-correntes")
    b = draw(a.seed)
    with tempfile.TemporaryDirectory(dir=base.parent) as tmp:
        stage = Path(tmp) / base.name
        b.svg(stage.with_suffix(".svg"))
        if not paper(b.still(a.width),a.seed).save(str(stage.with_suffix(".png"))):
            raise OSError("PNG write failed")
        for ext in (".svg", ".png"):
            publish(stage.with_suffix(ext), base.with_suffix(ext))
        print("MARKS",sum(len(layer.marks) for layer in b.layers))
        if not a.still_only:
            n = b.movie(stage.with_suffix(".mp4"),a.video_width,a.fps,encoder)
            publish(stage.with_suffix(".mp4"), base.with_suffix(".mp4"))
            print("REPLAY_OK",n,"frames",n/a.fps,"seconds")


if __name__ == "__main__":
    main()
