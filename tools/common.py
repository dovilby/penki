import json

SHELL = """<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="{color}">
<meta name="format-detection" content="telephone=no">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/engine.css">
<link rel="manifest" href="../manifest.webmanifest">
<link rel="apple-touch-icon" href="../assets/icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
</head>
<body>
<header class="top" id="hd"></header>
<nav class="nav" id="nav"></nav>
<main id="app"></main>
<script>window.SUBJ={data};</script>
<script src="../assets/engine.js"></script>
</body>
</html>
"""


def G(s,o,a,w="",alt=None): return dict(s=s,o=o,a=a,w=w,**({"alt":alt} if alt else {}))
def Q(q,o,a,w="",alt=None): return dict(q=q,o=o,a=a,w=w,**({"alt":alt} if alt else {}))
def TF(q,a,w="",alt=None): return dict(k="tf",q=q,a=a,w=w,**({"alt":alt} if alt else {}))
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


def write(path, subj):
    answers = [(p["t"], p.pop("ans", "")) for p in subj["paper"]]
    json.dump({"title":subj["title"],"answers":answers}, open(path.replace(".html",".answers.json").replace("/site/","/build/out_"), "w", encoding="utf-8"), ensure_ascii=False)
    html = SHELL.format(color={"5":"#1d4f91","3":"#5b2a86"}[subj.get("grade","5")], title=subj["title"],
                        data=json.dumps(subj, ensure_ascii=False))
    open(path, "w", encoding="utf-8").write(html)
    n = sum(len(t["q"]) for t in subj["topics"])
    print(path, "tasks:", n, "paper:", len(subj["paper"]))
