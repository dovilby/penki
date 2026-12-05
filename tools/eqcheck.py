import json,re
h=open('/home/claude/site/3-klase/matematika.html',encoding='utf-8').read()
D=json.loads(re.search(r'window\.SUBJ=(\{.*?\});</script>',h,re.S).group(1))
num=r'(\d{1,3}(?: \d{3})*)'
v=lambda s:int(s.replace(' ',''))
eq=re.compile(num+r'\s([+−·:])\s([a-zA-Z◇?])\s=\s'+num+r'|([a-zA-Z◇?])\s([+−·:])\s'+num+r'\s=\s'+num)
ex=re.compile(r'reikšmę: '+num+r'\s([+−·:])\s([a-z]), kai [a-z] = '+num)
def solve(m):
    if m.group(1):
        A,op,C=v(m.group(1)),m.group(2),v(m.group(4))
        return {'+':C-A,'−':A-C,'·':C//A,':':A//C}[op]
    op,B,C=m.group(6),v(m.group(7)),v(m.group(8))
    return {'+':C-B,'−':C+B,'·':C//B,':':C*B}[op]
n=bad=0
def chk(t,where):
    global n,bad
    if t.get('k')!='in': return
    m=eq.search(t['q']); e=ex.search(t['q'])
    if m and 'reikšmę' not in t['q']:
        n+=1;s=solve(m)
        if str(s)!=t['a'][0]: bad+=1;print("BAD",where,t['q'],t['a'][0],s)
    elif e:
        n+=1;A,op,R=v(e.group(1)),e.group(2),v(e.group(4))
        s={'+':A+R,'−':A-R,'·':A*R,':':A//R}[op]
        if str(s)!=t['a'][0]: bad+=1;print("BAD",where,t['q'],t['a'][0],s)
for tp in D['topics']:
    for i,t in enumerate(tp['q']+tp['h']):
        chk(t,tp['id']+str(i))
        if t.get('alt'): chk(t['alt'],tp['id']+str(i)+'alt')
print("checked",n,"bad",bad)
