import numpy as np, math, json, itertools, warnings
warnings.filterwarnings("ignore")
from global_land_mask import globe
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
LON0,LON1,LAT0,LAT1=13.0,30.5,48.8,59.2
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
pts=""
for n,(nm,la,lo) in P.items():
    x,y=xy(lo,la)
    pts+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#c0392b" stroke="#fff" stroke-width="2"/><text x="{x:.1f}" y="{y+4.5:.1f}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff" font-family="sans-serif">{n}</text>'
sx,sy=xy(16.6,55.75)
svg=(f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px;display:block;margin:0 auto" role="img" aria-label="Schema: Baltijos jūros regionas su 5 pažymėtomis vietomis" xmlns="http://www.w3.org/2000/svg">'
     f'<rect width="{W}" height="{H}" fill="#f3ecd9"/><path d="{d}" fill="#cfe6f7" stroke="#7aa6c2" stroke-width="0.8" fill-rule="evenodd"/>'
     f'<text x="{sx:.1f}" y="{sy:.1f}" font-size="12" font-style="italic" fill="#2b5a7a" text-anchor="middle" font-family="sans-serif">Baltijos</text><text x="{sx:.1f}" y="{sy+14:.1f}" font-size="12" font-style="italic" fill="#2b5a7a" text-anchor="middle" font-family="sans-serif">jūra</text>'
     f'{pts}<rect width="{W}" height="{H}" fill="none" stroke="#9c8f6a"/></svg>')
for n,(nm,la,lo) in P.items(): print(nm,"sausumoje" if not water.contains(Point(lo,la)) else "VANDENYJE?!", globe.is_land(la,lo))
print("Baltijos etiketė vandenyje:",water.contains(Point(16.6,55.75)) and water.contains(Point(16.6,55.45)))
print("size",W,H,len(svg))
json.dump(svg,open("/home/claude/build/map/ldk.json","w"))
open("/tmp/map.html","w").write("<html><head><meta charset='utf-8'></head><body style='margin:0'>"+svg+"</body></html>")
