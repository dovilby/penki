/* Bendros funkcijos: saugykla, vaikų profiliai, trupmenos, kontrolinių kalendorius, spausdinami testai. */
(function(){
const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}},del(k){try{localStorage.removeItem(k)}catch(e){}},keys(){try{return Object.keys(localStorage)}catch(e){return[]}}};
const J=(k,d)=>{try{const v=JSON.parse(ls.get(k));return v==null?d:v}catch(e){return d}};
const profiles=()=>J("uzd-profiles",[]);
const prof=()=>{const p=ls.get("uzd-prof")||"";return profiles().some(x=>x.id===p)?p:""};
const profName=()=>{const p=prof();const x=profiles().find(y=>y.id===p);return x?x.n:(profiles().length?"Pirmas vaikas":"")};
const px=()=>{const p=prof();return p?p+"-":""};
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
/* {2 3/4} arba {3/4} – trupmenos rodymas */
const fmt=h=>String(h??"").replace(/\{(?:(\d+) )?(\d+)\/(\d+)\}/g,(m,w,n,d)=>`<span class="mx" aria-label="${w?w+" ir ":""}${n}/${d}">${w?`<b>${w}</b>`:""}<span class="fr"><i>${n}</i><i>${d}</i></span></span>`);
const plain=s=>String(s??"").replace(/\{(?:(\d+) )?(\d+)\/(\d+)\}/g,(m,w,n,d)=>(w?w+" ":"")+n+"/"+d);
const hash=s=>{let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h};
const shuf=(arr,seed)=>{const a=arr.map((x,i)=>[x,i]);let h=hash(seed)||1;for(let i=a.length-1;i>0;i--){h=(h*1103515245+12345)>>>0;const j=(h>>>8)%(i+1);[a[i],a[j]]=[a[j],a[i]]}if(a.length>1&&a.every((p,i)=>p[1]===i))a.push(a.shift());return a};
const kind=t=>t.k||"ch";
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a||1};
const frStr=a=>{const[w,n,d]=a;if(!n)return String(w);return(w?w+" ":"")+n+"/"+d};

/* Kontroliniai (data, dalykas, kas tikrinama) */
const TESTS=[
 {key:"hist5-iii-v2",href:"5-klase/istorija.html",t:"Istorija",topic:"Lietuvos karalystė ir Didžioji Kunigaikštystė",d:"2026-12-07",d2:"2026-12-08"},
 {key:"lt5-fonetika-v2",href:"5-klase/fonetika.html",t:"Lietuvių kalba",topic:"Fonetika: ilgieji ir trumpieji balsiai, i–y, u–ū, e ir ia, supanašėjimas ir susiliejimas, j, ie ir uo",d:"2026-12-09"},
 {key:"mat5-trupmenos",href:"5-klase/matematika.html",t:"Matematika",topic:"K-2.2: veiksmai su trupmenomis (II ciklo 4–7 skyreliai)",d:"2026-12-17"},
 {key:"en5-nicholas-v2",href:"5-klase/anglu.html",t:"Anglų kalba",topic:"Saint Nicholas: žodžiai, Past Simple, didžiosios raidės",d:null}
];
const MON=["sausio","vasario","kovo","balandžio","gegužės","birželio","liepos","rugpjūčio","rugsėjo","spalio","lapkričio","gruodžio"];
const WD=["sekmadienis","pirmadienis","antradienis","trečiadienis","ketvirtadienis","penktadienis","šeštadienis"];
const day0=()=>{const d=new Date();d.setHours(0,0,0,0);return d};
const pd=s=>{const[y,m,d]=s.split("-").map(Number);return new Date(y,m-1,d)};
const daysTo=s=>Math.round((pd(s)-day0())/864e5);
const dateLT=s=>{const d=pd(s);return`${MON[d.getMonth()]} ${d.getDate()} d., ${WD[d.getDay()]}`};
const testDate=x=>!x.d?"Data dar nežinoma":x.d2?`${MON[pd(x.d).getMonth()]} ${pd(x.d).getDate()}–${pd(x.d2).getDate()} d.`:dateLT(x.d);
const left=x=>{if(!x.d)return"";const n=daysTo(x.d2||x.d),m=daysTo(x.d);if(n<0)return"jau praėjo";if(m<=0)return"šiandien";if(m===1)return"rytoj!";return`liko ${m} d.`};

/* Kontrolinio užduotys: po lygiai iš kiekvienos temos, visada tos pačios pagal varianto numerį */
const TEST_K=["ch","tf","in","fr","match","order","sort","tap","line"];
function pickTest(D,seed,n){n=n||20;const per=D.topics.map((t,ti)=>shuf(t.q.map((q,qi)=>[ti,qi]).filter(([,qi])=>TEST_K.includes(kind(t.q[qi]))),seed+"-"+ti).map(x=>x[0]));
  const out=[];let r=0;while(out.length<n&&per.some(p=>p.length>r)){per.forEach(p=>{if(out.length<n&&p[r])out.push(p[r])});r++}return out}

