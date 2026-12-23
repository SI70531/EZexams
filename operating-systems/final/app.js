/* operating-systems final page logic (moved out of index.html, which now holds only the content).
   Loaded as a classic script at the same place the inline script was, so it runs in the same order. */
(function(){
  const tt=document.getElementById("toTop");
  addEventListener("scroll",()=>tt.classList.toggle("show",scrollY>500),{passive:true});
  tt.addEventListener("click",()=>scrollTo({top:0,behavior:"smooth"}));
})();
const VIEWS=[["home","Home"],["ch6","Ch6 Memory"],["ch7","Ch7 Virtual Mem"],["ch8","Ch8 Storage"],["traps","Summary & traps"],["|"],["past","Past exam 1"]];
const KEY="os-final-v1";
window.EZLAST={ch:"ch8",label:"Summary & traps",go:"traps"};   /* last chapter and its "next" button (assets/ezsubject.js) */
let S={quiz:{},exam:{}};
try{const raw=localStorage.getItem(KEY);if(raw)S=Object.assign(S,JSON.parse(raw));}catch(e){}

const tabs=document.getElementById("tabs");
const PID={home:0,ch6:6,ch7:7,ch8:8,traps:9,past:11,review:10};
 /* a chapter is done only when its written part is done too */
function procState(id){
  if(QUIZ[id]){const w=chwStat(id),n=QUIZ[id].length+w.n,k=Object.keys(S.quiz[id]||{}).length+w.k;return {state:k===0?"new":k<n?"running":"terminated",done:k,n};}
  if(id==="past"||id.startsWith("mock")){const e=(typeof EX!=="undefined"&&EX[id])||{};const n=e.n||0,k=e.graded||0;return {state:k===0?"new":k<n?"running":"terminated",done:k,n};}
  if(id==="home"){const c=["ch6","ch7","ch8"].filter(c=>procState(c).state==="terminated").length;return {state:"running",done:c,n:3};}
  return {state:"ready",done:0,n:0};
}
function refreshPCB(){
  document.querySelectorAll(".pcb[data-pcb]").forEach(el=>{
    const id=el.dataset.pcb,p=procState(id),pct=p.n?Math.round(p.done/p.n*100):0;
    const lab=id==="home"?"chapters":QUIZ[id]?"quiz":p.n?"graded":"progress";
    el.innerHTML='<div class="ph"><span>PCB</span><span>pid '+String(PID[id]??0).padStart(2,"0")+'</span></div>'+
      '<div class="pr"><span>state</span><b class="st '+p.state+'">'+p.state+'</b></div>'+
      '<div class="pr"><span>'+lab+'</span><b>'+(p.n?p.done+" / "+p.n:"—")+'</b></div>'+
      '<div class="bar"><i style="width:'+pct+'%"></i></div>';
    el.setAttribute("aria-label","Progress: "+p.state+(p.n?"，"+p.done+"/"+p.n:""));
  });
}
document.addEventListener("click",e=>{if(e.target.closest(".opt"))setTimeout(()=>{refreshPCB();renderTabs(S.last);},0);});
document.addEventListener("click",e=>{const b=e.target.closest("[data-go]");if(b){show(b.dataset.go);}});
window.addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(h&&h!==S.last)show(h);});

/* AI practice, one question at a time (assets/ezgen.js); chapter exercises are made on demand, answers stay on the Worker */
if(window.EZGEN)EZGEN.attach({course:"Operating Systems",s:"osf",ai:[],fixed:[],scope:{},get:()=>S,quiz:()=>QUIZ,save:()=>save(),render:c=>{renderQuiz(c);renderTabs(c)},renderAll:()=>{Object.keys(QUIZ).forEach(renderQuiz);renderTabs(S.last)}});

/* ---------- quizzes ---------- */
Object.keys(QUIZ).forEach(renderQuiz);

/* ---------- keyword grader ---------- */
/* ---------- keyword grader (used when Claude is not available, e.g. on github.io) ---------- */
const T=(s)=>s.split(",").map(x=>x.trim()).join("\\s*[,\\s]\\s*");          // tuple like 7,4,3
const SEQ=(n,first)=>"p["+first+"](?:\\s*(?:,|→|->|>|-|、|\\s)\\s*p\\d){"+(n-1)+"}"; // safe sequence
const G=(w,re,k)=>({w,re,k});
const KEYS={};
if(typeof KEYS_MORE!=="undefined")Object.assign(KEYS,KEYS_MORE);

