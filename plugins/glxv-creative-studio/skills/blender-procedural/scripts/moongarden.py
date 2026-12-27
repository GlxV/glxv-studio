"""Original moon garden study. Run only in a disposable background Blender session."""
import argparse
import os
import tempfile
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

pi, sin, cos = math.pi, math.sin, math.cos
tau = 2 * pi
V = Vector
parser = argparse.ArgumentParser(description=("Jardim lunar. Execute apenas em uma sessão descartável do Blender em segundo plano." if _PT else __doc__))
parser.add_argument("--out", required=True, type=Path)
parser.add_argument("--width", type=int, default=2160)
parser.add_argument("--samples", type=int, default=64)
parser.add_argument("--seed", type=int, default=218)
parser.add_argument("--preview", action="store_true", help=("Gerar apenas o PNG" if _PT else "Only write PNG"))
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
if not bpy.app.background or bpy.data.filepath:
    raise RuntimeError("Use --background --factory-startup without opening a project")
if not (240 <= args.width <= 8192 and 1 <= args.samples <= 4096):
    parser.error(("Use largura de 240 a 8192 e de 1 a 4096 amostras" if _PT else "Use width 240..8192 and samples 1..4096"))
rng = random.Random(args.seed)
rand = rng.uniform
pick = rng.choice
out = args.out.resolve()
out.mkdir(parents=True, exist_ok=True)
base = out / "Tsukimi"
for ext in (["png"] if args.preview else ["png", "blend", "glb"]):
    if os.path.lexists(base.with_suffix("." + ext)):
        raise FileExistsError("Choose another directory for Tsukimi")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.system = "METRIC"
sc.unit_settings.scale_length = 1.0


def linear(hex_color):
    def channel(i):
        v = int(hex_color[i:i+2], 16) / 255
        return ((v + .055) / 1.055)**2.4 if v > .04045 else v / 12.92
    return tuple(channel(i) for i in (0, 2, 4)) + (1,)


def material(name, color, metal=0., rough=.5, glow=0.):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF").inputs
    m.diffuse_color = p['Base Color'].default_value = linear(color)
    p['Metallic'].default_value = metal
    p['Roughness'].default_value = rough
    if glow:
        p['Emission Color'].default_value = linear(color)
        p['Emission Strength'].default_value = glow
    return m


ink = material('Midnight lacquer', '14132A', .34, .24)
roof = material('Indigo tiles', '25304F', .35, .34)
brass = material('Aged brass', 'E9943A', .75, .28)
gold = material('Gold leaf', 'FFCA64', .62, .24, .19)
laquer = material('Vermilion', 'DC3724', .17, .29)
red = material('Oxblood', '8A1D34', .21, .29)
cedar = material('Cedar', '883629', 0., .53)
paper = material('Rice paper', 'FFE0A3', 0., .48, .2)
flame = material('Lantern', 'FFA336', .02, .38, 4)
hot = material('Fireflies', 'FFD073', .05, .4, 6)
moon = material('Full moon', 'FFB15E', 0., .52, 2.6)
water = material('Lagoon', '087886', .49, .16)
foam = material('Reflections', '61D3CF', .30, .3, .25)
bark = material('Dark bark', '39182B')
rock = [material('Slate ' + h, h, 0., .84) for h in ('242643','343450','534664','3F4969')]
grass = [material('Moss ' + h, h) for h in ('124352','187265','19987B','86B255')]
petals = [material('Bloom ' + h, h, 0., .63, .055) for h in
          ('B91B54', 'DC2258', 'FC4980', 'FF839D', 'FFB9A3')]
stage = material('Studio backdrop', '211431', .05, .60)


class Part:
    """Batch triangles by assembly. No per-petal objects or operator loops."""
    def __init__(self, name, bevel=0.):
        self.name, self.bevel = name, bevel
        self.v, self.f, self.slots, self.ids, self.smooth = [], [], [], [], []

    def add(self, mat, vertices, faces, smooth=False):
        start = len(self.v)
        self.v.extend(vertices)
        if mat not in self.slots:
            self.slots.append(mat)
        idx = self.slots.index(mat)
        for face in faces:
            self.f.append(tuple(start+i for i in face))
            self.ids.append(idx)
            self.smooth.append(smooth)

    def bake(self):
        data = bpy.data.meshes.new(self.name)
        data.from_pydata(self.v, [], self.f)
        for mat in self.slots:
            data.materials.append(mat)
        data.polygons.foreach_set("material_index", self.ids)
        data.polygons.foreach_set("use_smooth", self.smooth)
        data.update()
        if data.validate(verbose=False):
            raise ValueError("Invalid geometry in " + self.name)
        obj = bpy.data.objects.new(self.name, data)
        sc.collection.objects.link(obj)
        if self.bevel:
            mod = obj.modifiers.new("Soft edges", "BEVEL")
            mod.width, mod.segments = self.bevel, 3
            mod.harden_normals = True
            obj.modifiers.new("Surface normals", "WEIGHTED_NORMAL")
        return obj


