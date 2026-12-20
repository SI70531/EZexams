/* economics final page logic (built by tools/src/econ_final_build.py from economics/midterm/app.js) (moved out of index.html, which now holds only the content).
   Loaded as a classic script at the same place the inline script was, so it runs in the same order. */
(function(){
  const tt=document.getElementById("toTop");
  addEventListener("scroll",()=>tt.classList.toggle("show",scrollY>500),{passive:true});
  tt.addEventListener("click",()=>scrollTo({top:0,behavior:"smooth"}));
})();
const CHN={"traps": "Summary & traps", "ch13": "Ch13 Costs", "ch21": "Ch21 Consumer choice", "ch10": "Ch10 Externalities", "ch11": "Ch11 Public goods", "ch12": "Ch12 Tax system", "ch19": "Ch19 Earnings", "ch20": "Ch20 Inequality", "ch28": "Ch28 Unemployment", "ch22": "Ch22 Micro frontiers"};
const VIEWS=[["home", "Home"], ["ch13", "Ch13 Costs"], ["ch21", "Ch21 Consumer choice"], ["ch10", "Ch10 Externalities"], ["ch11", "Ch11 Public goods"], ["ch12", "Ch12 Tax system"], ["ch19", "Ch19 Earnings"], ["ch20", "Ch20 Inequality"], ["ch28", "Ch28 Unemployment"], ["ch22", "Ch22 Micro frontiers"], ["traps", "Summary & traps"]];
const KEY="econ-final-v1";
let S={quiz:{},exam:{}};
try{const raw=localStorage.getItem(KEY);if(raw)S=Object.assign(S,JSON.parse(raw));}catch(e){}
S.quiz=S.quiz||{};S.exam=S.exam||{};
const tabs=document.getElementById("tabs");
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const ABCD="ABCDEFGH";
/* multiple-answer questions keep "a" as a list of option indexes and the pick as a list; this compares a pick with the answer for both kinds */
window.EZsame=(p,a)=>Array.isArray(a)?(Array.isArray(p)&&p.length===a.length&&a.every(x=>p.includes(x))):p===a;
const letters=a=>(Array.isArray(a)?a:[a]).map(x=>ABCD[x]).join(", ");
const CHS=VIEWS.map(v=>v[0]).filter(k=>/^ch\d+$/.test(k)&&QUIZ[k]); /* recommended reading order, same as the tabs */
/* 2026-12-19: the AI chapter questions were removed (Ch19 and Ch20 now have fixed questions); answers saved for the old AI slots no longer match, so they are cleared once */
if(!S.noAi1219){CHS.forEach(c=>{if(S.quiz)delete S.quiz[c];if(S.gen)delete S.gen[c];});S.noAi1219=1;try{save();}catch(e){}}

/* ---------- Chinese toggle ---------- */
function applyZh(){document.body.classList.toggle("nozh",!!S.hideZh);document.querySelectorAll(".zhbtn").forEach(b=>{b.textContent=S.hideZh?"Show Chinese translation":"Hide Chinese translation (exam mode)";b.setAttribute("aria-pressed",String(!!S.hideZh));});}
document.addEventListener("click",e=>{if(e.target.closest(".zhbtn")){S.hideZh=!S.hideZh;save();applyZh();}});

/* ---------- progress ---------- */
function quizStat(ch){const a=S.quiz[ch]||{},qs=QUIZ[ch];const k=Object.keys(a).filter(i=>qs[i]).length;const r=Object.keys(a).filter(i=>qs[i]&&EZsame(a[i],qs[i].a)).length;return {k,r,n:qs.length};}
/* mock exams work like the other subjects' exams: click an option and it is checked right away.
   Answers live in S.quiz["mock1mc"] (like a chapter quiz), so 清除作答, the wrong-answer area and sync treat them the same way. */
const MKEY=id=>id.replace("-","")+"mc";
function examStat(id){const a=S.quiz[MKEY(id)]||{},qs=MOCK[id];const k=Object.keys(a).filter(i=>qs[i]).length;const r=qs.filter((q,i)=>EZsame(a[i],q.a)).length;return {k,r,n:qs.length,done:k>=qs.length};}
(function(){let ch=false;Object.keys(MOCK).forEach(id=>{const e=S.exam[id];if(e&&e.ans&&Object.keys(e.ans).length&&!S.quiz[MKEY(id)]){S.quiz[MKEY(id)]=Object.assign({},e.ans);ch=true;}});if(ch)save();})(); /* answers from the old 交卷 version */
function procState(id){
  if(QUIZ[id]){const s=quizStat(id),h=QUIZ["hw"+id.slice(2)]?quizStat("hw"+id.slice(2)):{k:0,n:0};const k=s.k+h.k,n=s.n+h.n;return {state:k===0?"new":k<n?"running":"terminated",done:k,n};}
  if(MOCK[id]){const s=examStat(id);return {state:s.done?"terminated":s.k?"running":"new",done:s.done?s.n:s.k,n:s.n};}
  if(id==="home"){const c=CHS.filter(c=>{const p=procState(c);return p.n>0&&p.done>=p.n;}).length;return {state:"running",done:c,n:CHS.length};}
  return {state:"ready",done:0,n:0};
}
function refreshPCB(){
  document.querySelectorAll(".pcb[data-pcb]").forEach(el=>{
    const id=el.dataset.pcb,p=procState(id),pct=p.n?Math.round(p.done/p.n*100):0;
    const lab=id==="home"?"chapters":QUIZ[id]?"quiz":MOCK[id]?"answered":"progress";
    const no=VIEWS.findIndex(v=>v[0]===id);
    el.innerHTML='<div class="ph"><span>ECON</span><span>no. '+String(Math.max(no,0)).padStart(2,"0")+'</span></div>'+
      '<div class="pr"><span>state</span><b class="st '+p.state+'">'+p.state+'</b></div>'+
      '<div class="pr"><span>'+lab+'</span><b>'+(p.n?p.done+" / "+p.n:"—")+'</b></div>'+
      '<div class="bar"><i style="width:'+pct+'%"></i></div>';
    el.setAttribute("aria-label","Progress: "+p.state+(p.n?"，"+p.done+"/"+p.n:""));
  });
}
document.addEventListener("click",e=>{const b=e.target.closest("[data-go]");if(b){show(b.dataset.go);}});
window.addEventListener("hashchange",()=>{const h=location.hash.slice(1);if(h&&h!==S.last)show(h);});

/* ---------- question markup ---------- */
function stemHTML(it,i){
  return (it.fig?'<div class="qfig">'+it.fig+'</div>':'')+'<div class="stem"><span class="num">'+(it.hw&&/#(\S+)$/.test(it.hw)?it.hw.match(/#(\S+)$/)[1]:(i+1))+'.</span>'+esc(it.q)+'</div>';
}
function optHTML(it,oi,k){
  const z=null; /* questions are English only; 中文 only in the explanation */
  return '<span class="ab">'+ABCD[k]+'</span><span class="ot"><span class="oe">'+esc(it.o[oi])+'</span>'+(z?'<span class="zho">'+esc(z)+'</span>':'')+'</span>';
}
function answerLine(it){
  const k=it.a,z=null;
  if(Array.isArray(k))return '<div class="ansline"><b>Answer: '+k.map(x=>'('+ABCD[x].toLowerCase()+') '+esc(it.o[x])).join('；')+'</b></div>';
  return '<div class="ansline"><b>Answer: ('+ABCD[k].toLowerCase()+') '+esc(it.o[k])+'</b>'+(z?'<span class="zho">Answer: '+esc(z)+'</span>':'')+'</div>';
}

/* AI practice, one question at a time (assets/ezgen.js); chapter exercises are made on demand, answers stay on the Worker */
const EQ=Object.assign({},QUIZ);
const MOCKSET={};
if(window.EZGEN)EZGEN.attach({course:"Economics",s:"econf",ai:[],batch:[],mock:[],fixed:[],scope:{},titles:{},get:()=>S,quiz:()=>EQ,save:()=>save(),render:c=>{if(MOCKSET[c])renderExam(MOCKSET[c]);else renderQuiz(c);renderTabs(c);refreshPCB()},renderAll:()=>{Object.keys(QUIZ).forEach(renderQuiz);Object.keys(MOCK).forEach(renderExam);renderTabs(S.last)}});

/* ---------- chapter quizzes ---------- */
function renderQuiz(ch){
  if(!QUIZ[ch]){const m=Object.keys(MOCK).find(id=>MKEY(id)===ch);if(m)renderExam(m);return;}
  const box=document.querySelector('[data-quiz="'+ch+'"]');if(!box)return;
  const qs=QUIZ[ch];
  const nh=qs.filter(q=>q.h).length;
  const isHw=/^hw/.test(ch);
  box.innerHTML=isHw?'<h2>Homework multiple choice ('+qs.length+' questions)</h2><p><button class="btn zhbtn" type="button"></button></p>':
    '<h2>Multiple-choice questions ('+qs.length+' questions)</h2><p><button class="btn zhbtn" type="button"></button></p>';
  const SHOW=window.EZGEN&&EZGEN.isAi(ch)?EZGEN.order(ch,qs):qs.map((_,k)=>k);
  SHOW.forEach((i,pos)=>{
    const it=qs[i];
    const d=document.createElement("div");d.className="qitem";d.dataset.i=i;d.innerHTML=stemHTML(it,pos);if(it.gid&&window.EZGEN)EZGEN.tag(d);
    const os=document.createElement("div");os.className="opts";const btns=[];
    it.o.forEach((_,oi)=>{
      const b=EZopt();b.className="opt";b.type="button";b.innerHTML=optHTML(it,oi,oi);b.dataset.oi=oi;btns.push(b);
      b.addEventListener("click",()=>{if(S.quiz[ch]&&S.quiz[ch][i]!==undefined)return;S.quiz[ch]=S.quiz[ch]||{};S.quiz[ch][i]=oi;if(window.EZGEN&&EZGEN.isAi(ch))EZGEN.stamp(ch,i);save();if(it.a==null&&window.EZGEN){btns.forEach(x=>x.disabled=true);EZGEN.reveal(ch,i,oi).then(ok=>{if(!ok){delete S.quiz[ch][i];save();}renderQuiz(ch);renderTabs(ch);refreshPCB();});return;}mark();renderScore();renderTabs(ch);refreshPCB();});
      os.appendChild(b);
    });
    d.appendChild(os);
    const ex=document.createElement("div");ex.className="expl";ex.hidden=true;d.appendChild(ex);
    function mark(){
      const pick=(S.quiz[ch]||{})[i];if(pick===undefined)return;
      if(it.a==null){btns.forEach(b=>b.disabled=true);return;}
      btns.forEach(b=>{b.disabled=true;const oi=+b.dataset.oi;if(oi===it.a)b.classList.add("right");else if(oi===pick)b.classList.add("wrong");});
      const ok=pick===it.a;
      ex.innerHTML='<span class="tag '+(ok?"ok":"no")+'">'+(ok?"Correct":"Wrong, correct answer is "+ABCD[it.a])+'</span>'+answerLine(it)+'<div>'+esc(it.e)+'</div>';ex.hidden=false;
    }
    mark();box.appendChild(d);
  });
  if(window.EZGEN)EZGEN.mount(box,ch,()=>{renderQuiz(ch);renderTabs(ch);refreshPCB();});
  const sc=document.createElement("div");sc.className="qscore";box.appendChild(sc);
  function renderScore(){
    const s=quizStat(ch);sc.innerHTML="";
    const t=document.createElement("span");t.textContent=s.k<s.n?("answered "+s.k+" / "+s.n+", correct so far "+s.r+" questions"):("Done! Correct "+s.r+" / "+s.n+(s.r>=s.n*0.8?"，這章很穩。":"，錯的題目回上面找對應段落再讀一次。"));sc.appendChild(t);
    const rb=document.createElement("button");rb.className="btn";rb.type="button";rb.textContent="Redo chapter";rb.addEventListener("click",()=>{(window.EZundo||((w,f)=>f()))("This chapter's answers",()=>{delete S.quiz[ch];if(window.EZGEN)EZGEN.reset(ch);S.quizReset=S.quizReset||{};S.quizReset[ch]=Date.now();save();renderQuiz(ch);renderTabs(ch);refreshPCB();applyZh();},null,rb);});sc.appendChild(rb);
    const idx=VIEWS.findIndex(v=>v[0]===ch);const nx=VIEWS[idx+1];
    if(isHw&&s.k>=s.n&&(QUIZ["ch"+ch.slice(2)]||[]).length){const nb=document.createElement("button");nb.className="btn primary";nb.type="button";nb.textContent="Next: Part 2, "+(QUIZ["ch"+ch.slice(2)]||[]).length+" questions";nb.addEventListener("click",()=>{const t=document.getElementById("ch"+ch.slice(2)+"-mc");if(t){t.scrollIntoView({block:"start"});scrollBy(0,-76);}});sc.appendChild(nb);}
    else if(s.k>=s.n){const nb=document.createElement("button");nb.className="btn primary";nb.type="button";if(nx&&nx[0]!=="|"){nb.textContent="Next chapter: "+CHN[nx[0]];nb.dataset.go=nx[0];}else{nb.textContent="Summary & traps";nb.dataset.go="traps";}sc.appendChild(nb);}
  }
  renderScore();
}
Object.keys(QUIZ).forEach(renderQuiz);

/* ---------- mock exams ---------- */
const timers={};
function renderExam(id){
  const sec=document.getElementById(id);const box=sec.querySelector(".exambody");const tools=sec.querySelector(".examtools");
  const qs=MOCK[id],key=MKEY(id);
  box.classList.add("quiz","exmc");box.dataset.quiz=key;
  box.innerHTML="";
  const SHOW=window.EZGEN&&EZGEN.isAi(key)?EZGEN.order(key,qs):qs.map((_,k)=>k);
  SHOW.forEach((i,pos)=>{
    const it=qs[i];
    const d=document.createElement("div");d.className="qitem";d.dataset.i=i;d.id=id+"-q"+(pos+1);d.innerHTML=stemHTML(it,pos);if(it.gid&&window.EZGEN)EZGEN.tag(d);
    const os=document.createElement("div");os.className="opts";const btns=[];
    const MULTI=Array.isArray(it.a);let sub=null;const chosen=new Set();
    if(MULTI){
      it.o.forEach((_,oi)=>{const b=EZopt();b.className="opt";b.type="button";b.innerHTML=optHTML(it,oi,oi);b.dataset.oi=oi;btns.push(b);
        b.addEventListener("click",()=>{if(S.quiz[key]&&S.quiz[key][i]!==undefined)return;if(chosen.has(oi))chosen.delete(oi);else chosen.add(oi);b.classList.toggle("sel",chosen.has(oi));b.setAttribute("aria-pressed",String(chosen.has(oi)));if(sub)sub.disabled=!chosen.size;});os.appendChild(b);});
      const hint=document.createElement("p");hint.className="small multihint";hint.textContent="Select all that apply, then press Submit answer.";
      sub=document.createElement("button");sub.type="button";sub.className="btn primary msub";sub.textContent="Submit answer";sub.disabled=true;
      sub.addEventListener("click",()=>{if(!chosen.size||(S.quiz[key]&&S.quiz[key][i]!==undefined))return;S.quiz[key]=S.quiz[key]||{};S.quiz[key][i]=[...chosen].sort((x,y)=>x-y);save();mark();upd();});
      d.appendChild(hint);
    }else{
    it.o.forEach((_,oi)=>{const b=EZopt();b.className="opt";b.type="button";b.innerHTML=optHTML(it,oi,oi);b.dataset.oi=oi;btns.push(b);
      b.addEventListener("click",()=>{if(S.quiz[key]&&S.quiz[key][i]!==undefined)return;S.quiz[key]=S.quiz[key]||{};S.quiz[key][i]=oi;if(window.EZGEN&&EZGEN.isAi(key))EZGEN.stamp(key,i);save();if(it.a==null&&window.EZGEN){btns.forEach(x=>x.disabled=true);EZGEN.reveal(key,i,oi).then(ok=>{if(!ok){delete S.quiz[key][i];save();}renderExam(id);applyZh();});return;}mark();upd();});os.appendChild(b);});
    }
    d.appendChild(os);if(sub)d.appendChild(sub);const ex=document.createElement("div");ex.className="expl";ex.hidden=true;d.appendChild(ex);box.appendChild(d);
    function mark(){
      const pick=(S.quiz[key]||{})[i];if(pick===undefined)return;
      if(it.a==null){btns.forEach(b=>b.disabled=true);return;}
      const PA=Array.isArray(pick)?pick:[pick],AA=Array.isArray(it.a)?it.a:[it.a];
      btns.forEach(b=>{b.disabled=true;const oi=+b.dataset.oi;b.classList.toggle("sel",PA.includes(oi));if(AA.includes(oi))b.classList.add("right");else if(PA.includes(oi))b.classList.add("wrong");});
      if(sub)sub.hidden=true;
      const ok=EZsame(pick,it.a);
      ex.innerHTML='<span class="tag '+(ok?"ok":"no")+'">'+(ok?"Correct":"Wrong, correct answer is "+letters(it.a))+'</span><span class="small">（'+(CHN["ch"+it.ch]||"")+'）</span>'+answerLine(it)+'<div>'+esc(it.e)+'</div>';ex.hidden=false;
    }
    mark();
  });
  if(window.EZGEN)EZGEN.mount(box,key,()=>{renderExam(id);applyZh();});
  function upd(){
    const e=examStat(id),a=S.quiz[key]||{};
    tools.querySelector(".score").textContent="Correct "+e.r+" / "+e.k+" answered ("+e.n+" questions in total)";
    const rep=sec.querySelector(".report");
    if(e.done){
      const by={};qs.forEach((q,i)=>{const c="ch"+q.ch;by[c]=by[c]||[0,0];by[c][1]++;if(EZsame(a[i],q.a))by[c][0]++;});
      let h='<h3>各章答對率</h3><table class="prog"><tr><th class="l">章節</th><th>Correct</th><th></th></tr>';
      Object.keys(by).forEach(c=>{const[r,n]=by[c];h+='<tr><td class="l"><button class="btn" data-go="'+c+'">'+CHN[c]+'</button></td><td>'+r+' / '+n+'</td><td>'+(r<n?"回去複習":"OK")+'</td></tr>';});
      rep.innerHTML=h+'</table>';rep.hidden=false;
    }else rep.hidden=true;
    renderTabs(S.last);refreshPCB();
  }
  /* 清除作答: press twice, like the other subjects */
  const rb=tools.querySelector(".reset");
  rb.onclick=()=>{
    (window.EZundo||((w,f)=>f()))("All answers",()=>{
    rb.dataset.armed="";rb.textContent="Clear answers";
    const a=S.quiz[key]||{};S.qclr=S.qclr||{};const c=S.qclr[key]=S.qclr[key]||{};Object.keys(a).forEach(i=>c[i]=Date.now());
    delete S.quiz[key];if(window.EZGEN)EZGEN.reset(key);S.quizReset=S.quizReset||{};S.quizReset[key]=Date.now();save();stopT();renderExam(id);applyZh();window.scrollTo(0,0);
    },null,rb);
  };
  /* timer: start → 暫停 → 繼續計時 / 結束 (結束 puts it back to 60 minutes), same as the other subjects */
  const tb=tools.querySelector(".tbtn"),tt=tools.querySelector(".timer");
  let tEnd=tools.querySelector(".tend");if(!tEnd){tEnd=document.createElement("button");tEnd.type="button";tEnd.className="btn tend";tEnd.textContent="End";tEnd.hidden=true;tb.after(tEnd);}
  let full=3600,left=full;
  const draw=()=>{tt.textContent=String(Math.floor(left/60)).padStart(2,"0")+":"+String(left%60).padStart(2,"0");};
  function stopT(){if(timers[id]){clearInterval(timers[id]);timers[id]=null;}left=full;tb.textContent="Start timer";tEnd.hidden=true;draw();}
  tb.onclick=()=>{
    if(timers[id]){clearInterval(timers[id]);timers[id]=null;tb.textContent="Resume";tEnd.hidden=false;return;}
    if(tb.textContent!=="Resume"){full=(window.EZtimer?EZtimer.minutes(tools,60):60)*60;left=full;}
    tb.textContent="Pause";tEnd.hidden=true;draw();
    timers[id]=setInterval(()=>{left--;if(left<=0){clearInterval(timers[id]);timers[id]=null;tt.textContent="Time's up";tb.textContent="Restart timer";left=full;return;}draw();},1000);
  };
  tEnd.onclick=()=>stopT();
  if(!timers[id])draw();
  upd();
}
Object.keys(MOCK).forEach(renderExam);

/* ---------- home ---------- */
/* chapter exercises in the progress table: jump straight to the chapter's multiple choice */
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-goend]");if(!b)return;const c=b.dataset.goend;
  setTimeout(()=>{const todo=window.EZtodo&&EZtodo(c);if(todo){EZglow(todo);return;}const t=document.querySelector("#"+c+" .quiz");if(t){t.scrollIntoView({block:"start"});scrollBy(0,-76);}},80);});