/* ---------- exams ---------- */
const timers={};
let SAMPLE=null; // resolved later; null = grading unavailable
const EX={}; // per-exam helpers
function rubricPrompt(items){
  return [
"You are grading answers to an Operating Systems final exam (Silberschatz, Operating System Concepts). The exam is normally answered by hand in English.",
"The student may answer in English OR Traditional Chinese, or a mix. Both are fully acceptable: judge only the concepts, keywords, numbers and steps, never the language, spelling or grammar.",
"Scoring procedure (follow it the same way every time, so the same answer always gets the same score):",
"1. Split the reference answer into its key points (ideas, keywords, numbers, steps) and give each an equal share of the item's points.",
"2. For each key point decide only: present and correct (full share), partly there or vaguely stated (half share), missing or wrong (0).",
"3. Add the shares and round DOWN to the nearest 0.5. Do not add credit for effort, length or style, and do not take off for extra correct details.",
"4. Example: a 4-point item whose reference has 4 key points, with 3 correct and 1 missing, scores 3; with 2 correct and 2 vaguely stated, scores 3; with 1 correct, scores 1.",
"Grading rules:",
"- Compare against the reference answer. Award points for each key idea/keyword present and correct; deduct for missing or wrong ones.",
"- List questions: give proportional credit per correct item.",
"- Calculations: credit the method and the final value; small rounding differences are fine; a correct final value with no work still gets most credit.",
"- Drawing questions: the student describes the diagram in words (e.g. states and labeled arrows, or user/kernel threads and how they map). Credit the correct components and transitions.",
"- Banker's / Gantt / detection questions: any valid safe sequence or equivalent correct reasoning gets full credit.",
"- An empty or irrelevant answer scores 0.",
"For EACH item reply with: id, score (0 to the item's points, in steps of 0.5), verdict (\"correct\" if score equals points, \"partial\" if above 0, otherwise \"wrong\"), feedback (1-3 short sentences in Traditional Chinese, keeping technical terms in English, saying what is right and what is missing or wrong), missing (array of short English keywords the answer lacked; empty if none).",
"Reply with ONLY a JSON array of objects: [{\"id\":\"...\",\"score\":0,\"verdict\":\"wrong\",\"feedback\":\"...\",\"missing\":[]}]",
"",
"ITEMS:",
items.map(it=>"### id: "+it.id+" (points: "+it.pts+")\nQUESTION:\n"+it.q+"\nREFERENCE ANSWER:\n"+it.ref+"\nSTUDENT ANSWER:\n"+it.ans).join("\n\n")
  ].join("\n");
}
document.querySelectorAll(".exam").forEach(ex=>{
  const id=ex.dataset.exam;
  const st=exState(id);
  const qs=[...ex.querySelectorAll(".exq")];
  const CHW=!window.EZ_NOAI&&!!(window.EZchw&&EZchw.is(ex));   /* chapter-end written part: AI only (assets/ezchw.js) */
  const total=qs.reduce((s,q)=>s+ +q.dataset.pts,0);
  const tools=ex.querySelector(".examtools");
  const score=tools.querySelector(".score");
  const gAll=tools.querySelector(".gradeall");
  const gMsg=tools.querySelector(".gmsg");
  function txt(el){if(!el)return "";const c=el.cloneNode(true);c.querySelectorAll("svg").forEach(x=>x.remove());c.querySelectorAll("br,p,div,li,tr,h4").forEach(x=>x.append("\n"));return c.textContent.replace(/[ \t]+/g," ").replace(/\n\s*\n+/g,"\n").trim();}
  function qInfo(q){
    const ta=q.querySelector("textarea");
    return {id:q.id,pts:+q.dataset.pts,q:q.querySelector(".qtext").innerText.trim().slice(0,3000),ref:txt(q.querySelector(".qa .inner")).slice(0,4000),ans:ta.value.trim().slice(0,4000)};
  }
  function render(q){
    const g=st.grade[q.id];const box=q.querySelector(".gres");const ta=q.querySelector("textarea");
    const stale=g&&g.ans!==ta.value.trim();
    q.classList.toggle("aigraded",!!(g&&g.ai&&!stale)); q.classList.toggle("kwgraded",!!(g&&!g.ai)); /* AI graded: no self-grading controls */
    const fbs=q.dataset.fill?[...q.querySelectorAll("input.fb")].sort((a,b)=>a.dataset.b-b.dataset.b):[];
    fbs.forEach(el=>el.classList.remove("ok","no"));
    if(!g){box.hidden=true;q.dataset.verdict="";return;}
    if(g.fill){
      const al=JSON.parse(q.dataset.fill),stale=g.ans!==q.querySelector("textarea").value.trim();let v=[];try{v=JSON.parse(g.ans||"[]");}catch(e){}
      box.hidden=false;q.dataset.verdict=stale?"":g.verdict;q.classList.add("kwgraded");
      box.className="gres "+(stale?"stale":g.verdict);box.innerHTML="";
      const h=document.createElement("div");h.className="ghead";h.textContent=g.score+" / "+q.dataset.pts+" pts"+(stale?" (answer changed; press Check answer again)":"");box.appendChild(h);
      if(stale)return;
      al.forEach((a,i)=>{const ok=!!g.ok[i];if(fbs[i])fbs[i].classList.add(ok?"ok":"no");
        const d=document.createElement("div");d.className=ok?"ok":"no";d.textContent="("+"ABCDEFGH"[i]+") "+(ok?"✓ Correct":"✗ Answer: "+a[0]);
        if(!ok&&(v[i]||"").trim()){const b=document.createElement("button");b.type="button";b.className="btn";b.textContent="Mine means the same";
          b.addEventListener("click",()=>{const o=g.ok.slice();o[i]=1;st.grade[q.id]=fillScore(+q.dataset.pts,o,g.ans);save();render(q);upd();});d.appendChild(b);}
        box.appendChild(d);});
      return;
    }
    box.hidden=false;q.dataset.verdict=stale?"":g.verdict;
    if(g.self){
      const keys=(typeof KEYS_MORE!=="undefined"&&KEYS_MORE[q.id])||[];
      box.className="gres selfck "+(stale?"stale":g.verdict);box.innerHTML="";
      const h=document.createElement("div");h.className="ghead";
      h.textContent="Self-check　"+g.score+" / "+q.dataset.pts+" pts"+(stale?" (answer changed; press Check answer again)":"");box.appendChild(h);
      const tip=document.createElement("div");tip.className="small";tip.textContent="對照下面的參考答案，勾選你的答案有寫到的得分點（已先依關鍵字勾好，請自己確認）。";box.appendChild(tip);
      const ul=document.createElement("ul");ul.className="selfpts";
      keys.forEach((k,i)=>{const li=document.createElement("li");const lb=document.createElement("label");const cb=document.createElement("input");cb.type="checkbox";cb.checked=!!g.ticks[i];cb.disabled=stale;
        cb.addEventListener("change",()=>{const t=g.ticks.slice();t[i]=cb.checked;st.grade[q.id]=selfScore(q.id,+q.dataset.pts,t,g.ans);save();render(q);upd();});
        const sp=document.createElement("span");sp.textContent=k.k+"（"+(Math.round(k.w*100)/100)+" pts）";lb.append(cb,sp);li.appendChild(lb);ul.appendChild(li);});
      box.appendChild(ul);return;
    }
    box.className="gres "+(stale?"stale":g.verdict);
    box.innerHTML="";
    const h=document.createElement("div");h.className="ghead";
    h.textContent=(g.verdict==="correct"?"✓ Correct":g.verdict==="partial"?"△ Partly correct":"✗ Wrong")+"　"+g.score+" / "+q.dataset.pts+" pts"+(stale?" (answer changed; grade again)":"");
    box.appendChild(h);
    const f=document.createElement("div");f.textContent=g.feedback||"";box.appendChild(f);
    if(!g.ai&&!CHW&&g.missing&&g.missing.length){ /* AI feedback already says what is missing */const m=document.createElement("div");m.className="miss";m.textContent="Missing keywords: "+g.missing.join("、");box.appendChild(m);}
  }
  function upd(){
    let got=0,graded=0;
    qs.forEach(q=>{const g=st.grade[q.id];if(g){got+=+g.score||0;graded++;}});
    score.textContent="Score "+(Math.round(got*10)/10)+" / "+total+" pts"+(graded?" (graded "+graded+"/"+qs.length+" questions)":"");
    EX[id]=Object.assign(EX[id]||{},{total,got,graded,n:qs.length});
    if(typeof refreshPCB==="function"){refreshPCB();renderTabs(S.last);}
  }
  function kwGrade(list){
    list.forEach(it=>{const r=keywordGrade(it.id,it.pts,it.ans);if(!r)return;r.ans=it.ans;st.grade[it.id]=r;render(document.getElementById(it.id));});
    save();upd();
  }
  function selfCheck(list,stat,one){
    if(!one)list=list.filter(it=>it.ans);
    if(!list.length){stat.textContent="Nothing answered yet.";return;}
    list.forEach(it=>{
      const fq=document.getElementById(it.id);
      if(fq&&fq.dataset.fill){
        const old=st.grade[it.id],same=old&&old.fill&&old.ans===it.ans,norm=t=>String(t).normalize("NFKC").toLowerCase().replace(/[\s\-_’'.,，。、()]/g,"");
        let v=[];try{v=JSON.parse(it.ans||"[]");}catch(e){}
        const ok=JSON.parse(fq.dataset.fill).map((al,i)=>(same&&old.ok[i])?1:al.some(x=>norm(x)===norm(v[i]||""))?1:0);
        st.grade[it.id]=fillScore(it.pts,ok,it.ans);render(fq);return;
      }
      const keys=(typeof KEYS_MORE!=="undefined"&&KEYS_MORE[it.id])||[];
      const old=st.grade[it.id];
      const ticks=old&&old.self&&old.ans===it.ans&&Array.isArray(old.ticks)?old.ticks:keys.map(k=>{try{return new RegExp(k.re,"i").test(it.ans);}catch(e){return false;}});
      st.grade[it.id]=selfScore(it.id,it.pts,ticks,it.ans);
      const q=document.getElementById(it.id);const d=q&&q.querySelector("details.qa");if(d)d.open=true;
      render(q);
    });
    save();upd();stat.textContent=list.length>1?"Reference answers opened. Tick the points your answers cover.":"";
  }
  function fillScore(pts,ok,ans){
    const sc=Math.round(pts*ok.filter(Boolean).length/ok.length*100)/100;
    return {score:sc,verdict:sc>=pts?"correct":sc>0?"partial":"wrong",feedback:"",missing:[],ans,fill:true,ok:ok.slice()};
  }
  function selfScore(id,pts,ticks,ans){
    const keys=(typeof KEYS_MORE!=="undefined"&&KEYS_MORE[id])||[];
    let sc=keys.reduce((s,k,i)=>s+(ticks[i]?k.w:0),0);sc=Math.min(pts,Math.round(sc*2)/2);
    return {score:sc,verdict:sc>=pts?"correct":sc>0?"partial":"wrong",feedback:"",missing:[],ans,self:true,ticks:ticks.slice()};
  }
  async function grade(list,btns,stat,one){
    if(window.EZ_NOAI)return selfCheck(list,stat,one);   /* one: the single 批改這題 button — a blank answer (can't write it) is graded too, as 0 with the model answer */
    if(CHW)return EZchw.grade((one?list:list.filter(it=>it.ans)).map(it=>document.getElementById(it.id)),{st,render,upd,save,btns,stat,blank:!!one});
    if(!one)list=list.filter(it=>it.ans);
    if(!list.length){stat.textContent="Nothing answered yet.";return;}
    if(!SAMPLE){kwGrade(list);stat.textContent="Graded (keyword matching).";return;}
    btns.forEach(b=>b.disabled=true);stat.textContent="Grading…";
    try{
      const out=await SAMPLE.json(rubricPrompt(list),{modelTier:"default"});
      const arr=(Array.isArray(out)?out:(out&&Array.isArray(out.items)?out.items:[])).slice();
      let n=0;
      /* items the reply left out are asked for once more; any still missing get keyword grading */
      let miss=list.filter(it=>!arr.some(x=>x&&String(x.id)===it.id));
      if(miss.length&&miss.length<list.length+1){try{const o2=await SAMPLE.json(rubricPrompt(miss),{modelTier:"default"});const a2=Array.isArray(o2)?o2:(o2&&Array.isArray(o2.items)?o2.items:[]);arr.push(...a2);}catch(e2){}}
      miss=list.filter(it=>!arr.some(x=>x&&String(x.id)===it.id));
      if(miss.length)kwGrade(miss);
      list.forEach(it=>{
        const r=arr.find(x=>x&&String(x.id)===it.id);if(!r)return;
        let sc=Math.max(0,Math.min(it.pts,Number(r.score)||0));sc=Math.round(sc*2)/2;
        const v=sc>=it.pts?"correct":sc>0?"partial":"wrong";
        st.grade[it.id]={score:sc,verdict:v,feedback:String(r.feedback||""),missing:Array.isArray(r.missing)?r.missing.map(String).slice(0,8):[],ans:it.ans,ai:true};n++;
        render(document.getElementById(it.id));
      });
      save();upd();
      stat.textContent=miss.length?(n?"Graded ("+miss.length+" with no reply; used keyword matching).":"No reply; this time graded by keyword matching."):"Grading complete.";
    }catch(e){if(window.EZAI&&EZAI.isOwn(SAMPLE)){/* keep grades Gemini already gave for unchanged answers */kwGrade(list.filter(it=>!(st.grade[it.id]&&st.grade[it.id].ai&&st.grade[it.id].ans===it.ans)));stat.textContent=EZAI.errText(e)+" Graded by keyword matching this time.";return;}const c=e&&e.code;if(["not_granted","sampling_disabled","not_declared","capability_disabled","capability_removed"].includes(c)){SAMPLE=null;setGradingMode();kwGrade(list);stat.textContent="Graded (keyword matching).";}else stat.textContent=errCopy(e);}
    finally{btns.forEach(b=>b.disabled=false);}
  }
  qs.forEach(q=>{
    const ta=q.querySelector("textarea");
    ta.value=st.ans[q.id]||"";
    q._ezclear=()=>{ta.value="";delete st.ans[q.id];delete st.grade[q.id];const gs=q.querySelector(".gstat");if(gs)gs.textContent="";save();render(q);upd();}; /* 清除作答 (ezquiz.js) */
    let tmr=null;
    ta.addEventListener("input",()=>{clearTimeout(tmr);tmr=setTimeout(()=>{st.ans[q.id]=ta.value;save();render(q);},400);});
    const btn=q.querySelector(".grade"),stat=q.querySelector(".gstat");
    btn.addEventListener("click",()=>{st.ans[q.id]=ta.value;save();grade([qInfo(q)],[btn,gAll],stat,true);});
    const pts=+q.dataset.pts;
    render(q);if(CHW)EZchw.setup(q);
  });
  gAll.addEventListener("click",()=>{
    const list=qs.map(q=>{st.ans[q.id]=q.querySelector("textarea").value;return qInfo(q);})
      .filter(it=>it.ans); /* re-grade everything answered, including questions graded before */
    save();
    if(!list.length){gMsg.textContent="Nothing answered yet.";return;}
    grade(list,[gAll,...qs.map(q=>q.querySelector(".grade"))],gMsg);
  });
  upd();
  const tEl=tools.querySelector(".timer"),tBtn=tools.querySelector(".tbtn");
  let FULL=60*60,left=FULL,h=null;
  function fmt(){const m=Math.floor(left/60),s=left%60;tEl.textContent=String(m).padStart(2,"0")+":"+String(s).padStart(2,"0");}
  fmt();
  const startLabel=tBtn.textContent;
  /* paused: 「繼續計時」 + 「結束」; 結束 puts the clock back to the full time */
  const tEnd=document.createElement("button");tEnd.type="button";tEnd.className=tBtn.className.replace(/\btbtn\b/,"").trim()+" tend";tEnd.textContent="End";tEnd.hidden=true;
  tBtn.after(tEnd);
  function stopTimer(){clearInterval(h);h=null;}
  tBtn.addEventListener("click",()=>{
    if(h){stopTimer();tBtn.textContent="Resume";tEnd.hidden=false;return;}
    if(tBtn.textContent!=="Resume"){FULL=(window.EZtimer?EZtimer.minutes(tools,60):60)*60;left=FULL;fmt();}
    tEnd.hidden=true;tBtn.textContent="Pause";
    h=setInterval(()=>{left--;fmt();if(left<=0){stopTimer();tEl.textContent="Time's up";tBtn.textContent="Restart timer";left=FULL;}},1000);
  });
  tEnd.addEventListener("click",()=>{stopTimer();left=FULL;fmt();tBtn.textContent=startLabel;tEnd.hidden=true;});
  tools.querySelector(".reset").addEventListener("click",e=>{
    const b=e.currentTarget;
    (window.EZundo||((w,f)=>f()))("All answers",()=>{
    b.dataset.armed="";b.textContent="Clear answers";
    st.ans={};st.grade={};st.resetAt=Date.now();save();
    qs.forEach(q=>{q.querySelector("textarea").value="";q.querySelector(".gstat").textContent="";render(q);});
    ex.querySelectorAll("details.qa").forEach(d=>d.open=false);upd();
    },null,b);
  });
  EX[id].upd=upd;
});
setGradingMode();
(async()=>{try{SAMPLE=window.claude&&await window.claude.use("sample");}catch(e){SAMPLE=null;}if(!SAMPLE&&window.EZAI)SAMPLE=EZAI.sampler();setGradingMode();})();

/* ---------- interactive figures ---------- */
const W={};
function el(tag,attrs,html){const e=document.createElement(tag);if(attrs)for(const k in attrs){if(k==="cls")e.className=attrs[k];else e.setAttribute(k,attrs[k]);}if(html!=null)e.innerHTML=html;return e;}
function fmtN(x){return Math.round(x*100)/100;}
const nums=s=>String(s).trim().split(/[\s,]+/).map(Number).filter(x=>!isNaN(x));

/* 1. first / best / worst fit */
W.fit=function(box){
  box.innerHTML='<div class="wtitle">Try it: place the requests with first, best or worst fit</div><div class="wrow"><label>Holes in KB (in memory order)<input class="h" value="100 500 200 300 600"></label><label>Requests in KB (in arrival order)<input class="r" value="212 417 112 426"></label></div><div class="wbtns"></div><div class="wres"></div>';
  const H=box.querySelector(".h"),R=box.querySelector(".r"),btns=box.querySelector(".wbtns"),res=box.querySelector(".wres");
  let alg="first";
  ["first","best","worst"].forEach(a=>{const b=el("button",{cls:"btn chip",type:"button"},a[0].toUpperCase()+a.slice(1)+"-fit");b.onclick=()=>{alg=a;run();};btns.appendChild(b);});
  function run(){
    [...btns.children].forEach(b=>b.classList.toggle("primary",b.textContent.toLowerCase().startsWith(alg)));
    const holes=nums(H.value),reqs=nums(R.value);
    let h='<table class="wtable"><tr><th>Request</th>'+holes.map((_,i)=>'<th>Hole '+(i+1)+'</th>').join("")+'<th>Placed in</th></tr>';
    h+='<tr><td>start</td>'+holes.map(x=>'<td>'+x+'</td>').join("")+'<td></td></tr>';
    reqs.forEach(r=>{
      let pick=-1;
      holes.forEach((x,i)=>{if(x<r)return;if(pick<0||(alg==="best"&&x<holes[pick])||(alg==="worst"&&x>holes[pick]))pick=i;});
      const before=holes[pick];if(pick>=0)holes[pick]-=r;
      h+='<tr class="'+(pick<0?"hl":"")+'"><td>'+r+'K</td>'+holes.map((x,i)=>'<td'+(i===pick?' style="font-weight:700;color:var(--seal)"':'')+'>'+x+'</td>').join("")+'<td>'+(pick<0?'<b>must wait</b>':'hole '+(pick+1)+' ('+before+'K → '+holes[pick]+'K left)')+'</td></tr>';
    });
    res.innerHTML=h+'</table><p class="wnote">Bold red = the hole just used; the number shown is what is left of it.</p>';
  }
  H.oninput=run;R.oninput=run;run();
};

/* 2. paging address translation */
W.paging=function(box){
  box.innerHTML='<div class="wtitle">Try it: translate a logical address with a page table</div><div class="wrow"><label>Page size (bytes, power of 2)<input class="ps" type="number" min="1" value="4"></label><label>Page table (frame of page 0, 1, 2 …)<input class="pt" value="5 6 1 2"></label><label>Logical address<input class="la" type="number" min="0" value="13"></label></div><div class="wcalc"></div>';
  const PS=box.querySelector(".ps"),PT=box.querySelector(".pt"),LA=box.querySelector(".la"),out=box.querySelector(".wcalc");
  function run(){
    const ps=Math.max(1,+PS.value||1),pt=nums(PT.value),la=Math.max(0,+LA.value||0);
    const p=Math.floor(la/ps),d=la%ps,bits=Math.log2(ps);
    let s='page size = '+ps+(Number.isInteger(bits)?' = 2^'+bits+' → offset uses the low '+bits+' bits':'')+'<br>';
    s+='p = '+la+' div '+ps+' = <b>'+p+'</b>,  d = '+la+' mod '+ps+' = <b>'+d+'</b><br>';
    if(p>=pt.length)s+='<span style="color:var(--bad)">page '+p+' is not in the page table → invalid → trap</span>';
    else s+='frame f = page table['+p+'] = <b>'+pt[p]+'</b><br>physical = f × '+ps+' + d = '+pt[p]+' × '+ps+' + '+d+' = <b>'+(pt[p]*ps+d)+'</b>';
    out.innerHTML=s;
  }
  [PS,PT,LA].forEach(x=>x.oninput=run);run();
};

/* 3. TLB effective access time */
W.eat=function(box){
  box.innerHTML='<div class="wtitle">Slider: how the TLB hit ratio changes the effective access time</div><div class="wrow"><label>Hit ratio α = <b class="av"></b><input class="a" type="range" min="0" max="100" value="80"></label><label>TLB search ε (ns)<input class="e" type="number" min="0" value="20"></label><label>Memory access m (ns)<input class="m" type="number" min="1" value="100"></label></div><div class="wcalc"></div><svg class="wsvg amd" viewBox="0 0 640 200"></svg>';
  const A=box.querySelector(".a"),E=box.querySelector(".e"),M=box.querySelector(".m");
  function run(){
    const a=A.value/100,e=+E.value||0,m=+M.value||1;
    const eat=x=>x*(m+e)+(1-x)*(2*m+e);
    box.querySelector(".av").textContent=Math.round(a*100)+"%";
    box.querySelector(".wcalc").innerHTML='EAT = '+fmtN(a)+' × ('+m+' + '+e+') + '+fmtN(1-a)+' × (2×'+m+' + '+e+') = '+fmtN(a*(m+e))+' + '+fmtN((1-a)*(2*m+e))+' = <b>'+fmtN(eat(a))+' ns</b>　(no TLB: '+(2*m)+' ns)';
    const L=50,R=620,B=170,T=15,lo=m+e,hi=2*m+e,X=x=>L+x*(R-L),Y=v=>B-(v-lo*0.9)/(hi*1.05-lo*0.9)*(B-T);
    let h='';[lo,(lo+hi)/2,hi].forEach(v=>{h+='<line class="grid" x1="'+L+'" x2="'+R+'" y1="'+Y(v)+'" y2="'+Y(v)+'"/><text x="'+(L-6)+'" y="'+(Y(v)+4)+'" text-anchor="end">'+fmtN(v)+'</text>';});
    [0,.25,.5,.75,1].forEach(x=>h+='<text x="'+X(x)+'" y="'+(B+18)+'" text-anchor="middle">'+(x*100)+'%</text>');
    h+='<line class="ax" x1="'+L+'" y1="'+B+'" x2="'+R+'" y2="'+B+'"/><path class="curve" d="M'+X(0)+','+Y(eat(0))+'L'+X(1)+','+Y(eat(1))+'"/><circle class="dot" r="5" cx="'+X(a)+'" cy="'+Y(eat(a))+'"/>';
    box.querySelector("svg").innerHTML=h;
  }
  [A,E,M].forEach(x=>x.oninput=run);run();
};

/* 4. page-replacement simulator */
W.pagerep=function(box){
  box.innerHTML='<div class="wtitle">Simulator: FIFO, OPT and LRU on any reference string</div><div class="wrow"><label>Reference string<input class="rs" value="7 0 1 2 0 3 0 4 2 3 0 3 0 3 2 1 2 0 1 7 0 1"></label><label>Frames<input class="nf" type="number" min="1" max="8" value="3"></label></div><div class="wbtns"></div><div class="wres"></div><div class="wcalc"></div>';
  const RS=box.querySelector(".rs"),NF=box.querySelector(".nf"),btns=box.querySelector(".wbtns");
  let alg="FIFO";
  ["FIFO","OPT","LRU"].forEach(a=>{const b=el("button",{cls:"btn chip",type:"button"},a);b.onclick=()=>{alg=a;run();};btns.appendChild(b);});
  function sim(R,n,a){
    const fr=[],q=[],last={},cols=[];let f=0;
    R.forEach((p,i)=>{
      if(fr.includes(p)){last[p]=i;cols.push({fr:fr.slice(),hit:true});return;}
      f++;let v=null;
      if(fr.length<n)fr.push(p);
      else{
        if(a==="FIFO")v=q.shift();
        else if(a==="LRU")v=fr.reduce((x,y)=>last[y]<last[x]?y:x);
        else{const nx=x=>{const k=R.indexOf(x,i+1);return k<0?1e9:k;};v=fr.reduce((x,y)=>nx(y)>nx(x)?y:x);}
        fr[fr.indexOf(v)]=p;
      }
      if(a==="FIFO")q.push(p);
      last[p]=i;cols.push({fr:fr.slice(),hit:false,out:v,inn:p});
    });
    return {cols,f};
  }
  function run(){
    [...btns.children].forEach(b=>b.classList.toggle("primary",b.textContent===alg));
    const R=nums(RS.value).slice(0,40),n=Math.min(8,Math.max(1,+NF.value||3));
    const r=sim(R,n,alg);
    let h='<table class="wtable refstr"><tr><th>ref</th>'+R.map(x=>'<th>'+x+'</th>').join("")+'</tr>';
    for(let k=0;k<n;k++)h+='<tr><th>f'+(k+1)+'</th>'+r.cols.map(c=>'<td>'+(c.hit?'':(c.fr[k]!==undefined?(c.fr[k]===c.inn?'<b style="color:var(--seal)">'+c.fr[k]+'</b>':c.fr[k]):''))+'</td>').join("")+'</tr>';
    h+='<tr><th>fault</th>'+r.cols.map(c=>'<td>'+(c.hit?'':'✱')+'</td>').join("")+'</tr></table>';
    box.querySelector(".wres").innerHTML=h;
    const all=["FIFO","OPT","LRU"].map(a=>a+' '+sim(R,n,a).f).join(" · ");
    box.querySelector(".wcalc").innerHTML='<b>'+alg+': '+r.f+' page faults</b>　('+all+')<br>Empty columns are hits. The red number is the page just loaded.';
  }
  RS.oninput=run;NF.oninput=run;run();
};

/* 5. disk-scheduling simulator */
W.disk=function(box){
  box.innerHTML='<div class="wtitle">Simulator: disk scheduling and total head movement</div><div class="wrow"><label>Request queue<input class="q" value="98 183 37 122 14 124 65 67"></label><label>Head start<input class="h" type="number" min="0" value="53"></label><label>Last cylinder<input class="mx" type="number" min="1" value="199"></label><label>Direction<select class="dir"><option value="down">toward 0</option><option value="up">toward the last cylinder</option></select></label></div><div class="wbtns"></div><svg class="wsvg" viewBox="0 0 640 260"></svg><div class="wcalc"></div>';
  const Q=box.querySelector(".q"),H=box.querySelector(".h"),MX=box.querySelector(".mx"),D=box.querySelector(".dir"),btns=box.querySelector(".wbtns");
  let alg="FCFS";
  ["FCFS","SSTF","SCAN","C-SCAN","LOOK","C-LOOK"].forEach(a=>{const b=el("button",{cls:"btn chip",type:"button"},a);b.onclick=()=>{alg=a;run();};btns.appendChild(b);});
  function order(q,h,mx,up){
    const lo=q.filter(x=>x<h).sort((a,b)=>b-a),hi=q.filter(x=>x>=h).sort((a,b)=>a-b);
    if(alg==="FCFS")return {path:q.slice(),jump:-1};
    if(alg==="SSTF"){const r=q.slice(),p=[];let c=h;while(r.length){let k=0;r.forEach((x,i)=>{if(Math.abs(x-c)<Math.abs(r[k]-c))k=i;});c=r.splice(k,1)[0];p.push(c);}return {path:p,jump:-1};}
    if(alg==="SCAN")return up?{path:hi.concat(lo.length?[mx]:[],lo),jump:-1}:{path:lo.concat(hi.length?[0]:[],hi),jump:-1};
    if(alg==="LOOK")return {path:up?hi.concat(lo):lo.concat(hi),jump:-1};
    if(alg==="C-SCAN"){if(up){const p=hi.concat(lo.length?[mx,0]:[],lo.slice().reverse());return {path:p,jump:lo.length?hi.length+1:-1};}const p=lo.concat(hi.length?[0,mx]:[],hi.slice().reverse());return {path:p,jump:hi.length?lo.length+1:-1};}
    if(up){const p=hi.concat(lo.slice().reverse());return {path:p,jump:lo.length&&hi.length?hi.length:-1};}
    const p=lo.concat(hi.slice().reverse());return {path:p,jump:hi.length&&lo.length?lo.length:-1};
  }
  function run(){
    [...btns.children].forEach(b=>b.classList.toggle("primary",b.textContent===alg));
    const q=nums(Q.value).slice(0,20),h=+H.value||0,mx=Math.max(1,+MX.value||199),up=D.value==="up";
    const {path,jump}=order(q,h,mx,up);
    let c=h,tot=0,jl=0;const parts=[];
    path.forEach((x,i)=>{const d=Math.abs(x-c);tot+=d;if(i===jump)jl=d;parts.push(d);c=x;});
    const X=v=>30+v/mx*580,Y=i=>30+i*(210/Math.max(1,path.length));
    let s='<line class="ax" x1="30" y1="18" x2="610" y2="18"/>';
    [0,Math.round(mx/4),Math.round(mx/2),Math.round(mx*3/4),mx].forEach(v=>s+='<text x="'+X(v)+'" y="12" text-anchor="middle">'+v+'</text>');
    let px=X(h),py=Y(0);s+='<circle class="dot" r="5" cx="'+px+'" cy="'+py+'"/>';
    path.forEach((x,i)=>{const nx=X(x),ny=Y(i+1);s+='<line x1="'+px+'" y1="'+py+'" x2="'+nx+'" y2="'+ny+'" stroke="'+(i===jump?'var(--muted)':'var(--indigo)')+'" stroke-width="2.5"'+(i===jump?' stroke-dasharray="5 4"':'')+'/><circle r="4" cx="'+nx+'" cy="'+ny+'" fill="'+(q.includes(x)?'var(--seal)':'var(--muted)')+'"/><text x="'+(nx+7)+'" y="'+(ny+4)+'">'+x+'</text>';px=nx;py=ny;});
    box.querySelector("svg").innerHTML=s;
    box.querySelector(".wcalc").innerHTML=h+' → '+path.join(' → ')+'<br>'+parts.join(' + ')+' = <b>'+tot+' cylinders</b>'+(jump>=0?'　(without the return jump: '+(tot-jl)+')':'');
  }
  [Q,H,MX,D].forEach(x=>x.oninput=run);run();
};

document.querySelectorAll(".widget[data-w]").forEach(b=>{try{W[b.dataset.w](b);}catch(e){b.textContent="Interactive figure failed to load";}});

/* Card menus (Ch6 page-table structures, Ch7 page replacement, Ch8 disk scheduling): click a card to show only that topic; the button at its bottom returns to the menu. */
;(function(){
  const menus=[...document.querySelectorAll(".algmenu")];if(!menus.length)return;
  function open(m,k,noScroll){
    const id=m.dataset.menu;
    document.querySelectorAll('.algp[data-menu="'+id+'"]').forEach(g=>{g.hidden=g.dataset.alg!==k;});
    m.hidden=!!k;
    document.querySelectorAll('.algafter[data-menu="'+id+'"]').forEach(g=>{g.hidden=!!k;});
    if(!noScroll){
      const target=k?document.querySelector('.algp[data-alg="'+k+'"][data-menu="'+id+'"] > .alg'):m;
      if(target){const y=target.getBoundingClientRect().top+scrollY-96;scrollTo({top:Math.max(0,y),behavior:"smooth"});}
    }
  }
  const menuOf=g=>document.querySelector('.algmenu[data-menu="'+g.dataset.menu+'"]');
  document.addEventListener("click",e=>{
    const o=e.target.closest("[data-alg-open]");if(o){open(o.closest(".algmenu"),o.dataset.algOpen);return;}
    const b=e.target.closest("[data-alg-back]");if(b){const g=b.closest(".algp");open(menuOf(g),null);}
  });
  function reveal(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return;const t=document.getElementById(h);const g=t&&t.closest(".algp");if(g&&g.hidden){open(menuOf(g),g.dataset.alg,true);t.scrollIntoView();}}
  window.addEventListener("hashchange",reveal);reveal();
})();






/* ---------- home ---------- */
/* chapter exercises in the progress table: jump straight to the chapter's exercises (multiple choice, or the written part once the MC is done) */
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-goend]");if(!b)return;const c=b.dataset.goend;
  setTimeout(()=>{const todo=window.EZtodo&&EZtodo(c);if(todo){EZglow(todo);return;}const s=chScore(c),w=document.querySelector("#"+c+" .chw"),t=(s.k>=s.n&&w)?w:document.querySelector("#"+c+" .quiz");if(t){t.scrollIntoView({block:"start"});scrollBy(0,-76);}},80);});
