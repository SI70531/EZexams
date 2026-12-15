/* EZexams fill-in answers: one box per answer, checked on the spot, no AI.

   A question with parts:  q = {title?, intro?, q?, ans, parts:[{t, pts, f:[field, …]}]}
   A field is one of
     {l, v, tol}                 a number: accepts .123, 0.123, 12.3%, 1/5, $2,131.40, −0.5; right if within tol
     {l, s, alt?}                a short text: compared without spaces, case and commas (postfix, a traversal, a hex address)
     {l, opts:[…], v}            a choice from a list
     {l, rub:[[pts, point, regex], …]}   an explanation: a text box; after Check the scoring points appear, the ones the
                                 answer already mentions are ticked (keyword match), and you change the ticks yourself
   A part's points are split evenly over its number / text / choice boxes; an explanation box scores its ticked points.

   State of one question (kept by the caller, so it syncs with the page): g = {a:{"pi-fi": value}, k:{"pi-fi": [ticks]}, c: 1 once checked}
   EZfill.mount(el, q, g, save)  draws the question into el and keeps g up to date (save() after every change)
   EZfill.score(q, g)            points earned (null until checked) */
(function(){
  if(window.EZfill)return;
  const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
  function num(t){
    t=String(t==null?"":t).trim().replace(/[$,\s，]/g,"").replace(/[−–—]/g,"-").replace(/^[≈~=]+/,"");
    if(!t)return null;
    let m=t.match(/^(-?\d*\.?\d+)\/(\d*\.?\d+)$/);if(m)return +m[1]/+m[2];
    m=t.match(/^(-?\d*\.?\d+)%$/);if(m)return +m[1]/100;
    return /^-?\d*\.?\d+(e-?\d+)?$/i.test(t)?+t:null;
  }
  const norm=t=>String(t==null?"":t).toLowerCase().replace(/[−–—]/g,"-").replace(/[×✕]/g,"*").replace(/÷/g,"/").replace(/->|→/g,".").replace(/[\s,，、;；{}"'`。]+/g,"").replace(/^0x/,"");
  const kind=f=>f.rub?"ex":f.opts?"ch":f.s!=null?"tx":"nu";
  function right(f,a){
    const k=kind(f);
    if(k==="ch")return a!==undefined&&a!==null&&a!==""&&+a===f.v;
    if(k==="tx"){const n=norm(a);return !!n&&[f.s].concat(f.alt||[]).some(s=>norm(s)===n);}
    if(k==="nu"){const x=num(a);return x!==null&&Math.abs(x-f.v)<=(f.tol==null?.0015:f.tol)+1e-12;}
    return false;
  }
  const show=f=>{const k=kind(f);if(k==="ch")return f.opts[f.v];if(k==="tx")return f.s;const v=f.v;
    return Math.abs(v)<1&&v!==0?String(v).replace(/^(-?)0\./,"$1."):String(v);};
  function exPts(f,ticks){return f.rub.reduce((s,r,i)=>s+((ticks||[])[i]?r[0]:0),0);}
  function score(q,g){
    if(!g||!g.c)return null;let s=0;
    q.parts.forEach((p,pi)=>{
      const auto=p.f.map((f,fi)=>[f,fi]).filter(([f])=>!f.rub);
      if(auto.length){const ok=auto.filter(([f,fi])=>right(f,(g.a||{})[pi+"-"+fi])).length;
        const exMax=p.f.filter(f=>f.rub).reduce((a,f)=>a+f.rub.reduce((b,r)=>b+r[0],0),0);
        s+=(p.pts-exMax)*ok/auto.length;}
      p.f.forEach((f,fi)=>{if(f.rub)s+=exPts(f,(g.k||{})[pi+"-"+fi]);});
    });
    return Math.round(s*10)/10;
  }
  let css=false;
  function addCss(){
    if(css)return;css=true;
    const st=document.createElement("style");
    st.textContent=`
.ezfill .parts{margin:.4em 0 .6em;padding-left:1.4em}
.ezfill .parts>li{margin:.6em 0}
.ezfill .parts.one{list-style:none;padding-left:0}
.ezfill .fl{display:flex;flex-wrap:wrap;gap:8px 14px;margin-top:4px}
.ezfill .fd{display:flex;align-items:center;gap:6px;font-size:.92em;max-width:100%}
.ezfill .fd.wide{flex:1 1 100%}
.ezfill .fd label{color:var(--muted)}
.ezfill .fd input,.ezfill .fd select{font:inherit;font-size:.95em;width:9em;max-width:100%;padding:4px 8px;border:1px solid var(--line-strong,var(--line));border-radius:7px;background:var(--bg);color:var(--ink)}
.ezfill .fd.wide input{flex:1;width:auto}
.ezfill .fd select{width:auto}
.ezfill .fd.ex{flex-direction:column;align-items:stretch;flex:1 1 100%}
.ezfill .fd.ex textarea{width:100%;box-sizing:border-box;min-height:5em;font:inherit;padding:8px 10px;border:1px solid var(--line-strong,var(--line));border-radius:8px;background:var(--bg);color:var(--ink)}
.ezfill .fd.ok input,.ezfill .fd.ok select{border-color:var(--ok,#2f9e78);box-shadow:0 0 0 1px var(--ok,#2f9e78)}
.ezfill .fd.no input,.ezfill .fd.no select{border-color:var(--seal,#c2452d);box-shadow:0 0 0 1px var(--seal,#c2452d)}
.ezfill .fd .mk{font-size:.85em;font-family:var(--f-mono,monospace)}
.ezfill .fd.ok .mk{color:var(--ok,#2f9e78)}.ezfill .fd.no .mk{color:var(--seal,#c2452d)}
.ezfill .rub{list-style:none;padding:0;margin:6px 0 0}
.ezfill .rub li{display:flex;gap:8px;align-items:flex-start;padding:4px 0;border-top:1px dashed var(--line);font-size:.92em}
.ezfill .rub li input{margin-top:.35em}
.ezfill .rub .rp{font-family:var(--f-mono,monospace);font-size:.82em;color:var(--muted);min-width:3.2em}
.ezfill .wbar{display:flex;gap:10px;align-items:center;margin-top:8px;flex-wrap:wrap}
.ezfill .gs{font-family:var(--f-mono,monospace);font-size:.9em}
.ezfill .model{margin-top:10px}`;
    document.head.appendChild(st);
  }
  function mount(el,q,g,save){
    addCss();
    g.a=g.a||{};g.k=g.k||{};
    el.classList.add("ezfill");
    const one=q.parts.length===1&&!q.parts[0].t;   /* a single unnamed part: just its boxes, no numbering */
    let h=(q.title||q.intro?'<div class="qb"><p>'+(q.title?'<b>'+q.title+'.</b> ':'')+(q.intro||"")+'</p></div>':(q.q?'<div class="qb">'+q.q+'</div>':""))+'<ol class="parts'+(one?' one':'')+'">';
    q.parts.forEach((p,pi)=>{
      h+='<li>'+p.t+(p.pts&&!one?' <span class="small" style="color:var(--muted)">('+p.pts+' pts)</span>':'')+'<div class="fl">';
      p.f.forEach((f,fi)=>{const k=kind(f),key=pi+"-"+fi;
        if(k==="ex")h+='<div class="fd ex" data-k="'+key+'"><label>'+esc(f.l||"")+'</label><textarea placeholder="Explain in a few lines (English or Chinese)"></textarea><ul class="rub" hidden></ul></div>';
        else h+='<span class="fd'+(k==="tx"&&(f.s||"").length>10?" wide":"")+'" data-k="'+key+'"><label>'+esc(f.l||"")+'</label>'+
          (k==="ch"?'<select><option value="">choose</option>'+f.opts.map((o,oi)=>'<option value="'+oi+'">'+esc(o)+'</option>').join("")+'</select>'
                   :'<input autocomplete="off" autocapitalize="off" spellcheck="false"'+(k==="nu"?' inputmode="decimal"':'')+'>')+'<span class="mk"></span></span>';});
      h+='</div></li>';});
    h+='</ol><div class="wbar"><button type="button" class="btn primary chk">Check</button><span class="gs"></span></div><div class="model" hidden><div class="box en"><span class="lbl">ANSWER</span>'+q.ans+'</div></div>';
    el.innerHTML=h;
    const fd=key=>{const[pi,fi]=key.split("-").map(Number);return q.parts[pi].f[fi];};
    el.querySelectorAll(".fd").forEach(d=>{
      const inp=d.querySelector("input,select,textarea"),key=d.dataset.k;
      inp.value=g.a[key]==null?"":g.a[key];
      const keep=()=>{g.a[key]=inp.value;save();};
      inp.addEventListener("input",keep);inp.addEventListener("change",keep);
      if(inp.tagName==="INPUT")inp.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();el.querySelector(".chk").click();}});
    });
    function draw(){
      const on=!!g.c;
      el.querySelector(".model").hidden=!on;
      el.querySelector(".chk").textContent=on?"Check again":"Check";
      const sc=score(q,g),tot=q.parts.reduce((a,p)=>a+p.pts,0);
      el.querySelector(".gs").textContent=on?sc+" / "+tot+" pts":"";
      el.querySelectorAll(".fd").forEach(d=>{
        const key=d.dataset.k,f=fd(key),mk=d.querySelector(".mk");
        if(f.rub){
          const ul=d.querySelector(".rub");ul.hidden=!on;if(!on)return;
          const t=g.k[key]||[];
          ul.innerHTML=f.rub.map((r,i)=>'<li><input type="checkbox" data-i="'+i+'"'+(t[i]?" checked":"")+'><span class="rp">'+r[0]+' pts</span><span>'+r[1]+'</span></li>').join("");
          ul.querySelectorAll("input").forEach(cb=>cb.addEventListener("change",()=>{const T=g.k[key]=g.k[key]||[];T[+cb.dataset.i]=cb.checked?1:0;save();draw();}));
          return;
        }
        d.classList.remove("ok","no");mk.textContent="";
        if(!on)return;
        const ok=right(f,g.a[key]);d.classList.add(ok?"ok":"no");mk.textContent=ok?"✓":"✗ "+show(f);
      });
    }
    el.querySelector(".chk").addEventListener("click",()=>{
      el.querySelectorAll(".fd").forEach(d=>{const key=d.dataset.k,f=fd(key),v=d.querySelector("input,select,textarea").value;g.a[key]=v;
        if(f.rub)g.k[key]=f.rub.map(r=>{if(!String(v).trim()||!r[2])return 0;try{return new RegExp(r[2],"i").test(v)?1:0;}catch(e){return 0;}});});
      g.c=1;save();draw();
    });
    draw();
    el._ezfillDraw=draw;
  }
  window.EZfill={mount,score,right,num,norm,show};
})();