const EXORD=[],EXNAME={y110:"110 past exam",y112:"112 past exam",y113:"113 past exam","mock-1":"Mock exam"};
function renderHome(){
  const t=document.getElementById("progTable");
  let html='<tr><th class="l">Item</th><th>Status</th></tr>';let next=null;
  CHS.forEach(c=>{const s=quizStat(c);const hk="hw"+c.slice(2),h=QUIZ[hk]?quizStat(hk):null;
    /* no score here: just how many of the chapter's multiple-choice and assignment questions are answered and right */
    const tn=s.n+(h?h.n:0),tk=s.k+(h?h.k:0),done=s.k>=s.n&&(!h||h.k>=h.n);
    html+='<tr><td class="l"><button class="btn" data-go="'+c+'" data-goend="'+c+'">'+c.replace("ch","Ch")+' chapter exercises</button></td><td>'+(tk?('<b class="pscore">Answered '+tk+' / '+tn+' questions</b><span class="psub">'+(h?'<span>Assignment '+h.r+'/'+h.k+' correct</span>':'')+(s.n?'<span>MC '+s.r+'/'+s.k+' correct</span>':'')+(done?'<span class="pok">✓ Done</span>':'<span class="ptodo">Not done</span>')+'</span>'):"Not started")+'</td></tr>';
    if(!next&&(s.k<s.n||(h&&h.k<h.n)))next=[c,"Read "+CHN[c]+", then do the chapter exercises"];});
  EXORD.forEach(id=>{const nm=EXNAME[id];const e=examStat(id);
    html+='<tr><td class="l"><button class="btn" data-go="'+id+'">'+nm+'</button></td><td>'+(e.k?('<b class="pscore">Answered '+e.k+' / '+e.n+' questions</b><span class="psub"><span>MC '+e.r+'/'+e.k+' correct</span>'+(e.done?'<span class="pok">✓ Done</span>':'<span class="ptodo">Not done</span>')+'</span>'):"Not started")+'</td></tr>';
    if(!next&&!e.done)next=[id,"Take the "+nm+" ("+(id==="mock-1"?60:110)+" min)"];});
  t.innerHTML=html;
  const ns=document.getElementById("nextStep");ns.innerHTML="";const p=document.createElement("b");
  if(next){p.textContent="Next: "+next[1];ns.appendChild(p);const b=document.createElement("button");b.className="btn primary";b.style.marginLeft="10px";b.textContent="Start";b.dataset.go=next[0];ns.appendChild(b);}
  else{p.textContent="All done. Before the exam, read Summary & traps and redo the questions you got wrong.";ns.appendChild(p);}
}
applyZh();
const start=(location.hash||"").slice(1)||S.last||"home";
show(start);