function renderHome(){
  const t=document.getElementById("progTable");
  let html='<tr><th class="l">Item</th><th>Status</th></tr>';
  let next=null;
  [["ch6","Ch6 chapter exercises"],["ch7","Ch7 chapter exercises"],["ch8","Ch8 chapter exercises"]].forEach(([c,n])=>{
    html+=chRow(c,n);
    if(!next&&!chScore(c).done)next=[c,n.replace(" chapter exercises","")];
  });
  [["past","Past exam 1"]].forEach(([id,n])=>{
    const e=EX[id]||{graded:0,total:100,got:0};
    html+='<tr><td class="l"><button class="btn" data-go="'+id+'">'+n+'</button></td><td>'+(e.graded?("Score "+(Math.round(e.got*10)/10)+" / "+e.total):"Not started")+'</td></tr>';
    if(!next&&!e.graded)next=[id,n];
  });
  t.innerHTML=html;
  const ns=document.getElementById("nextStep");
  ns.innerHTML="";const p=document.createElement("b");
  if(next){p.textContent="Next: "+(next[0].startsWith("ch")?"Read "+next[1]+", then do the chapter quiz and Q&A":"Do "+next[1]);ns.appendChild(p);const b=document.createElement("button");b.className="btn primary";b.style.marginLeft="10px";b.textContent="Start";b.dataset.go=next[0];ns.appendChild(b);}
  else{p.textContent="All chapters done. Read the Summary & traps tab the night before the exam.";ns.appendChild(p);}
}

