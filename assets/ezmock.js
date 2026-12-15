/* EZexams ready-made mock exams (no AI anywhere: the questions, the answers, the model answers and the explanations are all
   written in advance in <subject>/final/mocks.js, built from tools/src/mocks/*.py).

   window.EZMOCKS = [{id, title, mins, intro, parts:[
       {t:"mc", title, pts, qs:[{q, o:[…], a, e, ch}]},          multiple choice: pick once, see the answer and the explanation
       {t:"w",  title, qs:[{q, pts, ch, ans, rub:[[pts, point, regex], …]}]}   written: write, then Check: the model answer and
   ]}]                                                              the scoring points appear; points your answer already covers are
                                                                    ticked for you (plain keyword match), and you can change the ticks.

   Loaded after the page's app.js. It adds one tab per mock (after a separator), and keeps answers in the page's own state so they
   sync like everything else: S.ex2[id].ans["mc-i"] = picked option, S.ex2[id].ans[qid] = written text,
   S.ex2[id].grade[qid] = {score, chk}, with S.ex2[id].at / clr times (ezsync.js merges them question by question). */
(function(){
  const M=window.EZMOCKS;
  if(!M||!M.length||typeof VIEWS==="undefined"||typeof S==="undefined")return;
  const main=document.querySelector("main");if(!main)return;
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  const L="ABCDEFGH";
  const BY={};M.forEach(m=>BY[m.id]=m);
  const st=id=>{S.ex2=S.ex2||{};id=(BY[id]&&BY[id].sk)||id;const x=S.ex2[id]=S.ex2[id]||{ans:{},grade:{}};x.ans=x.ans||{};x.grade=x.grade||{};x.at=x.at||{};x.clr=x.clr||{};return x;};
  const now=()=>Date.now();
  const allQ=m=>{const r=[];m.parts.forEach((p,pi)=>p.qs.forEach((q,qi)=>r.push({p,pi,q,qi,key:(p.t==="mc"?"mc-":"w-")+pi+"-"+qi})));return r;};
  function stat(id){
    const m=BY[id],x=st(id);let n=0,k=0,got=0,tot=0,mcR=0,mcN=0;
    allQ(m).forEach(({p,q,key})=>{n++;
      if(p.t==="mc"){const pts=p.pts||1;tot+=pts;mcN++;const a=x.ans[key];if(a!==undefined&&a!==null){k++;if(+a===q.a){got+=pts;mcR++;}}}
      else{tot+=q.pts;const g=x.grade[key];if(g){k++;got+=+g.score||0;}}});
    return {n,k,got:Math.round(got*10)/10,tot:Math.round(tot*10)/10,mcR,mcN,done:k>=n};
  }

  /* ---- styles (built on the site's quiz classes .opt / .right / .wrong / .expl) ---- */
  const css=document.createElement("style");
  css.textContent=`
.fm .fmbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:6px 0 14px}
.fm .fmbar .score{font-family:var(--f-mono,monospace);font-size:.92em;margin-right:auto}
.fm .fmbar .timer{font-family:var(--f-mono,monospace);font-weight:600}
.fm .fmq{border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin:12px 0;background:var(--paper)}
.fm .fmq .qh{font-family:var(--f-mono,monospace);font-size:.8em;color:var(--muted);margin:0 0 4px}
.fm .fmq .qb{margin:0 0 10px}
.fm .fmq .qb pre{margin:8px 0}
.fm .fmq textarea{width:100%;box-sizing:border-box;min-height:6.5em;font:inherit;padding:8px 10px;border:1px solid var(--line-strong);border-radius:8px;background:var(--bg);color:var(--ink)}
.fm .fmq .wbar{display:flex;gap:8px;align-items:center;margin-top:8px;flex-wrap:wrap}
.fm .fmq .wbar .gs{font-family:var(--f-mono,monospace);font-size:.9em}
.fm .model{margin-top:10px}
.fm .rub{list-style:none;padding:0;margin:8px 0 0}
.fm .rub li{display:flex;gap:8px;align-items:flex-start;padding:5px 0;border-top:1px dashed var(--line)}
.fm .rub li input{margin-top:.35em;flex:0 0 auto}
.fm .rub li .rp{font-family:var(--f-mono,monospace);font-size:.85em;color:var(--muted);flex:0 0 auto;min-width:3.2em}
.fm .opts{display:grid;gap:6px}
.fm .expl{margin-top:8px}
.fm .rep table{width:100%}
`;
  document.head.appendChild(css);

  /* ---- tabs ---- */
  if(VIEWS.length&&VIEWS[VIEWS.length-1][0]!=="|")VIEWS.push(["|"]);
  M.forEach(m=>{if(!VIEWS.some(v=>v[0]===m.id))VIEWS.push([m.id,m.tab||m.title]);});
  const prevState=window.procState;
  window.procState=function(id){
    if(BY[id]){const s=stat(id);return {state:s.k===0?"new":s.done?"terminated":"running",done:s.k,n:s.n};}
    return prevState?prevState(id):{state:"ready",done:0,n:0};
  };

  /* ---- one mock ---- */
  function build(m){
    let sec=document.getElementById(m.id);
    if(!sec){sec=document.createElement("section");sec.setAttribute("role","tabpanel");sec.id=m.id;sec.hidden=true;main.appendChild(sec);}
    sec.className="view fm";   /* an existing tab (e.g. an assignment) is taken over: its old answers stay in the page state under its own key */
    const total=Math.round(10*m.parts.reduce((s,p)=>s+(p.t==="mc"?(p.pts||1)*p.qs.length:p.qs.reduce((a,q)=>a+q.pts,0)),0))/10;
    let h='<div class="vhead"><div class="pcb" data-pcb="'+m.id+'" role="img"></div><p class="vmeta">'+esc(m.kind||"Mock exam")+' · '+m.mins+' min · '+total+' pts</p><h1>'+esc(m.title)+'</h1><p>'+m.intro+'</p></div>';
    h+='<div class="fmbar"><span class="score"></span><span class="timer"></span><button class="btn tbtn" type="button">Start timer</button><button class="btn reset" type="button">Clear answers</button></div>';
    const hasMC=m.parts.some(p=>p.t==="mc"),hasW=m.parts.some(p=>p.t!=="mc");
    h+='<p class="box tip"><span class="lbl">How it works</span>'+(hasMC?'選擇題點一個選項就鎖定，馬上顯示對錯和中文解析。':'')+
      (m.parts.some(p=>p.qs.some(q=>q.parts))?'計算寫在自己的紙或平板上，每個答案填一格（數字取到小數第三位），按「Check」逐格對答案，錯的格子會顯示正確答案，下面附解析；說明題寫在文字框，按 Check 後對照評分要點自己勾。':'')+
      (hasW&&!m.parts.some(p=>p.qs.some(q=>q.parts))?'問答題先寫完再按「Check」：會出現參考答案和評分要點，你的答案已經寫到的要點會先幫你勾起來（關鍵字比對，不是 AI），再自己對照參考答案調整勾選，分數跟著勾選算。':'')+
      '全部題目、答案和解析都是事先寫好的，不需要連線產生。</p>';
    m.parts.forEach((p,pi)=>{
      const pts=p.t==="mc"?(p.pts||1)*p.qs.length:p.qs.reduce((a,q)=>a+q.pts,0);
      h+='<h3>'+esc(p.title)+' ('+pts+' pts)</h3>';
      p.qs.forEach((q,qi)=>{
        const key=(p.t==="mc"?"mc-":"w-")+pi+"-"+qi,no=qi+1;
        if(p.t==="mc"){
          h+='<div class="fmq qitem" data-k="'+key+'"><p class="qh">Q'+no+' · '+(p.pts||1)+' pts · '+esc(q.ch||"")+'</p><div class="qb">'+q.q+'</div><div class="opts">'+
            q.o.map((o,oi)=>'<button type="button" class="opt" data-oi="'+oi+'"><b>('+L[oi].toLowerCase()+')</b> '+o+'</button>').join("")+
            '</div><div class="expl" hidden></div></div>';
        }else if(q.parts){
          h+='<div class="fmq fill" data-k="'+key+'"><p class="qh">Q'+no+' · '+q.pts+' pts · '+esc(q.ch||"")+'</p><div class="fbody"></div></div>';
        }else{
          h+='<div class="fmq" data-k="'+key+'"><p class="qh">Q'+no+' · '+q.pts+' pts · '+esc(q.ch||"")+'</p><div class="qb">'+q.q+'</div>'+
            '<textarea placeholder="Write your answer (English or Chinese is fine)"></textarea>'+
            '<div class="wbar"><button type="button" class="btn primary chk">Check</button><span class="gs"></span></div><div class="model" hidden></div></div>';
        }
      });
    });
    h+='<div class="rep" hidden></div>';
    sec.innerHTML=h;
    wire(m,sec);
  }

  function wire(m,sec){
    const x=()=>st(m.id),qs=allQ(m),Q={};qs.forEach(o=>Q[o.key]=o);
    function showMC(el,o){
      const a=x().ans[o.key];const bs=[...el.querySelectorAll(".opt")],ex=el.querySelector(".expl");
      bs.forEach(b=>{b.disabled=a!==undefined;b.classList.remove("sel","right","wrong");});
      if(a===undefined){ex.hidden=true;return;}
      bs.forEach(b=>{const oi=+b.dataset.oi;if(oi===+a)b.classList.add("sel");if(oi===o.q.a)b.classList.add("right");else if(oi===+a)b.classList.add("wrong");});
      const ok=+a===o.q.a;
      ex.innerHTML='<span class="tag '+(ok?"ok":"no")+'">'+(ok?"Correct":"Wrong, the answer is ("+L[o.q.a].toLowerCase()+")")+'</span><div>'+o.q.e+'</div>';ex.hidden=false;
    }
    function score(o,chk){return Math.round(o.q.rub.reduce((s,r,i)=>s+(chk[i]?r[0]:0),0)*10)/10;}
    function showW(el,o){
      const X=x(),ta=el.querySelector("textarea"),md=el.querySelector(".model"),gs=el.querySelector(".gs"),g=X.grade[o.key];
      if(document.activeElement!==ta)ta.value=X.ans[o.key]||"";
      if(!g){md.hidden=true;gs.textContent="";el.querySelector(".chk").textContent="Check";return;}
      el.querySelector(".chk").textContent="Check again";
      gs.textContent=g.score+" / "+o.q.pts+" pts";
      md.innerHTML='<div class="box en"><span class="lbl">ANSWER</span>'+o.q.ans+'</div><p class="small">評分要點（勾選你的答案有寫到的）：</p><ul class="rub">'+
        o.q.rub.map((r,i)=>'<li><input type="checkbox" data-i="'+i+'"'+(g.chk[i]?" checked":"")+'><span class="rp">'+r[0]+' pts</span><span>'+r[1]+'</span></li>').join("")+'</ul>';
      md.hidden=false;
      md.querySelectorAll("input[type=checkbox]").forEach(cb=>cb.addEventListener("change",()=>{
        const X=x(),G=X.grade[o.key];if(!G)return;G.chk[+cb.dataset.i]=cb.checked?1:0;G.score=score(o,G.chk);X.at[o.key]=now();save();
        gs.textContent=G.score+" / "+o.q.pts+" pts";upd();}));
    }
    /* fill-in question (assets/ezfill.js): ans[key] holds its boxes {a, k, c}, grade[key] its score once checked */
    function showF(el,o){
      const X=x();let g=X.ans[o.key];if(!g||typeof g!=="object")g={};
      window.EZfill.mount(el.querySelector(".fbody"),o.q,g,()=>{
        const X=x();X.ans[o.key]=g;X.at[o.key]=now();
        if(g.c)X.grade[o.key]={score:window.EZfill.score(o.q,g)};
        save();if(g.c)upd();});
    }
    sec.querySelectorAll(".fmq").forEach(el=>{
      const o=Q[el.dataset.k];
      if(el.classList.contains("fill")){showF(el,o);return;}
      if(o.p.t==="mc"){
        el.querySelectorAll(".opt").forEach(b=>b.addEventListener("click",()=>{
          const X=x();if(X.ans[o.key]!==undefined)return;X.ans[o.key]=+b.dataset.oi;X.at[o.key]=now();save();showMC(el,o);upd();}));
        showMC(el,o);
      }else{
        const ta=el.querySelector("textarea");
        ta.addEventListener("input",()=>{const X=x();X.ans[o.key]=ta.value;X.at[o.key]=now();save();});
        el.querySelector(".chk").addEventListener("click",()=>{
          const X=x(),t=ta.value||"";X.ans[o.key]=t;
          const chk=o.q.rub.map(r=>{if(!t.trim()||!r[2])return 0;try{return new RegExp(r[2],"i").test(t)?1:0;}catch(e){return 0;}});
          X.grade[o.key]={score:score(o,chk),chk};X.at[o.key]=now();save();showW(el,o);upd();});
        showW(el,o);
      }
    });
    /* clear: every answered question gets a clear time, so another device's older answer does not come back */
    const rb=sec.querySelector(".reset");
    rb.addEventListener("click",()=>{
      const go=()=>{const X=x(),t=now();Object.keys(Object.assign({},X.ans,X.grade)).forEach(k=>X.clr[k]=t);X.ans={};X.grade={};save();
        sec.querySelectorAll(".fmq").forEach(el=>{const o=Q[el.dataset.k];if(el.classList.contains("fill"))showF(el,o);else if(o.p.t==="mc")showMC(el,o);else{el.querySelector("textarea").value="";showW(el,o);}});upd();window.scrollTo(0,0);};
      if(window.EZundo)EZundo("All answers in "+m.title,go,null,rb);
      else if(rb.dataset.armed){rb.dataset.armed="";rb.textContent="Clear answers";go();}
      else{rb.dataset.armed="1";rb.textContent="Press again to clear";setTimeout(()=>{rb.dataset.armed="";rb.textContent="Clear answers";},3000);}
    });
    /* timer: counts down from the exam length; Start → Pause → Resume */
    const tb=sec.querySelector(".tbtn"),tm=sec.querySelector(".timer");let left=m.mins*60,run=null;
    const fmt=s=>String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");
    tb.addEventListener("click",()=>{
      if(run){clearInterval(run);run=null;tb.textContent="Resume";return;}
      tm.textContent=fmt(left);tb.textContent="Pause";
      run=setInterval(()=>{left--;tm.textContent=fmt(Math.max(left,0));if(left<=0){clearInterval(run);run=null;tm.textContent="Time's up";tb.textContent="Start timer";left=m.mins*60;}},1000);
    });
    function upd(){
      const s=stat(m.id);
      sec.querySelector(".score").textContent="Score "+s.got+" / "+s.tot+" · answered "+s.k+" / "+s.n+(s.mcN?" · multiple choice "+s.mcR+" / "+s.mcN+" correct":"");
      const rep=sec.querySelector(".rep");
      if(s.done){
        const by={},X=x();
        qs.forEach(({p,q,key})=>{const c=q.ch||"?";by[c]=by[c]||[0,0];
          if(p.t==="mc"){by[c][1]+=p.pts||1;if(+X.ans[key]===q.a)by[c][0]+=p.pts||1;}
          else{by[c][1]+=q.pts;by[c][0]+=+((X.grade[key]||{}).score)||0;}});
        let h='<h3>各章得分</h3><table class="prog"><tr><th class="l">Chapter</th><th>Score</th><th></th></tr>';
        Object.keys(by).forEach(c=>{const[r,n]=by[c];const pct=n?r/n:1;const go=c.toLowerCase().replace(/\s+/g,"");
          h+='<tr><td class="l">'+(document.getElementById(go)?'<button class="btn" data-go="'+go+'">'+esc(c)+'</button>':esc(c))+'</td><td>'+(Math.round(r*10)/10)+' / '+n+'</td><td>'+(pct<0.7?"回去複習":"OK")+'</td></tr>';});
        rep.innerHTML=h+'</table>';rep.hidden=false;
      }else rep.hidden=true;
      try{renderTabs(S.last);}catch(e){}
      try{refreshPCB();}catch(e){}
    }
    upd();
    sec._upd=()=>{sec.querySelectorAll(".fmq").forEach(el=>{const o=Q[el.dataset.k];if(el.classList.contains("fill"))showF(el,o);else if(o.p.t==="mc")showMC(el,o);else showW(el,o);});upd();};
  }

  M.forEach(build);
  /* another device's answers arrive through ezsync: redraw */
  addEventListener("ezsync:applied",()=>M.forEach(m=>{const s=document.getElementById(m.id);if(s&&s._upd)s._upd();}));
  try{renderTabs(S.last);}catch(e){}
  /* the page was opened on a mock tab (link or last visit): app.js did not know the tab yet and showed Home, so open it now */
  const O=window.EZMOCK_OPEN||{},h=location.hash.slice(1),want=BY[h]?h:BY[O.hash]?O.hash:(!O.hash&&BY[O.last])?O.last:null;
  if(want)try{show(want,false);}catch(e){}
})();
