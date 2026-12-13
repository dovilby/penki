import json,re,glob
NUM=r'\d{1,3}(?: \d{3})*'
pat=re.compile(r'(?<![\d:])(?<!\d,)(?<!\d )(?<!\d [+−·:] )('+NUM+r'(?:\s[+−·:]\s'+NUM+r')+)\s=\s('+NUM+r')(?!\d)(?!,\d)(?!\s[+−·:]\s\d)')
def val(x): return int(x.replace(" ",""))
def calc(expr):
    toks=re.split(r'\s([+−·:])\s',expr)
    nums=[val(t) for t in toks[0::2]]; ops=toks[1::2]
    # pirmiausia · ir :
    st=[nums[0]]; so=[]
    for o,x in zip(ops,nums[1:]):
        if o in '·:':
            if o==':' and x==0: return None
            st[-1]=st[-1]*x if o=='·' else st[-1]/x
        else: so.append(o); st.append(x)
    r=st[0]
    for o,x in zip(so,st[1:]): r=r+x if o=='+' else r-x
    return r
bad=0;n=0
files=glob.glob('./site*/*/data/*.js')+glob.glob('out_*/*.json')
for f in files:
    txt=open(f,encoding='utf-8').read()
    for m in pat.finditer(txt):
        e,r=m.groups(); n+=1
        if calc(e)!=val(r): bad+=1;print("BAD",f.split('/')[-1],m.group(0))
print("checked",n,"bad",bad)
