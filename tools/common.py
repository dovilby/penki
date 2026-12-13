import json

SHELL = """<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="{color}">
<meta name="format-detection" content="telephone=no">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="stylesheet" href="../assets/engine.css?v=55">
<link rel="manifest" href="../manifest.webmanifest">
<link rel="apple-touch-icon" href="../assets/icon-180.png">
<link rel="icon" href="../assets/favicon-32.png">
<meta name="apple-mobile-web-app-capable" content="yes">
</head>
<body>
<header class="top" id="hd"></header>
<nav class="nav" id="nav"></nav>
<main id="app"></main>
<script src="../assets/site.js?v=55"></script>
<script src="../assets/qrcode.js"></script>
<script src="../assets/core.js?v=55"></script>
<script src="data/{name}.js?v={ver}"></script>
<script>window.SUBJ=window.SUBJS["{key}"];</script>
<script src="../assets/engine.js?v=55"></script>
</body>
</html>
"""


def G(s,o,a,w="",alt=None,**kw): return dict(s=s,o=o,a=a,w=w,**({"alt":alt} if alt else {}),**kw)
def Q(q,o,a,w="",alt=None,**kw): return dict(q=q,o=o,a=a,w=w,**({"alt":alt} if alt else {}),**kw)
def TF(q,a,w="",alt=None,**kw): return dict(k="tf",q=q,a=a,w=w,**({"alt":alt} if alt else {}),**kw)
def IN(q,a,w="",alt=None,has=False,cs=False):
    d=dict(k="in",q=q,a=a,w=w)
    if has: d["has"]=True
    if cs: d["cs"]=True
    if alt: d["alt"]=alt
    return d
def MATCH(q,p,w="",alt=None): return dict(k="match",q=q,p=p,w=w,**({"alt":alt} if alt else {}))
def ORDER(q,items,w="",alt=None): return dict(k="order",q=q,items=items,w=w,**({"alt":alt} if alt else {}))
def SORT(q,g,items,w="",alt=None): return dict(k="sort",q=q,g=g,items=items,w=w,**({"alt":alt} if alt else {}))
def OPEN(q,m): return dict(k="open",q=q,m=m)
def CONJ(q,cj,w="",alt=None): return dict(k="cj",q=q,cj=cj,w=w,**({"alt":alt} if alt else {}))
def TAP(q,s,wrong,fix,w="",alt=None):
    toks=s.split(" ")
    idx=wrong if isinstance(wrong,int) else [t.strip(".,!?:;„“") for t in toks].index(wrong)
    d=dict(k="tap",q=q,t=toks,a=idx,fix=fix,w=w)
    if alt: d["alt"]=alt
    return d
def CROSS(q,rows,w=""):
    kw="".join(r[1][r[2]] for r in rows)
    return dict(k="cross",q=q,rows=[{"c":c,"a":a,"i":i} for c,a,i in rows],kw=kw,w=w)
def N(v,var=None,units=()):
    b=str(v); vs=[b]
    if len(b)>3: vs.append(f"{b[:-3]} {b[-3:]}")
    out=list(vs)
    for x in vs:
        if var: out.append(f"{var}={x}")
        for u in units: out.append(f"{x} {u}")
    return out

def interleave(old, new, every=3):
    """Put a new-type task after every `every` old tasks, rest at the end."""
    out, ni = [], 0
    for i, t in enumerate(old):
        out.append(t)
        if (i + 1) % every == 0 and ni < len(new):
            out.append(new[ni]); ni += 1
    out.extend(new[ni:])
    return out


def FR(q,a,w="",alt=None,u="",fig=None,loose=False,ref=None):
    """a – Fraction arba int; saugoma [sveikoji, skaitiklis, vardiklis] paprasčiausiu pavidalu"""
    from fractions import Fraction
    a=Fraction(a); W=a.numerator//a.denominator; r=a-W
    d=dict(k="fr",q=q,a=[W,r.numerator,r.denominator if r else 1],w=w)
    if u: d["u"]=u
    if fig: d["fig"]=fig
    if loose: d["loose"]=True
    if ref: d["ref"]=ref
    if alt: d["alt"]=alt
    return d
def LINE(q,items,w="",alt=None):
    return dict(k="line",q=q,items=items,w=w,**({"alt":alt} if alt else {}))

import os, hashlib
def _autow(t):
    """Jungimo ir rūšiavimo užduotims be paaiškinimo – parodomos teisingos poros ar grupės."""
    if t.get("w"): return
    if t.get("k")=="match" and t.get("p"): t["w"]="Teisingos poros: "+"; ".join(f"{a} → {b}" for a,b in t["p"]).rstrip(".")+"."
    elif t.get("k")=="sort" and t.get("g") and t.get("items"):
        w="; ".join(f"{g}: "+", ".join(w for w,gi in t["items"] if gi==i) for i,g in enumerate(t["g"]))+"."
        t["w"]=w[:1].upper()+w[1:]

