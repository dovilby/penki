TPL = r'''<!DOCTYPE html>
<html lang="lt" data-grade="__G__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="__C__">
<meta name="format-detection" content="telephone=no">
<title>__G__ klasė – užduotys</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/engine.css">
<link rel="manifest" href="../manifest.webmanifest">
<link rel="apple-touch-icon" href="../assets/icon-180.png">
<style>
.subj{display:flex;gap:14px;align-items:center;text-decoration:none;color:var(--ink);background:var(--card);border:2px solid var(--line);border-left:8px solid var(--hd);border-radius:14px;padding:14px 16px;margin:10px 0;min-height:76px}
.subj:hover{border-color:var(--acc)}
.subj.off{opacity:.65;border-left-color:var(--line)}
.subj b{display:block;font-size:18px;line-height:1.25}.subj span{color:var(--mute);font-size:15px}
.d{flex:none;background:var(--hdl);color:var(--acc);border-radius:10px;padding:6px 10px;font-weight:900;font-size:14px;text-align:center;min-width:70px}
.g{margin-left:auto;flex:none;text-align:right}.g b{font-size:20px;color:var(--acc)}.g small{display:block;color:#6b4a00;font-weight:800}
</style>
</head>
<body>
<header class="top"><a href="../">← Visos klasės</a><h1>__G__ klasė</h1><p>Pasirink dalyką. Pradžioje – taisyklių atmintinė.</p></header>
<main>
<h2>Dalykai</h2>
<div id="list"></div>
<h2 style="margin-top:28px">Bendra ataskaita tėvams</h2>
<div id="rep"></div>
</main>
<script>
{
const SUBJ=__S__;
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const get=k=>{try{return JSON.parse(localStorage.getItem("uzd-sum-"+k))}catch(e){return null}};
const R=SUBJ.map(s=>({...s,r:s.key?get(s.key):null}));
document.getElementById("list").innerHTML=R.map(x=>x.href?`<a class="subj" href="${x.href}"><span class="d">${esc(x.d)}</span><div><b>${esc(x.t)}</b><span>${x.r?`Atlikta ${x.r.done} iš ${x.r.n}`:esc(x.s)}</span></div>${x.r&&(x.r.done||x.r.due)?`<span class="g">${x.r.done?`<b>${x.r.g1}/10</b>`:""}${x.r.due?`<small>kartoti: ${x.r.due}</small>`:""}</span>`:""}</a>`:`<div class="subj off"><span class="d">${esc(x.d)}</span><div><b>${esc(x.t)}</b><span>${esc(x.s)}</span></div></div>`).join("");
const has=R.filter(x=>x.r&&x.r.done);
const txt=()=>"__G__ klasės ataskaita ("+new Date().toLocaleDateString("lt-LT")+")\n\n"+has.map(x=>{const r=x.r;return `${r.title}\nAtlikta ${r.done} iš ${r.n}. Iš pirmo karto teisingai ${r.first} – įvertinimas ${r.g1} iš 10${r.done<r.n?" (preliminarus)":""}. Po taisymo: ${r.now} (${r.g2} iš 10). Sudėtingesnės: ${r.hard||0} iš ${r.hardN||0}. Ant lapo: ${r.paper} iš ${r.paperN}.`+(r.advice&&r.advice.length?"\nPakartoti: "+r.advice.join(", "):"")+(r.wrong.length?"\nKur suklysta: "+r.wrong.slice(0,8).join("; ")+(r.wrong.length>8?"; ...":""):"")}).join("\n\n");
const el=document.getElementById("rep");
if(!has.length){el.innerHTML=`<div class="plan">Kai vaikas atliks bent vieną užduotį, čia atsiras visų dalykų ataskaita su įvertinimais 0–10, kurią galima išsiųsti mamai ar tėčiui.</div>`}
else{const t=txt();el.innerHTML=`<div class="scroll"><table class="rt"><tr><th>Dalykas</th><th>Atlikta</th><th>Įvertinimas</th><th>Po taisymo</th><th>Ant lapo</th></tr>${has.map(x=>`<tr><td>${esc(x.r.title)}</td><td>${x.r.done}/${x.r.n}</td><td><b>${x.r.g1}/10</b>${x.r.done<x.r.n?" *":""}</td><td>${x.r.g2}/10</td><td>${x.r.paper}/${x.r.paperN}</td></tr>`).join("")}</table></div>
<p class="tip">* preliminarus – atliktos ne visos užduotys. Įvertinimas skaičiuojamas pagal atsakymus iš pirmo karto.</p>
<div class="share"><button class="btn" id="sh">Siųsti mamai ar tėčiui</button><a class="btn ghost" href="mailto:?subject=${encodeURIComponent("__G__ klasės ataskaita")}&body=${encodeURIComponent(t)}">El. paštu</a><a class="btn ghost" href="sms:?&body=${encodeURIComponent(t)}">SMS žinute</a><button class="btn ghost" id="cp">Kopijuoti</button></div><p class="hint" id="h" hidden></p>`;
 const msg=m=>{const h=document.getElementById("h");h.textContent=m;h.hidden=false};
 const copy=async()=>{try{await navigator.clipboard.writeText(t);msg("Nukopijuota – įklijuok į žinutę.")}catch(e){msg("Nepavyko nukopijuoti.")}};
 document.getElementById("sh").onclick=async()=>{if(navigator.share){try{await navigator.share({title:"__G__ klasės ataskaita",text:t})}catch(e){}}else copy()};
 document.getElementById("cp").onclick=copy;}
if("serviceWorker"in navigator&&location.protocol==="https:")navigator.serviceWorker.register("../sw.js",{scope:"../"}).catch(()=>{});
}
</script>
</body>
</html>
'''
import json
def make(g,color,subj,path):
    open(path,"w",encoding="utf-8").write(TPL.replace("__G__",g).replace("__C__",color).replace("__S__",json.dumps(subj,ensure_ascii=False)))
make("5","#1d4f91",[
 {"key":"lt5-fonetika-v2","href":"fonetika.html","d":"12-09","t":"Lietuvių kalba: fonetika","s":"Kontrolinis gruodžio 9 d."},
 {"key":"en5-nicholas-v2","href":"anglu.html","d":"EN","t":"Anglų kalba: Saint Nicholas","s":"Žodžiai, Past Simple, didžiosios raidės"},
 {"key":"hist5-iii-v2","href":"istorija.html","d":"III sk.","t":"Istorija: Lietuvos karalystė ir Didžioji Kunigaikštystė","s":"Nuo Mindaugo iki Žalgirio"},
 {"key":None,"href":None,"d":"12-17","t":"Matematika: K-2.2, veiksmai su trupmenomis","s":"Ruošiama – reikia vadovėlio nuotraukų"}],"/home/claude/site/5-klase/index.html")
make("3","#5b2a86",[
 {"key":"mat3-reiskiniai","href":"matematika.html","d":"I sk.","t":"Matematika: reiškiniai ir lygtys","s":"Raidiniai reiškiniai, lygtys, uždaviniai"}],"/home/claude/site/3-klase/index.html")
print("ok")
