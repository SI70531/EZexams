/* Animated second-chance (clock) figure: the hand walks the ring, clears 1-bits and stops at the first 0.
   Plays when it scrolls into view (and again after it leaves); Back / Play / Next step through it. UI only. */
(function(){
  const PAGES=["A","B","C","D","E"],BITS=[1,1,0,1,0],C=[160,108],R=80,NS="http://www.w3.org/2000/svg";
  /* hand: which page it points at; cleared: how many 1-bits are already cleared */
  const STEPS=[
    {hand:0,cleared:0,en:"Start: a page fault needs a victim. The hand points at A, the oldest page in FIFO order.",zh:"開始：發生分頁錯誤，需要挑一頁換掉。指針停在 A（FIFO 順序中最舊的頁）。"},
    {hand:0,cleared:1,en:"A's reference bit is 1: it was used recently, so clear the bit to 0 and keep A (second chance).",zh:"A 的參考位元是 1：最近被用過，所以把位元清成 0，A 留下（給第二次機會）。"},
    {hand:1,cleared:1,en:"Move the hand clockwise to the next page, B.",zh:"指針順時針移到下一頁 B。"},
    {hand:1,cleared:2,en:"B's bit is also 1: clear it to 0 and keep B.",zh:"B 的位元也是 1：清成 0，B 留下。"},
    {hand:2,cleared:2,en:"Move the hand to C.",zh:"指針移到 C。"},
    {hand:2,cleared:2,victim:2,en:"C's bit is 0: it has not been used since the last pass, so C is the victim and is replaced.",zh:"C 的位元是 0：沒有再被用過，所以 C 就是犧牲頁，換掉它。"}
  ];
  const css=`.ck svg{display:block;width:100%;max-width:720px;margin:0 auto;height:auto}
.ck .ck-ring,.ck .ck-pg,.ck .ck-hand,.ck .ck-log{transition:opacity .5s ease,transform .7s cubic-bezier(.45,0,.2,1)}
.ck .ck-pg,.ck .ck-pg rect,.ck .ck-pg text{transform-box:fill-box;transform-origin:50% 50%}
.ck .ck-pg rect{fill:#fff6e0;stroke:#8a5a00;transition:fill .4s,stroke .4s,stroke-width .4s}
.ck .ck-pg.on rect{stroke:#b3261e;stroke-width:2.6}
.ck .ck-pg.victim rect{fill:#dbe8fb;stroke:#1f5fbf;stroke-width:2.6}
.ck .ck-pg.flip text{animation:ckflip .6s ease}
.ck .ck-pg.victim{animation:ckpop .7s ease 2}
@keyframes ckflip{0%{transform:none}45%{transform:scaleY(0)}100%{transform:none}}
@keyframes ckpop{50%{transform:scale(1.18)}}
.ck .ck-hand{transform-box:view-box;transform-origin:${C[0]}px ${C[1]}px}
.ck .off{opacity:0}
.ck .ck-pg.off{transform:scale(.6)}
.ck .ck-note{min-height:5.2em;margin:8px auto;max-width:720px;text-align:center}
.ck .ck-note .zhn{display:block}
.ck .ck-ctl{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;align-items:center;margin:4px 0 10px}`;
  const st=document.createElement("style");st.textContent=css;document.head.appendChild(st);

  function build(box){
    const svg=box.querySelector("svg"),cap=box.querySelector(".cap");
    const el=(tag,at,parent)=>{const e=document.createElementNS(NS,tag);for(const k in at)e.setAttribute(k,at[k]);(parent||svg).appendChild(e);return e;};
    svg.textContent="";svg.setAttribute("viewBox","0 0 620 205");svg.removeAttribute("width");
    const ring=el("circle",{class:"ck-ring",cx:C[0],cy:C[1],r:R,fill:"none",stroke:"#1d2433","stroke-dasharray":"5 4"});
    const hand=el("g",{class:"ck-hand"});
    el("line",{x1:C[0],y1:C[1],x2:C[0],y2:C[1]-48,stroke:"#b3261e","stroke-width":2.6},hand);
    el("path",{d:`M${C[0]-6},${C[1]-47}L${C[0]},${C[1]-61}L${C[0]+6},${C[1]-47}z`,fill:"#b3261e"},hand);
    el("circle",{cx:C[0],cy:C[1],r:4,fill:"#b3261e"},hand);
    const pg=PAGES.map((p,i)=>{
      const a=(i*72-90)*Math.PI/180,x=C[0]+R*Math.cos(a),y=C[1]+R*Math.sin(a),g=el("g",{class:"ck-pg"});
      el("rect",{x:x-26,y:y-14,width:52,height:28,rx:5},g);
      const t=el("text",{x:x,y:y+4.5,"text-anchor":"middle","font-size":13},g);
      return{g,t};
    });
    const logs=[["A has bit 1 → clear to 0, move on",48,1],["B has bit 1 → clear to 0, move on",98,3],["C has bit 0 → C is the victim",158,5]].map(([s,y,at])=>{
      const t=el("text",{class:"ck-log",x:300,y:y,"font-size":13},svg);t.textContent=s;
      if(at===5){t.setAttribute("fill","#1f5fbf");t.setAttribute("font-weight","bold");}
      return{t,at};
    });
    const note=document.createElement("p");note.className="ck-note";note.setAttribute("aria-live","polite");
    const ctl=document.createElement("div");ctl.className="ck-ctl";
    const btn=label=>{const b=document.createElement("button");b.type="button";b.className="btn";b.textContent=label;ctl.appendChild(b);return b;};
    const back=btn("← Back"),play=btn("Play"),next=btn("Next →"),count=document.createElement("span");ctl.appendChild(count);
    box.insertBefore(note,cap);box.insertBefore(ctl,cap);

    /* narrow screens: the three log lines go under the ring so the drawing stays readable */
    const fit=()=>{
      const narrow=box.clientWidth>0&&box.clientWidth<560;
      svg.setAttribute("viewBox",narrow?"20 0 280 280":"0 0 620 205");
      logs.forEach((l,i)=>{l.t.setAttribute("x",narrow?160:300);l.t.setAttribute("y",narrow?222+i*24:[48,98,158][i]);l.t.setAttribute("text-anchor",narrow?"middle":"start");});
    };
    fit();if("ResizeObserver"in window)new ResizeObserver(fit).observe(box);
    let k=0,timers=[],playing=false,prevCleared=0;
    const stop=()=>{timers.forEach(clearTimeout);timers=[];playing=false;play.textContent=k===STEPS.length-1?"Replay":"Play";};
    const later=(f,ms)=>timers.push(setTimeout(f,ms));
    function show(n){
      k=n;const s=STEPS[n];
      hand.style.transform=`rotate(${s.hand*72}deg)`;
      pg.forEach((p,i)=>{
        const bit=i<s.cleared?0:BITS[i];
        p.t.textContent=PAGES[i]+":"+bit;
        p.g.classList.toggle("flip",i>=prevCleared&&i<s.cleared);
        p.g.classList.toggle("on",i===s.hand&&s.victim!==i);
        p.g.classList.toggle("victim",s.victim===i);
      });
      prevCleared=s.cleared;
      logs.forEach(l=>l.t.classList.toggle("off",n<l.at));
      note.textContent=s.en;const z=document.createElement("span");z.className="zhn";z.textContent=s.zh;note.appendChild(z);
      back.disabled=n===0;next.disabled=n===STEPS.length-1;count.textContent=`Step ${n} / ${STEPS.length-1}`;
    }
    function run(){
      playing=true;play.textContent="Pause";
      const tick=()=>{if(k>=STEPS.length-1){stop();return;}show(k+1);later(tick,2200);};
      later(tick,1400);
    }
    /* backdrop first, then the pages one by one, then the hand, then the walk */
    function intro(){
      stop();prevCleared=0;show(0);
      const parts=[ring,...pg.map(p=>p.g),hand];
      parts.forEach(e=>e.classList.add("off"));
      playing=true;play.textContent="Pause";
      parts.forEach((e,i)=>later(()=>e.classList.remove("off"),80+i*170));
      later(run,80+parts.length*170);
    }
    const reveal=()=>{[ring,hand,...pg.map(p=>p.g)].forEach(e=>e.classList.remove("off"));};
    back.onclick=()=>{stop();reveal();prevCleared=STEPS[k-1].cleared;show(k-1);play.textContent="Play";};
    next.onclick=()=>{stop();reveal();show(k+1);stop();};
    play.onclick=()=>{
      if(playing){stop();reveal();return;}
      reveal();if(k===STEPS.length-1){intro();return;}
      run();
    };
    show(0);
    let seen=false;
    new IntersectionObserver(es=>es.forEach(e=>{
      if(!e.isIntersecting){if(seen){seen=false;stop();}}
      else if(!seen&&e.intersectionRatio>=.4){seen=true;intro();}
    }),{threshold:[0,.4]}).observe(svg);
  }
  document.querySelectorAll("[data-clock]").forEach(build);
})();
