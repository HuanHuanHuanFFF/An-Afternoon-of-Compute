"use strict";
// Progressive enhancement: every destination and every record is already in the HTML.
(() => {
const box = document.getElementById("q"), group = document.getElementById("field"),
      status = document.getElementById("count"), list = document.querySelector(".records");
const stop = new Set("a an and are as at be been by can could did do does down for from has have how i if in into is it its me my of on or than that the them they this to under what when where which while why will with without would".split(" "));
const words = x => x.normalize("NFKC").toLowerCase().replace(/[^\p{L}\p{N}]+/gu," ").trim().split(/\s+/).filter(Boolean);
const stem = w => w.length>4 && w.endsWith("ies") ? w.slice(0,-3)+"y" : w.length>3 && w.endsWith("s") && !w.endsWith("ss") ? w.slice(0,-1) : w;
const norm = x => words(x).map(stem);
const rows=Array.from(list.children,(node,i)=>{
 const title=node.querySelector(":scope > a"), strong=norm(title.textContent), all=norm(node.textContent+" "+node.dataset.search);
 return {node,i,strong:new Set(strong),all:new Set(all),raw:all.join(" "),field:node.dataset.field};
});
function hits(row,word) {return row.all.has(word) || (/\p{Script=Han}/u.test(word) && row.raw.includes(word));}
function update(){
 const q=[...new Set(norm(box.value).filter(w=>!stop.has(w)))], idf=q.map(w=>Math.log(1+rows.length/(1+rows.filter(r=>hits(r,w)).length)));
 let count=0;
 const ranked=rows.map(r=>{
  let n=0,score=0; q.forEach((w,i)=>{if(hits(r,w)){n++;score+=idf[i]*(r.strong.has(w)?3:1);}});
  const visible=(!group.value||r.field===group.value) && (!q.length || n>=Math.max(q.length>1?2:1,Math.ceil(q.length*.60)));
  r.node.hidden=!visible;if(visible)count++;return {r,score,n};
 }).sort((a,b)=>b.n-a.n || b.score-a.score || a.r.i-b.r.i);
 const frag=document.createDocumentFragment();ranked.forEach(v=>frag.append(v.r.node));list.append(frag);
 const filtering=q.length>0 || !!group.value;
 list.classList.toggle("searching",q.length>0);
 status.textContent=!filtering ? "" : count ? count+" / "+rows.length+" entries · 条目" : "No matching entry. Try a shorter phrase. / 未找到匹配项";
 for (const button of choices) button.setAttribute("aria-pressed",String(button.dataset.topic===group.value));
 const url = new URL(location.href);
 for(const [key,value] of [["q",box.value],["topic",group.value]]) {
   if(value) url.searchParams.set(key,value);
   else url.searchParams.delete(key);
 }
 if (url.href !== location.href && location.protocol !== "file:") history.replaceState(null,"",url);
}
const choices=document.querySelectorAll(".topic-list button");
for(const button of choices){
 button.addEventListener("click",()=>{
   group.value=button.dataset.topic;
   update();
   window.scrollTo(0,0);
 });
}
box.addEventListener("input",update);
group.addEventListener("change",update);
const params=new URLSearchParams(location.search);
box.value=params.get("q")||"";
group.value=params.get("topic")||"";
if(group.selectedIndex<0) group.value="";
document.querySelector(".chooser").hidden=false;
document.querySelector(".lookup").hidden=false;
if (/Mac|iPad|iPhone/.test(navigator.platform)) document.querySelector("kbd").textContent="⌘ K";
update();
if(location.hash==="#q") box.focus({preventScroll:true});
})();
