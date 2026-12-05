import json,re,glob
pat=re.compile(r'(?<![\d:])(\d{1,3}(?: \d{3})*)\s([+−·:])\s(\d{1,3}(?: \d{3})*)(?:\s([+−·:])\s(\d{1,3}(?: \d{3})*))?\s=\s(\d{1,3}(?: \d{3})*)(?!\d)(?!\s[+−·:]\s\d)')
def val(x): return int(x.replace(" ",""))
def ev(a,op,b):
    if op==':' and b==0: return None
    return a+b if op=='+' else a-b if op=='−' else a*b if op=='·' else a/b
bad=0;n=0
files=glob.glob('/home/claude/site/*/*.html')+glob.glob('out_*/*.json')
for f in files:
    txt=open(f,encoding='utf-8').read()
    for m in pat.finditer(txt):
        a,o1,b,o2,c,r=m.groups()
        a,b,r=val(a),val(b),val(r)
        if o2:
            c=val(c)
            # precedence
            if o2 in '·:' and o1 in '+−': res=ev(a,o1,ev(b,o2,c))
            else: res=ev(ev(a,o1,b),o2,c)
        else: res=ev(a,o1,b)
        n+=1
        if res!=r: bad+=1;print("BAD",f.split('/')[-1],m.group(0))
print("checked",n,"bad",bad)
