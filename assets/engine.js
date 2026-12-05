/* Užduočių variklis. Duomenys – window.SUBJ (žr. dalyko puslapį). */
{
const D=window.SUBJ,K="uzd-"+D.key;
let S=null;try{S=JSON.parse(localStorage.getItem(K))}catch(e){}
S=S||{};for(const k of["a","n","p","o","t"])S[k]=S[k]||{};
const save=()=>{try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}};
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const norm=(s,cs)=>{s=String(s).replace(/[„“”"'.,!?;:()–-]/g," ").replace(/\s+/g," ").trim();return cs?s:s.toLowerCase()};
const hash=s=>{let h=7;for(const c of String(s))h=(h*31+c.charCodeAt(0))>>>0;return h};
const shuf=(arr,seed)=>{const a=arr.map((x,i)=>[x,i]);let h=hash(seed)||1;for(let i=a.length-1;i>0;i--){h=(h*1103515245+12345)>>>0;const j=(h>>>8)%(i+1);[a[i],a[j]]=[a[j],a[i]]}if(a.length>2&&a.every((p,i)=>p[1]===i))a.push(a.shift());return a};
const LBL={ch:"Pasirink",tf:"Taip ar ne?",in:"Įrašyk",match:"Sujunk poras",order:"Sudėliok eilės tvarka",sort:"Surūšiuok",open:"Atsakyk savais žodžiais"};
const AUTO=["ch","tf","in"];
const kind=t=>t.k||"ch";
const app=document.getElementById("app"),nav=document.getElementById("nav");
document.title=D.title;document.documentElement.style.setProperty("--hd",D.color||"#f4c24d");
document.getElementById("hd").innerHTML=`<a href="${esc(D.back||"./")}">← ${esc(D.backLabel||"Atgal")}</a><h1>${esc(D.title)}</h1><p>${esc(D.sub||"")}</p><div class="meter" aria-hidden="true"><i id="gm"></i></div><small id="gt"></small>`;

const ref=(ns,i)=>{if(ns==="mix"){const[ti,qi]=S.mix.l[i];return D.topics[ti].q[qi]}return D.topics.find(t=>t.id===ns).q[i]};
const getA=(ns,i)=>(ns==="mix"?S.mix.a:S.a[ns]||{})[i];
const setA=(ns,i,v)=>{if(ns==="mix")S.mix.a[i]=v;else(S.a[ns]=S.a[ns]||{})[i]=v;save()};
const score=(ns,list)=>{let d=0,k=0;list.forEach((_,i)=>{const a=getA(ns,i);if(a){d++;if(a.ok)k++}});return{d,k,n:list.length}};
const stars=p=>{const n=p>=.9?3:p>=.7?2:p>=.5?1:0;return"★".repeat(n)+"<s>"+"★".repeat(3-n)+"</s>"};
function newMix(){const all=[];D.topics.forEach((t,ti)=>t.q.forEach((q,i)=>{if(AUTO.includes(kind(q)))all.push([ti,i])}));const s=shuf(all,Date.now()+"");S.mix={l:s.slice(0,15).map(x=>x[0]),a:{}};save()}

function task(t,i,ns){
  const k=kind(t),st=getA(ns,i),done=!!st,ok=st&&st.ok,id=ns+"-"+i,tmp=S.t[id];
  let p="",b="",fb="";
  if(k==="ch"){
    const shown=t.a==="nieko"?"∅":t.a;
    p=t.s?esc(t.s).replace("_",`<span class="gap ${done&&ok?"g-ok":""}">${done?esc(shown):"?"}</span>`):esc(t.q);
    b=`<div class="opts">${t.o.map(o=>`<button class="opt ${o.length>16?"long":""} ${done&&o===t.a?"right":""} ${done&&o===st.v&&!ok?"wrong":""}" data-act="ch" data-v="${esc(o)}" ${done?"disabled":""}>${esc(o)}</button>`).join("")}</div>`;
    if(done&&!ok)fb="Teisingai: "+(t.a==="nieko"?"nieko nerašome":t.a)+".";
  }else if(k==="tf"){
    p=esc(t.q);
    b=`<div class="opts">${[[true,"Taip"],[false,"Ne"]].map(([v,l])=>`<button class="opt ${done&&v===t.a?"right":""} ${done&&v===st.v&&!ok?"wrong":""}" data-act="tf" data-v="${v?1:0}" ${done?"disabled":""}>${l}</button>`).join("")}</div>`;
    if(done&&!ok)fb="Teisingai: "+(t.a?"taip":"ne")+".";
  }else if(k==="in"){
    const val=done?st.v:(tmp||"");
    const inp=cls=>`<input class="inp ${cls}" data-in="${id}" value="${esc(val)}" ${done?"disabled":""} autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Atsakymas">`;
    if(t.q.includes("___")){const [a,c]=t.q.split("___");p=esc(a)+inp("inl")+esc(c)}
    else{p=esc(t.q);b=`<div>${inp("")}</div>`}
    if(!done)b+=`<div class="opts" style="margin-top:8px"><button class="btn sm" data-act="in">Tikrinti</button></div>`;
    if(done&&!ok)fb="Teisingai: "+t.a[0]+".";
  }else if(k==="match"){
    p=esc(t.q);const R=shuf(t.p.map(x=>x[1]),id),pk=done?st.v:(tmp||{});
    b=t.p.map((pr,j)=>{const v=pk[j];const good=done&&+v===j;
      return`<div class="mrow"><span>${esc(pr[0])}</span><select data-m="${j}" ${done?"disabled":""} aria-label="${esc(pr[0])}"><option value="">– pasirink –</option>${R.map(([r,ri])=>`<option value="${ri}" ${v!==undefined&&+v===ri?"selected":""}>${esc(r)}</option>`).join("")}</select>${done?`<span class="mk ${good?"y":"n"}">${good?"✓":"✗ "+esc(pr[1])}</span>`:""}</div>`}).join("");
    if(!done)b+=`<div class="opts" style="margin-top:10px"><button class="btn sm" data-act="mc">Tikrinti</button></div>`;
  }else if(k==="order"){
    p=esc(t.q);const seq=done?st.v:(tmp||[]),C=shuf(t.items,id);
    b=`<ol class="seq">${seq.map((x,j)=>`<li>${esc(t.items[x])}${done?` <span class="mk ${x===j?"y":"n"}">${x===j?"✓":"✗"}</span>`:""}</li>`).join("")||`<li style="list-style:none;margin-left:-26px;color:var(--mute)">Spausk korteles iš eilės – nuo pirmos iki paskutinės.</li>`}</ol>`;
    if(!done)b+=`<div class="chips">${C.filter(([,ci])=>!seq.includes(ci)).map(([c,ci])=>`<button class="opt" data-act="op" data-v="${ci}">${esc(c)}</button>`).join("")}</div>${seq.length?`<button class="btn ghost sm" data-act="or">Iš naujo</button>`:""}`;
    if(done&&!ok)fb="Teisinga tvarka: "+t.items.join(" → ")+".";
  }else if(k==="sort"){
    p=esc(t.q);const pk=done?st.v:(tmp||{});
    b=t.items.map(([w,g],j)=>`<div class="srow"><span>${esc(w)}</span><div class="opts">${t.g.map((gn,gi)=>`<button class="opt ${pk[j]===gi?(done?(gi===g?"right":"wrong"):"sel"):""} ${done&&gi===g&&pk[j]!==gi?"right":""}" data-act="sp" data-j="${j}" data-v="${gi}" ${done?"disabled":""}>${esc(gn)}</button>`).join("")}</div></div>`).join("");
    if(!done)b+=`<div class="opts" style="margin-top:10px"><button class="btn sm" data-act="sc">Tikrinti</button></div>`;
  }else if(k==="open"){
    p=esc(t.q);
    b=`<textarea class="ta" data-open="${id}" placeholder="Rašyk čia..." aria-label="Atsakymas">${esc(S.o[id]||"")}</textarea>`;
    if(done||tmp==="shown")b+=`<div class="model"><b>Pavyzdinis atsakymas:</b> ${esc(t.m)}</div>`;
    if(!done&&tmp!=="shown")b+=`<div class="opts"><button class="btn sm" data-act="os">Palyginti su pavyzdžiu</button></div>`;
    else if(!done)b+=`<p style="margin:6px 0">Ar tavo atsakyme yra ta pati esmė?</p><div class="opts"><button class="btn sm" data-act="ok1">Taip, pavyko</button><button class="btn ghost sm" data-act="ok0">Dar pasimokysiu</button></div>`;
  }
  const w=done?`<p class="fb"><b>${ok?(k==="open"?"Puiku!":"Teisingai!"):(k==="open"?"Pasikartok šią vietą.":"Ne visai.")}</b> ${esc(fb)} ${esc(t.w||"")}</p>`:"";
  const nt=S.n[id]||"";
  return`<div class="q ${done?(ok?"ok":"bad"):""}" data-ns="${ns}" data-i="${i}"><div class="qn">${i+1}. ${LBL[k]}</div><div class="qs">${p}</div>${b}<p class="hint" hidden></p>${w}<details class="note" ${nt?"open":""}><summary>Mano užrašai</summary><textarea class="ta" data-note="${id}" placeholder="Čia gali pasirašyti pastabų, sprendimą ar ką norėsi paklausti.">${esc(nt)}</textarea></details></div>`;
}

const views=()=>[["atmintine","Atmintinė"],...D.topics.map((t,i)=>[t.id,(i+1)+". "+(t.s||t.n)]),["mix","Mišrus testas"],["lapas","Ant lapo"],["uzrasai","Užrašai"]];
function memo(){
  return`<div class="row"><h2>Taisyklių atmintinė</h2><button class="btn ghost sm" data-act="print">Spausdinti</button></div>
  ${D.plan?`<div class="plan"><span class="hand">Kaip mokytis</span><ol>${D.plan.map(x=>`<li>${x}</li>`).join("")}</ol></div>`:""}
  <div class="memo">${D.memo.map(m=>`<section class="mc"><h3>${esc(m.h)}</h3>${m.li?`<ul>${m.li.map(x=>`<li>${x}</li>`).join("")}</ul>`:""}${m.tb?`<table>${m.tb.map((r,ri)=>`<tr>${r.map(c=>ri===0&&m.th?`<th>${c}</th>`:`<td>${c}</td>`).join("")}</tr>`).join("")}</table>`:""}</section>`).join("")}</div>
  <h2 class="noprint">Užduotys</h2><div class="grid noprint">${D.topics.map((t,i)=>{const s=score(t.id,t.q);return`<a class="tc" href="#${t.id}"><b>${i+1}. ${esc(t.n)}</b><span>${s.d} iš ${s.n} atlikta</span><div class="bar"><i style="width:${s.d/s.n*100}%"></i></div><div class="stars">${stars(s.d?s.k/s.n:0)}</div></a>`}).join("")}
  <a class="tc" href="#mix"><b>Mišrus testas</b><span>15 atsitiktinių klausimų iš visų temų</span></a>
  <a class="tc" href="#lapas"><b>Ant lapo</b><span>${D.paper.length} užduotys, kurias atlieki tik ant popieriaus</span></a></div>`;
}
function topic(ti){const t=D.topics[ti],s=score(t.id,t.q),nx=views()[ti+2];
  return`<h2>${ti+1}. ${esc(t.n)}</h2>${t.r?`<details class="rule"><summary>Prisimink taisyklę</summary><ul>${t.r.map(x=>`<li>${x}</li>`).join("")}</ul></details>`:""}
  ${t.q.map((q,i)=>task(q,i,t.id)).join("")}
  <div class="foot"><strong>${s.k} iš ${s.n} teisingai <span class="stars">${stars(s.d===s.n?s.k/s.n:0)}</span></strong><button class="btn ghost" data-act="reset" data-v="${t.id}">Iš naujo</button><a class="btn" href="#${nx[0]}">Toliau →</a></div>`}
function mix(){if(!S.mix)newMix();const l=S.mix.l.map(([ti,qi])=>D.topics[ti].q[qi]),s=score("mix",l);
  return`<h2>Mišrus testas</h2><p>15 klausimų iš visų temų. Pabaigęs gauk naujų.</p>${l.map((q,i)=>task(q,i,"mix")).join("")}
  <div class="foot"><strong>${s.k} iš ${s.n} teisingai <span class="stars">${stars(s.d===s.n?s.k/s.n:0)}</span></strong><button class="btn" data-act="newmix">Naujas testas</button></div>`}
function paper(){const dn=D.paper.filter((_,i)=>S.p[i]).length;
  return`<div class="row"><h2>Ant lapo</h2><button class="btn ghost sm" data-act="print">Spausdinti užduotis</button></div>
  <div class="plan"><b>Pasiimk popieriaus lapą ir rašiklį.</b> Šias užduotis atlik tik ant lapo – ekrane nieko nerašyk. Kai baigsi, pažymėk varnelę ir paduok lapą tėvams patikrinti. Atlikta: ${dn} iš ${D.paper.length}.</div>
  ${D.paper.map((x,i)=>`<section class="pp"><span class="tag">Ant lapo ${i+1}</span><h3>${esc(x.t)}</h3><div class="d">${x.d}</div><label><input type="checkbox" data-p="${i}" ${S.p[i]?"checked":""}> Atlikau ant lapo</label><details class="ans"><summary>Atsakymai ir vertinimas tėvams</summary>${x.ans}</details></section>`).join("")}`}
function notes(){const list=Object.entries(S.n).filter(([,v])=>v&&v.trim());
  const name=id=>{const[ns,i]=id.split("-");if(ns==="mix")return"Mišrus testas, "+(+i+1)+" klausimas";const ti=D.topics.findIndex(t=>t.id===ns);return ti<0?id:`${ti+1}. ${D.topics[ti].n}, ${+i+1} užduotis`};
  return`<h2>Mano užrašai</h2><p>Čia rašyk, ką nori įsiminti, ko nesupratai ar ką paklausti mokytojos.</p><textarea class="ta" style="min-height:220px" data-gn placeholder="Rašyk čia...">${esc(S.gn||"")}</textarea>
  <h3 style="margin-top:20px">Užrašai prie užduočių</h3>${list.length?list.map(([id,v])=>`<div class="q"><div class="qn">${esc(name(id))}</div><div style="white-space:pre-wrap">${esc(v)}</div></div>`).join(""):`<p style="color:var(--mute)">Kol kas tuščia. Prie kiekvienos užduoties spausk „Mano užrašai“.</p>`}`}

function render(){let h=location.hash.slice(1);const V=views();if(!V.some(v=>v[0]===h))h="atmintine";
  nav.innerHTML=V.map(([id,l])=>`<a href="#${id}" class="${id==="lapas"?"paper":""}" ${id===h?'aria-current="page"':""}>${esc(l)}</a>`).join("");
  const ti=D.topics.findIndex(t=>t.id===h);
  app.innerHTML=h==="atmintine"?memo():h==="mix"?mix():h==="lapas"?paper():h==="uzrasai"?notes():topic(ti);
  let d=0,n=0;D.topics.forEach(t=>{const s=score(t.id,t.q);d+=s.d;n+=s.n});
  document.getElementById("gm").style.width=(n?d/n*100:0)+"%";document.getElementById("gt").textContent=`Atlikta ${d} iš ${n} užduočių · ant lapo ${D.paper.filter((_,i)=>S.p[i]).length} iš ${D.paper.length}`;
  nav.querySelector("[aria-current]")?.scrollIntoView({inline:"center",block:"nearest"})}
const rer=()=>{const y=scrollY;render();scrollTo(0,y)};
const hint=(card,msg)=>{const h=card.querySelector(".hint");h.textContent=msg;h.hidden=false};

app.addEventListener("click",e=>{const b=e.target.closest("[data-act]");if(!b)return;const act=b.dataset.act;
  if(act==="print"){try{window.print()}catch(x){}return}
  if(act==="reset"){const t=D.topics.find(x=>x.id===b.dataset.v);delete S.a[t.id];t.q.forEach((_,i)=>delete S.t[t.id+"-"+i]);save();render();scrollTo(0,0);return}
  if(act==="newmix"){Object.keys(S.t).forEach(k=>k.startsWith("mix-")&&delete S.t[k]);newMix();render();scrollTo(0,0);return}
  const card=b.closest(".q");if(!card)return;const ns=card.dataset.ns,i=+card.dataset.i,t=ref(ns,i),id=ns+"-"+i;
  if(act==="ch"){setA(ns,i,{v:b.dataset.v,ok:b.dataset.v===t.a});rer()}
  else if(act==="tf"){const v=b.dataset.v==="1";setA(ns,i,{v,ok:v===t.a});rer()}
  else if(act==="in"){const v=card.querySelector("[data-in]").value;if(!v.trim())return hint(card,"Pirmiausia įrašyk atsakymą.");
    const ok=t.a.some(a=>t.has?norm(v,t.cs).includes(norm(a,t.cs)):norm(v,t.cs)===norm(a,t.cs));setA(ns,i,{v,ok});rer()}
  else if(act==="mc"){const pk=S.t[id]||{};if(t.p.some((_,j)=>pk[j]===undefined||pk[j]===""))return hint(card,"Sujunk visas poras.");
    setA(ns,i,{v:pk,ok:t.p.every((_,j)=>+pk[j]===j)});rer()}
  else if(act==="op"){const seq=(S.t[id]||[]).concat(+b.dataset.v);if(seq.length===t.items.length)setA(ns,i,{v:seq,ok:seq.every((x,j)=>x===j)});else{S.t[id]=seq;save()}rer()}
  else if(act==="or"){S.t[id]=[];save();rer()}
  else if(act==="sp"){const pk=S.t[id]||{};pk[b.dataset.j]=+b.dataset.v;S.t[id]=pk;save();rer()}
  else if(act==="sc"){const pk=S.t[id]||{};if(t.items.some((_,j)=>pk[j]===undefined))return hint(card,"Surūšiuok visus žodžius.");
    setA(ns,i,{v:pk,ok:t.items.every(([,g],j)=>pk[j]===g)});rer()}
  else if(act==="os"){S.t[id]="shown";save();rer()}
  else if(act==="ok1"||act==="ok0"){setA(ns,i,{v:S.o[id]||"",ok:act==="ok1"});rer()}
});
app.addEventListener("input",e=>{const el=e.target,d=el.dataset;
  if(d.note!==undefined)S.n[d.note]=el.value;else if(d.open!==undefined)S.o[d.open]=el.value;else if(d.in!==undefined)S.t[d.in]=el.value;else if(d.gn!==undefined)S.gn=el.value;else return;save()});
app.addEventListener("change",e=>{const el=e.target;
  if(el.dataset.m!==undefined){const card=el.closest(".q"),id=card.dataset.ns+"-"+card.dataset.i,pk=S.t[id]||{};pk[el.dataset.m]=el.value===""?undefined:+el.value;S.t[id]=pk;save()}
  else if(el.dataset.p!==undefined){S.p[el.dataset.p]=el.checked;save();rer()}});
app.addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.dataset.in!==undefined){e.preventDefault();e.target.closest(".q").querySelector('[data-act="in"]')?.click()}});
addEventListener("hashchange",()=>{render();scrollTo(0,0)});
render();
}