/* chapter-end written questions: the questions and reference answers are moved into the account's question store
   (Worker, /gen/adopt), so they behave like every other question: the same on every device, the reference stays on the
   Worker, and grading gets the notes section the question belongs to. 'static': until a question has moved, the
   page-written one stays as it is. */

const start=(location.hash||"").slice(1)||S.last||"home";
show(start);


/* self-check styles (no AI grading on this page) */
(function(){const s=document.createElement("style");s.textContent=".gres.selfck .selfpts{list-style:none;margin:8px 0 0;padding:0}.gres.selfck .selfpts li{padding:4px 0;border-top:1px dashed var(--line,#ddd)}.gres.selfck .selfpts li:first-child{border-top:0}.gres.selfck label{display:flex;gap:8px;align-items:flex-start;cursor:pointer}.gres.selfck input{margin-top:5px;flex:none}";document.head.appendChild(s);
document.querySelectorAll(".exq .grade").forEach(b=>b.textContent="Check answer");document.querySelectorAll(".examtools .gradeall").forEach(b=>b.textContent="Check all");})();

/* Quick read (default) / Full notes switch for the lecture notes: quick read shows short bullets, the key worked examples, figures, tables and formulas; full notes shows everything. */
(function(){
  const KEY="os-final-notesmode";let mode="quick";try{mode=localStorage.getItem(KEY)||"quick";}catch(e){}
  const secs=[...document.querySelectorAll('section.view[id^="ch"]')].filter(s=>s.querySelector(".qk,.fullonly"));
  function apply(){document.body.classList.toggle("qkmode",mode==="quick");secs.forEach(n=>n.classList.toggle("quick",mode==="quick"));
    document.querySelectorAll(".qkbar .btn").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.mode===mode)));}
  secs.forEach(s=>{const h=s.querySelector(".vhead");if(!h)return;
    const bar=document.createElement("div");bar.className="qkbar";
    bar.innerHTML='<button type="button" class="btn" data-mode="quick">Quick read</button><button type="button" class="btn" data-mode="full">Full notes</button>';
    h.appendChild(bar);});
  document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest(".qkbar .btn");if(!b)return;mode=b.dataset.mode;try{localStorage.setItem(KEY,mode);}catch(_){}apply();window.dispatchEvent(new Event("scroll"));});
  /* reading-order buttons: jump to a section of the same chapter */
  document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-sec-go]");if(!b)return;const h=b.closest(".view").querySelector('h3[data-sec="'+b.dataset.secGo+'"]');if(!h)return;const go=b2=>{const d=h.getBoundingClientRect().top-96;if(Math.abs(d)>4)scrollTo({top:Math.max(0,scrollY+d),behavior:b2});};go("smooth");setTimeout(()=>go("smooth"),1100);});
  apply();
})();