/* Teisingas atsakymas tekstu (atsakymų lapui ir ataskaitoms) */
function ansText(t,seed){const k=kind(t);
  if(k==="ch"){const O=t.o.length>=4?shuf(t.o,seed||"").map(x=>x[0]):t.o;return"ABCDEF"[O.indexOf(t.a)]+") "+t.a}
  if(k==="tf")return t.a?"Taip":"Ne";
  if(k==="in")return t.a[0];
  if(k==="fr")return t.a[1]?"{"+frStr(t.a)+"}"+(t.u?" "+t.u:""):frStr(t.a)+(t.u?" "+t.u:"");
  if(k==="match"){const R=shuf(t.p.map(x=>x[1]),seed||"");return t.p.map((p,i)=>`${i+1}–${"ABCDEFGH"[R.findIndex(r=>r[1]===i)]}`).join(", ")}
  if(k==="order"){const C=shuf(t.items,seed||"");return t.items.map((_,i)=>"ABCDEFGH"[C.findIndex(c=>c[1]===i)]).join(" → ")}
  if(k==="sort")return t.g.map((g,gi)=>g+": "+t.items.filter(x=>x[1]===gi).map(x=>x[0]).join(", ")).join("; ");
  if(k==="tap")return`${t.t[t.a].replace(/[.,!?:;„“]/g,"")} → ${t.fix}`;
  if(k==="line")return t.items.map(x=>x[1]+" – "+x[0]).join("; ");
  if(k==="cross")return t.rows.map((r,i)=>`${i+1}. ${r.a}`).join("; ")+"; žodis "+t.kw;
  if(k==="open")return"Pavyzdys: "+t.m;return""}

/* Spausdinamas lapas */
function qPrint(t,seed){const k=kind(t),L="ABCDEFGH";let q=fmt(esc(t.q||""));let s=t.s?fmt(esc(t.s)).replace("_",'<span class="pl">______</span>'):"";let b="";
  if(k==="ch"){const O=t.o.length>=4?shuf(t.o,seed).map(x=>x[0]):t.o;if(t.s)q=(t.q?q+"<br>":"")+s;b=`<div class="po">${O.map((o,i)=>`<span>○ ${L[i]}) ${fmt(esc(o))}</span>`).join("")}</div>`}
  else if(k==="tf")b=`<div class="po"><span>○ Taip</span><span>○ Ne</span></div>`;
  else if(k==="in")b=`<div class="pl wide"></div>`;
  else if(k==="fr")b=`<div class="pfr">Atsakymas: <span class="pbox"></span> <span class="pfrac"><span class="pbox"></span><span class="pbox"></span></span></div>`;
  else if(k==="match"){const R=shuf(t.p.map(x=>x[1]),seed);b=`<table class="pt"><tr><td>${t.p.map((p,i)=>`${i+1}. ${fmt(esc(p[0]))}`).join("<br>")}</td><td>${R.map(([r],i)=>`${L[i]}) ${fmt(esc(r))}`).join("<br>")}</td></tr></table><div>Atsakymas: ${t.p.map((_,i)=>`${i+1}–___`).join("  ")}</div>`}
  else if(k==="order"){const C=shuf(t.items,seed);b=`<div>${C.map(([c],i)=>`${L[i]}) ${fmt(esc(c))}`).join("<br>")}</div><div>Tvarka: ${t.items.map(()=>"___").join(" → ")}</div>`}
  else if(k==="sort")b=`<div>Žodžiai: <b>${t.items.map(x=>esc(x[0])).join(", ")}</b></div><table class="pt grid"><tr>${t.g.map(g=>`<th>${esc(g)}</th>`).join("")}</tr><tr>${t.g.map(()=>"<td>&nbsp;<br>&nbsp;<br>&nbsp;</td>").join("")}</tr></table>`;
  else if(k==="tap")b=`<div class="pq">${esc(t.t.join(" "))}</div><div>Pabrauk klaidingą žodį ir parašyk teisingai: <span class="pl">______________</span></div>`;
  else if(k==="line"){const C=shuf(t.items,seed);b=`<div>${C.map(([c],i)=>`${L[i]}) ${esc(c[0])}`).join("<br>")}</div><div>Prie metų įrašyk raidę: ${t.items.map(x=>`${esc(x[1])} – ___`).join(";  ")}</div>`}
  else if(k==="open")b=`<div class="pl wide"></div><div class="pl wide"></div><div class="pl wide"></div>`;
  const fig=t.fig?figHtml(t.fig):"";
  return`<div class="pqn">${q}</div>${fig}${b}`}
