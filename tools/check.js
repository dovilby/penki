const fs=require("fs");
const norm=(s,cs)=>{s=String(s).replace(/[„“”"'.,!?;:()–—-]/g," ").replace(/\s+/g," ").trim();return cs?s:s.toLowerCase()};
let bad=0;const err=(...a)=>{bad++;console.log("ERR",...a)};
const FILES=["site/5-klase/fonetika","site/5-klase/anglu","site/5-klase/anglu1","site/5-klase/tikyba","site/5-klase/istorija","site/5-klase/matematika","site/5-klase/gamta","site/5-klase/organizmas","site/5-klase/skiemuo","site3/3-klase/matematika","site3/3-klase/lietuviu","site3/3-klase/anglu","site3/3-klase/lietuviu2","site3/3-klase/gamta","site3/3-klase/visuomeninis","site3/3-klase/matematika2","site3/3-klase/lietuviu3","site3/3-klase/gamta2","site3/3-klase/visuomeninis2"];
let out="";
const fmt0=q=>{const k=q.k||"ch";if(k==="cj")return "IŠASMENUOK: "+q.q+" => "+q.cj.map(r=>r[0]+" "+r[1].join("/")).join(", ")+" ~ "+q.w;if(k==="mp")return "ŽEMĖLAPIS: "+q.q+" => taškas "+q.a+" ~ "+q.w;if(k==="ch")return (q.s||q.q)+" ["+q.o.join(" | ")+"] => "+q.a+" ~ "+q.w;if(k==="tf")return "TAIP/NE: "+q.q+" => "+(q.a?"taip":"ne")+" ~ "+q.w;if(k==="in")return "ĮRAŠYK: "+q.q+" => "+q.a[0]+" ~ "+q.w;if(k==="match")return "SUJUNK: "+q.q+" "+q.p.map(p=>p.join(" → ")).join("; ");if(k==="order")return "TVARKA: "+q.q+" "+q.items.join(" > ")+" ~ "+q.w;if(k==="sort")return "RŪŠIUOK: "+q.q+" ["+q.g+"] "+q.items.map(x=>x[0]+" = "+q.g[x[1]]).join(", ")+" ~ "+q.w;if(k==="tap")return "RASK KLAIDĄ: "+q.q+" "+q.t.join(" ")+" => klaida: "+q.t[q.a]+" → "+q.fix+" ~ "+q.w;if(k==="fr")return "APSKAIČIUOK: "+q.q+" => "+q.a.join(" ")+(q.u?" "+q.u:"")+" ~ "+q.w;if(k==="line")return "LAIKO JUOSTA: "+q.q+" "+q.items.map(x=>x[1]+" "+x[0]).join("; ");if(k==="cross")return "KRYŽIAŽODIS: "+q.rows.map(r=>r.c+" = "+r.a).join("; ")+" | raktažodis "+q.kw;return "SAVAIS ŽODŽIAIS: "+q.q+" :: pavyzdys: "+q.m};
const fmt=q=>fmt0(q)+(q.hint?" [UŽUOMINA: "+q.hint+"]":"")+(q.fig?" [PAVEIKSLĖLIS: "+JSON.stringify(q.fig)+"]":"");
for(const f of FILES){
 const src=fs.readFileSync("./"+f.replace(/(\d-klase)\//,"$1/data/")+".js","utf8");const D=JSON.parse(src.slice(src.indexOf("]=")+2,src.lastIndexOf(";")));
 out+="\n===== "+D.title+"\n";
 const chk=(q,where,isAlt,isH)=>{const k=q.k||"ch";
  if(k==="ch"){if(!q.o.includes(q.a))err(where,"ans not in opts");if(new Set(q.o).size!==q.o.length)err(where,"dup opts");if(q.s&&q.s.split("_").length!==2)err(where,"gap count",q.s)}
  if(k==="in"){const ok=q.a.some(a=>q.has?norm(q.a[0],q.cs).includes(norm(a,q.cs)):norm(q.a[0],q.cs)===norm(a,q.cs));if(!ok)err(where,"a0 fails")}
  if(k==="tf"&&typeof q.a!=="boolean")err(where,"tf");
  if(k==="fr"&&q.form==="exact"){const[w,n,d]=q.a;if(!(Number.isInteger(w)&&Number.isInteger(n)&&d>0&&w===0&&n>0))err(where,"fr exact form")}else if(k==="fr"){const[w,n,d]=q.a;if(!(Number.isInteger(w)&&Number.isInteger(n)&&d>0&&n<d))err(where,"fr form");const g=(a,b)=>b?g(b,a%b):a;if(n&&g(n,d)!==1)err(where,"fr not simplified")}
  if(k==="line"&&new Set(q.items.map(x=>x[1])).size!==q.items.length)err(where,"line dup years");
  if(q.ref&&q.ref.m!=null&&!D.memo[q.ref.m])err(where,"bad ref");
  if(k==="sort"){if(q.items.some(x=>x[1]>=q.g.length))err(where,"sort idx");if(new Set(q.items.map(x=>x[0])).size!==q.items.length)err(where,"sort dup")}
  if(k==="match"&&new Set(q.p.map(x=>x[1])).size!==q.p.length)err(where,"match dup");
  if(k==="order"&&new Set(q.items).size!==q.items.length)err(where,"order dup");
  if(k==="open"&&!q.m)err(where,"no model");
  if(k==="cj"&&!(q.cj.length===6&&q.cj.every(r=>r[0]&&r[1].length&&r[1].every(x=>x.trim()))))err(where,"cj rows");
  if(k==="tap"&&!(q.a>=0&&q.a<q.t.length))err(where,"tap idx");
  if(k==="cross")q.rows.forEach(r=>{if(!(r.i<r.a.length))err(where,"cross idx")});
  if(!isAlt&&!["open","cross"].includes(k)&&!q.alt)err(where,"no alt");
  if(q.alt)chk(q.alt,where+"/alt",true);
 };
 D.topics.forEach(t=>{out+="\n-- "+t.n+"\n";t.q.forEach((q,i)=>{chk(q,f+":"+t.id+":"+(i+1));out+=(i+1)+". "+fmt(q)+"\n";if(q.alt)out+="   panaši: "+fmt(q.alt)+"\n"});
   out+="  [Nori sudėtingiau?]\n";(t.h||[]).forEach((q,i)=>{chk(q,f+":"+t.id+":h"+(i+1),false,true);out+="  H"+(i+1)+". "+fmt(q)+"\n";if(q.alt)out+="     panaši: "+fmt(q.alt)+"\n"});
   if(t.kh&&t.kh.length){out+="  [Sudėtingesnis kontrolinis]\n";t.kh.forEach((q,i)=>{if(!["ch","tf","in","fr","mp","match","order","sort","tap","line"].includes(q.k||"ch"))err(f+":"+t.id+":kh"+(i+1),"kh kind");chk(q,f+":"+t.id+":kh"+(i+1));if(q.alt&&(q.alt.k||"ch")!==(q.k||"ch"))err(f+":"+t.id+":kh"+(i+1),"alt kind");out+="  K"+(i+1)+". "+fmt(q)+"\n";if(q.alt)out+="     panaši: "+fmt(q.alt)+"\n"})}});
 out+="\n-- Atmintinė\n"+D.memo.map(m=>m.h+": "+(m.tb?m.tb.map(r=>r.join(" | ")).join(" / "):"")+" "+(m.li||[]).join(" / ")).join("\n").replace(/<[^>]+>/g,"")+"\n";
 const A=JSON.parse(fs.readFileSync("./build/out_"+f.split("/").slice(1).join("/")+".answers.json","utf8"));D.topics.forEach(t=>{if(t.ref&&t.ref.m!=null&&!D.memo[t.ref.m])err(t.id,"bad topic ref")});
 out+="\n-- Ant lapo\n"+D.paper.map((p,i)=>(i+1)+". "+p.t+": "+p.d.replace(/<[^>]+>/g," ")+" || ATS.: "+A.answers[i][1].replace(/<[^>]+>/g," ")).join("\n")+"\n";
}
fs.writeFileSync("./build/review/visos_uzduotys.txt",out);
console.log(bad?"FAILED "+bad:"all ok");