def sides(n, rings):
    return [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i)
            for j in range(rings-1) for i in range(n)]


def tube(g, m, points, radius, n=10, smooth=True):
    pts = list(map(V, points))
    v, ref = [], None
    for j, p in enumerate(pts):
        d = (pts[min(j+1, len(pts)-1)]-pts[max(0, j-1)]).normalized()
        if ref is None:
            ref = V((1,0,0) if abs(d.x)<.8 else (0,1,0))
        b = d.cross(ref).normalized()
        ref = b.cross(d).normalized()
        r = radius[j] if isinstance(radius, (tuple, list)) else radius
        v.extend(p + r*(ref*cos(tau*i/n)+b*sin(tau*i/n)) for i in range(n))
    g.add(m, v, sides(n, len(pts)), smooth)
    g.add(m, v[:n]+v[-n:], [tuple(reversed(range(n))), tuple(range(n, 2*n))])


def rod(g, m, a, b, r, n=12):
    tube(g, m, [a,b], r, n)


def disk(g, m, x, y, z, radius, height, n=48):
    rod(g,m,(x,y,z-height/2),(x,y,z+height/2),radius,n)


def box(g, m, p, dims, angle=0):
    x,y,z = p
    a,b,c = (i/2 for i in dims)
    v = [(x+u*cos(angle)-w*sin(angle),y+w*cos(angle)+u*sin(angle),z+h)
         for h in (-c,c) for u,w in ((-a,-b),(a,-b),(a,b),(-a,b))]
    g.add(m,v,sides(4,2)+[(3,2,1,0),(4,5,6,7)])


def stone(g,m,p,radii,n=8,jitter=0.,smooth=False,angle=0.,rows=4):
    a,b,c = radii
    x,y,z = p
    v = [(x,y,z-c)]
    phase = rand(0,tau)
    for j in range(1,rows):
        elev = pi*(j/rows-.5)
        for i in range(n):
            t = tau*i/n+phase+j*.28
            k = rand(1-jitter,1+jitter)
            u,w = a*cos(t)*cos(elev)*k,b*sin(t)*cos(elev)*k
            v.append((x+cos(angle)*u-sin(angle)*w, y+sin(angle)*u+cos(angle)*w, z+c*sin(elev)*k))
    v.append((x,y,z+c))
    f = [(0,1+(i+1)%n,1+i) for i in range(n)]
    for q in sides(n,rows-1):
        f.extend([(q[0]+1,q[1]+1,q[2]+1),(q[2]+1,q[3]+1,q[0]+1)])
    k = len(v)-1-n
    f.extend((k+i,k+(i+1)%n,k+n) for i in range(n))
    g.add(m,v,f,smooth)


def ring(g,m,x,y,z,r,width,a=0,b=tau,vertical=False,count=90):
    pts = []
    for i in range(count+1):
        t = a + (b-a)*i/count
        h = sin(t)*r
        pts.append((x+cos(t)*r, y if vertical else y+h, z+h if vertical else z))
    tube(g,m,pts,width,7)


def light(name,loc,color,energy,size,aim=None):
    data = bpy.data.lights.new(name, "AREA" if aim else "POINT")
    data.energy = energy
    data.color = linear(color)[:3]
    if aim:
        data.shape, data.size = "DISK", size
    else:
        data.shadow_soft_size = size
    ob = bpy.data.objects.new(name,data)
    sc.collection.objects.link(ob)
    ob.location = loc
    if aim:
        ob.rotation_euler = (V(aim)-V(loc)).to_track_quat('-Z','Y').to_euler()