def stabilize(subj):
    """Kiekviena užduotis gauna pastovų numerį (kid), kad išėmus ar pakeitus kitas užduotis vaiko pažanga neprisirištų prie kito klausimo."""
    import hashlib
    drop=subj.pop("_drop",{}); rekey=subj.pop("_rekey",{})
    for t in subj["topics"]:
        for q in t["q"]+t.get("h",[])+t.get("kh",[]):
            _autow(q)
            if q.get("alt"): _autow(q["alt"])
    for t in subj["topics"]:
        for part,lst in (("q",t["q"]),("h",t.get("h",[]))):
            c=0
            for q in lst:
                if "kid" in q: continue
                q["kid"]=c; c+=1
            tag=t["id"]+(":h" if part=="h" else "")
            for i in rekey.get(tag,[]): lst[i]["kid"]=str(lst[i]["kid"])+"r"
            for i in sorted(drop.get(tag,[]),reverse=True): lst.pop(i)
    sig=json.dumps([[t["id"],[q["kid"] for q in t["q"]],[q["kid"] for q in t.get("h",[])]] for t in subj["topics"]])
    subj["kv"]=hashlib.sha1(sig.encode()).hexdigest()[:10]


import re as _re_k
_KRX=_re_k.compile(r"\b([Vv])ainik(uot|av|uojam)([a-ząčęėįšųūž]*)\b(?!\s*\(karūn)")
_KSKIP={"key","id","kid","kv","dl","tts","grade","fig","img","map","k","ref"}
def karun(o,parent=None):
    """Prie kiekvieno žodžio „vainikuotas / vainikavimas“ prideda skliaustuose „karūnuotas / karūnavimas“."""
    if isinstance(o,str):
        return _KRX.sub(lambda m:m.group(0)+" (karūn"+m.group(2)+m.group(3)+")",o)
    if isinstance(o,list):
        return [karun(x,parent) for x in o]
    if isinstance(o,dict):
        out={}
        for k,v in o.items():
            if k in _KSKIP or (k=="a" and o.get("k")=="in"): out[k]=v
            else: out[k]=karun(v,o)
        return out
    return o

def write(path, subj):
    import openkp; openkp.apply(subj)
    import cards; cards.apply(subj)
    stabilize(subj)
    subj.update(karun(subj))
    subj["ktn"]={"hist5-iii-v2":28,"lt5-fonetika-v2":30,"mat5-trupmenos":25,"en5-nicholas-v2":25,"gm5-lasteles":30,"mat3-reiskiniai":25,"lt3-esamasis":26,"en5-unit1":25,"tikyba5-ii":20,"gm5-organizmas":25,"lt5-skiemuo":20,"en3-starter":20}.get(subj["key"],20)
    answers = [(p["t"], p.pop("ans", "")) for p in subj["paper"]]
    os.makedirs(os.path.dirname(path)+"/data", exist_ok=True)
    name=os.path.basename(path).replace(".html","")
    folder=os.path.basename(os.path.dirname(path)); os.makedirs("./build/out_"+folder,exist_ok=True)
    subj["dl"]=name
    json.dump({"title":subj["title"],"answers":answers}, open("./build/out_"+folder+"/"+name+".answers.json", "w", encoding="utf-8"), ensure_ascii=False)
    js='(window.SUBJS=window.SUBJS||{})['+json.dumps(subj["key"])+']='+json.dumps(subj, ensure_ascii=False)+';\n'
    open(os.path.dirname(path)+"/data/"+name+".js","w",encoding="utf-8").write(js)
    ats='(window.ATS=window.ATS||{})['+json.dumps(subj["key"])+']='+json.dumps(answers, ensure_ascii=False)+';\n'
    open(os.path.dirname(path)+"/data/"+name+"-ats.js","w",encoding="utf-8").write(ats)
    ver=hashlib.md5(js.encode()).hexdigest()[:8]
    html = SHELL.replace("{color}",{"5":"#1d4f91","3":"#5b2a86"}[subj.get("grade","5")]).replace("{title}",subj["title"]).replace("{name}",name).replace("{ver}",ver).replace("{key}",subj["key"])
    open(path, "w", encoding="utf-8").write(html)
    n = sum(len(t["q"]) for t in subj["topics"])
    print(path, "tasks:", n, "paper:", len(subj["paper"]))

import re as _re2
def explain_lists(subj):
    """Jei sujungimo ar rūšiavimo užduoties paaiškinime tik puslapis – pridedamas teisingas atsakymas."""
    def one(t):
        w=t.get("w","")
        if _re2.fullmatch(r"(Pavyzdžiai iš vadovėlio|Vadovėlio) p\. [^.]*(\.)?( \(išnaša\))?\.?",w.strip()) or not w.strip():
            if t.get("k")=="match":
                t["w"]="; ".join(f"{a} – {b}".rstrip(".") for a,b in t["p"])+". "+w
            elif t.get("k")=="sort":
                t["w"]=" ".join(f"{g[0].upper()+g[1:]}: "+", ".join(x for x,i in t["items"] if i==gi)+"." for gi,g in enumerate(t["g"]))+" "+w
        if t.get("alt"): one(t["alt"])
    for tp in subj["topics"]:
        for t in tp["q"]+tp.get("h",[]): one(t)
