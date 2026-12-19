/* EZexams: AI explanation for multiple-choice questions (uses the Gemini key set on the home page, see ezai.js).
   - Answer a question and Gemini explains it: if you were wrong, what exactly went wrong in your pick,
     then why each of the four options is right or wrong, and the one point to remember.
   - Every answered question in the open tab is analysed automatically (also ones answered on an earlier visit),
     one at a time and at most about 9 a minute; the one you just answered goes first.
   - Results are kept in this browser (localStorage "ezexp2:<page>"), so each question is only asked once.
   - Without a key (or if Gemini fails), the original short explanation stays as it is.
   Option letters are taken from the page, so they match the order you see.
   Load after the page's main script and ezai.js.
   Pages without QUIZ (e.g. toeic/) use the same markup (.quiz[data-quiz] … .qitem[data-i], .opt[data-oi] with an .ab
   letter, an .expl box) and hand over each question with window.EZQ={question:(key,i,item)=>({q,o,a,e,ctx})};
   ctx is optional context (a passage or a transcript) that goes into the prompt.
   Pre-written explanations (no AI): a question with w = [why option 0, why option 1, …] (by original option
   position) and pt = key point is explained from those, never sent to Gemini; a wrong pick shows its own "why" on top.
   A page that sets window.EZ_NOAI = true never asks Gemini for any question (the page's own text stays). */