stand = Part('01 | Enamel and gold')
garden = Part('02 | Banks')
garden_detail = Part('03 | Garden foliage')
pond = Part('04 | Pond and koi')
stairs = Part('05 | Flagstones', .025)
gate = Part('06 | Torii', .016)
veil = Part('07 | Sacred rope')
bridge = Part('08 | Bridge', .012)
rail = Part('09 | Parapets')
wood = Part('10 | Sakura wood')
bloom = Part('11 | Sakura canopy')
lamp = Part('12 | Garden lanterns', .009)
orbit = Part('13 | Lunar dial')
spark = Part('14 | Golden dust')
floor = Part('Backdrop')
disk(floor,stage,0,0,-.92,100,.2,128)
for z, r, h, mat in [(-.71,3.47,.22,ink),(-.61,3.51,.06,brass),(-.44,3.61,.30,ink),
                     (-.29,3.67,.06,gold),(-.16,3.69,.22,roof),(-.064,3.72,.09,brass),
                     (-.015,3.69,.065,ink),(.008,3.54,.042,water)]:
    disk(stand,mat,0,0,z,r,h,144)
for z,r,w,m in [(-.72,3.42,.07,ink),(-.58,3.53,.05,brass),(-.34,3.61,.03,brass),
                (-.23,3.68,.035,ink),(-.05,3.69,.06,brass),(.012,3.62,.07,ink),(.055,3.62,.018,gold)]:
    ring(stand,m,0,0,z,r,w,count=144)
for i in range(64):
    t = tau*i/64
    u = V((cos(t),sin(t),0))
    v = V((-sin(t),cos(t),0))
    p = u*3.69+V((0,0,-.157))
    for s in [-1,1]:
        tube(stand,gold,[p-v*.172,p+V((0,0,.077*s)),p+v*.172],.009,5)
    stone(stand,brass,p,(.039,.039,.038),6,rows=3)

# Sloped island, rock garden and winding embankment.
for x,y,rx,ry,h in [(-1.82,.60,1.39,1.17,.65),(-.13,1.70,2.58,1.36,.78),
                     (1.9,.63,1.41,1.1,.48),(-2.52,-.73,.80,.9,.33)]:
    stone(garden,rock[1],(x,y,.01),(rx,ry,h),24,.04,rows=8)
    stone(garden,grass[1],(x,y,.14),(rx*.97,ry*.93,h*.91),24,.035,rows=7)
for i in range(55):
    t = rand(-.6,pi+.67)
    r = rand(2.54,3.23)
    x,y = r*cos(t),r*sin(t)
    h = rand(.22,.56) * (1+.7*(y>1.9))
    if x>1.75 and y<0: h *= .58
    stone(garden,pick(rock),(x,y,.08),(.45,.43,h),7,.2)
    if i%3:
        stone(garden,pick(grass[:3]),(x,y,.08+h*.83),(.37,.36,.21),8,.16)
for x,y,z in [(-2.66,.65,1.11),(-2.65,1.34,1.46),(2.46,1.26,1.23),(2.86,1.10,.88),
              (2.53,1.86,1.08),(-1.86,-.86,.56),(-1.35,-.70,.36),(2.51,-.33,.49)]:
    stone(garden,rock[2],(x,y,.04),(.54,.53,z),7,.16)
    stone(garden,rock[1],(x-.22,y-.31,.19),(.43,.36,z*.61),6,.19)
for i in range(85):
    x,y = rand(-2.97,2.97),rand(-1.05,2.1)
    if x*x+y*y>9.3 or -.53<x<1.52 or (x>1 and y<-.33): continue
    z = .33+max(0,y)*.22
    rr = rand(.16,.38)
    stone(garden,pick(grass[:3]),(x,y,z),(rr,rr,rr*.92),8,.14)
    for j in range(9):
        a = rand(0,tau)
        d = V((cos(a),sin(a),0))
        p = V((x,y,z))+d*rr*.45
        tube(garden_detail,pick(grass[1:]),[p,p+d*.07+V((0,0,rr*.75)),p+d*.22+V((0,0,rand(.7,1.65)*rr))],[.02,.048,.002],4)

# An arched footbridge and stairs align to the gate.
cx = .50
for i in range(6):
    y = -.34+i*.30
    z = .18+i*.143
    box(stairs,rock[1+i%3],(cx,y,z/2),(1.54,.38,z))
    box(stairs,rock[2],(cx,y-.023,z),(1.60,.39,.076))
    for s in (-1,1):
        box(stairs,rock[0],(cx+s*.89,y,z/2),( .18,.33,z+.15))