function printSheet(D,seed,withAns){const items=pickTest(D,seed,20);const tasks=items.map(([ti,qi])=>D.topics[ti].q[qi]);
  const head=`<div class="ph"><b>${esc(D.title)}</b><span>Variantas Nr. ${seed}</span></div><div class="pn">Vardas: ____________________ &nbsp; Data: ____________ &nbsp; Taškai: ____ iš ${tasks.length}</div><p class="pi">Atsakymus rašyk tik šiame lape. Pasirinkimą pažymėk ○ → ●. Laikas – apie 30 min.</p>`;
  const body=`<ol class="plist">${tasks.map((t,i)=>`<li>${qPrint(t,"kt"+seed+"-"+i)}</li>`).join("")}</ol>`;
  const ans=withAns?`<div class="pbreak"></div><div class="ph"><b>Atsakymai tėvams – ${esc(D.title)}</b><span>Variantas Nr. ${seed}</span></div><ol class="plist akey">${tasks.map((t,i)=>`<li>${fmt(esc(ansText(t,"kt"+seed+"-"+i)))}</li>`).join("")}</ol><p>Vertinimas: teisingų atsakymų dalis × 10, suapvalinta. Pvz., 17 iš 20 = 9 (8,5 → 9).</p>`:"";
  return`<div class="sheet">${head}${body}</div>${ans?`<div class="sheet">${ans}</div>`:""}`}
function printHTML(html){let el=document.getElementById("print-area");if(!el){el=document.createElement("div");el.id="print-area";document.body.appendChild(el)}el.innerHTML=html;document.body.classList.add("printing");setTimeout(()=>{try{window.print()}catch(e){}setTimeout(()=>{document.body.classList.remove("printing")},500)},150)}

/* Paveikslėliai: skritulių dalys ir skaičių tiesė */
function pie(k,n,col){const r=30,c=32;if(n===1)return`<svg viewBox="0 0 64 64" width="64" height="64"><circle cx="${c}" cy="${c}" r="${r}" fill="${k?col:"#fff"}" stroke="#334" stroke-width="2"/></svg>`;
  let s="";for(let i=0;i<n;i++){const a0=-Math.PI/2+i*2*Math.PI/n,a1=a0+2*Math.PI/n;const x0=c+r*Math.cos(a0),y0=c+r*Math.sin(a0),x1=c+r*Math.cos(a1),y1=c+r*Math.sin(a1);
  s+=`<path d="M${c},${c} L${x0.toFixed(2)},${y0.toFixed(2)} A${r},${r} 0 0 1 ${x1.toFixed(2)},${y1.toFixed(2)} Z" fill="${i<k?col:"#fff"}" stroke="#334" stroke-width="1.5"/>`}
  return`<svg viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="${k} iš ${n}">${s}</svg>`}
function figHtml(f){if(f.pie){const cols=["#3d6fd1","#e0a400","#d8572a"];return`<div class="fig">${f.pie.map((p,i)=>(i&&f.ops?`<b class="op">${esc(f.ops[i-1])}</b>`:"")+pie(p[0],p[1],p[2]||cols[i%3])).join("")}</div>`}
  if(f.nl){const{den,pts,max}=f.nl,M=max||1,W=320,x0=14,x1=W-14,n=den*M;let s=`<line x1="${x0}" y1="30" x2="${x1+8}" y2="30" stroke="#334" stroke-width="2"/><path d="M${x1+8},25 L${x1+14},30 L${x1+8},35" fill="none" stroke="#334" stroke-width="2"/>`;
    for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/n,big=i%den===0;s+=`<line x1="${x}" y1="${big?20:24}" x2="${x}" y2="${big?40:36}" stroke="#334" stroke-width="${big?2:1.2}"/>`;if(big)s+=`<text x="${x}" y="56" font-size="13" text-anchor="middle" fill="#223">${i/den}</text>`}
    (pts||[]).forEach(([v,l])=>{const x=x0+(x1-x0)*v/n;s+=`<circle cx="${x}" cy="30" r="5" fill="#d8572a"/><text x="${x}" y="14" font-size="13" font-weight="800" text-anchor="middle" fill="#d8572a">${esc(l)}</text>`});
    return`<div class="fig"><svg viewBox="0 0 ${W+16} 62" width="100%" style="max-width:${W+16}px" role="img" aria-label="Skaičių tiesė">${s}</svg></div>`}return""}

const inapp=()=>/FBAN|FBAV|FB_IAB|Messenger|Instagram|Line\/|Snapchat|TikTok/i.test(navigator.userAgent||"");
const inappBanner=()=>inapp()?`<div class="inapp"><b>Atidaryk naršyklėje.</b> Dabar puslapis atidarytas programėlės viduje (pvz., Messenger), ir pažanga gali išsitrinti. Spausk ⋯ arba ⋮ viršuje → „Atidaryti naršyklėje“.</div>`:"";

window.UZD={ls,J,profiles,prof,profName,px,esc,fmt,plain,hash,shuf,kind,gcd,frStr,TESTS,MON,WD,daysTo,dateLT,testDate,left,pickTest,ansText,printSheet,printHTML,figHtml,inapp,inappBanner};
})();