/* ---------- interactive figures ---------- */
(function(){
const $=(r,s)=>r.querySelector(s),$$=(r,s)=>[...r.querySelectorAll(s)];
const f=(x,d=1)=>{const v=Math.round(x*Math.pow(10,d))/Math.pow(10,d);return v.toLocaleString("en-US");};
const W=380,H=292,L=46,B=240,R=360,T=18;
const X=q=>L+(R-L)*q/100,Y=p=>B-(B-T)*p/100;
const pt=(q,p)=>X(q).toFixed(1)+","+Y(p).toFixed(1);
const poly=(cls,pts)=>'<polygon class="'+cls+'" points="'+pts.map(a=>pt(a[0],a[1])).join(" ")+'"/>';
const line=(cls,q1,p1,q2,p2)=>'<line class="'+cls+'" x1="'+X(q1).toFixed(1)+'" y1="'+Y(p1).toFixed(1)+'" x2="'+X(q2).toFixed(1)+'" y2="'+Y(p2).toFixed(1)+'"/>';
const txt=(cls,q,p,s,anchor)=>'<text class="'+cls+'" x="'+X(q).toFixed(1)+'" y="'+Y(p).toFixed(1)+'"'+(anchor?' text-anchor="'+anchor+'"':'')+'>'+s+'</text>';
const axes=(xl,yl)=>'<line class="ax" x1="'+L+'" y1="'+B+'" x2="'+R+'" y2="'+B+'"/><line class="ax" x1="'+L+'" y1="'+B+'" x2="'+L+'" y2="'+T+'"/><text x="'+R+'" y="'+(B+38)+'" text-anchor="end">'+xl+'</text><text x="'+(L+6)+'" y="'+(T+4)+'">'+yl+'</text>';
const svg=inner=>'<svg viewBox="0 0 '+W+' '+(H)+'" role="img">'+inner+'</svg>';
const clip=(q1,p1,q2,p2)=>{ // clip a line segment to the 0..100 box
  const ts=[0,1];const dq=q2-q1,dp=p2-p1;
  [[-dq,q1],[dq,100-q1],[-dp,p1],[dp,100-p1]].forEach(([pp,qq])=>{if(pp===0){if(qq<0)ts[0]=2;}else{const r=qq/pp;if(pp<0)ts[0]=Math.max(ts[0],r);else ts[1]=Math.min(ts[1],r);}});
  if(ts[0]>ts[1])return null;return [q1+ts[0]*dq,p1+ts[0]*dp,q1+ts[1]*dq,p1+ts[1]*dp];};
const lin=(cls,a,b)=>{const c=clip(0,a,100,a+100*b);return c?line(cls,c[0],c[1],c[2],c[3]):"";}; // P = a + bQ
const range=(el,cls)=>$(el,cls);

/* PPF */
(function(){const el=document.getElementById("w-ppf");if(!el)return;
 const c=range(el,".p-c"),u=range(el,".p-u"),tc=$(el,".p-tc"),tb=$(el,".p-tb");
 function draw(){
  const cm=tb.checked?120:tc.checked?120:90,wm=tb.checked?110:90;
  const cur=(x,cmx,wmx)=>wmx*Math.sqrt(Math.max(0,1-Math.pow(x/cmx,2)));
  const cv=+c.value/100*cm,idle=+u.value/100;
  const pts0=[],pts=[];for(let i=0;i<=60;i++){const x=90*i/60;pts0.push(pt(x*100/130,cur(x,90,90)*100/130));const x2=cm*i/60;pts.push(pt(x2*100/130,cur(x2,cm,wm)*100/130));}
  const wv=cur(cv,cm,wm),qx=cv*(1-idle),qy=wv*(1-idle);
  const step=10,next=Math.min(cv+step,cm),oc=wv-cur(next,cm,wm);
  let g=axes("Computers 電腦","Wheat 小麥");
  if(tc.checked||tb.checked)g+='<polyline class="line dash" points="'+pts0.join(" ")+'"/>';
  g+='<polyline class="line" points="'+pts.join(" ")+'"/>';
  g+='<circle class="dotp" cx="'+X(qx*100/130)+'" cy="'+Y(qy*100/130)+'" r="5"/>';
  g+=txt("t-ink",qx*100/130+2,qy*100/130+4,idle>0?"Interior point: inefficient":"On the PPF: efficient");
  $(el,".p-svg").innerHTML=svg(g);
  $(el,".p-out").textContent="Computers "+f(qx,0)+", wheat "+f(qy,0)+" tons.\n"+(idle>0?"Idle resources: "+Math.round(idle*100)+"% (e.g., unemployment) → the point is inside the curve, so both goods could increase together.\n":"")+
   (cv<cm?"Making "+f(next-cv,0)+" more computers means giving up "+f(oc,1)+" tons of wheat (opportunity cost 機會成本). The more computers, the larger this number → increasing opportunity cost, which is why the PPF bows outward.":"All resources go to computers, so wheat is 0.")+
   (tb.checked?"\nBoth technologies improve → the whole PPF shifts outward (economic growth 經濟成長).":tc.checked?"\nOnly computer technology improves → the x-intercept grows, maximum wheat output is unchanged, and the PPF pivots outward.":"");
 }
 [c,u,tc,tb].forEach(i=>i.addEventListener("input",draw));draw();
})();

/* comparative advantage */
(function(){const el=document.getElementById("w-ca");if(!el)return;
 const ins=$$(el,"input");
 function draw(){
  const [ax,ay,bx,by]=ins.map(i=>Math.max(0.1,+i.value||0.1));
  // hours per unit: ax = A hours per X ...
  const aox=ax/ay,box_=bx/by; // OC of 1 X in Y
  const r=(n)=>f(n,2);
  let h='<table><tr><th></th><th>Giving up per 1 X</th><th>Giving up per 1 Y</th></tr><tr><td>Country A (A 國)</td><td>'+r(aox)+' Y</td><td>'+r(1/aox)+' X</td></tr><tr><td>Country B (B 國)</td><td>'+r(box_)+' Y</td><td>'+r(1/box_)+' X</td></tr></table>';
  const absX=ax<bx?"A":ax>bx?"B":"Tie",absY=ay<by?"A":ay>by?"B":"Tie";
  let msg="Absolute advantage (絕對利益, less time): X → "+absX+", Y → "+absY+"\n";
  if(Math.abs(aox-box_)<1e-9)msg+="Both countries have the same opportunity cost → no comparative advantage, no gains from trade.";
  else{const cx=aox<box_?"A":"B",cy=cx==="A"?"B":"A";const lo=Math.min(aox,box_),hi=Math.max(aox,box_);
   msg+="Comparative advantage (比較利益, lower opportunity cost): X → country "+cx+", Y → country "+cy+"\n→ country "+cx+" exports X, country "+cy+" exports Y.\nBoth gain if the price is between "+r(lo)+" and "+r(hi)+" units of Y per X.";}
  $(el,".ca-t").innerHTML=h;$(el,".ca-out").textContent=msg;
 }
 ins.forEach(i=>i.addEventListener("input",draw));
 $$(el,".ca-ex").forEach(b=>b.addEventListener("click",()=>{b.dataset.v.split(",").forEach((v,k)=>ins[k].value=v);draw();}));draw();
})();

/* supply and demand shifts: D: P = 80 - 0.6Q + d ; S: P = 20 + 0.6Q - s */
(function(){const el=document.getElementById("w-sd");if(!el)return;
 const D=range(el,".sd-d"),Sx=range(el,".sd-s");
 const EV={inc:[12,0,"Income rises (normal good 正常財) → demand shifts right"],sub:[12,0,"Price of a substitute rises → demand shifts right"],comp:[-12,0,"Price of a complement rises → demand shifts left"],exb:[12,0,"Buyers expect higher prices → demand now shifts right"],inp:[0,-12,"Input price rises → supply shifts left"],tech:[0,12,"Technology improves → supply shifts right"],exs:[0,-12,"Sellers expect higher prices → supply now shifts left (they hold back stock)"],both:[12,12,"Demand and supply both increase"],zero:[0,0,"Back to start"]};
 let note="";
 function draw(){
  const d=+D.value,s=+Sx.value;
  const q=(60+d+s)/1.2,p=80-0.6*q+d;
  let g=axes("Q quantity","P price");
  if(d)g+=lin("line dash",80,-0.6);if(s)g+=lin("line2 dash",20,0.6);
  g+=lin("line",80+d,-0.6)+lin("line2",20-s,0.6);
  g+=line("gl",0,p,q,p)+line("gl",q,0,q,p);
  if(d||s)g+='<circle class="dot0" cx="'+X(50)+'" cy="'+Y(50)+'" r="4"/>';
  g+='<circle class="dotp" cx="'+X(q)+'" cy="'+Y(p)+'" r="5"/>';
  g+=txt("t-ink",Math.min(96,(80+d-8)/0.6),10,"D","middle")+txt("t-seal",Math.min(96,(92-20+s)/0.6),94,"S","middle");
  $(el,".sd-svg").innerHTML=svg(g);
  const ar=(v,base)=>v>base+0.05?"↑":v<base-0.05?"↓":"unchanged";
  $(el,".sd-out").textContent=(note?note+"\n":"")+"Equilibrium price P = "+f(p)+" ("+ar(p,50)+"), equilibrium quantity Q = "+f(q)+" ("+ar(q,50)+")\n"+
   (d===0&&s===0?"Drag the two sliders, or press an event button above.":d&&s?"Both curves are moving: see which variable moves the same way under both effects (determinate) and which moves in opposite ways (ambiguous, depends on which shifts more).":d?"The demand curve shifts → price and quantity move in the same direction; supply doesn't move, so we move along the supply curve (change in quantity supplied 供給量變動).":"The supply curve shifts → price and quantity move in opposite directions; demand doesn't move, so we move along the demand curve (change in quantity demanded 需求量變動).");
 }
 [D,Sx].forEach(i=>i.addEventListener("input",()=>{note="";draw();}));
 $$(el,".sd-ev").forEach(b=>b.addEventListener("click",()=>{const e=EV[b.dataset.e];D.value=e[0];Sx.value=e[1];note=e[2];draw();}));draw();
})();

/* elasticity & total revenue on P = 100 - Q */
(function(){const el=document.getElementById("w-el");if(!el)return;
 const P=range(el,".el-p");
 function draw(){
  const p=+P.value,q=100-p,e=p/q,tr=p*q;
  let g=axes("Q quantity","P price");
  g+=poly("rev",[[0,0],[q,0],[q,p],[0,p]]);
  g+=lin("line",100,-1)+'<circle class="dotp" cx="'+X(q)+'" cy="'+Y(p)+'" r="5"/>';
  g+=txt("t-ink",q/2,p/2,"TR = "+f(tr,0),"middle")+txt("t-brass",40,52,"midpoint elasticity = 1");
  g+='<circle class="dot0" cx="'+X(50)+'" cy="'+Y(50)+'" r="3.5"/>';
  $(el,".el-svg").innerHTML=svg(g);
  const kind=Math.abs(e-1)<0.02?"unit elastic (單一彈性, =1)":e>1?"elastic (富有彈性, >1)":"inelastic (缺乏彈性, <1)";
  const up=(p+1)*(99-p)-tr;
  $(el,".el-out").textContent="P = $"+p+", Q = "+q+", total revenue TR = P × Q = "+f(tr,0)+"\nElasticity at this point = "+f(e,2)+" → "+kind+"\nIf the price rises $1: TR "+(up>0?"increases by ":"decreases by ")+f(Math.abs(up),0)+(Math.abs(e-1)<0.02?" (almost no change)":"")+"\n"+(e>1?"Elastic: price and revenue move in \"opposite directions\" → only a price cut raises revenue.":e<1?"Inelastic: price and revenue move in the \"same direction\" → a price rise raises revenue.":"At the midpoint, TR is at its maximum.")+"\nNote: the slope is the same all along the line, but elasticity keeps falling from top to bottom.";
 }
 P.addEventListener("input",draw);draw();
 const mpEl=document.getElementById("w-mp");const ins=$$(mpEl,".mp input");
 function mp(){const[p1,p2,q1,q2]=ins.map(i=>+i.value);const dq=(q2-q1)/((q1+q2)/2),dp=(p2-p1)/((p1+p2)/2);
  $(mpEl,".mp-out").textContent="%ΔQ = ("+q2+" − "+q1+") ÷ "+f((q1+q2)/2,2)+" = "+f(dq*100,1)+"%\n%ΔP = ("+p2+" − "+p1+") ÷ "+f((p1+p2)/2,2)+" = "+f(dp*100,1)+"%\nElasticity = |"+f(dq*100,1)+" ÷ "+f(dp*100,1)+"| = "+(dp?f(Math.abs(dq/dp),2):"—")+(dp?(Math.abs(dq/dp)>1?" → elastic":Math.abs(dq/dp)<1?" → inelastic":" → unit elastic"):"")+"\nTotal revenue: "+f(p1*q1,0)+" → "+f(p2*q2,0);}
 ins.forEach(i=>i.addEventListener("input",mp));mp();
})();

/* price ceiling / floor on D: P = 80 - 0.6Q, S: P = 20 + 0.6Q (eq 50, 50) */
(function(){const el=document.getElementById("w-pc");if(!el)return;
 const P=range(el,".pc-p"),ty=$$(el,"input[name=pctype]");
 function draw(){
  const pr=+P.value,ceil=ty[0].checked;
  const qd=(80-pr)/0.6,qs=(pr-20)/0.6;
  const binding=ceil?pr<50:pr>50;
  let g=axes("Q quantity","P price")+lin("line",80,-0.6)+lin("line2",20,0.6);
  g+=line(binding?"ctrl":"ctrl dash",0,pr,100,pr)+txt(binding?"t-seal":"t-ink",99,pr+2.5,(ceil?"Price ceiling ":"Price floor ")+"$"+pr,"end");
  if(binding){const lo=Math.min(qd,qs),hi=Math.max(qd,qs);g+=line("gap",lo,pr,hi,pr)+line("gl",qd,0,qd,pr)+line("gl",qs,0,qs,pr)+txt("t-ink",qd,-6,"QD","middle")+txt("t-seal",qs,-6,"QS","middle")+txt("t-seal",(lo+hi)/2,pr+(ceil?-6:5),ceil?"shortage":"surplus","middle");}
  g+='<circle class="dot0" cx="'+X(50)+'" cy="'+Y(50)+'" r="4"/>';
  $(el,".pc-svg").innerHTML=svg(g);
  $(el,".pc-out").textContent=!binding?((ceil?"Ceiling":"Floor")+" set at $"+pr+(ceil?" , above":" , below")+" the equilibrium price $50 → not binding (沒有約束力); the market still clears at P = 50, Q = 50."):
   ((ceil?"Ceiling":"Floor")+" $"+pr+(ceil?" below":" above")+" the equilibrium price $50 → binding (有約束力)\nQuantity demanded QD = "+f(qd)+", quantity supplied QS = "+f(qs)+"\n"+(ceil?"Shortage = QD − QS = "+f(qd-qs)+", and the quantity actually traded is only QS = "+f(qs)+" (less than equilibrium). Expect queues, black markets and lower quality.":"Surplus = QS − QD = "+f(qs-qd)+", and the quantity actually traded is only QD = "+f(qd)+" (less than equilibrium). In the minimum-wage example, surplus labor = unemployment.")+"\nThe farther the ceiling is below equilibrium, the larger the shortage; in the long run, with more elastic supply and demand, the shortage grows too.");
 }
 P.addEventListener("input",draw);ty.forEach(i=>i.addEventListener("change",()=>{P.value=ty[0].checked?35:65;draw();}));draw();
})();

/* tax wedge, surplus, DWL (eq at Q=50, P=50) */
function taxLab(el){
 const tS=$(el,".tx-t"),bS=$(el,".tx-b"),dS=$(el,".tx-d"),who=$$(el,"input[type=radio]");
 function draw(){
  const t=+tS.value,b=+bS.value/10,d=+dS.value/10;
  const a=50+50*b,c=50-50*d;
  const qt=Math.max(0,50-t/(b+d)),pb=a-b*qt,ps=pb-t;
  let g=axes("Q quantity","P price");
  g+=poly("cs",[[0,a],[0,pb],[qt,pb]]);
  g+=poly("ps",[[0,ps],[0,c],[qt,ps]]);
  if(t>0){g+=poly("rev",[[0,pb],[qt,pb],[qt,ps],[0,ps]])+poly("dwl",[[qt,pb],[50,50],[qt,ps]]);}
  g+=lin("line",a,-b)+lin("line2",c,d);
  if(t>0){const onB=who[0].checked;g+=onB?lin("line dash",a-t,-b):lin("line2 dash",c+t,d);
   g+=txt("t-ink",2,pb+2,"PB="+f(pb))+txt("t-ink",2,ps-5,"PS="+f(ps))+txt("t-ink",qt/2,(pb+ps)/2-1.5,"tax revenue","middle")+txt("t-seal",qt+(50-qt)*0.62,50,"DWL","start");}
  g+=txt("t-ink",qt/4,pb+(a-pb)/4,"CS","middle")+txt("t-ink",qt/4,ps-(ps-c)/2.2,"PS","middle");
  $(el,".tx-svg").innerHTML=svg(g);
  const cs=0.5*qt*(a-pb),psv=0.5*qt*(ps-c),rev=t*qt,dwl=0.5*t*(50-qt);
  const csq=0.5*50*(a-50),psq=0.5*50*(50-c);
  const sh=t>0?(pb-50)/t:d/(b+d);
  $(el,".tx-out").textContent=(t===0?"No tax: consumer surplus CS = "+f(csq,0)+", producer surplus PS = "+f(psq,0)+", total surplus = "+f(csq+psq,0)+" (the maximum).\nDrag \"tax\" to the right to see what happens.":
   "Tax per unit $"+t+", levied on "+(who[0].checked?"buyers (the demand curve shifts down)":"sellers (the supply curve shifts up)")+"\nQuantity 50 → "+f(qt)+"\nBuyers pay PB = "+f(pb)+" (pay "+f(pb-50)+" more), sellers keep PS = "+f(ps)+" (keep "+f(50-ps)+" less)\nBuyers bear "+Math.round(sh*100)+"%, sellers bear "+Math.round((1-sh)*100)+"% → "+(Math.abs(sh-0.5)<0.02?"same elasticity, split evenly":sh>0.5?"buyers are less elastic and bear more":"sellers are less elastic and bear more")+
   "\nCS = "+f(cs,0)+" (was "+f(csq,0)+"), PS = "+f(psv,0)+" (was "+f(psq,0)+")\nTax revenue = "+t+" × "+f(qt)+" = "+f(rev,0)+", deadweight loss DWL = ½ × "+t+" × "+f(50-qt)+" = "+f(dwl,0))+
   "\nTry: double the tax and the DWL becomes 4 times; switch the tax between buyers and sellers and the numbers are identical; flatten the two curves (more elastic) and the DWL grows.";
 }
 [tS,bS,dS].forEach(i=>i.addEventListener("input",draw));who.forEach(i=>i.addEventListener("change",draw));draw();
}
document.querySelectorAll(".w-tax").forEach(taxLab);

/* tariff: domestic D: P = 100 - Q, S: P = Q (no-trade eq 50, 50) */
(function(){const el=document.getElementById("w-tar");if(!el)return;
 const wS=$(el,".tr-w"),tS=$(el,".tr-t");
 function draw(){
  const pw=+wS.value,t=+tS.value;let g=axes("Q quantity","P price");let msg="";
  if(pw>=50){const qs=pw,qd=100-pw;
   g+=poly("cs",[[0,100],[0,pw],[qd,pw]])+poly("ps",[[0,pw],[0,0],[qs,pw]])+poly("gain",[[qd,pw],[50,50],[qs,pw]]);
   g+=lin("line",100,-1)+lin("line2",0,1)+line("ctrl",0,pw,100,pw)+txt("t-seal",99,pw+2.5,"World price $"+pw,"end")+line("gap",qd,pw,qs,pw);
   msg="World price $"+pw+" ≥ domestic price $50 → exporting country; the domestic price becomes $"+pw+"\nDomestic production "+qs+", domestic consumption "+qd+", exports "+(qs-qd)+"\nConsumer surplus "+f(0.5*qd*qd,0)+" (was 1,250, falls), producer surplus "+f(0.5*qs*qs,0)+" (was 1,250, rises)\nTotal surplus rises by "+f(0.5*(pw-50)*(qs-qd),0)+" (green triangle). A tariff only matters to an importing country; it does nothing here.";
  }else{const pd=Math.min(50,pw+t),qs=pd,qd=100-pd,qs0=pw,qd0=100-pw;
   g+=poly("cs",[[0,100],[0,pd],[qd,pd]])+poly("ps",[[0,pd],[0,0],[qs,pd]]);
   if(pd>pw)g+=poly("rev",[[qs,pd],[qd,pd],[qd,pw],[qs,pw]])+poly("dwl",[[qs0,pw],[qs,pd],[qs,pw]])+poly("dwl",[[qd,pd],[qd0,pw],[qd,pw]]);
   g+=poly("gain",[[qd,pd],[50,50],[qs,pd]]);
   g+=lin("line",100,-1)+lin("line2",0,1)+line("ctrl",0,pw,100,pw)+txt("t-ink",99,pw-5,"World price $"+pw,"end");
   if(t>0)g+=line("ctrl dash",0,pd,100,pd)+txt("t-seal",99,pd+2.5,"Tariff $"+f(pd),"end");
   const imp=qd-qs,rev=(pd-pw)*imp,dwl=0.5*(pd-pw)*(qs-qs0)+0.5*(pd-pw)*(qd0-qd);
   msg="World price $"+pw+" < domestic price $50 → importing country\n"+(t>0?"Tariff $"+t+": domestic price = "+pw+" + "+t+" = $"+f(pd)+(pw+t>=50?" (the tariff is so high that it equals no trade)":"")+"\n":"")+
    "Domestic production "+f(qs)+", domestic consumption "+f(qd)+", imports "+f(imp)+"\nConsumer surplus "+f(0.5*qd*qd,0)+", producer surplus "+f(0.5*qs*qs,0)+(t>0?", tariff revenue "+f(rev,0)+" (gray)\nDeadweight loss DWL = "+f(dwl,0)+" (two yellow triangles: overproduction on the left, under-consumption on the right)":"")+
    "\nCompared with no trade, total surplus rises by "+f(0.5*(50-pd)*(qd-qs),0)+" (green). "+(t>0?"The tariff shrinks the green area.":"");
  }
  $(el,".tr-svg").innerHTML=svg(g);$(el,".tr-out").textContent=msg;
 }
 [wS,tS].forEach(i=>i.addEventListener("input",draw));draw();
})();


/* ---------- v2 labs ---------- */
/* Ch1 marginal decision */
(function(){const el=document.getElementById("w-marg");if(!el)return;
 const [s,c,a,b]=[".mg-s",".mg-c",".mg-a",".mg-b"].map(k=>$(el,k));
 function draw(){const sv=+s.value||0,cv=+c.value||0,av=+a.value||0,bv=+b.value||0;const mb=av-bv;
  $(el,".mg-out").textContent="Sunk cost $"+f(sv,0)+": already spent and unrecoverable → left out of the calculation.\nMarginal benefit MB = value if done − value if not done = "+f(av,0)+" − "+f(bv,0)+" = $"+f(mb,0)+"\nMarginal cost MC = $"+f(cv,0)+"\n"+(mb>cv?"MB > MC → do it (gain $"+f(mb-cv,0)+")":mb<cv?"MB < MC → don't do it (lose $"+f(cv-mb,0)+")":"MB = MC → indifferent")+"\nThe most you would pay for this: $"+f(mb,0);}
 [s,c,a,b].forEach(i=>i.addEventListener("input",draw));
 $$(el,".mg-ex").forEach(btn=>btn.addEventListener("click",()=>{btn.dataset.v.split(",").forEach((v,k)=>[s,c,a,b][k].value=v);draw();}));draw();
})();

/* Ch2 circular flow */
(function(){const el=document.getElementById("w-cf");if(!el)return;
 const EV={a:["g","Milk","$1","Selena pays a grocery store $1 for milk"],b:["f","1 hour of labor","$8 wage","Stuart works an hour at a fast-food restaurant and earns $8"],c:["g","Haircut","$40","Shanna spends $40 on a haircut"],d:["f","Acme's capital (10% stake)","$20,000 profit","Salma owns 10% of Acme and earns $20,000"]};
 let cur="a";
 function draw(){const e=EV[cur],g=e[0]==="g";
  const box=(x,y,w,h,t,on)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="8" fill="'+(on?"var(--indigo-mid)":"var(--paper2)")+'" stroke="var(--ink)" stroke-width="1.4"/><text x="'+(x+w/2)+'" y="'+(y+h/2+5)+'" text-anchor="middle">'+t+'</text>';
  let s='<svg viewBox="0 0 380 280" role="img"><defs><marker id="cfa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--ink)"/></marker><marker id="cfm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--seal)"/></marker></defs>';
  s+=box(10,115,80,44,"Firms 廠商",true)+box(290,115,80,44,"Households",true)+box(120,12,140,44,"Goods &amp; services mkt",g)+box(120,222,140,44,"Factor markets",!g);
  if(g){s+='<path d="M90,130 L190,130 L190,58" stroke="var(--indigo)" stroke-width="2.5" fill="none" marker-end="url(#cfa)"/><path d="M262,34 L330,34 L330,113" stroke="var(--indigo)" stroke-width="2.5" fill="none" marker-end="url(#cfa)"/>';
   s+='<path d="M350,113 L350,20 L262,20" stroke="var(--seal)" stroke-width="2.5" stroke-dasharray="6 3" fill="none" marker-end="url(#cfm)"/><path d="M118,20 L30,20 L30,113" stroke="var(--seal)" stroke-width="2.5" stroke-dasharray="6 3" fill="none" marker-end="url(#cfm)"/>';
   s+='<text x="195" y="100" class="t-ink">'+e[1]+' →</text><text x="190" y="85" text-anchor="middle" class="t-seal">← '+e[2]+'</text>';}
  else{s+='<path d="M330,161 L330,244 L262,244" stroke="var(--indigo)" stroke-width="2.5" fill="none" marker-end="url(#cfa)"/><path d="M118,244 L50,244 L50,161" stroke="var(--indigo)" stroke-width="2.5" fill="none" marker-end="url(#cfa)"/>';
   s+='<path d="M30,161 L30,262 L118,262" stroke="var(--seal)" stroke-width="2.5" stroke-dasharray="6 3" fill="none" marker-end="url(#cfm)"/><path d="M262,262 L350,262 L350,161" stroke="var(--seal)" stroke-width="2.5" stroke-dasharray="6 3" fill="none" marker-end="url(#cfm)"/>';
   s+='<text x="190" y="190" text-anchor="middle" class="t-ink">← '+e[1]+'</text><text x="190" y="208" text-anchor="middle" class="t-seal">'+e[2]+' →</text>';}
  $(el,".cf-svg").innerHTML=s+'</svg>';
  $(el,".cf-out").textContent=e[3]+"\nMarket: "+(g?"goods and services (households are buyers, firms are sellers)":"factors of production (households are sellers, firms are buyers)")+"\nReal flow (blue): "+e[1]+(g?": firm → household":": household → firm")+"\nMoney (red dashed): "+e[2]+(g?": household → firm (household spending = firm revenue)":": firm → household (firm payment = household income)");
  $$(el,".cf-ev").forEach(b=>b.classList.toggle("primary",b.dataset.e===cur));}
 $$(el,".cf-ev").forEach(b=>b.addEventListener("click",()=>{cur=b.dataset.e;draw();}));draw();
})();

/* Ch2 homework: Larry, Moe, Curly */
(function(){const el=document.getElementById("w-lmc");if(!el)return;
 const r=[".lm-l",".lm-m",".lm-c"].map(k=>$(el,k));const PR=[[1,1],[1,2],[2,1]];
 const XX=x=>L+(R-L)*x/45,YY=y=>B-(B-T)*y/45;
 function draw(){const h=r.map(i=>+i.value);let lawn=0,car=0;h.forEach((v,k)=>{lawn+=v*PR[k][0];car+=(10-v)*PR[k][1];});
  const ppf=[[0,40],[20,30],[30,20],[40,0]];const maxCar=lawn<=20?40-lawn/2:lawn<=30?30-(lawn-20):20-2*(lawn-30);
  let g=axes("Mowing (lawns)","Car washing (cars)")+'<polyline class="line" points="'+ppf.map(p=>XX(p[0]).toFixed(1)+","+YY(p[1]).toFixed(1)).join(" ")+'"/>';
  ppf.forEach(p=>g+='<circle class="dot0" cx="'+XX(p[0])+'" cy="'+YY(p[1])+'" r="3"/>');
  g+='<circle class="dotp" cx="'+XX(lawn)+'" cy="'+YY(car)+'" r="6"/><text class="t-ink" x="'+(XX(lawn)+8)+'" y="'+(YY(car)-8)+'">('+lawn+', '+car+')</text>';
  [10,20,30,40].forEach(v=>{g+='<text x="'+XX(v)+'" y="'+(B+14)+'" text-anchor="middle" font-size="11">'+v+'</text><text x="'+(L-4)+'" y="'+(YY(v)+4)+'" text-anchor="end" font-size="11">'+v+'</text>';});
  $(el,".lm-svg").innerHTML=svg(g);
  const eff=Math.abs(maxCar-car)<1e-9;
  $(el,".lm-out").textContent="Larry: "+h[0]+" lawns, "+(10-h[0])+" cars; Moe: "+h[1]+" lawns, "+(10-h[1])*2+" cars; Curly: "+h[2]*2+" lawns, "+(10-h[2])+" cars\nTotal: "+lawn+" lawns, "+car+" cars\n"+(eff?"On the PPF → efficient.":"Inside the PPF → inefficient: for the same "+lawn+" lawns, up to "+maxCar+" cars could be washed ("+(maxCar-car)+" more).")+"\nOpportunity cost (cars per lawn): Curly 0.5, Larry 1, Moe 2 → to mow, send Curly first, then Larry, then Moe, so the PPF bows outward.";}
 r.forEach(i=>i.addEventListener("input",draw));
 $$(el,".lm-ex").forEach(b=>b.addEventListener("click",()=>{b.dataset.v.split(",").forEach((v,k)=>{r[k].value=v;r[k].dispatchEvent(new Event("input"));});draw();}));draw();
})();

/* Ch4 latte market from the slides */
(function(){const el=document.getElementById("w-lat");if(!el)return;
 const P=$(el,".la-p");const XX=q=>L+(R-L)*q/35,YY=p=>B-(B-T)*p/7;
 function draw(){const p=+P.value;const sam=16-2*p,dean=8-p,qd=sam+dean,sb=3*p,pe=2*p,qs=sb+pe;
  let g=axes("Q cups","P");
  g+='<line class="line" x1="'+XX(24)+'" y1="'+YY(0)+'" x2="'+XX(6)+'" y2="'+YY(6)+'"/><line class="line2" x1="'+XX(0)+'" y1="'+YY(0)+'" x2="'+XX(30)+'" y2="'+YY(6)+'"/>';
  g+='<text class="t-ink" x="'+XX(6)+'" y="'+(YY(6)-6)+'">D</text><text class="t-seal" x="'+XX(30)+'" y="'+(YY(6)-6)+'">S</text>';
  g+='<line class="ctrl" x1="'+L+'" y1="'+YY(p)+'" x2="'+R+'" y2="'+YY(p)+'"/>';
  if(qd!==qs)g+='<line class="gap" x1="'+XX(Math.min(qd,qs))+'" y1="'+YY(p)+'" x2="'+XX(Math.max(qd,qs))+'" y2="'+YY(p)+'"/>';
  g+='<circle class="dot0" cx="'+XX(15)+'" cy="'+YY(3)+'" r="4"/>';
  [0,1,2,3,4,5,6].forEach(v=>g+='<text x="'+(L-4)+'" y="'+(YY(v)+4)+'" text-anchor="end" font-size="11">$'+v+'</text>');
  [5,10,15,20,25,30].forEach(v=>g+='<text x="'+XX(v)+'" y="'+(B+14)+'" text-anchor="middle" font-size="11">'+v+'</text>');
  $(el,".la-svg").innerHTML=svg(g);
  $(el,".la-out").textContent="P = $"+f(p,2)+"\nQuantity demanded QD = Sam "+f(sam)+" + Dean "+f(dean)+" = "+f(qd)+"\nQuantity supplied QS = Starbucks "+f(sb)+" + Peet's "+f(pe)+" = "+f(qs)+"\n"+(qd===qs?"QD = QS → equilibrium! Equilibrium price $3, equilibrium quantity 15 cups.":qs>qd?"QS > QD → surplus (過剩) "+f(qs-qd)+" cups → sellers cut prices, moving the price toward $3.":"QD > QS → shortage (短缺) "+f(qd-qs)+" cups → the price rises toward $3.");}
 P.addEventListener("input",draw);draw();
})();


/* Ch5 elasticity decides who changes more */
(function(){const el=document.getElementById("w-es");if(!el)return;
 const K=$(el,".es-k"),wr=$$(el,"input[name=es-w]");
 function draw(){const k=+K.value/10,dem=wr[0].checked;let g=axes("Q","P");
  let db,sb,dd=0,ds=0;if(dem){db=0.7;sb=k;dd=15;}else{db=k;sb=0.7;ds=-15;}
  const q2=50+(dd+ds)/(db+sb),p2=50+dd-db*(q2-50);
  g+=lin("line",50+50*db,-db)+lin("line2",50-50*sb,sb);
  if(dd)g+=lin("line dash",50+50*db+dd,-db);if(ds)g+=lin("line2 dash",50-50*sb-ds,sb);
  g+=line("gl",0,p2,q2,p2)+line("gl",q2,0,q2,p2)+'<circle class="dot0" cx="'+X(50)+'" cy="'+Y(50)+'" r="4"/><circle class="dotp" cx="'+X(q2)+'" cy="'+Y(p2)+'" r="5"/>';
  $(el,".es-svg").innerHTML=svg(g);
  const dp=(p2-50)/50*100,dq=(q2-50)/50*100;
  $(el,".es-out").textContent=(dem?"Demand increases (D shifts up 15); supply slope = "+f(k,1)+(k>1?" (steep → inelastic)":" (flat → elastic)"):"Supply decreases (S shifts up 15); demand slope = "+f(k,1)+(k>1?" (steep → inelastic)":" (flat → elastic)"))+"\nPrice 50 → "+f(p2)+" ("+f(dp)+"%), quantity 50 → "+f(q2)+" ("+f(dq)+"%)\nTotal revenue TR = P×Q: 2,500 → "+f(p2*q2,0)+"\n"+(dem?(k>1?"Inelastic supply: an increase in demand mainly pushes up the price (beachfront property).":"Elastic supply: an increase in demand mainly raises the quantity (new cars)."):(k>1?"Inelastic demand: a supply cut sharply raises the price and total revenue rises (OPEC in the short run).":"Elastic demand: the price rises only a little and the quantity falls a lot (OPEC in the long run)."));}
 K.addEventListener("input",draw);wr.forEach(r=>r.addEventListener("change",draw));
 $$(el,".es-ex").forEach(b=>b.addEventListener("click",()=>{const[v,w]=b.dataset.v.split(",");K.value=v;wr[+w].checked=true;K.dispatchEvent(new Event("input"));draw();}));draw();
})();

/* Ch7 consumer and producer surplus on the shoe market: D P=60-2Q, S P=15+Q */
(function(){const el=document.getElementById("w-sur");if(!el)return;
 const P=$(el,".su-p");const XX=q=>L+(R-L)*q/32,YY=p=>B-(B-T)*p/65;const pp=(a)=>a.map(v=>XX(v[0]).toFixed(1)+","+YY(v[1]).toFixed(1)).join(" ");
 function draw(){const p=+P.value,qd=(60-p)/2,qs=p-15,q=Math.max(0,Math.min(qd,qs));
  const wtp=60-2*q,mc=15+q;
  let g=axes("Q pairs","P");
  g+='<polygon class="cs" points="'+pp([[0,60],[0,p],[q,p],[q,wtp]])+'"/><polygon class="ps" points="'+pp([[0,p],[0,15],[q,mc],[q,p]])+'"/>';
  if(Math.abs(q-15)>0.01)g+='<polygon class="dwl" points="'+pp([[q,wtp],[15,30],[q,mc]])+'"/>';
  g+='<line class="line" x1="'+XX(0)+'" y1="'+YY(60)+'" x2="'+XX(30)+'" y2="'+YY(0)+'"/><line class="line2" x1="'+XX(0)+'" y1="'+YY(15)+'" x2="'+XX(32)+'" y2="'+YY(47)+'"/>';
  g+='<line class="ctrl" x1="'+L+'" y1="'+YY(p)+'" x2="'+R+'" y2="'+YY(p)+'"/><circle class="dot0" cx="'+XX(15)+'" cy="'+YY(30)+'" r="4"/>';
  [10,20,30,40,50,60].forEach(v=>g+='<text x="'+(L-4)+'" y="'+(YY(v)+4)+'" text-anchor="end" font-size="11">'+v+'</text>');[5,10,15,20,25,30].forEach(v=>g+='<text x="'+XX(v)+'" y="'+(B+14)+'" text-anchor="middle" font-size="11">'+v+'</text>');
  $(el,".su-svg").innerHTML=svg(g);
  const cs=q*(60-p)-q*q,ps=q*(p-15)-q*q/2,ts=cs+ps;
  $(el,".su-out").textContent="P = $"+p+": QD = "+f(qd)+", QS = "+f(qs)+" → quantity traded Q = "+f(q)+"\nCS (blue) = "+f(cs,1)+", PS (red) = "+f(ps,1)+", total surplus = "+f(ts,1)+" (maximum 337.5)\n"+(Math.abs(p-30)<0.01?"Equilibrium: total surplus is maximized → efficient. CS = ½×15×30 = 225, PS = ½×15×15 = 112.5":"The price is not the equilibrium (like a price control) → the quantity traded is below 15, and yellow = the lost total surplus "+f(337.5-ts,1)+"。"+(p>30?"The price is high, so CS shrinks and PS may rise at first.":"The price is low, so PS shrinks and CS may rise at first."));}
 P.addEventListener("input",draw);draw();
})();

/* Ch8 Laffer: Qs=2P, Qd=300-(P+T) */
(function(){const el=document.getElementById("w-laf");if(!el)return;
 const Tt=$(el,".lf-t");const XX=t=>L+(R-L)*t/300,YY=v=>B-(B-T)*v/31000;
 function draw(){const t=+Tt.value,q=200-2*t/3,rev=t*q,dwl=t*t/3;
  let g=axes("Tax T","$");let r=[],d=[];for(let x=0;x<=300;x+=5){r.push(XX(x).toFixed(1)+","+YY(x*(200-2*x/3)).toFixed(1));d.push(XX(x).toFixed(1)+","+YY(x*x/3).toFixed(1));}
  g+='<polyline class="line" points="'+r.join(" ")+'"/><polyline class="line2" points="'+d.join(" ")+'"/>';
  g+='<line class="gl" x1="'+XX(t)+'" y1="'+B+'" x2="'+XX(t)+'" y2="'+T+'"/><circle class="dotp" cx="'+XX(t)+'" cy="'+YY(rev)+'" r="5"/><circle class="dot0" cx="'+XX(t)+'" cy="'+YY(dwl)+'" r="4"/>';
  g+='<text class="t-ink" x="'+XX(150)+'" y="'+(YY(15000)-8)+'" text-anchor="middle">tax revenue (稅收)</text><text class="t-seal" x="'+XX(270)+'" y="'+(YY(24300)-8)+'" text-anchor="middle">DWL</text>';
  [100,200,300].forEach(v=>g+='<text x="'+XX(v)+'" y="'+(B+14)+'" text-anchor="middle" font-size="11">'+v+'</text>');[10000,20000,30000].forEach(v=>g+='<text x="'+(L-4)+'" y="'+(YY(v)+4)+'" text-anchor="end" font-size="11">'+v/1000+'k</text>');
  $(el,".lf-svg").innerHTML=svg(g);
  $(el,".lf-out").textContent="T = $"+t+": Q = 200 − 2T/3 = "+f(q)+", buyers pay "+f(100+2*t/3)+", sellers keep "+f(100-t/3)+"\nTax revenue R = T × Q = "+f(rev,0)+"\nDWL = T²/3 = "+f(dwl,0)+"\n"+(t<150?"On the left side of the Laffer curve (拉弗曲線): raising the tax raises revenue.":t===150?"T = 150: revenue is at its maximum (15,000).":"On the right side of the Laffer curve: cutting the tax actually collects more revenue, and the DWL is smaller too."+(t===200?" (homework e: $200 is a bad policy)":""));}
 Tt.addEventListener("input",draw);draw();
})();

/* slider value labels */
document.querySelectorAll(".ilab input[type=range]").forEach(r=>{const b=r.parentElement.querySelector("b");if(!b)return;const u=()=>{b.textContent=(r.dataset.pre||"")+(r.dataset.div?(r.value/r.dataset.div):r.value)+(r.dataset.suf||"");};r.addEventListener("input",u);u();});
})();