box(stairs,rock[1],(cx,1.54,.43),(2.38,.96,.94))
box(stairs,rock[3],(cx,1.56,.925),(2.48,.99,.07))


def bridge_point(t,x=0,h=0):
    return cx+x, -3.38+t*2.89, .112+.323*sin(t*pi)+.106*t+h


for t in (.025,.23,.75,.963):
    for s in (-1,1):
        x,y,z=bridge_point(t,s*.47)
        disk(rail,ink,x,y,z*.43,.081,z,10)
for j in range(21):
    t = j/20
    box(bridge,cedar if j%3 else red,bridge_point(t),(1.16,.134,.112))
    for s in (-1,1):
        disk(rail,brass,*bridge_point(t,s*.417,.062),.017,.015,8)
for s in (-1,1):
    for m,x,h,r in [(red,.524,-.045,.085),(laquer,.532,.48,.052),(laquer,.532,.232,.023),
                    (brass,.532,.53,.013)]:
        tube(rail,m,[bridge_point(i/40,s*x,h) for i in range(41)],r)
    for i in range(6):
        t = i/5
        box(bridge,laquer,bridge_point(t,s*.526,.24),(.099,.099,.68))
        for h in (.065,.528,.585):
            box(bridge,brass if h!=.528 else ink,bridge_point(t,s*.526,h),(.129,.129,.049))
        stone(rail,gold,bridge_point(t,s*.526,.654),(.066,.066,.094),8,smooth=True)


# Upper beams have an upswept silhouette.
gy = 1.18
for s in (-1,1):
    x = cx + s*.95
    for z,r,h,m in [(1.02,.237,.20,ink),(1.138,.235,.053,brass),(1.28,.173,.274,roof),
                    (1.43,.174,.047,gold),(2.54,.151,2.20,laquer),(3.57,.18,.13,red),
                    (3.64,.19,.05,gold),(3.699,.237,.089,ink)]:
        disk(veil,m,x,gy,z,r,h,32)
    for u in (-1,1):
        box(gate,gold,(x,gy+u*.194,3.16),(.13,.042,.12))
    box(gate,red,(x,gy,3.765),(.52,.48,.16))
    box(gate,brass,(x,gy,3.85),(.54,.5,.05))


def beam(m,width,depth,z,h,curve):
    v = []
    n = 32
    for i in range(n+1):
        t = 2*i/n-1
        v.extend((cx+t*width/2,gy+dy*depth/2,z+curve*t**4+dz*h/2)
                 for dy,dz in [(-1,-1),(1,-1),(1,1),(-1,1)])
    gate.add(m,v,sides(4,n+1)+[(3,2,1,0),tuple(range(n*4,n*4+4))])


beam(laquer,3.00,.27,3.16,.20,.006)
beam(laquer,3.44,.37,3.86,.16,.205)
beam(gold,3.56,.42,3.962,.056,.227)
beam(ink,3.72,.5,4.091,.208,.265)
beam(roof,3.80,.57,4.208,.064,.274)
beam(brass,3.82,.58,4.25,.027,.278)
for s in (-1,1):
    box(gate,ink,(cx+1.464*s,gy,3.166),(.11,.312,.249))
    box(gate,gold,(cx+1.39*s,gy,3.166),(.036,.297,.223))
box(gate,red,(cx,gy,3.53),(.30,.2,.69))
box(gate,brass,(cx,gy-.19,3.52),(.438,.115,.674))
box(gate,ink,(cx,gy-.25,3.52),(.377,.045,.61))
ring(veil,gold,cx,gy-.29,3.52,.124,.014,vertical=True,count=30)
for i in range(5):
    a = tau*i/5
    stone(veil,gold,(cx+.064*sin(a),gy-.29,3.52+.064*cos(a)),(.034,.019,.034),6)
for k in range(3):
    pts = []
    for i in range(91):
        t = i/45-1
        a = tau*(i/5+k/3)
        pts.append((cx+t*.98,gy-.176+.015*cos(a),2.689+.31*t*t+.015*sin(a)))
    tube(veil,brass,pts,.019,6)