/* fill-in-the-blank questions in the chapter parts: the boxes write into the question's hidden textarea, so saving,
   syncing, progress and "Clear answer" work like the other written questions */
(function(){
  const s=document.createElement("style");
  s.textContent=`.fillq .fl-line{line-height:2.4;margin:.4em 0}
.fillq input.fb{font:inherit;color:var(--ink);text-align:center;border:0;border-bottom:2px solid #9a5a8f;background:rgba(216,165,208,.18);border-radius:6px 6px 0 0}
.fillq input.il{width:10em;max-width:100%;padding:0 6px;margin:0 3px}
.fillq .ffwrap{overflow-x:auto}.fillq .ffig{position:relative;min-width:560px;max-width:760px;margin:0 auto;container-type:inline-size}
.fillq .ffig svg{display:block;width:100%;height:auto}
.fillq .ffig input.fb{position:absolute;border:2px solid #9a5a8f;border-radius:6px;background:var(--bg);font-size:2.2cqw;line-height:3.8cqw;padding:0 4px}
.fillq input.fb.ok{border-color:#1f7a4d}.fillq input.fb.no{border-color:#b3341f}
.fillq .gres .ok{color:#1f7a4d}.fillq .gres .no{color:#b3341f}.fillq .gres .btn{margin-left:8px;padding:0 8px;font-size:.85em}`;
  document.head.appendChild(s);
  document.querySelectorAll(".exq.fillq").forEach(q=>{
    const ta=q.querySelector("textarea"),boxes=[...q.querySelectorAll("input.fb")].sort((a,b)=>a.dataset.b-b.dataset.b);
    let v=[];try{v=JSON.parse(ta.value||"[]");}catch(e){}
    boxes.forEach((el,i)=>{el.value=v[i]||"";
      el.addEventListener("input",()=>{const a=boxes.map(x=>x.value);ta.value=a.some(x=>x.trim())?JSON.stringify(a):"";ta.dispatchEvent(new Event("input",{bubbles:true}));});
      el.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();q.querySelector(".grade").click();}});
    });
    const clear=q._ezclear;q._ezclear=()=>{boxes.forEach(el=>{el.value="";el.classList.remove("ok","no");});if(clear)clear();};
  });
})();