(function(){
  if(typeof QUIZ==="undefined"&&!(window.EZQ&&EZQ.question))return;
  const css=`.aiexp{margin-top:10px;padding:10px 12px;border:1px solid var(--line,#ccc);border-radius:8px;background:var(--paper,#fff);font-size:.95em;line-height:1.6}
.aiexp .aih{font-family:var(--f-mono,monospace);font-size:calc(11.5px*var(--ts,1));font-weight:700;letter-spacing:.08em;color:var(--indigo,#3949ab);margin-bottom:4px}
.aiexp .aimis{margin:0 0 8px;color:var(--bad,#c62828)}
.aiexp ul{list-style:none;margin:0;padding:0}
.aiexp li{display:flex;gap:8px;align-items:flex-start;padding:5px 0;border-top:1px dashed var(--line,#ddd)}
.aiexp li:first-child{border-top:0}
.aiexp li .ab{flex:none;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;width:calc(24px*var(--ts,1));height:calc(24px*var(--ts,1));padding:0;line-height:1;font-family:var(--f-display);font-size:calc(12px*var(--ts,1));font-weight:700;border:1.5px solid currentColor;border-radius:50%;margin-top:calc(2px*var(--ts,1))}
.aiexp li.ok .ab{color:var(--ok,#2e7d32)}.aiexp li.no .ab{color:var(--muted,#888)}.aiexp li.mine.no .ab{color:var(--bad,#c62828)}
.aiexp .aipt{margin:8px 0 0;font-weight:600}
.aiexp .aimsg{color:var(--muted,#888)}
.aiexp .btn{margin-top:2px}
.expl.hasai .oexp{display:none}`;
  const st=document.createElement("style");st.textContent=css;document.head.appendChild(st);

  /* the explanations are kept in this browser AND synced to the account (own key "exp-<subject>"), so a second device does not ask Gemini again */
  const OLD="ezexp2:"+location.pathname;
  const SLUG=((location.pathname.match(/([a-z0-9-]+)\/midterm\/?/)||[])[1]||"page").slice(0,30);
  const LS="exp-"+SLUG;
  let CACHE={};try{CACHE=JSON.parse(localStorage.getItem(LS)||"{}")||{};}catch(e){}
  try{const o=JSON.parse(localStorage.getItem(OLD)||"{}")||{};Object.keys(o).forEach(k=>{if(!CACHE[k])CACHE[k]=o[k];});}catch(e){}
  let synced=false;
  const saveCache=()=>{
    try{
      let str=JSON.stringify(CACHE);
      if(str.length>4500000){const ks=Object.keys(CACHE).sort((a,b)=>(CACHE[b].at||0)-(CACHE[a].at||0));while(str.length>4500000&&ks.length>1){delete CACHE[ks.pop()];str=JSON.stringify(CACHE);}}
      localStorage.setItem(LS,str);
      if(synced&&window.EZSync)EZSync.changed(LS);
    }catch(e){}
  };
  const mergeExp=(local,remote)=>{const out=Object.assign({},remote||{});Object.keys(local||{}).forEach(k=>{if(!out[k]||((local[k].at||0)>(out[k].at||0)))out[k]=local[k];});return out;};
  window.addEventListener("load",()=>setTimeout(()=>{
    if(!window.EZSync||!EZSync.register)return;
    try{localStorage.setItem(LS,JSON.stringify(CACHE));}catch(e){}
    EZSync.register(LS,{merge:mergeExp,sig:o=>JSON.stringify(Object.keys(o||{}).sort()),noReload:true,
      after:()=>{try{CACHE=JSON.parse(localStorage.getItem(LS)||"{}")||{};}catch(e){}
        document.querySelectorAll(".quiz[data-quiz] .qitem").forEach(el=>{const y=info(el);if(y&&CACHE[y.id])draw(el,y);});}});
    synced=true;
  },400));
  /* an explanation that argues with the answer key is thrown away (and asked again) */
  const BAD=/答案有誤|答案錯誤|答案不正確|答案應為|題目有誤|題目錯誤|題目.{0,6}(有誤|錯誤)|標準答案.{0,8}(有誤|錯誤|不正確)|(題庫|解答|選項)(標示|標記|設定).{0,6}(有誤|錯誤)/;
  const badExp=c=>!!c&&(BAD.test(c.mistake||"")||BAD.test(c.point||"")||Object.values(c.opts||{}).some(o=>BAD.test(o&&o.why||"")));
  {let dirty=false;Object.keys(CACHE).forEach(k=>{if(badExp(CACHE[k])){delete CACHE[k];dirty=true;}});if(dirty)saveCache();}
  const PEND={},ERR={},FRESH=new WeakSet();
  const connected=()=>!!(window.EZAI&&EZAI.connected());

  /* the question behind an item: QUIZ[key][i], or an economics mock (MOCK[view id][i]) */
  function info(it){
    const box=it.closest(".quiz[data-quiz]");if(!box)return null;
    const key=box.dataset.quiz,i=it.dataset.i!=null?+it.dataset.i:[...box.querySelectorAll(":scope > .qitem")].indexOf(it);
    const vw=(box.closest(".view")||{}).id;
    const q=(window.EZQ&&EZQ.question?EZQ.question(key,i,it):null)||(typeof QUIZ!=="undefined"&&QUIZ[key]&&QUIZ[key][i])||(typeof MOCK!=="undefined"&&MOCK[vw]&&MOCK[vw][i]);if(!q)return null;
    const right=it.querySelector(".opt.right");if(!right)return null;
    const wrong=it.querySelector(".opt.wrong");const pick=(wrong||right).dataset.oi;
    return {key,i,q,pick,ok:!wrong,id:key+"|"+i+"|"+pick+(q.gid?"|"+q.gid:"")};
  }
  const optText=o=>{const e=o.querySelector(".oe");if(e)return e.textContent.trim();const c=o.cloneNode(true);c.querySelectorAll(".ab").forEach(x=>x.remove());return c.textContent.trim();};
  const letterOf=(it,oi)=>{const a=it.querySelector('.opt[data-oi="'+oi+'"] .ab');return a?a.textContent.trim():"?";};

  function prompt(it,x){
    const os=[...it.querySelectorAll(".opt[data-oi]")];
    const lines=os.map(o=>"("+o.querySelector(".ab").textContent.trim()+") "+optText(o));
    return [
"You are a patient tutor explaining one multiple-choice question ("+document.title+").",
x.q.ctx?"CONTEXT (passage or transcript the question is about): "+x.q.ctx:"",
"LANGUAGE RULE (mandatory): every explanation string (mistake, why, point) MUST be written in Traditional Chinese (Taiwan). Do NOT write those fields in English, even though the question and options are in English. Only technical terms stay in English inside the Chinese sentence, e.g. 中斷（interrupt）.",
"QUESTION:",x.q.q,
"OPTIONS:",...lines,
"CORRECT ANSWER: ("+letterOf(it,x.q.a)+")",
"ANSWER KEY RULE (mandatory): the CORRECT ANSWER above comes from the verified answer key and is final. Never say that the question, the options or the answer key is wrong or inaccurate (never write 答案有誤, 答案錯誤, 題目有誤). Explain why the keyed option is right and why each other option is wrong.",
"STUDENT PICKED: ("+letterOf(it,x.pick)+")"+(x.ok?" — correct":" — wrong"),
x.q.e?"TEACHER'S SHORT NOTE (use it as the ground truth): "+x.q.e:"",
"Math: write formulas in plain text with Unicode, e.g. O(n log n), n², 2ⁿ, log₂n, 1 + 2 + 4 + … + n. Never use LaTeX, dollar signs or backslash commands.",
"Reply with ONLY this JSON:",
'{"mistake":"","options":[{"letter":"A","correct":false,"why":""}],"point":""}',
"- mistake: if the student was wrong, 1-2 sentences on the exact misunderstanding behind their pick (what they probably confused). Empty string if they were right.",
"- options: one entry for EVERY option in the order given, with its letter; correct=true only for the right answer; why = 1-2 sentences on why that option is right or wrong. Refer to options by their content, not by letter.",
"- point: one short sentence in Traditional Chinese, the key idea to remember for the exam.\n"+"REMINDER: mistake, why and point are Traditional Chinese sentences. English only for technical terms and the letters in the JSON keys."
    ].filter(Boolean).join("\n");
  }

  /* one request at a time, at most about 9 a minute (the free tier allows about 10);
     a question you just answered jumps to the front of the line */
  const Q=[],QD=new Set();let running=false,lastStart=0;
  const fixed=x=>!!(x&&x.q&&Array.isArray(x.q.w)&&x.q.w.length);
  function enqueue(it,x,front){
    if(fixed(x)||window.EZ_NOAI)return;
    if(CACHE[x.id]||PEND[x.id]||ERR[x.id])return;
    const i=Q.findIndex(j=>j.x.id===x.id);
    if(i>=0){if(!front)return;Q.splice(i,1);}
    else if(!connected())return;
    const job={it,x,tries:0};if(front)Q.unshift(job);else Q.push(job);QD.add(x.id);draw(it,x);pump();
  }
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  async function pump(){
    if(running)return;running=true;
    try{
      while(Q.length){
        const wait=lastStart+6800-Date.now();if(wait>0){await sleep(wait);if(!Q.length)break;}   /* pick the job only after waiting, so a fresh answer can still jump ahead */
        /* written answers being graded go first: wait until grading is done */
        if(window.EZAI&&EZAI.gradingBusy&&EZAI.gradingBusy()){WAITMSG="Written question still being graded. Analysis continues when it finishes…";if(Q[0])redraw(Q[0].x.id);while(EZAI.gradingBusy())await sleep(1000);WAITMSG="";if(!Q.length)break;}
        const job=Q.shift(),x=job.x;
        if(CACHE[x.id]){QD.delete(x.id);continue;}
        const it=findItem(x.id)||job.it;if(!it||!it.isConnected){QD.delete(x.id);continue;}
        const s=window.EZAI&&EZAI.sampler({low:true});if(!s){QD.delete(x.id);continue;}
        lastStart=Date.now();QD.delete(x.id);PEND[x.id]=true;redraw(x.id);
        const optsOi=[...it.querySelectorAll(".opt[data-oi]")].map(o=>({oi:o.dataset.oi,L:o.querySelector(".ab").textContent.trim()}));
        try{
          const out=await s.json(prompt(it,x));
          const arr=(out&&Array.isArray(out.options))?out.options:[];
          /* keep each option's analysis by its original position, so it still fits after the options move */
          const by={};arr.forEach(o=>{const m=optsOi.find(z=>z.L===String(o.letter||"").replace(/[()\s]/g,"").toUpperCase());if(m)by[m.oi]={ok:!!o.correct,why:String(o.why||"")};});
          if(!Object.keys(by).length)throw Object.assign(new Error("invalid_json"),{code:"invalid_json"});
          if(badExp({mistake:out.mistake,point:out.point,opts:by}))throw Object.assign(new Error("invalid_json"),{code:"invalid_json"});   /* it argued with the answer key: ask again */
          CACHE[x.id]={mistake:x.ok?"":String(out.mistake||""),opts:by,point:String(out.point||""),at:Date.now()};saveCache();
          delete PEND[x.id];redraw(x.id);
        }catch(e){
          delete PEND[x.id];
          const c=e&&e.code;
          /* quota or overload: wait a minute and carry on by itself */
          if((c==="rate_limited"||c==="busy"||c==="invalid_json"||c==="empty_completion")&&job.tries<3){
            job.tries++;Q.unshift(job);QD.add(x.id);WAITMSG=c==="rate_limited"?"Can't be used right now. Trying again in a minute…":"Busy for now. Continuing automatically shortly…";redraw(x.id);
            await sleep(c==="invalid_json"||c==="empty_completion"?3000:60000);WAITMSG="";continue;
          }
          ERR[x.id]=window.EZAI?EZAI.errText(e):"Analysis failed.";redraw(x.id);
        }
      }
    }finally{running=false;}
  }
  let WAITMSG="";
  function findItem(id){return [...document.querySelectorAll(".quiz[data-quiz] .qitem")].find(el=>{const y=info(el);return y&&y.id===id;});}
  function redraw(id){document.querySelectorAll(".quiz[data-quiz] .qitem").forEach(el=>{const y=info(el);if(y&&y.id===id)draw(el,y);});}

  /* the page's own explanation text moves into .oexp, so it can step aside when the AI one is there */
  function wrapOrig(ex){
    if(ex.querySelector(":scope > .oexp"))return;
    const keep=n=>n.nodeType===1&&(n.classList.contains("tag")||n.classList.contains("small")||n.classList.contains("aiexp")||n.classList.contains("ansline"));
    const nodes=[...ex.childNodes].filter(n=>!keep(n)&&!(n.nodeType===3&&!n.textContent.trim()));if(!nodes.length)return;
    const w=document.createElement("div");w.className="oexp";nodes[0].before(w);nodes.forEach(n=>w.appendChild(n));
  }
  function draw(it,x){
    const ex=it.querySelector(".expl");if(!ex||ex.hidden)return;
    wrapOrig(ex);
    const c=fixed(x)?{mistake:x.ok?"":String(x.q.w[x.pick]||"").replace(/^錯[：:]\s*/,""),opts:Object.fromEntries(x.q.w.map((w,i)=>[String(i),{why:w}])),point:x.q.pt||"",fixed:1}:CACHE[x.id];
    let sig,html;
    if(c){
      const os=[...it.querySelectorAll(".opt[data-oi]")];
      sig="r2:"+x.id+":"+os.map(o=>o.dataset.oi+o.querySelector(".ab").textContent).join("");
      html='<div class="aih">Explanation</div>'+(c.mistake?'<p class="aimis"><b>Your choice ('+letterOf(it,x.pick)+') is wrong:</b>'+tx(c.mistake)+'</p>':'')+
        /* right or wrong comes from the answer key, not from the AI's own "correct" flag (it sometimes gets it wrong) */
        '<ul>'+os.map(o=>{const a=c.opts[o.dataset.oi];if(!a)return "";if(c.fixed&&c.mistake&&o.dataset.oi===String(x.pick))return "";const L=o.querySelector(".ab").textContent.trim(),ok=o.dataset.oi===String(x.q.a);
          return '<li class="'+(ok?"ok":"no")+(o.dataset.oi===String(x.pick)?" mine":"")+'"><span class="ab">'+L+'</span><span>'+(ok?"<b>Correct.</b>":"")+tx(a.why)+'</span></li>';}).join("")+'</ul>'+
        (c.point?'<p class="aipt">Key point: '+tx(c.point)+'</p>':'');
    }else if(PEND[x.id]){sig="p:"+x.id;html='<div class="aih">Explanation</div><span class="aimsg">Analyzing…</span>';}
    else if(QD.has(x.id)){const m=WAITMSG&&Q[0]&&Q[0].x.id===x.id?WAITMSG:"Queued. This question is next after the ones ahead.";sig="q:"+x.id+m;html='<div class="aih">Explanation</div><span class="aimsg">'+m+'</span>';}
    else if(ERR[x.id]){sig="e:"+x.id+ERR[x.id];html='<div class="aih">Explanation</div><span class="aimsg">'+esc(ERR[x.id])+'</span> <button class="btn aigo" type="button">Try again</button>';}
    else if(!x.ok&&!window.EZ_NOAI){sig="h:"+x.id;html='<span class="aimsg">Set up a free Gemini key on the <a href="../../#ai">home page</a>, and this area will explain why you were wrong and why each of the four options is right or wrong.</span>';}
    else{const old=ex.querySelector(":scope > .aiexp");if(old)old.remove();ex.classList.remove("hasai");return;}
    let box=ex.querySelector(":scope > .aiexp");
    if(box&&box.dataset.sig===sig)return;
    if(!box){box=document.createElement("div");box.className="aiexp";ex.appendChild(box);}
    box.dataset.sig=sig;box.innerHTML=html;
    /* while the AI explanation is on its way, the page's own text steps aside too (it would otherwise show, then vanish) */
    ex.classList.toggle("hasai",!!c||!!PEND[x.id]||QD.has(x.id));
    const b=box.querySelector(".aigo");if(b)b.onclick=()=>{delete ERR[x.id];enqueue(it,x,true);};
  }
  const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));

  /* Gemini often answers with LaTeX ($O(\log n)$, \dots, ^{2}). The page has no math engine, so turn the
     common pieces into plain Unicode / <sup> / <sub> here. Also covers answers cached before this fix. */
  const SYM={log:"log",ln:"ln",dots:"…",ldots:"…",cdots:"⋯",times:"×",cdot:"·",le:"≤",leq:"≤",ge:"≥",geq:"≥",
    neq:"≠",ne:"≠",approx:"≈",equiv:"≡",infty:"∞",to:"→",rightarrow:"→",leftarrow:"←",Rightarrow:"⇒",in:"∈",
    sum:"Σ",pm:"±",lceil:"⌈",rceil:"⌉",lfloor:"⌊",rfloor:"⌋",mid:"|",cup:"∪",cap:"∩",
    alpha:"α",beta:"β",gamma:"γ",delta:"δ",Delta:"Δ",epsilon:"ε",theta:"θ",Theta:"Θ",lambda:"λ",mu:"μ",
    pi:"π",sigma:"σ",omega:"ω",Omega:"Ω"};
  function tex(t){
    let s=t;
    for(let k=0;k<3;k++)s=s.replace(/\\(?:text|mathrm|mathit|mathbf|operatorname)\{([^{}]*)\}/g,"$1")
      .replace(/\\frac\{([^{}]*)\}\{([^{}]*)\}/g,"($1)/($2)").replace(/\\sqrt\{([^{}]*)\}/g,"√($1)");
    s=s.replace(/\\[,;!]|\\quad|\\qquad/g," ").replace(/\\\{/g,"{").replace(/\\\}/g,"}")
      .replace(/\\([a-zA-Z]+)/g,(m,w)=>SYM[w]!==undefined?SYM[w]:w);
    s=s.replace(/\^\{([^{}]*)\}/g,"<sup>$1</sup>").replace(/\^(\S)/g,"<sup>$1</sup>")
      .replace(/_\{([^{}]*)\}/g,"<sub>$1</sub>").replace(/_(\S)/g,"<sub>$1</sub>");
    return s.replace(/[{}]/g,"").trim();
  }
  /* escape first, then convert the math segments (\( \), \[ \] and $ $) */
  const tx=s=>esc(s).replace(/\\\((.+?)\\\)|\\\[(.+?)\\\]|\$([^$\n]+)\$/g,(m,a,b,c)=>tex(a!==undefined?a:b!==undefined?b:c));

  let busy=false;
  function all(){
    if(busy)return;busy=true;
    try{document.querySelectorAll("section.view:not([hidden]) .quiz[data-quiz] .qitem, .quiz[data-quiz]:not(section.view .quiz) .qitem").forEach(it=>{const x=info(it);if(!x)return;
      /* every answered question in the tab you are looking at is analysed by itself, the one just answered first */
      const v=it.closest(".view");const shown=!v||!v.hidden;
      if(FRESH.has(it)){FRESH.delete(it);enqueue(it,x,true);}else if(shown)enqueue(it,x,false);
      draw(it,x);});}
    finally{busy=false;}
  }
  /* an option clicked now: explain it right away */
  document.addEventListener("click",e=>{const o=e.target.closest&&e.target.closest(".quiz[data-quiz] .opt");if(!o)return;const it=o.closest(".qitem");if(it&&!it.querySelector(".opt.right"))FRESH.add(it);},true);
  /* run right away (inside the mutation callback, before the browser paints), so nothing shows half-drawn for a frame */
  const later=()=>{if(busy)return;all();};
  new MutationObserver(ms=>{if(window.EZnoise&&EZnoise(ms))return;later();}).observe(document.body,{childList:true,subtree:true});
  /* only the tab on screen is drawn; opening another tab draws it */
  document.querySelectorAll("section.view").forEach(v=>new MutationObserver(()=>{if(!v.hidden)later();}).observe(v,{attributes:true,attributeFilter:["hidden"]}));
  all();
})();