for i in range(-2,3):
    x = cx+i*.318
    z = 2.68+.31*(i/3)**2
    y = gy-.20
    for j in range(3):
        box(gate,paper,(x+(.056 if j%2 else 0),y,z-j*.099-.048),(.109,.018,.11))
    for s in (-1,1):
        rod(veil,gold,(x+s*.095,y,z),(x+s*.095,y,z-.134),(.016,.027))


# Lamps share a silhouette, with scale driven by their location.
def lantern(x,y,z,k):
    def cube(m,h,a,b):
        box(lamp,m,(x,y,z+h*k),(a*k,a*k,b*k))
    def disc(m,h,r,d):
        disk(veil,m,x,y,z+h*k,r*k,d*k,20)
    cube(rock[0],.089,.66,.188)
    cube(rock[2],.216,.527,.092)
    disc(rock[1],.444,.159,.46)
    disc(brass,.605,.188,.068)
    cube(roof,.707,.624,.133)
    cube(gold,.79,.55,.04)
    cube(flame,1.048,.435,.484)
    for a in (-1,1):
        for b in (-1,1):
            box(lamp,ink,(x+a*.216*k,y+b*.216*k,z+1.06*k),(.045*k,.045*k,.57*k))
        for i in (-1,0,1):
            box(lamp,ink,(x+i*.108*k,y+a*.222*k,z+1.06*k),(.018*k,.018*k,.57*k))
    cube(ink,1.18,.49,.03)
    cube(roof,1.32,.575,.114)
    cube(brass,1.402,.766,.056)
    cube(ink,1.46,.815,.086)
    v = [(x+u*k*r,y+w*k*r,z+h*k) for h,r in [(1.49,.4),(1.56,.249),(1.73,.081)]
         for u,w in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    lamp.add(roof,v,sides(4,3)+[(3,2,1,0),(8,9,10,11)])
    disc(gold,1.75,.111,.06)
    stone(veil,brass,(x,y,z+1.858*k),(.074*k,.074*k,.124*k),10,smooth=True)
    light('Warm pool',(x,y-.36*k,z+1.03*k),'FF8238',29*k,.33*k)


for x,y,z,k in [(-1.67,-1.0,.45,.75),(2.47,-.74,.34,.82),(-.617,.091,.46,.52),(1.74,.31,.50,.48)]:
    stone(garden,rock[0],(x,y,z*.33),(.38,.41,z*.96),8,.145)
    lantern(x,y,z,k)

# A wind-bent flowering tree with tapering branches and individual blossom sprays.
def branch(pts, radii):
    tube(wood,bark,pts,radii,9)


branch([(-1.83,.49,.29),(-1.52,.44,1.14),(-1.60,.55,1.72),(-2.05,.54,2.19),
        (-2.19,.66,2.84),(-1.96,.61,3.43),(-2.06,.58,4.04)],[.30,.25,.207,.179,.124,.088,.026])
for i in range(7):
    a = i*tau/7
    branch([(-1.54,.48,1.18),(-1.75+.38*cos(a),.49+.41*sin(a),.75),
            (-1.82+.80*cos(a),.42+.84*sin(a),.41)],[.106,.09,.018])


def flowers(p,rr):
    # Broad faceted masses in the shade. Smaller luminous petals along the rim.
    x,y,z = p
    for i in range(13):
        a,t = rand(0,tau),rand(0,.77)
        r = rr*rand(.29,.57)
        h = rr*(.2-.43*t*t+rand(-.28,.28))
        pos = (x+cos(a)*t*rr,y+sin(a)*t*rr,z+h)
        m = petals[0 if h<-.19*rr else pick([1,1,2,2,2,3])]
        stone(bloom,m,pos,(r,r*.95,r*.68),7,.21,rows=4)
    for i in range(49):
        a,t = rand(0,tau),math.sqrt(rng.random())*1.15
        h = rand(.08,.64)-.4*t*t
        r = rand(.045,.126)*(.48+rr)
        pos = V((x+cos(a)*t*rr,y+sin(a)*t*rr,z+h*rr))
        stone(bloom,pick(petals[1:] if h<.2 else petals[2:]),pos,(r,r,r*.8),5,.17,rows=3)
        if i%4==0:
            for j in range(5):
                phi = tau*j/5
                q = pos+V((r*cos(phi)*.61,-r*.74,r*sin(phi)*.61))
                stone(bloom,pick(petals[2:]),q,(r*.49,r*.36,r*.51),4,rows=2)


for src,end,rr in [
    ((-1.6,.55,1.72),(-1.13,.23,2.53),.45),((-2.05,.54,2.19),(-2.93,.18,2.62),.72),
    ((-2.19,.66,2.84),(-3.31,.58,3.42),.58),((-2.19,.66,2.84),(-2.04,-.18,3.12),.67),
    ((-2.19,.66,2.84),(-1.43,1.04,3.43),.59),((-1.96,.61,3.43),(-1.23,.22,4.33),.51),
    ((-1.96,.61,3.43),(-2.71,.34,4.16),.64),((-2.06,.58,4.04),(-2.14,.89,4.68),.74),
    ((-2.06,.58,4.04),(-1.51,.49,4.84),.61),((-2.06,.58,4.04),(-2.43,-.05,4.48),.58)]:
    mid = V(src).lerp(V(end),.54)+V((.07,-.03,-.14))
    branch([src,mid,end],[rr*.189,.069,.023])
    flowers(end,rr)
    for j in range(3):
        q = V(end)+V((rand(-.73,.73),rand(-.72,.72),rand(-.54,.42)))*rr
        branch([mid,mid.lerp(q,.62)+V((.10,0,-.095)),q],[.042,.027,.012])
        flowers(q,rr*.58)

# Water details and tiny swimming fish.
for x,y,r in [(-2.12,-1.77,.24),(-2.43,-1.46,.145),(-2.53,-1.87,.12),
              (1.74,-2.21,.16),(1.98,-2.03,.226),(2.23,-1.86,.15),(-.52,-.89,.128)]:
    disk(pond,pick(grass[1:3]),x,y,.049,r,.025,20)
    if r>.18:
        for i in range(9):
            a = tau*i/9
            stone(pond,pick(petals[2:]),(x+.074*cos(a),y+.074*sin(a),.126),(.086,.046,.064),7,angle=a)
        stone(pond,gold,(x,y,.147),(.065,.065,.054),7)
for x,y,a in [(-1.18,-2.17,.15),(-.75,-1.7,-1.16),(1.68,-1.33,-1.88)]:
    def local(t,d,z=.056):
        return (x+t*cos(a)-d*sin(a),y+t*sin(a)+d*cos(a),z)
    stone(pond,paper,local(0,0),(.228,.094,.041),12,smooth=True,angle=a)
    for t,d in [(.109,.014),(-.065,-.026)]:
        stone(pond,laquer,local(t,d,.084),(.062,.054,.019),10,smooth=True,angle=a)
    for s in (-1,1):
        stone(pond,laquer,local(-.249,s*.047),(.11,.036,.012),8,angle=a-s*.53)
        stone(pond,gold,local(.169,s*.044,.083),(.012,.012,.012),6)
    for j in range(3):
        ring(pond,foam,x,y,.046,.342+j*.094,.007, a+.6+j*.25,a+2+j*.55,count=24)
for i in range(68):
    x,y = rand(-3.1,3.1),rand(-3.1,-.62)
    if x*x+y*y<11.6 and abs(x-cx)>.66:
        stone(pond,pick(petals[1:]),(x,y,.054),(.055,.029,.008),5,angle=rand(0,tau),rows=2)

# A golden astronomical dial rises behind the gate.
mx,my,mz = .16,2.62,3.09
rod(orbit,moon,(mx,my-.048,mz),(mx,my+.048,mz),2.035,144)
for r,w,m in [(2.04,.052,gold),(2.16,.013,gold),(2.29,.027,brass),(2.36,.011,gold)]:
    ring(orbit,m,mx,my,mz,r,w,vertical=True,count=144)
for i in range(112):
    t = tau*i/112
    if sin(t)<-.58: continue
    p = V((mx,my,mz))
    d = V((cos(t),0,sin(t)))
    rod(orbit,gold,p+d*2.17,p+d*(2.35 if i%4==0 else 2.235),.010,6)
    if i%8==0:
        stone(orbit,hot,p+d*2.424,(.047,.047,.047),8)
for i in range(140):
    x,y,z = rand(-3.5,3.5),rand(-1.75,2.06),rand(.47,4.68)
    if abs(x-cx)<1.33 and z>2.24: continue
    r = rand(.008,.025)
    stone(spark,hot,(x,y,z),(r,r,r),5,rows=3)
for i in range(42):
    x,y,z = rand(-3.18,.23),rand(-1.82,.27),rand(.77,4.58)
    stone(spark,pick(petals[1:]),(x,y,z),(.049,.017,.029),5,angle=rand(0,tau),rows=3)
objects = [part.bake() for part in (stand,garden,garden_detail,pond,stairs,gate,veil,bridge,rail,
                                    wood,bloom,lamp,orbit,spark)]
floor.bake()
light('Key',(-4,-5,8),'FFE2D3',820,5,(0,0,1.6))
light('Edge',(4,3,6),'70BCFF',1050,3,(0,0,2))
light('Petal rim',(-4,2,5.4),'FF2B76',570,2.8,(-2,0,3.55))
light('Cool fill',(3,-4,4),'6D96FF',395,4,(.1,0,1))
light('Halo',(0,5.8,2.1),'B23BFF',850,4,(0,5,-.80))
light('Gilt',(-1,-5,1.6),'FF893B',155,2.4,(0,0,.16))
cam_data = bpy.data.cameras.new('Portrait lens')
cam = bpy.data.objects.new('Portrait lens',cam_data)
sc.collection.objects.link(cam)
cam.location=(2.8,-16,9.35)
cam.rotation_euler = (V((0,0,2.0))-cam.location).to_track_quat('-Z','Y').to_euler()
cam_data.type,cam_data.ortho_scale = 'ORTHO', 9.35
sc.camera=cam
sc.world = bpy.data.worlds.new("Twilight")
sc.world.use_nodes = True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=linear("544275")
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.38
sc.render.engine = "CYCLES"
sc.cycles.device = 'CPU'
sc.cycles.samples = args.samples
sc.cycles.seed = args.seed
sc.cycles.max_bounces = 5
sc.cycles.use_denoising = True
sc.cycles.adaptive_threshold = .04
sc.render.resolution_percentage = 100
sc.render.resolution_x = args.width
sc.render.resolution_y = round(args.width*1.05)
sc.render.image_settings.file_format = 'PNG'
sc.render.image_settings.color_mode = 'RGB'
sc.render.filepath = "//Tsukimi.png"
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast'
sc.use_nodes = True
tree = sc.node_tree
tree.nodes.clear()
layers = tree.nodes.new('CompositorNodeRLayers')
glow = tree.nodes.new('CompositorNodeGlare')
glow.glare_type = 'FOG_GLOW'
glow.quality = 'HIGH'
glow.inputs['Threshold'].default_value = 3.
glow.inputs['Strength'].default_value = .42
composite = tree.nodes.new('CompositorNodeComposite')
tree.links.new(layers.outputs['Image'],glow.inputs['Image'])
tree.links.new(glow.outputs['Image'],composite.inputs['Image'])
layers.location.x,composite.location.x = -340,340

def publish(staged, target):
    """Publish only closed files. Never replace another render's output."""
    if os.name == "nt":
        os.rename(staged, target)
    else:
        os.link(staged, target)


with tempfile.TemporaryDirectory(dir=out) as tmp:
    stage = Path(tmp) / base.name
    if not args.preview:
        for ob in sc.objects:
            ob.select_set(ob in objects)
        bpy.context.view_layer.objects.active = objects[0]
        result = bpy.ops.export_scene.gltf(filepath=str(stage.with_suffix('.glb')),export_format='GLB',
            export_apply=True,export_animations=False,export_cameras=False,export_lights=False,
            use_selection=True,export_materials='EXPORT')
        if result != {'FINISHED'}:
            raise RuntimeError(result)
        for ob in objects:
            ob.select_set(False)
        for screen in bpy.data.screens:
            for area in screen.areas:
                if area.type == 'VIEW_3D':
                    area.spaces.active.region_3d.view_perspective = 'CAMERA'
                    area.spaces.active.shading.color_type = 'MATERIAL'
                    area.spaces.active.overlay.show_overlays = False
        bpy.ops.wm.save_as_mainfile(filepath=str(stage.with_suffix('.blend')),compress=True)
    sc.render.filepath=str(stage.with_suffix('.png'))
    if bpy.ops.render.render(write_still=True) != {'FINISHED'}:
        raise RuntimeError("Render failed")
    for ext in ([".png"] if args.preview else [".glb", ".blend", ".png"]):
        publish(stage.with_suffix(ext), base.with_suffix(ext))
print("OK", base, args.width, args.samples)
