import numpy as np, math, json, itertools, warnings
warnings.filterwarnings("ignore")
from global_land_mask import globe
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
LON0,LON1,LAT0,LAT1=16.0,27.4,49.4,58.0
C=math.cos(math.radians(54));W=340
K=W/((LON1-LON0)*C);H=round((LAT1-LAT0)*K)
def xy(lon,lat): return ((lon-LON0)*C*K,(LAT1-lat)*K)
st=0.02
lats=np.arange(LAT0,LAT1+st,st);lons=np.arange(LON0,LON1+st,st)
LO,LA=np.meshgrid(lons,lats)
M=globe.is_land(LA,LO).astype(float)
fig=plt.figure();cs=plt.contourf(LO,LA,M,levels=[-0.5,0.5])  # water polygons
from shapely.geometry import GeometryCollection
water=GeometryCollection()
for path in cs.get_paths():
    for poly in path.to_polygons():
        if len(poly)<4: continue
        P=Polygon(poly).buffer(0)
        water=water.symmetric_difference(P)   # lyginis-nelyginis: salos lieka sausuma
# išmetam mažus ežerėlius ir mažas salas (< 0.02 kv. laipsnio), supaprastinam
def clean(g):
    out=[]
    for p in getattr(g,"geoms",[g]):
        if p.geom_type!="Polygon" or p.area<0.02: continue
        holes=[h for h in p.interiors if Polygon(h).area>=0.02]
        out.append(Polygon(p.exterior,holes).simplify(0.02))
    return unary_union(out)
water=clean(water)
def ring(c): return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in (xy(*p) for p in c.coords))+"Z"
d=""
for g in getattr(water,"geoms",[water]):
    d+=ring(g.exterior)+"".join(ring(i) for i in g.interiors)
P={"1":("Marienburgas",54.0359,19.0266),"2":("Vilnius",54.6872,25.2797),"3":("Krokuva",50.0647,19.9450),"4":("Ryga",56.9496,24.1052),"5":("Žalgiris",53.4867,20.1223)}
# etikečių vieta: (dx, dy, lygiavimas)
LP={"1":(0,-20,"middle"),"2":(0,-20,"middle"),"3":(18,5,"start"),"4":(18,5,"start"),"5":(18,14,"start")}
def marks(labels,nums=True):
    o=""
    for n,(nm,la,lo) in P.items():
        x,y=xy(lo,la)
        o+=(f'<g class="mk" data-v="{n}"><circle cx="{x:.1f}" cy="{y:.1f}" r="24" fill="transparent"/>'
            f'<circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="{13 if nums else 7}" fill="#c0392b" stroke="#fff" stroke-width="2.5"/>'
            +(f'<text x="{x:.1f}" y="{y+5.5:.1f}" text-anchor="middle" font-size="16" font-weight="800" fill="#fff" font-family="sans-serif">{n}</text>' if nums else '')+'</g>')
        if labels:
            dx,dy,an=LP[n]
            o+=(f'<text class="lbl" x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{an}" font-size="14" font-weight="800" fill="#222" stroke="#fff" stroke-width="4" paint-order="stroke" font-family="sans-serif">{nm}</text>')
    return o
sx,sy=xy(18.3,56.3)
cx,cy=W-26,30
comp=(f'<g aria-hidden="true"><circle cx="{cx}" cy="{cy+4}" r="19" fill="#fff" fill-opacity=".85" stroke="#9c8f6a"/>'
      f'<path d="M{cx},{cy-11} L{cx+6},{cy+8} L{cx},{cy+4} L{cx-6},{cy+8}Z" fill="#c0392b"/>'
      f'<text x="{cx}" y="{cy+20}" text-anchor="middle" font-size="11" font-weight="800" fill="#333" font-family="sans-serif">Š</text></g>')
def svg(labels,nums=True):
    return (f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W+60}px;display:block;margin:0 auto" role="img" aria-label="Schema: Baltijos jūros regionas su 5 pažymėtomis vietomis" xmlns="http://www.w3.org/2000/svg">'
     f'<rect width="{W}" height="{H}" fill="#f3ecd9"/><path d="{d}" fill="#cfe6f7" stroke="#7aa6c2" stroke-width="0.8" fill-rule="evenodd"/>'
     f'<text x="{sx:.1f}" y="{sy:.1f}" font-size="13" font-style="italic" fill="#2b5a7a" text-anchor="middle" font-family="sans-serif">Baltijos</text><text x="{sx:.1f}" y="{sy+15:.1f}" font-size="13" font-style="italic" fill="#2b5a7a" text-anchor="middle" font-family="sans-serif">jūra</text>'
     f'{comp}{marks(labels,nums)}<rect width="{W}" height="{H}" fill="none" stroke="#9c8f6a"/></svg>')
for n,(nm,la,lo) in P.items(): print(nm,"sausumoje" if not water.contains(Point(lo,la)) else "VANDENYJE?!", globe.is_land(la,lo))
print("Baltijos etiketė vandenyje:",water.contains(Point(18.3,56.3)) and water.contains(Point(18.3,56.0)))
print("size",W,H)
for n,(nm,la,lo) in P.items(): print(n,nm,[round(v) for v in xy(lo,la)])
json.dump(svg(False),open("./build/map/ldk.json","w"));json.dump(svg(True,False),open("./build/map/ldk_n.json","w"));json.dump(svg(True),open("./build/map/ldk_nn.json","w"))
open("map.html","w").write("<html><head><meta charset='utf-8'></head><body style='margin:0;display:flex;gap:10px'><div style='width:360px'>"+svg(False)+"</div><div style='width:360px'>"+svg(True)+"</div></body></html>")
