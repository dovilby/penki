/* Užduočių variklis v3. Duomenys – window.SUBJ. */
{
const D=window.SUBJ,K="uzd-"+D.key,GR=D.grade||"5",NK="uzd-notes-"+GR,SK="uzd-sum-"+D.key;
const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
let S=null;try{S=JSON.parse(ls.get(K))}catch(e){}
S=S||{};for(const k of["a","f","o","t","p","w","rv","log","c"])S[k]=S[k]||{};
let NOTES=ls.get(NK)||"",ONLYWRONG=false;
const save=()=>ls.set(K,JSON.stringify(S));
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const norm=(s,cs)=>{s=String(s).replace(/[„“”"'.,!?;:()–—-]/g," ").replace(/\s+/g," ").trim();return cs?s:s.toLowerCase()};
const up=s=>String(s||"").toLocaleUpperCase("lt").trim();
const hash=s=>{let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h};
const shuf=(arr,seed)=>{const a=arr.map((x,i)=>[x,i]);let h=hash(seed)||1;for(let i=a.length-1;i>0;i--){h=(h*1103515245+12345)>>>0;const j=(h>>>8)%(i+1);[a[i],a[j]]=[a[j],a[i]]}if(a.length>1&&a.every((p,i)=>p[1]===i))a.push(a.shift());return a};
const LBL={ch:"Pasirink",tf:"Taip ar ne?",in:"Įrašyk",match:"Sujunk poras",order:"Sudėliok eilės tvarka",sort:"Surūšiuok",open:"Atsakyk savais žodžiais",tap:"Rask klaidą",cross:"Kryžiažodis"};
const AUTO=["ch","tf","in"];
const kind=t=>t.k||"ch";
const REG={};
const DAY=864e5,today=()=>{const d=new Date();d.setHours(0,0,0,0);return d.getTime()};
const week=()=>{const d=new Date(today());const wd=(d.getDay()+6)%7;return new Date(d.getTime()-wd*DAY).toISOString().slice(0,10)};
const GOAL=GR==="3"?25:40;
const app=document.getElementById("app"),nav=document.getElementById("nav");
document.documentElement.dataset.grade=GR;
document.getElementById("hd").innerHTML=`<a href="${esc(D.back||"./")}">← ${esc(D.backLabel||"Atgal")}</a><h1>${esc(D.title)}</h1><p>${esc(D.sub||"")}</p><div class="meter" aria-hidden="true"><i id="gm"></i></div><small id="gt"></small>`;

/* senų kartojimo atsakymų išvalymas */
Object.keys(S.a).forEach(k=>{if(k.startsWith("rv-")&&S.a[k].day!==today())delete S.a[k]});

const topicKeys=t=>t.q.map((_,i)=>t.id+"-"+i);
const hardKeys=t=>(t.h||[]).map((_,i)=>t.id+"-h"+i);
const stat=keys=>{let d=0,f=0,k=0;keys.forEach(x=>{const a=S.a[x];if(a){d++;if(a.ok)k++}if(S.f[x])f++});return{d,k,f,n:keys.length}};
const stars=p=>{const n=p>=.9?3:p>=.7?2:p>=.5?1:0;return"★".repeat(n)+"<s>"+"★".repeat(3-n)+"</s>"};
const grade=(x,n)=>n?Math.round(x/n*10):0;
const keyTask=key=>{const m=key.match(/^(.+?)-(h?)(\d+)$/);if(!m)return null;const t=D.topics.find(x=>x.id===m[1]);if(!t)return null;return(m[2]?t.h:t.q)[+m[3]]};

function setA(key,v,kind){
  v.day=today();S.a[key]=v;
  S.log[week()]=(S.log[week()]||0)+1;
  if(kind==="main"){if(!(key in S.f))S.f[key]=!!v.ok;if(!v.ok){S.w[key]=true;S.rv[key]={st:0,due:today()+DAY}}else if(S.w[key])S.c.fix=(S.c.fix||0)+1}
  if(kind==="alt"&&v.ok)S.c.alt=(S.c.alt||0)+1;
  if(kind==="rv"){const base=key.slice(3),r=S.rv[base]||{st:0};if(v.ok){r.st++;S.c.rep=(S.c.rep||0)+1;if(r.st>=3)delete S.rv[base];else{r.due=today()+[1,3,7][r.st]*DAY;S.rv[base]=r}}else S.rv[base]={st:0,due:today()+DAY}}
  if(kind==="hard"&&v.ok)S.c.hard=(S.c.hard||0)+1;
  save()}
function newMix(){const all=[];D.topics.forEach((t,ti)=>t.q.forEach((q,i)=>{if(AUTO.includes(kind(q)))all.push([ti,i])}));const s=shuf(all,Date.now()+"");S.mix=s.slice(0,15).map(x=>x[0]);Object.keys(S.a).forEach(k=>k.startsWith("mix-")&&delete S.a[k]);Object.keys(S.t).forEach(k=>k.startsWith("mix-")&&delete S.t[k]);save()}
const dueKeys=()=>Object.keys(S.rv).filter(k=>S.rv[k].due<=today()&&keyTask(k)).concat(Object.keys(S.a).filter(k=>k.startsWith("rv-")).map(k=>k.slice(3))).filter((k,i,a)=>a.indexOf(k)===i&&keyTask(k));

/* anglų kalbos įgarsinimas */
const EN=/^[A-Za-z][A-Za-z0-9 ,.'’!?“”:;()\-_]*$/;
const canSay=s=>D.tts&&"speechSynthesis"in window&&EN.test(String(s).trim())&&/[A-Za-z]{2}/.test(s);
const say=s=>{try{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(String(s).replace(/_+/g," … "));u.lang=D.tts;u.rate=.85;speechSynthesis.speak(u)}catch(e){}};
const SPK=`<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M3 9v6h4l5 4V5L7 9H3zm13.5 3a4.5 4.5 0 0 0-2.5-4v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>`;
const spk=(s,label)=>canSay(s)?`<button class="spk" data-say="${esc(s)}" aria-label="Klausyti: ${esc(label||s)}">${SPK}</button>`:"";

function body(t,key){
  REG[key]=t;
  const k=kind(t),st=S.a[key],done=!!st,ok=st&&st.ok,tmp=S.t[key];
  let p="",b="",fb="";
  if(k==="ch"){
    const shown=t.a==="nieko"?"∅":t.a;
    p=t.s?esc(t.s).replace("_",`<span class="gap ${done?(ok?"g-ok":"g-no"):""}">${done?esc(shown):"?"}</span>`):esc(t.q);
    const long=t.o.some(o=>o.length>14),O=t.o.length>=4?shuf(t.o,key).map(x=>x[0]):t.o;
    b=`<div class="opts ${long?"col":""}">${O.map(o=>`<button class="opt ${done&&o===t.a?"right":""} ${done&&o===st.v&&!ok?"wrong":""}" data-act="ch" data-v="${esc(o)}" ${done?"disabled":""}>${esc(o)}</button>`).join("")}</div>`;
    if(done&&!ok)fb="Teisingai: "+(t.a==="nieko"?"nieko nerašome":t.a)+".";
  }else if(k==="tf"){
    p=esc(t.q);
    b=`<div class="tfrow">${[[true,"Taip"],[false,"Ne"]].map(([v,l])=>`<button class="opt tfb ${done&&v===t.a?"right":""} ${done&&v===st.v&&!ok?"wrong":""}" data-act="tf" data-v="${v?1:0}" ${done?"disabled":""}>${l}</button>`).join("")}</div>`;
    if(done&&!ok)fb="Teisingai: "+(t.a?"taip":"ne")+".";
  }else if(k==="in"){
    const val=done?st.v:(tmp||"");
    p=esc(t.q);
    b=`<div class="inrow"><input class="inp" data-in="${key}" value="${esc(val)}" ${done?"disabled":""} autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="done" ${/^[\d\s]+$/.test(t.a[0])?'inputmode="numeric"':""} aria-label="Atsakymas">${done?"":`<button class="btn sm" data-act="in">Tikrinti</button>`}</div>`;
    if(done&&!ok)fb="Teisingai: "+t.a[0]+".";
    if(done)b+=spk(t.a[0],"atsakymas");
  }else if(k==="match"){
    p=esc(t.q);const R=shuf(t.p.map(x=>x[1]),key),pk=done?st.v:(tmp||{});
    b=`<div class="mlist">`+t.p.map((pr,j)=>{const v=pk[j];const good=done&&+v===j;
      return`<div class="mrow"><span class="ml">${esc(pr[0])} ${spk(pr[0])}</span><span class="arr" aria-hidden="true">→</span><select data-m="${j}" ${done?"disabled":""} aria-label="${esc(pr[0])}"><option value="">pasirink...</option>${R.map(([r,ri])=>`<option value="${ri}" ${v!==undefined&&v!==null&&+v===ri?"selected":""}>${esc(r)}</option>`).join("")}</select>${done?`<span class="mk ${good?"y":"n"}">${good?"✓":"✗ Teisingai: "+esc(pr[1])}</span>`:""}</div>`}).join("")+`</div>`;
    if(!done)b+=`<div class="opts"><button class="btn sm" data-act="mc">Tikrinti</button></div>`;
  }else if(k==="order"){
    p=esc(t.q);const seq=done?st.v:(tmp||[]),C=shuf(t.items,key);
    const list=`<ol class="seq">${t.items.map((_,j)=>{const x=seq[j];return`<li class="${x===undefined?"empty":""}"><span class="num">${j+1}</span><span>${x===undefined?"":esc(t.items[x])}</span>${done?`<span class="mk ${x===j?"y":"n"}">${x===j?"✓":"✗"}</span>`:""}</li>`}).join("")}</ol>`;
    b=done?list:`<p class="tip">Spausk korteles iš eilės – nuo pirmos iki paskutinės. Jos atsiras numeruotuose langeliuose.</p><div class="chips">${C.filter(([,ci])=>!seq.includes(ci)).map(([c,ci])=>`<button class="opt chip" data-act="op" data-v="${ci}">${esc(c)}</button>`).join("")}</div>${list}${seq.length?`<button class="btn ghost sm" data-act="or">Iš naujo</button>`:""}`;
    if(done&&!ok)fb="Teisinga tvarka: "+t.items.join(" → ")+".";
  }else if(k==="sort"){
    p=esc(t.q);const pk=done?st.v:(tmp||{});
    b=`<div class="bins">${t.items.map(([w,g],j)=>`<div class="srow"><span class="sw">${esc(w)} ${spk(w)}</span><div class="seg">${t.g.map((gn,gi)=>`<button class="${pk[j]===gi?(done?(gi===g?"right":"wrong"):"sel"):""} ${done&&gi===g&&pk[j]!==gi?"right":""}" data-act="sp" data-j="${j}" data-v="${gi}" ${done?"disabled":""}>${esc(gn)}</button>`).join("")}</div></div>`).join("")}</div>`;
    if(!done)b+=`<div class="opts"><button class="btn sm" data-act="sc">Tikrinti</button></div>`;
  }else if(k==="tap"){
    p=esc(t.q);
    b=`<div class="toks">${t.t.map((w,j)=>`<button class="tok ${done&&j===t.a?"right":""} ${done&&j===st.v&&!ok?"wrong":""}" data-act="tp" data-v="${j}" ${done?"disabled":""}>${esc(w)}</button>`).join(" ")}</div>`;
    if(done)fb=`Klaida – „${t.t[t.a].replace(/[.,!?:;„“]/g,"")}“, teisingai: „${t.fix}“.`;
  }else if(k==="cross"){
    p=esc(t.q);const mk=Math.max(...t.rows.map(r=>r.i)),cols=Math.max(...t.rows.map(r=>mk-r.i+r.a.length)),cur=done?st.v:(tmp||[]);
    b=`<ol class="clues">${t.rows.map((r,j)=>`<li>${esc(r.c)} <span class="len">(${[...r.a].length} raid.)</span></li>`).join("")}</ol><div class="cw" style="--cols:${cols+1}">`+t.rows.map((r,j)=>{const off=mk-r.i,L=[...r.a],row=cur[j]||[];const good=done&&L.every((c,ci)=>up(row[ci])===c);
      let cells=`<span class="cn">${j+1}</span>`+Array(off).fill('<span class="ce"></span>').join("");
      cells+=L.map((c,ci)=>`<input class="cc ${ci===r.i?"key":""} ${done?(good?"ok":"no"):""}" maxlength="1" data-cr="${j}" data-ci="${ci}" value="${esc(done&&!good?c:(row[ci]||""))}" ${done?"disabled":""} aria-label="${j+1} eilutė, ${ci+1} raidė" autocomplete="off" autocapitalize="characters" spellcheck="false">`).join("");
      return cells+Array(cols-off-L.length).fill('<span class="ce"></span>').join("")}).join("")+`</div>`;
    if(!done)b+=`<div class="opts"><button class="btn sm" data-act="cw">Tikrinti</button></div>`;
    if(done)fb=((t.w||"").includes(t.kw)?"":`Paslėptas žodis – ${t.kw}.`)+(ok?"":" Neteisingos eilutės parodytos su teisingais atsakymais.");
  }else if(k==="open"){
    p=esc(t.q);
    b=`<textarea class="ta paper" data-open="${key}" placeholder="Rašyk čia..." aria-label="Atsakymas">${esc(S.o[key]||"")}</textarea>`;
    if(done||tmp==="shown")b+=`<div class="model"><b>Pavyzdinis atsakymas.</b> ${esc(t.m)} ${spk(t.m)}</div>`;
    if(!done&&tmp!=="shown")b+=`<div class="opts"><button class="btn sm" data-act="os">Palyginti su pavyzdžiu</button></div>`;
    else if(!done)b+=`<p class="tip">Ar tavo atsakyme yra ta pati mintis?</p><div class="tfrow"><button class="opt tfb" data-act="ok1">Taip</button><button class="opt tfb" data-act="ok0">Ne</button></div>`;
    if(done&&!ok)fb="Perskaityk pavyzdį, uždenk jį ir parašyk atsakymą iš atminties į užrašus.";
  }
  const sayQ=t.say||(t.s&&canSay(t.s)?t.s:(t.q&&canSay(t.q)?t.q:""));
  const w=done?`<p class="fb"><b>${ok?(k==="open"?"Puiku!":"Teisingai!"):"Ne."}</b> ${esc(fb)} ${esc(t.w||"")}</p>`:"";
  return{k,done,ok,html:`<div class="qs">${p} ${sayQ?spk(sayQ,"užduotis"):""}</div>${b}<p class="hint" hidden></p>${w}`};
}
function card(t,key,num,kindOf){
  const r=body(t,key);let alt="";
  const ww=kindOf==="main"&&S.w[key];
  if(r.done&&!r.ok&&t.alt){const a=body(t.alt,key+"-alt");alt=`<div class="q alt k-${a.k} ${a.done?(a.ok?"ok":"bad"):""}" data-key="${key}-alt" data-kind="alt"><div class="qn"><span class="badge">Pabandyk panašią užduotį</span></div>${a.html}</div>`}
  const flag=ww?`<span class="flag ${r.done&&r.ok?"fixed":""}">${r.done&&r.ok?"Klaida ištaisyta":r.done?"Klaida":"Buvo klaida – pabandyk dar kartą"}</span>`:"";
  return`<div class="q k-${r.k} ${r.done?(r.ok?"ok":"bad"):""} ${ww?"was-wrong":""}" data-key="${key}" data-num="${esc(num)}" data-kind="${kindOf}"><div class="qn"><span class="badge">${LBL[r.k]}</span>${flag}<span>${esc(num)}</span></div>${r.html}${alt}
  <details class="note"><summary>Mano užrašai</summary><textarea class="ta" data-note placeholder="Bendri užrašai visoms užduotims. Rašyk, ką nori įsiminti ar paklausti.">${esc(NOTES)}</textarea><button class="btn ghost sm" data-act="ref">Įrašyti šios užduoties numerį</button></details></div>`;
}
const wrongKeys=keys=>keys.filter(x=>S.a[x]&&!S.a[x].ok);
function foot(keys,next){const s=stat(keys),w=wrongKeys(keys);
  return`<div class="foot"><div class="fs"><strong>${s.k} iš ${s.n} teisingai</strong><span class="stars">${stars(s.d===s.n?s.k/s.n:0)}</span></div>
  ${w.length?`<div class="redo"><p><b>Neteisingų atsakymų: ${w.length}.</b> Jie pažymėti raudonai. Spausk ir išsitaisyk – šie atsakymai bus išvalyti, o užduotys liks paryškintos.</p><button class="btn" data-act="redo" data-v="${esc(keys.join(","))}">Išsitaisyti klaidas</button></div>`:(s.d===s.n?`<p class="done-msg">Visos užduotys atliktos teisingai!</p>`:"")}
  <div class="row">${next}</div></div>`}

const views=()=>{const due=dueKeys().filter(k=>!S.a["rv-"+k]).length;return[["atmintine","Atmintinė"],...D.topics.map((t,i)=>[t.id,(i+1)+". "+(t.s||t.n)]),["mix","Mišrus testas"],["kartoti","Kartoti"+(due?` (${due})`:"")],["lapas","Ant lapo"],["uzrasai","Užrašai"],["ataskaita","Ataskaita"]]};

function badges(){const keys=D.topics.flatMap(topicKeys),s=stat(keys),pd=D.paper.filter((_,i)=>S.p[i]).length;
  const perfect=D.topics.some(t=>{const x=stat(topicKeys(t));return x.d===x.n&&x.f===x.n});
  const master=D.topics.some(t=>{const x=stat(topicKeys(t));return x.d===x.n&&x.f/x.n>=.9});
  const cross=D.topics.some(t=>(t.h||[]).some((q,i)=>kind(q)==="cross"&&S.a[t.id+"-h"+i]&&S.a[t.id+"-h"+i].ok));
  return[["Pirmas žingsnis","Atlikai pirmą užduotį",s.d>=1],["Temos meistras","Tema atlikta 90 % iš pirmo karto",master],["Be klaidų","Visa tema be nė vienos klaidos",perfect],["Klaidų taisytojas","Ištaisei 5 klaidas",(S.c.fix||0)+(S.c.alt||0)>=5],["Smalsuolis","Išsprendei 3 sudėtingesnes užduotis",(S.c.hard||0)>=3],["Kryžiažodžių žinovas","Išsprendei kryžiažodį",cross],["Ant lapo","Atlikai 3 užduotis ant lapo",pd>=3],["Kartojimo čempionas","5 kartojimo užduotys teisingai",(S.c.rep||0)>=5]]}
function advice(){const r=D.topics.map(t=>{const keys=topicKeys(t);return{n:t.s||t.n,id:t.id,w:keys.filter(k=>S.f[k]===false).length}}).filter(x=>x.w).sort((a,b)=>b.w-a.w);return r}
function challenge(){const n=S.log[week()]||0,p=Math.min(1,n/GOAL);return`<div class="chal"><b>Savaitės iššūkis:</b> atlik ${GOAL} užduočių per savaitę. Šią savaitę: ${n} iš ${GOAL}.${n>=GOAL?" Iššūkis įveiktas!":""}<div class="bar big"><i style="width:${p*100}%"></i></div></div>`}
function memo(){const due=dueKeys().filter(k=>!S.a["rv-"+k]).length,adv=advice();
  return`<div class="row"><h2>Taisyklių atmintinė</h2><button class="btn ghost sm" data-act="print">Spausdinti</button></div>
  ${D.plan?`<div class="plan"><b>Kaip mokytis</b><ol>${D.plan.map(x=>`<li>${x}</li>`).join("")}</ol></div>`:""}
  ${due?`<a class="duebox" href="#kartoti"><b>Šiandien pakartok ${due} ${due===1?"užduotį":"užduotis"}</b><span>Tai užduotys, kuriose anksčiau suklydai. Spausk čia.</span></a>`:""}
  <div class="memo">${D.memo.map(m=>`<section class="mc"><h3>${esc(m.h)}</h3>${m.tb?`<div class="scroll"><table>${m.tb.map((r,ri)=>`<tr>${r.map((c,ci)=>ri===0&&m.th?`<th>${c}</th>`:`<td>${c} ${m.say&&m.say.includes(ci)?spk(String(c).replace(/<[^>]+>/g,"")):""}</td>`).join("")}</tr>`).join("")}</table></div>`:""}${m.li?`<ul>${m.li.map(x=>`<li>${x}</li>`).join("")}</ul>`:""}</section>`).join("")}</div>
  <div class="noprint">${challenge()}
  ${adv.length?`<div class="plan"><b>Patarimas:</b> pakartok ${adv.slice(0,3).map(a=>`<a href="#${a.id}">${esc(a.n)}</a> (${a.w} ${a.w===1?"klaida":a.w<10?"klaidos":"klaidų"})`).join(", ")}.</div>`:""}
  <h2>Užduotys</h2><div class="grid">${D.topics.map((t,i)=>{const s=stat(topicKeys(t)),h=stat(hardKeys(t));return`<a class="tc" href="#${t.id}"><b>${i+1}. ${esc(t.n)}</b><span>${s.d} iš ${s.n} atlikta${h.n?` · sudėtingesnių ${h.d} iš ${h.n}`:""}</span><div class="bar"><i style="width:${s.d/s.n*100}%"></i></div><div class="stars">${stars(s.d?s.k/s.n:0)}</div></a>`}).join("")}
  <a class="tc" href="#mix"><b>Mišrus testas</b><span>15 atsitiktinių klausimų iš visų temų</span></a>
  <a class="tc paper" href="#lapas"><b>Ant lapo</b><span>${D.paper.length} užduotys tik popieriuje</span></a>
  <a class="tc" href="#ataskaita"><b>Ataskaita ir ženkliukai</b><span>Įvertinimas 0–10 ir siuntimas tėvams</span></a></div>
  <h2>Ženkliukai</h2><div class="badges">${badges().map(([n,d,on])=>`<div class="bd ${on?"on":""}"><span class="medal" aria-hidden="true">${on?"★":"☆"}</span><b>${esc(n)}</b><small>${esc(d)}</small></div>`).join("")}</div></div>`;
}
function topic(ti){const t=D.topics[ti],keys=topicKeys(t),nx=views()[ti+2],hk=hardKeys(t),ww=keys.filter(k=>S.w[k]).length;
  return`<h2>${ti+1}. ${esc(t.n)}</h2>${t.r?`<details class="rule"><summary>Prisimink taisyklę</summary><ul>${t.r.map(x=>`<li>${x}</li>`).join("")}</ul></details>`:""}
  ${ww?`<div class="wbar"><span>Šioje temoje buvo klaidų: <b>${ww}</b>. Jos paryškintos.</span><button class="btn ghost sm" data-act="onlywrong">${ONLYWRONG?"Rodyti visas užduotis":"Rodyti tik klaidas"}</button></div>`:""}
  <div class="${ONLYWRONG&&ww?"onlywrong":""}">${t.q.map((q,i)=>card(q,keys[i],`${i+1} iš ${t.q.length}`,"main")).join("")}</div>
  ${foot(keys,`<a class="btn" href="#${nx[0]}">Toliau →</a>`)}
  ${hk.length?`<section class="hard"><h2>Nori sudėtingiau?</h2><p>Šios užduotys sunkesnės – išbandyk savo jėgas! Į įvertinimą jos neįskaičiuojamos.</p>${t.h.map((q,i)=>card(q,hk[i],`Iššūkis ${i+1} iš ${hk.length}`,"hard")).join("")}</section>`:""}`}
function mix(){if(!S.mix)newMix();const keys=S.mix.map((_,j)=>"mix-"+j);
  return`<h2>Mišrus testas</h2><p>15 klausimų iš visų temų. Mišraus testo rezultatas į įvertinimą neįskaičiuojamas – tai pasitikrinimas.</p>${S.mix.map(([ti,qi],j)=>card(D.topics[ti].q[qi],keys[j],`${j+1} iš 15 · ${D.topics[ti].s||D.topics[ti].n}`,"mix")).join("")}
  ${foot(keys,`<button class="btn ghost" data-act="newmix">Naujas testas</button>`)}`}
function rep(){const keys=dueKeys();
  return`<h2>Kartoti</h2><p>Užduotys, kuriose suklydai, grįžta pakartoti po 1, 3 ir 7 dienų. Atsakius teisingai tris kartus, užduotis laikoma išmokta.</p>
  ${keys.length?keys.map((k,j)=>card(keyTask(k),"rv-"+k,`Kartojimas ${j+1} iš ${keys.length}`,"rv")).join(""):`<div class="plan">Šiandien kartoti nieko nereikia. Klaidingai atsakytos užduotys čia atsiras rytoj.</div>`}`}
function paper(){const dn=D.paper.filter((_,i)=>S.p[i]).length;
  return`<div class="row"><h2>Ant lapo</h2><button class="btn ghost sm" data-act="print">Spausdinti užduotis</button></div>
  <div class="plan"><b>Pasiimk popieriaus lapą ir rašiklį.</b> Šias užduotis atlik tik ant lapo – ekrane nieko nerašyk. Kai baigsi, pažymėk varnelę ir paduok lapą tėvams patikrinti. Atlikta: ${dn} iš ${D.paper.length}.</div>
  ${D.paper.map((x,i)=>`<section class="pp"><span class="tag">Ant lapo ${i+1}</span><h3>${esc(x.t)}</h3><div class="d">${x.d}</div><label><input type="checkbox" data-p="${i}" ${S.p[i]?"checked":""}> Atlikau ant lapo</label></section>`).join("")}`}
function notes(){return`<h2>Mano užrašai</h2><p>Tai bendras sąsiuvinis visoms ${esc(GR)} klasės užduotims: tą patį tekstą matai ir po kiekviena užduotimi. Rašyk, ką nori įsiminti, ko nesupratai ar ką paklausti mokytojos.</p><textarea class="ta paper big" data-note placeholder="Rašyk čia...">${esc(NOTES)}</textarea><div class="row" style="margin-top:10px"><button class="btn ghost sm" data-act="copynotes">Kopijuoti užrašus</button></div>`}

function summary(){
  const keys=D.topics.flatMap(topicKeys),s=stat(keys),pd=D.paper.filter((_,i)=>S.p[i]).length,hs=stat(D.topics.flatMap(hardKeys));
  const wrong=keys.filter(x=>S.f[x]===false).map(x=>{const t=keyTask(x),tp=D.topics.find(y=>x.startsWith(y.id+"-"));const tx=(t.s||t.q||"").replace(/\s+/g," ");return`${tp.s||tp.n}: ${tx.length>70?tx.slice(0,70)+"…":tx}`});
  const due=dueKeys().filter(k=>!S.a["rv-"+k]).length;
  return{title:D.title,grade:GR,n:s.n,done:s.d,first:s.f,now:s.k,g1:grade(s.f,s.n),g2:grade(s.k,s.n),paper:pd,paperN:D.paper.length,hard:hs.k,hardN:hs.n,due,wrong,advice:advice().map(a=>`${a.n} (${a.w})`),badges:badges().filter(b=>b[2]).map(b=>b[0]),topics:D.topics.map(t=>{const x=stat(topicKeys(t));return{n:t.n,d:x.d,f:x.f,k:x.k,all:x.n}}),when:new Date().toLocaleDateString("lt-LT")};
}
function reportText(r){return`${r.title} – ataskaita (${r.when})\nAtlikta: ${r.done} iš ${r.n} užduočių.\nIš pirmo karto teisingai: ${r.first} (${r.n?Math.round(r.first/r.n*100):0} %). Įvertinimas: ${r.g1} iš 10${r.done<r.n?" (preliminarus)":""}.\nPo taisymo teisingai: ${r.now} (${r.g2} iš 10).\nSudėtingesnės užduotys: ${r.hard} iš ${r.hardN}.\nUžduotys ant lapo: ${r.paper} iš ${r.paperN} (tikrina tėvai).\n`+r.topics.map(t=>`• ${t.n}: ${t.f} iš ${t.all} iš pirmo karto`).join("\n")+(r.advice.length?`\nPatarimas – pakartoti: ${r.advice.join(", ")}.`:"")+(r.badges.length?`\nŽenkliukai: ${r.badges.join(", ")}.`:"")+(r.wrong.length?`\nKur suklysta iš pirmo karto:\n`+r.wrong.slice(0,15).map(x=>"– "+x).join("\n")+(r.wrong.length>15?`\n...ir dar ${r.wrong.length-15}.`:""):"")}
function report(){const r=summary(),txt=reportText(r),all=r.done===r.n;
  return`<h2>Ataskaita</h2>
  <div class="rep"><div class="big-grade"><span>${r.g1}</span><small>iš 10</small></div><div><b>${all?"Įvertinimas":"Preliminarus įvertinimas"}</b> pagal atsakymus iš pirmo karto.<br>Atlikta ${r.done} iš ${r.n} užduočių. ${all?"":"Įvertinimas bus tikslus, kai atliksi visas."}<br>Po taisymo: ${r.now} teisingai (${r.g2} iš 10).<br>Sudėtingesnės: ${r.hard} iš ${r.hardN}. Ant lapo: ${r.paper} iš ${r.paperN}.</div></div>
  ${r.advice.length?`<div class="plan"><b>Ką pakartoti:</b> ${advice().map(a=>`<a href="#${a.id}">${esc(a.n)}</a> – ${a.w} ${a.w===1?"klaida":a.w<10?"klaidos":"klaidų"}`).join("; ")}.</div>`:""}
  <div class="scroll"><table class="rt"><tr><th>Tema</th><th>Atlikta</th><th>Iš pirmo karto</th><th>Po taisymo</th></tr>${r.topics.map(t=>`<tr><td>${esc(t.n)}</td><td>${t.d}/${t.all}</td><td>${t.f}</td><td>${t.k}</td></tr>`).join("")}</table></div>
  ${r.wrong.length?`<h3>Kur suklysta iš pirmo karto</h3><ul class="wl">${r.wrong.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`:""}
  ${challenge()}
  <h3>Ženkliukai</h3><div class="badges">${badges().map(([n,d,on])=>`<div class="bd ${on?"on":""}"><span class="medal" aria-hidden="true">${on?"★":"☆"}</span><b>${esc(n)}</b><small>${esc(d)}</small></div>`).join("")}</div>
  <h3>Išsiųsk mamai ar tėčiui</h3><div class="share">
  <button class="btn" data-act="share">Siųsti</button>
  <a class="btn ghost" href="mailto:?subject=${encodeURIComponent(r.title+" – ataskaita")}&body=${encodeURIComponent(txt)}">El. paštu</a>
  <a class="btn ghost" href="sms:?&body=${encodeURIComponent(txt)}">SMS žinute</a>
  <button class="btn ghost" data-act="copyrep">Kopijuoti</button></div><p class="hint" id="rh" hidden></p>
  <details class="ans"><summary>Kaip skaičiuojamas įvertinimas</summary><p>Įvertinimas = teisingų atsakymų iš pirmo karto dalis × 10, suapvalinta. Pvz., 45 iš 50 = 9. Analogiškos užduotys, taisymai, kartojimas, sudėtingesnės užduotys ir mišrus testas į įvertinimą neįskaičiuojami. Užduotis ant lapo tikrina tėvai.</p></details>`}

function render(){let h=location.hash.slice(1);const V=views();if(!V.some(v=>v[0]===h))h="atmintine";
  nav.innerHTML=V.map(([id,l])=>`<a href="#${id}" class="${id==="lapas"?"paper":""} ${id==="kartoti"&&l!=="Kartoti"?"due":""}" ${id===h?'aria-current="page"':""}>${esc(l)}</a>`).join("");
  const ti=D.topics.findIndex(t=>t.id===h);
  app.innerHTML=h==="atmintine"?memo():h==="mix"?mix():h==="kartoti"?rep():h==="lapas"?paper():h==="uzrasai"?notes():h==="ataskaita"?report():topic(ti);
  const r=summary();ls.set(SK,JSON.stringify(r));
  document.getElementById("gm").style.width=(r.n?r.done/r.n*100:0)+"%";document.getElementById("gt").textContent=`Atlikta ${r.done} iš ${r.n} · ant lapo ${r.paper} iš ${r.paperN}${r.due?` · šiandien kartoti ${r.due}`:""}`;
  nav.querySelector("[aria-current]")?.scrollIntoView({inline:"center",block:"nearest"})}
const rer=()=>{const y=scrollY;render();scrollTo(0,y)};
const hint=(el,msg)=>{const h=el.querySelector(":scope > .hint");h.textContent=msg;h.hidden=false};
const copy=async(txt,el,msg)=>{try{await navigator.clipboard.writeText(txt);if(el){el.textContent=msg;el.hidden=false}}catch(e){if(el){el.textContent="Nepavyko nukopijuoti – pažymėk tekstą ir nukopijuok ranka.";el.hidden=false}}};

app.addEventListener("click",async e=>{
  const sp=e.target.closest("[data-say]");if(sp){say(sp.dataset.say);return}
  const b=e.target.closest("[data-act]");if(!b)return;const act=b.dataset.act;
  if(act==="print"){try{window.print()}catch(x){}return}
  if(act==="newmix"){newMix();render();scrollTo(0,0);return}
  if(act==="onlywrong"){ONLYWRONG=!ONLYWRONG;rer();return}
  if(act==="redo"){const keys=b.dataset.v.split(",");let first=null;keys.forEach(x=>{if(S.a[x]&&!S.a[x].ok){first=first||x;delete S.a[x];delete S.t[x];delete S.a[x+"-alt"];delete S.t[x+"-alt"]}});save();render();
    const el=first&&app.querySelector(`[data-key="${first}"]`);if(el)el.scrollIntoView({block:"start"});return}
  if(act==="share"){const txt=reportText(summary());if(navigator.share){try{await navigator.share({title:D.title+" – ataskaita",text:txt})}catch(x){}}else copy(txt,document.getElementById("rh"),"Nukopijuota – įklijuok į žinutę mamai ar tėčiui.");return}
  if(act==="copyrep"){copy(reportText(summary()),document.getElementById("rh"),"Nukopijuota – įklijuok į žinutę mamai ar tėčiui.");return}
  if(act==="copynotes"){copy(NOTES,null);return}
  const card=b.closest(".q");if(!card)return;const key=card.dataset.key,t=REG[key],kd=card.dataset.kind;
  if(act==="ref"){const ta=b.parentElement.querySelector("textarea");const top=card.closest("main").querySelector("h2")?.textContent||"";NOTES=(NOTES?NOTES.replace(/\s*$/,"")+"\n":"")+`[${D.title} · ${top} · ${card.dataset.num}] `;ls.set(NK,NOTES);document.querySelectorAll("textarea[data-note]").forEach(x=>x.value=NOTES);ta.focus();return}
  if(act==="ch"){setA(key,{v:b.dataset.v,ok:b.dataset.v===t.a},kd);rer()}
  else if(act==="tf"){const v=b.dataset.v==="1";setA(key,{v,ok:v===t.a},kd);rer()}
  else if(act==="tp"){const v=+b.dataset.v;setA(key,{v,ok:v===t.a},kd);rer()}
  else if(act==="in"){const v=card.querySelector(`[data-in="${key}"]`).value;if(!v.trim())return hint(card,"Pirmiausia įrašyk atsakymą.");
    const ok=t.a.some(a=>t.has?norm(v,t.cs).includes(norm(a,t.cs)):norm(v,t.cs)===norm(a,t.cs));setA(key,{v,ok},kd);rer()}
  else if(act==="mc"){const pk=S.t[key]||{};if(t.p.some((_,j)=>pk[j]===undefined||pk[j]===null))return hint(card,"Sujunk visas poras.");
    setA(key,{v:pk,ok:t.p.every((_,j)=>+pk[j]===j)},kd);rer()}
  else if(act==="op"){const seq=(S.t[key]||[]).concat(+b.dataset.v);if(seq.length===t.items.length)setA(key,{v:seq,ok:seq.every((x,j)=>x===j)},kd);else{S.t[key]=seq;save()}rer()}
  else if(act==="or"){S.t[key]=[];save();rer()}
  else if(act==="sp"){const pk=S.t[key]||{};pk[b.dataset.j]=+b.dataset.v;S.t[key]=pk;save();rer()}
  else if(act==="sc"){const pk=S.t[key]||{};if(t.items.some((_,j)=>pk[j]===undefined))return hint(card,"Surūšiuok visus žodžius.");
    setA(key,{v:pk,ok:t.items.every(([,g],j)=>pk[j]===g)},kd);rer()}
  else if(act==="cw"){const cur=S.t[key]||[];const full=t.rows.every((r,j)=>[...r.a].every((_,ci)=>(cur[j]||[])[ci]));if(!full)return hint(card,"Užpildyk visus langelius.");
    setA(key,{v:cur,ok:t.rows.every((r,j)=>[...r.a].every((c,ci)=>up(cur[j][ci])===c))},kd);rer()}
  else if(act==="os"){S.t[key]="shown";save();rer()}
  else if(act==="ok1"||act==="ok0"){setA(key,{v:S.o[key]||"",ok:act==="ok1"},kd);rer()}
});
app.addEventListener("input",e=>{const el=e.target,d=el.dataset;
  if(d.note!==undefined){NOTES=el.value;ls.set(NK,NOTES);document.querySelectorAll("textarea[data-note]").forEach(t=>{if(t!==el)t.value=NOTES});return}
  if(d.cr!==undefined){const key=el.closest(".q").dataset.key,cur=S.t[key]||[],r=+d.cr,c=+d.ci;el.value=up(el.value).slice(-1);(cur[r]=cur[r]||[])[c]=el.value;S.t[key]=cur;save();
    if(el.value){const nx=el.parentElement.querySelector(`[data-cr="${r}"][data-ci="${c+1}"]`);if(nx)nx.focus()}return}
  if(d.open!==undefined)S.o[d.open]=el.value;else if(d.in!==undefined)S.t[d.in]=el.value;else return;save()});
app.addEventListener("change",e=>{const el=e.target;
  if(el.dataset.m!==undefined){const key=el.closest(".q").dataset.key,pk=S.t[key]||{};pk[el.dataset.m]=el.value===""?null:+el.value;S.t[key]=pk;save()}
  else if(el.dataset.p!==undefined){S.p[el.dataset.p]=el.checked;save();rer()}});
app.addEventListener("keydown",e=>{const d=e.target.dataset;
  if(e.key==="Enter"&&d.in!==undefined){e.preventDefault();e.target.closest(".q").querySelector('[data-act="in"]')?.click()}
  if(e.key==="Backspace"&&d.cr!==undefined&&!e.target.value){const pv=e.target.parentElement.querySelector(`[data-cr="${d.cr}"][data-ci="${+d.ci-1}"]`);if(pv){e.preventDefault();pv.focus();pv.value="";pv.dispatchEvent(new Event("input",{bubbles:true}))}}});
addEventListener("hashchange",()=>{ONLYWRONG=false;render();scrollTo(0,0)});
addEventListener("storage",e=>{if(e.key===NK){NOTES=e.newValue||"";document.querySelectorAll("textarea[data-note]").forEach(t=>{if(t!==document.activeElement)t.value=NOTES})}});
if("serviceWorker"in navigator&&location.protocol==="https:"){navigator.serviceWorker.register("../sw.js",{scope:"../"}).catch(()=>{})}
render();
}