/* ---------- final-exam interactive figures (tools/src/econ_final_widgets.js) ---------- */
(function(){
const $=(r,s)=>r.querySelector(s),$$=(r,s)=>[...r.querySelectorAll(s)];
const f=(x,d=1)=>(Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d});
const W=380,H=292,L=46,B=240,R=360,T=18;
const X=q=>L+(R-L)*q/100,Y=p=>B-(B-T)*p/100;
const line=(cls,q1,p1,q2,p2)=>'<line class="'+cls+'" x1="'+X(q1).toFixed(1)+'" y1="'+Y(p1).toFixed(1)+'" x2="'+X(q2).toFixed(1)+'" y2="'+Y(p2).toFixed(1)+'"/>';
const txt=(cls,q,p,s,a)=>'<text class="'+cls+'" x="'+X(q).toFixed(1)+'" y="'+Y(p).toFixed(1)+'"'+(a?' text-anchor="'+a+'"':'')+'>'+s+'</text>';
const axes=(xl,yl)=>'<line class="ax" x1="'+L+'" y1="'+B+'" x2="'+R+'" y2="'+B+'"/><line class="ax" x1="'+L+'" y1="'+B+'" x2="'+L+'" y2="'+T+'"/><text x="'+R+'" y="'+(B+38)+'" text-anchor="end">'+xl+'</text><text x="'+(L+6)+'" y="'+(T+4)+'">'+yl+'</text>';

/* Ch28 labor force statistics: three groups, rates, and what each event does to them */
(function(){const el=document.getElementById("w-lf");if(!el)return;
 const [E,U,N]=[".lf-e",".lf-u",".lf-n"].map(k=>$(el,k));
 const BASE=[151.1,7.8,94.5];
 const EV={lose:[-1,1,0,"Someone loses a job and starts looking: employed → unemployed. The u-rate rises and it shows the market getting worse."],
  disc:[0,-1,1,"A discouraged worker stops looking: unemployed → not in the labor force. The u-rate FALLS even though nothing got better."],
  part:[0,0,0,"A full-time worker is cut to part time: still employed. Nothing changes, so the u-rate misses it."],
  find:[1,-1,0,"An unemployed person finds a job: unemployed → employed. The u-rate falls; the participation rate is unchanged."],
  quit:[-1,0,1,"Someone quits to stay home: employed → not in the labor force. The u-rate rises (smaller labor force) and participation falls."],
  adult:[0,1,0,"A new adult starts looking: joins as unemployed. Both the u-rate and the participation rate rise."]};
 let prev=null,note="";
 function rates(){const e=Math.max(0,+E.value||0),u=Math.max(0,+U.value||0),n=Math.max(0,+N.value||0);const lf=e+u,pop=lf+n;return {e,u,n,lf,pop,ur:lf?100*u/lf:0,pr:pop?100*lf/pop:0};}
 function draw(){
  const r=rates(),tot=r.pop||1,w=300,x0=40;
  const seg=(v,cls,lab,x)=>{const ww=w*v/tot;return '<rect class="'+cls+'" x="'+x.toFixed(1)+'" y="70" width="'+Math.max(0,ww).toFixed(1)+'" height="46"/>'+(ww>34?'<text x="'+(x+ww/2).toFixed(1)+'" y="98" text-anchor="middle">'+lab+'</text>':'');};
  let x=x0,g='<svg viewBox="0 0 380 190" role="img">';
  g+='<text x="'+x0+'" y="56">Adult population '+f(r.pop)+' million</text>';
  g+=seg(r.e,"cs","E",x);x+=w*r.e/tot;
  g+=seg(r.u,"dwl","U",x);x+=w*r.u/tot;
  g+=seg(r.n,"rev","NILF",x);
  const lfx=x0+w*r.lf/tot;
  g+='<line class="gl" x1="'+x0+'" y1="128" x2="'+lfx.toFixed(1)+'" y2="128"/><text x="'+((x0+lfx)/2).toFixed(1)+'" y="146" text-anchor="middle">labor force '+f(r.lf)+'</text>';
  g+='<text x="'+x0+'" y="176">u-rate '+f(r.ur)+'%   ·   participation '+f(r.pr)+'%</text></svg>';
  $(el,".lf-svg").innerHTML=g;
  const ar=(v,o)=>o==null?"":Math.abs(v-o)<0.005?" (unchanged)":v>o?" (↑ from "+f(o,2)+"%)":" (↓ from "+f(o,2)+"%)";
  $(el,".lf-out").textContent=(note?note+"\n":"")+"Labor force = "+f(r.e)+" + "+f(r.u)+" = "+f(r.lf)+" million\nU-rate = 100 × "+f(r.u)+" ÷ "+f(r.lf)+" = "+f(r.ur,2)+"%"+ar(r.ur,prev&&prev.ur)+"\nParticipation rate = 100 × "+f(r.lf)+" ÷ "+f(r.pop)+" = "+f(r.pr,2)+"%"+ar(r.pr,prev&&prev.pr)+"\nEach event button moves 1 million people.";
 }
 [E,U,N].forEach(i=>i.addEventListener("input",()=>{prev=null;note="";draw();}));
 $$(el,".lf-ev").forEach(b=>b.addEventListener("click",()=>{const k=b.dataset.e;prev=rates();
  if(k==="reset"){[E,U,N].forEach((i,j)=>i.value=BASE[j]);prev=null;note="";draw();return;}
  const e=EV[k];[E,U,N].forEach((i,j)=>i.value=Math.max(0,Math.round(((+i.value||0)+e[j])*10)/10));note=e[3];draw();}));
 draw();
})();

/* Ch28 a wage above equilibrium: D: W = 100 − L, S: W = L (equilibrium 50, 50) */
(function(){const el=document.getElementById("w-wage");if(!el)return;
 const w=$(el,".wg-w"),why=$$(el,"input[name=wgwhy]");
 const WHY={min:"Minimum-wage law: binding only for the least skilled, so it explains only a small part of unemployment.",
  union:"Union: insiders keep the higher wage; outsiders who lose their jobs may move to non-union markets, raising labor supply and lowering wages there.",
  eff:"Efficiency wage: the firm chooses to pay more, for worker health, lower turnover, better applicants or more effort (less shirking)."};
 function draw(){
  const wv=+w.value,k=(why.find(i=>i.checked)||why[0]).value,above=wv>50;
  const ld=100-wv,ls=wv;
  let g=axes("L labor","W wage")+line("line",0,100,100,0)+line("line2",0,0,100,100)+txt("t-ink",96,8,"D","middle")+txt("t-seal",96,92,"S","middle");
  g+=line("gl",0,50,50,50)+line("gl",50,0,50,50)+'<circle class="dot0" cx="'+X(50)+'" cy="'+Y(50)+'" r="4"/>';
  g+=line(above?"ctrl":"ctrl dash",0,wv,100,wv)+txt(above?"t-seal":"t-ink",99,wv+2.5,"W = $"+wv,"end");
  if(above)g+=line("gl",ld,0,ld,wv)+line("gl",ls,0,ls,wv)+line("gap",ld,wv,ls,wv)+txt("t-ink",ld,-6,"LD","middle")+txt("t-seal",ls,-6,"LS","middle")+txt("t-seal",(ld+ls)/2,wv+5,"unemployment","middle");
  $(el,".wg-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".wg-out").textContent=!above?"Wage $"+wv+" is not above the equilibrium wage $50, so it does not bind: the market clears at W = 50, L = 50 and there is no structural unemployment. (Frictional unemployment can still exist.)":
   "Wage $"+wv+" is above the equilibrium wage $50\nLabor demanded LD = "+ld+", labor supplied LS = "+ls+"\nStructural unemployment = LS − LD = "+(ls-ld)+" (workers who want a job at this wage but can't find one)\nEmployment falls from 50 to "+ld+".\n"+WHY[k];
 }
 w.addEventListener("input",draw);why.forEach(i=>i.addEventListener("change",draw));draw();
})();

/* Ch12 tax bill: 2014 federal brackets + payroll 15.3% + state 4%, or a $4,000 lump-sum tax */
(function(){const el=document.getElementById("w-tax");if(!el)return;
 const inc=$(el,".tx-i"),pay=$(el,".tx-p"),st=$(el,".tx-s"),ls=$(el,".tx-l");
 const BR=[[0,9075,.10],[9075,36900,.15],[36900,89350,.25],[89350,186350,.28],[186350,405100,.33],[405100,406750,.35],[406750,1e12,.396]];
 const m=x=>"$"+(Math.round(x*100)/100).toLocaleString("en-US",{maximumFractionDigits:2});
 function fed(y){let t=0,parts=[];BR.forEach(([a,b,r])=>{if(y>a){const amt=Math.min(y,b)-a;t+=amt*r;parts.push([a,Math.min(y,b),r,amt*r]);}});return {t,parts};}
 function draw(){
  const y=+inc.value,lump=ls.checked;
  pay.disabled=st.disabled=lump;
  let g='<svg viewBox="0 0 380 210" role="img">';
  const x0=40,w=320,sc=v=>x0+w*Math.min(v,200000)/200000;
  g+='<line class="ax" x1="'+x0+'" y1="150" x2="'+(x0+w)+'" y2="150"/>';
  [0,50000,100000,150000,200000].forEach(v=>{g+='<text x="'+sc(v)+'" y="166" text-anchor="middle">'+(v/1000)+'k</text>';});
  let out;
  if(lump){
   g+='<rect class="bar2" x="'+x0+'" y="96" width="'+(sc(Math.min(4000,y||4000))-x0).toFixed(1)+'" height="40"/><text x="'+x0+'" y="88">lump-sum $4,000 whatever the income</text>';
   g+='<line class="ctrl" x1="'+sc(y)+'" y1="40" x2="'+sc(y)+'" y2="150"/><text class="t-seal" x="'+sc(y)+'" y="34" text-anchor="middle">income '+m(y)+'</text>';
   const av=y?4000/y*100:0;
   g+='<text x="'+x0+'" y="196">average '+(y?f(av,1)+"%":"–")+'   ·   marginal 0%</text>';
   out="Lump-sum tax = $4,000 at every income\nAverage tax rate = 4,000 ÷ "+y.toLocaleString("en-US")+" = "+(y?f(av,2)+"%":"undefined")+"\nMarginal tax rate = 0%: earning one more dollar adds no tax, so it does not distort work or saving (no deadweight loss).\nBut relative to income the poor pay much more: it is regressive.";
  }else{
   const F=fed(y);
   F.parts.forEach(([a,b,r],i)=>{const h=20+r*220;g+='<rect class="'+(i%2?"bar2":"bar")+'" x="'+sc(a).toFixed(1)+'" y="'+(150-h).toFixed(1)+'" width="'+Math.max(0,sc(b)-sc(a)).toFixed(1)+'" height="'+h.toFixed(1)+'"/>';if(sc(b)-sc(a)>22)g+='<text x="'+((sc(a)+sc(b))/2).toFixed(1)+'" y="'+(144-h).toFixed(1)+'" text-anchor="middle">'+Math.round(r*1000)/10+'%</text>';});
   g+='<line class="ctrl" x1="'+sc(y)+'" y1="20" x2="'+sc(y)+'" y2="150"/><text class="t-seal" x="'+Math.min(sc(y),330)+'" y="16" text-anchor="middle">income '+m(y)+'</text>';
   const P=pay.checked?y*.153:0,S=st.checked?y*.04:0,T=F.t+P+S;
   const top=F.parts.length?F.parts[F.parts.length-1][2]:.10;
   const mr=top+(pay.checked?.153:0)+(st.checked?.04:0);
   g+='<text x="'+x0+'" y="196">average '+(y?f(100*T/y,1)+"%":"–")+'   ·   marginal '+f(100*mr,1)+'%</text>';
   out="Federal income tax = "+(F.parts.map(([a,b,r,t])=>(b-a).toLocaleString("en-US")+" × "+Math.round(r*1000)/10+"%").join(" + ")||"0")+" = "+m(F.t)+
    (pay.checked?"\nPayroll tax = "+y.toLocaleString("en-US")+" × 15.3% = "+m(P):"")+(st.checked?"\nState tax = "+y.toLocaleString("en-US")+" × 4% = "+m(S):"")+
    "\nTotal tax = "+m(T)+"\nAverage tax rate = total tax ÷ income = "+(y?f(100*T/y,2)+"%":"undefined")+"\nMarginal tax rate = rate on the next dollar = "+[Math.round(top*1000)/10+"%"].concat(pay.checked?["15.3%"]:[]).concat(st.checked?["4%"]:[]).join(" + ")+" = "+f(100*mr,1)+"%";
  }
  $(el,".tx-svg").innerHTML=g+'</svg>';$(el,".tx-out").textContent=out;
 }
 [inc,pay,st,ls].forEach(i=>i.addEventListener("input",draw));[pay,st,ls].forEach(i=>i.addEventListener("change",draw));draw();
})();

/* Ch12 deadweight loss with a few buyers (pizza p14, fencing HW #3) */
(function(){const el=document.getElementById("w-dwl3");if(!el)return;
 const vi=$(el,".dw-v"),pi=$(el,".dw-p"),ti=$(el,".dw-t");
 function draw(){
  const v=vi.value.split(/[ ,;]+/).map(Number).filter(x=>x>0).sort((a,b)=>b-a).slice(0,8),p=Math.max(0,+pi.value||0),t=+ti.value,p2=p+t;
  const n=v.length||1,mx=Math.max(p2+2,...v,1)*1.15;
  const bx=i=>L+(R-L)*i/n,by=y=>B-(B-T)*y/mx;
  let g=axes("buyers","$");
  v.forEach((x,i)=>{const buy0=x>=p,buy1=x>=p2;
   if(buy0&&buy1){g+='<rect class="cs" x="'+bx(i)+'" y="'+by(x)+'" width="'+(bx(1)-bx(0)-2)+'" height="'+(by(p2)-by(x))+'"/>';if(t)g+='<rect class="rev" x="'+bx(i)+'" y="'+by(p2)+'" width="'+(bx(1)-bx(0)-2)+'" height="'+(by(p)-by(p2))+'"/>';}
   else if(buy0)g+='<rect class="dwl" x="'+bx(i)+'" y="'+by(x)+'" width="'+(bx(1)-bx(0)-2)+'" height="'+(by(p)-by(x))+'"/>';
   g+='<line class="line" x1="'+bx(i)+'" y1="'+by(x)+'" x2="'+bx(i+1)+'" y2="'+by(x)+'"/><text x="'+((bx(i)+bx(i+1))/2)+'" y="'+(by(x)-4)+'" text-anchor="middle">$'+x+'</text>';});
  g+='<line class="line2" x1="'+L+'" y1="'+by(p)+'" x2="'+R+'" y2="'+by(p)+'"/><text class="t-seal" x="'+(L-4)+'" y="'+(by(p)+4)+'" text-anchor="end">'+p+'</text>';
  if(t)g+='<line class="ctrl" x1="'+L+'" y1="'+by(p2)+'" x2="'+R+'" y2="'+by(p2)+'"/><text class="t-brass" x="'+(L-4)+'" y="'+(by(p2)+4)+'" text-anchor="end">'+p2+'</text>';
  $(el,".dw-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const cs0=v.filter(x=>x>=p).reduce((s,x)=>s+x-p,0),k=v.filter(x=>x>=p2).length,cs1=v.filter(x=>x>=p2).reduce((s,x)=>s+x-p2,0),rev=k*t;
  const out=v.filter(x=>x>=p&&x<p2);
  $(el,".dw-out").textContent="Before the tax (price $"+p+"): consumer surplus = "+(v.filter(x=>x>=p).map(x=>(x-p)).join(" + ")||"0")+" = $"+cs0+
   "\nAfter the tax (price $"+p2+"): "+k+" buyer(s) still buy; surplus = "+(v.filter(x=>x>=p2).map(x=>(x-p2)).join(" + ")||"0")+" = $"+cs1+
   "\nConsumer surplus falls by $"+(cs0-cs1)+"; tax revenue = "+k+" × $"+t+" = $"+rev+
   "\nDeadweight loss = "+(cs0-cs1)+" − "+rev+" = $"+(cs0-cs1-rev)+(out.length?" (the surplus of the buyer(s) valued at $"+out.join(", $")+" who stop buying)":" (nobody stops buying, so no deadweight loss)");
 }
 [vi,pi,ti].forEach(i=>i.addEventListener("input",draw));
 $$(el,".dw-ex").forEach(b=>b.addEventListener("click",()=>{vi.value=b.dataset.v;pi.value=b.dataset.p;ti.value=b.dataset.t;ti.dispatchEvent(new Event("input",{bubbles:true}));draw();}));
 draw();
})();

/* Ch22 pairwise majority voting: every agenda and its winner */
(function(){const el=document.getElementById("w-vote");if(!el)return;
 const setS=$(el,".vt-set"),ordS=$(el,".vt-ord");
 const SETS={abc:{items:["A","B","C"],types:[[35,["A","B","C"]],[45,["B","C","A"]],[20,["C","A","B"]]],def:"B,C,A"},
  town:{items:["police","taxes","arts","streetlights"],types:[[14,["taxes","police","streetlights","arts"]],[40,["streetlights","arts","taxes","police"]],[28,["arts","taxes","police","streetlights"]],[18,["police","arts","streetlights","taxes"]]],def:"police,taxes,arts,streetlights"}};
 const perms=a=>a.length<2?[a]:a.flatMap((x,i)=>perms(a.slice(0,i).concat(a.slice(i+1))).map(p=>[x].concat(p)));
 function vote(S,a,b){let va=0;S.types.forEach(([w,r])=>{if(r.indexOf(a)<r.indexOf(b))va+=w;});return [va,100-va];}
 function run(S,ord){let cur=ord[0],rounds=[];for(let i=1;i<ord.length;i++){const [x,y]=vote(S,cur,ord[i]);const win=x>=y?cur:ord[i];rounds.push([cur,ord[i],x,y,win]);cur=win;}return {w:cur,rounds};}
 function fill(){const S=SETS[setS.value];const ps=perms(S.items);
  ordS.innerHTML=ps.map(p=>{const v=p.join(",");return '<option value="'+v+'"'+(v===S.def?" selected":"")+'>'+p[0]+" vs "+p[1]+(p.slice(2).length?", then "+p.slice(2).join(", then "):"")+' → '+run(S,p).w+'</option>';}).join("");draw();}
 function draw(){const S=SETS[setS.value],ord=ordS.value.split(","),R=run(S,ord);
  const n=R.rounds.length,cw=340/n;let g='<svg viewBox="0 0 380 '+(60+n*0)+'" role="img">';
  g='<svg viewBox="0 0 380 150" role="img">';
  R.rounds.forEach(([a,b,x,y,w],i)=>{const cx=20+i*cw;
   g+='<rect class="'+(w===a?"bar":"bar2")+'" x="'+cx+'" y="'+(110-x)+'" width="'+(cw/2-8)+'" height="'+x+'"/><rect class="'+(w===b?"bar":"bar2")+'" x="'+(cx+cw/2-4)+'" y="'+(110-y)+'" width="'+(cw/2-8)+'" height="'+y+'"/>';
   g+='<text x="'+(cx+cw/4-4)+'" y="'+(104-x)+'" text-anchor="middle">'+x+'%</text><text x="'+(cx+3*cw/4-8)+'" y="'+(104-y)+'" text-anchor="middle">'+y+'%</text>';
   g+='<text x="'+(cx+cw/4-4)+'" y="124" text-anchor="middle">'+a+'</text><text x="'+(cx+3*cw/4-8)+'" y="124" text-anchor="middle">'+b+'</text><text class="t-seal" x="'+(cx+cw/2-6)+'" y="142" text-anchor="middle">round '+(i+1)+': '+w+'</text>';});
  $(el,".vt-svg").innerHTML=g+'</svg>';
  const ws={};perms(S.items).forEach(p=>{const w=run(S,p).w;ws[w]=(ws[w]||0)+1;});
  $(el,".vt-out").textContent=R.rounds.map(([a,b,x,y,w],i)=>"Round "+(i+1)+": "+a+" "+x+"% vs "+b+" "+y+"% → "+w).join("\n")+"\nWinner of this agenda: "+R.w+
   "\nOver all "+perms(S.items).length+" agendas the winner is: "+Object.keys(ws).map(k=>k+" ("+ws[k]+")").join(", ")+(Object.keys(ws).length>1?"\nDifferent orders give different winners: the Condorcet paradox.":"");}
 setS.addEventListener("change",fill);ordS.addEventListener("change",draw);fill();
})();

/* Ch22 median voter: two budget proposals, each voter picks the closer one */
(function(){const el=document.getElementById("w-med");if(!el)return;
 const A=$(el,".md-a"),Bp=$(el,".md-b");
 const D=[[20,5],[30,10],[40,20],[50,25],[60,20],[70,10],[80,10]];
 function draw(){const a=+A.value,b=+Bp.value;let va=0,vb=0,tie=0;
  let g='<svg viewBox="0 0 380 200" role="img"><line class="ax" x1="30" y1="160" x2="370" y2="160"/>';
  D.forEach(([x,p],i)=>{const da=Math.abs(x-a),db=Math.abs(x-b);const who=da<db?"a":db<da?"b":"t";if(who==="a")va+=p;else if(who==="b")vb+=p;else tie+=p;
   const bx=40+i*46,h=p*4.4;g+='<rect class="'+(who==="a"?"bar":who==="b"?"bar2":"soft")+'" x="'+bx+'" y="'+(160-h)+'" width="34" height="'+h+'"/><text x="'+(bx+17)+'" y="'+(154-h)+'" text-anchor="middle">'+p+'%</text><text x="'+(bx+17)+'" y="176" text-anchor="middle">$'+x+'</text>';});
  const px=v=>40+(v-20)/10*46+17;
  g+='<line class="mk-med" x1="'+px(50)+'" y1="30" x2="'+px(50)+'" y2="160"/><text class="t-brass" x="'+px(50)+'" y="24" text-anchor="middle">median $50</text>';
  g+='<text class="t-ink" x="'+px(a)+'" y="194" text-anchor="middle">▲1</text><text class="t-seal" x="'+px(b)+'" y="194" text-anchor="middle">▲2</text></svg>';
  $(el,".md-svg").innerHTML=g;
  const win=va>vb?"Proposal 1 ($"+a+")":vb>va?"Proposal 2 ($"+b+")":"a tie";
  $(el,".md-out").textContent=a===b?"Both proposals are the same.":"Each voter votes for the proposal closer to his favorite (dark = proposal 1, red = proposal 2, light = equally close, split evenly).\nProposal 1 $"+a+": "+(va+tie/2)+"%   Proposal 2 $"+b+": "+(vb+tie/2)+"%\nWinner: "+win+".\nThe proposal closer to the median voter's $50 always wins; move one to $50 and nothing can beat it.";}
 [A,Bp].forEach(i=>i.addEventListener("input",draw));draw();
})();

/* set a range or input from an example button and update its label */
const setv=(i,v)=>{i.value=v;i.dispatchEvent(new Event("input",{bubbles:true}));};
const nums=t=>t.split(/[ ,;]+/).map(Number).filter(x=>isFinite(x)&&x>=0);

/* Ch10 externality in the gasoline market: D P = 5 − Q/10, S P = Q/10, external cost or benefit e, tax or subsidy t */
(function(){const el=document.getElementById("w-ext");if(!el)return;
 const neg=$(el,".ex-neg"),pos=$(el,".ex-pos"),E=$(el,".ex-e"),Tt=$(el,".ex-t");
 const q=Q=>Q*100/50,p=P=>P*100/7;   /* Q 0–50, P 0–7 */
 function draw(){
  const n=neg.checked,e=+E.value,t=+Tt.value;
  const Qm=n?5*(5-t):5*(5+t),Qo=n?5*(5-e):5*(5+e);
  const D=Q=>5-Q/10,S=Q=>Q/10,SC=Q=>S(Q)+e,SV=Q=>D(Q)+e;
  let g=axes("Q (gallons)","P");
  g+=line("line",q(0),p(5),q(50),p(0))+txt("t-ink",q(46),p(1),"D","start");
  g+=line("line2",q(0),p(0),q(50),p(5))+txt("t-ink",q(44),p(5),"S","start");
  if(e>0){g+=n?line("dash",q(0),p(e),q(50),p(5+e))+txt("t-seal",q(22),p(5.9),"social cost","start"):line("dash",q(0),p(5+e),q(50),p(e))+txt("t-seal",q(2),p(5.4+e),"social value","start");}
  /* deadweight loss between the market quantity and the optimum */
  if(Math.abs(Qm-Qo)>1e-9){const a=Math.min(Qm,Qo),b=Math.max(Qm,Qo);
   const top=n?SC:SV,bot=n?D:S;
   const pts=[[a,top(a)],[b,top(b)],[b,bot(b)],[a,bot(a)]].map(([Q,P])=>X(q(Q)).toFixed(1)+","+Y(p(P)).toFixed(1)).join(" ");
   g+='<polygon class="dwl" points="'+pts+'"/>';}
  const Pm=n?D(Qm):D(Qm);
  g+='<line class="gl" x1="'+X(q(Qm)).toFixed(1)+'" y1="'+Y(0)+'" x2="'+X(q(Qm)).toFixed(1)+'" y2="'+Y(p(Pm)).toFixed(1)+'"/><circle class="dot0" cx="'+X(q(Qm)).toFixed(1)+'" cy="'+Y(p(Pm)).toFixed(1)+'" r="4"/>'+txt("t-ink",q(Qm),-6,"market "+f(Qm,1),"middle");
  g+='<line class="gl" x1="'+X(q(Qo)).toFixed(1)+'" y1="'+Y(0)+'" x2="'+X(q(Qo)).toFixed(1)+'" y2="'+Y(p(n?SC(Qo):SV(Qo))).toFixed(1)+'"/><circle class="dotp" cx="'+X(q(Qo)).toFixed(1)+'" cy="'+Y(p(n?SC(Qo):SV(Qo))).toFixed(1)+'" r="4"/>'+txt("t-seal",q(Qo),-13,"optimum "+f(Qo,1),"middle");
  $(el,".ex-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const dwl=0.5*Math.abs(Qm-Qo)*Math.abs(e-t);
  $(el,".ex-out").textContent=(n?"Negative externality: social cost = private cost + $"+f(e,2)+" per gallon\n":"Positive externality: social value = private value + $"+f(e,2)+" per gallon\n")+
   "Social optimum: "+(n?"D = social cost":"social value = S")+" → Q* = 5 × (5 "+(n?"− ":"+ ")+f(e,2)+") = "+f(Qo,1)+"\n"+
   (n?"With a tax of $"+f(t,2)+": D = S + tax → Q = 5 × (5 − "+f(t,2)+") = ":"With a subsidy of $"+f(t,2)+": D + subsidy = S → Q = 5 × (5 + "+f(t,2)+") = ")+f(Qm,1)+"\n"+
   "Deadweight loss = ½ × |Q − Q*| × |external effect − "+(n?"tax":"subsidy")+"| = ½ × "+f(Math.abs(Qm-Qo),2)+" × "+f(Math.abs(e-t),2)+" = $"+f(dwl,2)+"\n"+
   (Math.abs(e-t)<1e-9?(e>0?"The "+(n?"tax":"subsidy")+" equals the external effect: the externality is internalized and the market reaches the optimum.":"No externality: the market is already efficient."):
    t<e?"The "+(n?"tax":"subsidy")+" is smaller than the external effect: the market still produces too "+(n?"much.":"little."):"The "+(n?"tax":"subsidy")+" is bigger than the external effect: now the market produces too "+(n?"little.":"much."));
 }
 [neg,pos].forEach(i=>i.addEventListener("change",draw));[E,Tt].forEach(i=>i.addEventListener("input",draw));draw();
})();

/* Ch10 regulation (equal permits, no trading) vs. tradable permits: the cheapest abaters cut first */
(function(){const el=document.getElementById("w-permit");if(!el)return;
 const Ei=$(el,".pm-e"),Ci=$(el,".pm-c"),Ti=$(el,".pm-t");
 function draw(){
  const e=nums(Ei.value),c=nums(Ci.value),n=Math.min(e.length,c.length),tgt=Math.max(0,+Ti.value||0);
  if(!n){$(el,".pm-out").textContent="Enter emissions and costs.";return;}
  const tot=e.slice(0,n).reduce((a,b)=>a+b,0),cut=Math.max(0,tot-tgt),each=tgt/n;
  const reg=e.slice(0,n).map((x,i)=>Math.max(0,x-each));
  let left=cut;const tr=new Array(n).fill(0);
  [...Array(n).keys()].sort((a,b)=>c[a]-c[b]).forEach(i=>{const k=Math.min(e[i],left);tr[i]=k;left-=k;});
  const cR=reg.reduce((a,x,i)=>a+x*c[i],0),cT=tr.reduce((a,x,i)=>a+x*c[i],0);
  const names=n===2&&c[0]===100&&c[1]===200?["Acme","USE"]:[...Array(n)].map((_,i)=>String.fromCharCode(65+i));
  /* bars: units cut by each firm under each policy */
  const mx=Math.max(...e.slice(0,n),1),bw=(R-L)/(n*2+1);
  let g=axes("","units cut");
  for(let i=0;i<n;i++){const x0=L+bw*(2*i+0.5);
   const h1=(B-T)*reg[i]/mx,h2=(B-T)*tr[i]/mx;
   g+='<rect class="bar2" x="'+x0.toFixed(1)+'" y="'+(B-h1).toFixed(1)+'" width="'+(bw*0.9).toFixed(1)+'" height="'+h1.toFixed(1)+'"/>';
   g+='<rect class="bar" x="'+(x0+bw).toFixed(1)+'" y="'+(B-h2).toFixed(1)+'" width="'+(bw*0.9).toFixed(1)+'" height="'+h2.toFixed(1)+'"/>';
   g+='<text x="'+(x0+bw).toFixed(1)+'" y="'+(B+16)+'" text-anchor="middle">'+names[i]+' ($'+c[i]+')</text>';}
  g+='<rect class="bar2" x="'+(R-150)+'" y="'+(T)+'" width="12" height="10"/><text x="'+(R-134)+'" y="'+(T+9)+'">regulation</text><rect class="bar" x="'+(R-150)+'" y="'+(T+16)+'" width="12" height="10"/><text x="'+(R-134)+'" y="'+(T+25)+'">tradable permits</text>';
  $(el,".pm-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".pm-out").textContent="Total emissions "+tot+" → target "+tgt+": cut "+cut+" units\n"+
   "Regulation / permits that cannot be traded ("+f(each,1)+" each): "+names.slice(0,n).map((nm,i)=>nm+" cuts "+f(reg[i],1)+" × $"+c[i]+" = $"+f(reg[i]*c[i],0)).join(", ")+"\n  total cost = $"+f(cR,0)+"\n"+
   "Tradable permits (cheapest cut first): "+names.slice(0,n).map((nm,i)=>nm+" cuts "+f(tr[i],1)+" = $"+f(tr[i]*c[i],0)).join(", ")+"\n  total cost = $"+f(cT,0)+" (payments for permits are transfers between firms and cancel out)\n"+
   "Trading saves $"+f(cR-cT,0)+".";
 }
 [Ei,Ci,Ti].forEach(i=>i.addEventListener("input",draw));
 $$(el,".pm-ex").forEach(b=>b.addEventListener("click",()=>{Ei.value=b.dataset.e;Ci.value=b.dataset.c;Ti.value=b.dataset.t;draw();}));draw();
})();

/* Ch11 the four kinds of goods */
(function(){const el=document.getElementById("w-goods");if(!el)return;
 const x=$(el,".gd-x"),r=$(el,".gd-r");
 const K=[["Public good","公共財","national defense, a tornado siren, an uncongested free road","free riders: the market supplies too little, so the government provides it by cost–benefit analysis"],
  ["Club good","俱樂部財","cable TV, fire protection, an uncongested toll road","the market can sell it (excludable), often a natural monopoly"],
  ["Common resource","共有資源","fish in the ocean, clean air, a congested free road","overused (tragedy of the commons): regulation, corrective taxes or tolls, permits, or make it private"],
  ["Private good","私有財","ice-cream cones, clothing, a congested toll road","the market works well"]];
 function draw(){
  const k=(x.checked?1:0)+(r.checked?2:0);
  const cell=(i,cx,cy)=>'<rect x="'+cx+'" y="'+cy+'" width="140" height="80" rx="8" class="'+(i===k?"gain":"soft")+'"'+(i===k?' stroke="currentColor" stroke-width="2"':'')+'/><text x="'+(cx+70)+'" y="'+(cy+36)+'" text-anchor="middle" class="t-ink"'+(i===k?' font-weight="700"':'')+'>'+K[i][0]+'</text><text x="'+(cx+70)+'" y="'+(cy+56)+'" text-anchor="middle" class="t-ink">'+K[i][1]+'</text>';
  let g='<svg viewBox="0 0 400 210" role="img"><text x="170" y="16" text-anchor="middle" class="t-ink">not rival</text><text x="320" y="16" text-anchor="middle" class="t-ink">rival</text>'+
   '<text x="92" y="62" text-anchor="end" class="t-ink">not</text><text x="92" y="78" text-anchor="end" class="t-ink">excludable</text><text x="92" y="160" text-anchor="end" class="t-ink">excludable</text>';
  g+=cell(0,100,26)+cell(2,250,26)+cell(1,100,116)+cell(3,250,116)+'</svg>';
  $(el,".gd-svg").innerHTML=g;
  $(el,".gd-out").textContent=(x.checked?"Excludable":"Not excludable")+", "+(r.checked?"rival":"not rival")+" → "+K[k][0]+" ("+K[k][1]+")\nExamples: "+K[k][2]+"\nWhat happens: "+K[k][3];
 }
 [x,r].forEach(i=>i.addEventListener("change",draw));
 $$(el,".gd-ex").forEach(b=>b.addEventListener("click",()=>{x.checked=b.dataset.x==="1";r.checked=b.dataset.r==="1";draw();}));draw();
})();

/* Ch11 cost–benefit analysis vs. majority rule with the cost split equally */
(function(){const el=document.getElementById("w-pub");if(!el)return;
 const Vi=$(el,".pb-v"),Ci=$(el,".pb-c");
 function draw(){
  const v=nums(Vi.value).slice(0,8),c=Math.max(0,+Ci.value||0),n=v.length||1,sh=c/n,tot=v.reduce((a,b)=>a+b,0);
  const yes=v.filter(x=>x>=sh).length,pass=yes>n/2;
  const mx=Math.max(sh,...v,1)*1.15,bw=(R-L)/(n*1.5+0.5);
  let g=axes("","$");
  v.forEach((x,i)=>{const x0=L+bw*(0.5+1.5*i),h=(B-T)*x/mx;g+='<rect class="'+(x>=sh?"bar":"bar2")+'" x="'+x0.toFixed(1)+'" y="'+(B-h).toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+h.toFixed(1)+'"/><text x="'+(x0+bw/2).toFixed(1)+'" y="'+(B-h-4).toFixed(1)+'" text-anchor="middle">'+x+'</text><text x="'+(x0+bw/2).toFixed(1)+'" y="'+(B+16)+'" text-anchor="middle">'+(x>=sh?"yes":"no")+'</text>';});
  const ys=B-(B-T)*sh/mx;g+='<line class="ctrl" x1="'+L+'" y1="'+ys.toFixed(1)+'" x2="'+R+'" y2="'+ys.toFixed(1)+'"/><text class="t-seal" x="'+(L+4)+'" y="'+(ys-5).toFixed(1)+'">equal share $'+f(sh,2)+'</text>';
  $(el,".pb-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".pb-out").textContent="Cost–benefit analysis: total benefit = "+v.join(" + ")+" = $"+tot+(tot>=c?" ≥ ":" < ")+"cost $"+c+" → "+(tot>=c?"provide it (efficient)":"do not provide it")+"\n"+
   "Majority rule, each pays $"+f(sh,2)+": "+yes+" of "+n+" vote yes → "+(pass?"passes":"fails")+"\n"+
   ((tot>=c)===pass?"Here the vote agrees with cost–benefit analysis.":"Here the vote gets it wrong: "+(tot>=c?"an efficient good is rejected (a few people value it a lot).":"an inefficient good is approved (most people value it a little above the share)."));
 }
 [Vi,Ci].forEach(i=>i.addEventListener("input",draw));
 $$(el,".pb-ex").forEach(b=>b.addEventListener("click",()=>{Vi.value=b.dataset.v;Ci.value=b.dataset.c;draw();}));draw();
})();

/* Ch13 cost table and curves from FC and VC */
(function(){const el=document.getElementById("w-cost");if(!el)return;
 const Fi=$(el,".co-f"),Vi=$(el,".co-v");
 function draw(){
  const F=Math.max(0,+Fi.value||0),vc=nums(Vi.value).slice(0,10),n=vc.length;
  if(!n){$(el,".co-out").textContent="Enter VC values.";return;}
  const rows=vc.map((v,i)=>{const Q=i+1,tc=F+v,mc=v-(i?vc[i-1]:0);return {Q,v,tc,afc:F/Q,avc:v/Q,atc:tc/Q,mc};});
  const best=rows.reduce((a,r)=>r.atc<a.atc?r:a,rows[0]);
  const mx=Math.max(...rows.map(r=>Math.max(r.atc,r.mc)).slice(1),rows[rows.length-1].atc)*1.1;
  const qx=Q=>L+(R-L)*Q/(n+0.5),py=c=>B-(B-T)*Math.min(c,mx)/mx;
  let g=axes("Q","$");
  const pl=(cls,pts,lab)=>{g+='<polyline class="'+cls+'" fill="none" points="'+pts.map(([Q,c])=>qx(Q).toFixed(1)+","+py(c).toFixed(1)).join(" ")+'"/>';const [Q,c]=pts[pts.length-1];g+='<text x="'+(qx(Q)+4).toFixed(1)+'" y="'+(py(c)+4).toFixed(1)+'" class="t-ink">'+lab+'</text>';};
  if(F>0)pl("dash",rows.map(r=>[r.Q,r.afc]),"AFC");
  pl("line2",rows.map(r=>[r.Q,r.avc]),"AVC");
  pl("line",rows.map(r=>[r.Q,r.atc]),"ATC");
  g+='<polyline class="ctrl" fill="none" points="'+rows.map(r=>qx(r.Q-0.5).toFixed(1)+","+py(r.mc).toFixed(1)).join(" ")+'"/><text class="t-seal" x="'+(qx(n-0.5)+4).toFixed(1)+'" y="'+(py(rows[n-1].mc)+4).toFixed(1)+'">MC</text>';
  rows.forEach(r=>{g+='<text x="'+qx(r.Q).toFixed(1)+'" y="'+(B+14)+'" text-anchor="middle">'+r.Q+'</text>';});
  g+='<circle class="dotp" cx="'+qx(best.Q).toFixed(1)+'" cy="'+py(best.atc).toFixed(1)+'" r="4.5"/>';
  $(el,".co-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const c2=x=>f(x,2).padStart(8);
  $(el,".co-out").textContent="FC = $"+F+"   (MC is drawn between quantities)\n   Q      VC      TC     AFC     AVC     ATC      MC\n"+
   rows.map(r=>String(r.Q).padStart(4)+c2(r.v)+c2(r.tc)+c2(r.afc)+c2(r.avc)+c2(r.atc)+c2(r.mc)).join("\n")+
   "\nEfficient scale (lowest ATC): Q = "+best.Q+", ATC = $"+f(best.atc,2)+"\nWhile MC < ATC, ATC falls; once MC > ATC, ATC rises.";
 }
 [Fi,Vi].forEach(i=>i.addEventListener("input",draw));
 $$(el,".co-ex").forEach(b=>b.addEventListener("click",()=>{Fi.value=b.dataset.f;Vi.value=b.dataset.v;draw();}));draw();
})();

/* Ch21 budget line and optimum: she spends a fixed share α on fish (Cobb–Douglas), so MRS = PF/PM at the optimum */
(function(){const el=document.getElementById("w-budget");if(!el)return;
 const I=$(el,".bd-i"),PF=$(el,".bd-f"),PM=$(el,".bd-m"),A=$(el,".bd-a");
 const FX=650,MX=2600,fx=F=>X(F/FX*100),my=M=>Y(M/MX*100);
 function draw(){
  const inc=+I.value,pf=+PF.value,pm=+PM.value,a=(+A.value)/100;
  const F=a*inc/pf,M=(1-a)*inc/pm,U=Math.pow(F,a)*Math.pow(M,1-a);
  let g=axes("fish","mangos");
  /* the starting budget line ($1200, $4, $1) as a reference */
  g+='<line class="gl" x1="'+fx(0).toFixed(1)+'" y1="'+my(1200).toFixed(1)+'" x2="'+fx(300).toFixed(1)+'" y2="'+my(0).toFixed(1)+'"/>';
  const ic=[];for(let i=1;i<=80;i++){const ff=FX*i/80,mm=Math.pow(U/Math.pow(ff,a),1/(1-a));if(mm<=MX)ic.push(fx(ff).toFixed(1)+","+my(mm).toFixed(1));}
  g+='<polyline class="line2" fill="none" points="'+ic.join(" ")+'"/>';
  g+='<line class="line" x1="'+fx(0).toFixed(1)+'" y1="'+my(Math.min(inc/pm,MX)).toFixed(1)+'" x2="'+fx(Math.min(inc/pf,FX)).toFixed(1)+'" y2="'+my(inc/pf>FX?inc/pm-FX*pf/pm:0).toFixed(1)+'"/>';
  g+='<line class="gl" x1="'+fx(F).toFixed(1)+'" y1="'+Y(0)+'" x2="'+fx(F).toFixed(1)+'" y2="'+my(M).toFixed(1)+'"/><line class="gl" x1="'+X(0)+'" y1="'+my(M).toFixed(1)+'" x2="'+fx(F).toFixed(1)+'" y2="'+my(M).toFixed(1)+'"/>';
  g+='<circle class="dotp" cx="'+fx(F).toFixed(1)+'" cy="'+my(M).toFixed(1)+'" r="4.5"/><text class="t-seal" x="'+(fx(F)+6).toFixed(1)+'" y="'+(my(M)-6).toFixed(1)+'">('+f(F,0)+', '+f(M,0)+')</text>';
  $(el,".bd-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".bd-out").textContent="Budget line: "+pf+"·F + "+pm+"·M = "+inc+"   intercepts: "+f(inc/pf,0)+" fish or "+f(inc/pm,0)+" mangos\n"+
   "Slope = −PF/PM = −"+f(pf/pm,2)+" (give up "+f(pf/pm,2)+" mangos for one fish)\n"+
   "Optimum: spend "+Math.round(a*100)+"% on fish → F = "+f(a*inc,0)+" ÷ "+pf+" = "+f(F,1)+", M = "+f((1-a)*inc,0)+" ÷ "+pm+" = "+f(M,1)+"\n"+
   "At the optimum the indifference curve is tangent: MRS = PF/PM = "+f(pf/pm,2)+"\n(grey dashed line: the starting budget, $1200 with PF $4, PM $1)";
 }
 [I,PF,PM,A].forEach(i=>i.addEventListener("input",draw));
 $$(el,".bd-ex").forEach(b=>b.addEventListener("click",()=>{setv(I,b.dataset.i);setv(PF,b.dataset.f);setv(PM,b.dataset.m);}));draw();
})();
/* Ch19 discrimination by employers: share s of the demand comes from firms that hire only men.
   Each group's supply: L = W/2 (W in model units, $ = W/5). Demand per firm group: (share)·(100 − W).
   Non-discriminating firms hire whichever group is cheaper. */
(function(){const el=document.getElementById("w-disc");if(!el)return;
 const S=$(el,".dc-s"),WHO=$(el,".dc-who");let log="";
 function eq(s){
  if(s<=0.5)return {wm:50,wf:50,lm:25,lf:25,gap:false};  /* non-discriminating firms can absorb the extra women: one wage */
  const wm=100*s/(s+0.5),wf=100*(1-s)/(1.5-s);return {wm,wf,lm:wm/2,lf:wf/2,gap:true};
 }
 function panel(x0,lab,w,l,sh){
  const px=q=>x0+150*q/100,py=p=>190-160*p/100;
  let g='<line class="ax" x1="'+x0+'" y1="190" x2="'+(x0+150)+'" y2="190"/><line class="ax" x1="'+x0+'" y1="190" x2="'+x0+'" y2="25"/>';
  g+='<text x="'+(x0+150)+'" y="208" text-anchor="end">'+lab+'</text>';
  g+='<line class="line2" x1="'+px(0)+'" y1="'+py(0)+'" x2="'+px(50)+'" y2="'+py(100)+'"/>';            /* supply L = W/2 */
  g+='<line class="line" x1="'+px(0)+'" y1="'+py(sh)+'" x2="'+px(sh)+'" y2="'+py(0)+'"/>';                /* the demand this group faces */
  g+='<line class="gl" x1="'+x0+'" y1="'+py(w).toFixed(1)+'" x2="'+px(l).toFixed(1)+'" y2="'+py(w).toFixed(1)+'"/>';
  g+='<circle class="dotp" cx="'+px(l).toFixed(1)+'" cy="'+py(w).toFixed(1)+'" r="4.5"/><text class="t-seal" x="'+(px(l)+7).toFixed(1)+'" y="'+(py(w)-6).toFixed(1)+'">$'+f(w/5,2)+'</text>';
  return g;
 }
 function draw(){
  const s=(+S.value)/100,e=eq(s);
  /* each panel's demand line is drawn through its equilibrium, so the picture matches the numbers */
  const g='<svg viewBox="0 0 380 220" role="img">'+panel(30,"men",e.wm,e.lm,e.wm+e.lm)+panel(210,"women",e.wf,e.lf,e.wf+e.lf)+'</svg>';
  $(el,".dc-svg").innerHTML=g;
  const who=WHO.value;
  let why="";
  if(!e.gap)why="Discriminating firms are "+Math.round(s*100)+"% of the demand. The other firms still hire men and women and pay the same wage, so there is no gap: discrimination only shifts who works where.";
  else why="Discriminating firms are "+Math.round(s*100)+"% of the demand: too many for the other firms to absorb all the women. Men earn $"+f(e.wm/5,2)+", women $"+f(e.wf/5,2)+": a gap of $"+f((e.wm-e.wf)/5,2)+" an hour.";
  const fix=who==="emp"?"Employers: a non-discriminating firm pays women less for the same work, so it has lower costs and profits. Press “Time passes”: such firms enter and grow, the discriminating share falls and the gap closes.":
   who==="cus"?"Customers: firms that hire the group customers prefer earn more, so the profit motive keeps the discrimination going. “Time passes” changes nothing.":
   "Government: the law requires it (apartheid, segregation laws), so firms cannot compete it away. “Time passes” changes nothing.";
  $(el,".dc-out").textContent=(log?log+"\n":"")+why+"\n"+fix;
 }
 S.addEventListener("input",()=>{log="";draw();});WHO.addEventListener("change",()=>{log="";draw();});
 $(el,".dc-time").addEventListener("click",()=>{
  if(WHO.value!=="emp"){log="Time passes: nothing changes, because profits do not punish this discrimination.";draw();return;}
  const s=+S.value;if(s<=0){log="No discriminating firms left.";draw();return;}
  setv(S,Math.max(0,s-10));log="Time passes: non-discriminating firms earned profits and entered; the discriminating share fell from "+s+"% to "+S.value+"%.";draw();});
 draw();
})();

/* Ch20 minimum wage and total surplus: D: W = 10 − L/1000, S: W = L/1000 (slide 28) */
(function(){const el=document.getElementById("w-minw");if(!el)return;
 const M=$(el,".mw-w");
 function draw(){
  const w=+M.value,eqL=5000;let L,ws,es,dwl;
  if(w<=5){L=eqL;es=0.5*eqL*5;ws=0.5*eqL*5;dwl=0;}
  else{L=(10-w)*1000;const sl=L/1000;es=0.5*L*(10-w);ws=L*(w-sl)+0.5*L*sl;dwl=0.5*(eqL-L)*(w-sl);}
  const q=v=>v/100,p=v=>v*10;
  let g=axes("L (hours/day)","W ($/hour)");
  if(w>5){const sl=L/1000;
   g+='<polygon class="cs" points="'+[[0,10],[L,w],[0,w]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+='<polygon class="rev" points="'+[[0,w],[L,w],[L,sl],[0,0]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+='<polygon class="dwl" points="'+[[L,w],[eqL,5],[L,sl]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+=line("gl",0,p(w),100,p(w))+txt("t-seal",1,p(w)+2,"min wage $"+f(w,2));
  }else{
   g+='<polygon class="cs" points="'+[[0,10],[eqL,5],[0,5]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+='<polygon class="rev" points="'+[[0,5],[eqL,5],[0,0]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
  }
  g+=line("line",0,100,100,0)+line("line2",0,0,90,90)+txt("",100,4,"D","end")+txt("",90,93,"S","end");
  $(el,".mw-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const tot=es+ws;
  $(el,".mw-out").textContent=(w<=5?"$"+f(w,2)+" is not above the equilibrium wage $5: the law does not bind. ":"")+
   "Employment = "+L.toLocaleString("en-US")+" hours ("+(eqL-L).toLocaleString("en-US")+" hours of work lost)\n"+
   "Employer surplus (blue) = $"+f(es/1000,2)+"K\nWorker surplus (grey) = $"+f(ws/1000,2)+"K\nTotal surplus = $"+f(tot/1000,2)+"K (was $25K) → lost (red) $"+f(dwl/1000,2)+"K\n"+
   "Total earnings = $"+f(Math.max(w,5)*L/1000,2)+"K (was $25K)"+(w>5?(Math.max(w,5)*L>25000?": higher, because demand is inelastic enough here.":": lower: the lost hours outweigh the higher wage."):"");
 }
 M.addEventListener("input",draw);$$(el,".mw-ex").forEach(b=>b.addEventListener("click",()=>setv(M,b.dataset.w)));draw();
})();

/* Ch20 negative income tax: after-tax income = G + (1 − t) × income */
(function(){const el=document.getElementById("w-nit");if(!el)return;
 const G=$(el,".nt-g"),T=$(el,".nt-t"),I=$(el,".nt-i");
 function draw(){
  const g0=+G.value,t=(+T.value)/100,y=+I.value,be=t>0?g0/t:Infinity,after=g0+(1-t)*y;
  const MX=60,q=v=>v/MX*100;
  let g=axes("pre-tax income ($1,000s)","after-tax ($1,000s)");
  g+=line("gl",0,0,100,100)+txt("",100,97,"no tax","end");
  g+=line("line",0,q(g0),100,q(g0+(1-t)*MX));
  if(be<=MX)g+='<circle class="dotp" cx="'+X(q(be)).toFixed(1)+'" cy="'+Y(q(be)).toFixed(1)+'" r="4"/>'+txt("t-seal",q(be)+2,q(be)-6,"break-even "+f(be,1));
  g+=line("gl2",q(y),q(y),q(y),q(after))+'<circle class="dotp" cx="'+X(q(y)).toFixed(1)+'" cy="'+Y(q(after)).toFixed(1)+'" r="4.5"/>';
  $(el,".nt-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const net=after-y;
  $(el,".nt-out").textContent="After-tax income = "+f(g0,1)+" + (1 − "+f(t,2)+") × "+f(y,1)+" = $"+f(after,2)+"K\n"+
   (net>=0?"The family receives a transfer of $"+f(net,2)+"K.":"The family pays tax of $"+f(-net,2)+"K.")+"\n"+
   "Break-even income = G ÷ t = "+f(g0,1)+" ÷ "+f(t,2)+" = $"+(isFinite(be)?f(be,2)+"K":"∞")+"\n"+
   "Each extra $1 earned raises after-tax income by only $"+f(1-t,2)+": an effective marginal tax rate of "+Math.round(t*100)+"%. A bigger guarantee with the same break-even needs a higher rate, which weakens the incentive to work.";
 }
 [G,T,I].forEach(i=>i.addEventListener("input",draw));draw();
})();
})();
/* Quick read (default) / Full notes switch for the lecture notes: quick read shows short bullets, the key worked examples, figures, tables and formulas; full notes shows everything. */
(function(){
  const KEY="econ-final-notesmode";let mode="quick";try{mode=localStorage.getItem(KEY)||"quick";}catch(e){}
  const notes=[...document.querySelectorAll('section.view[id^="ch"] .note')];
  document.querySelectorAll(".ilab").forEach(l=>{l.classList.add("ilx");const h=l.previousElementSibling;if(h&&h.tagName==="H3")h.classList.add("ilx");});
  function apply(){document.body.classList.toggle("qkmode",mode==="quick");notes.forEach(n=>n.classList.toggle("quick",mode==="quick"));
    document.querySelectorAll(".qkbar .btn").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.mode===mode)));}
  document.querySelectorAll('section.view[id^="ch"] .vhead').forEach(h=>{
    if(!h.parentElement.querySelector(".note .qk"))return;
    const bar=document.createElement("div");bar.className="qkbar";
    bar.innerHTML='<button type="button" class="btn" data-mode="quick">Quick read</button><button type="button" class="btn" data-mode="full">Full notes</button>';
    h.appendChild(bar);});
  document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest(".qkbar .btn");if(!b)return;mode=b.dataset.mode;try{localStorage.setItem(KEY,mode);}catch(_){}apply();window.dispatchEvent(new Event("scroll"));});
  apply();
})();
