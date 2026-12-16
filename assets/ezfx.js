/* EZexams interaction layer (UI only: never touches questions, answers or saved progress).
   - reading-progress line at the very top, glassy sticky header
   - each tab slides in when opened; notes, cards and questions rise in as they scroll into view
   - typed "$ ..." prompt lines, ripple on every button press, cursor spotlight on cards
   - home tickets tilt toward the cursor with a moving shine
   - answering a multiple-choice question: the right option pops with a burst, a wrong one shakes
   - back-to-top button shows a ring of how far down the page you are
   Colours come from the page's theme tokens, so light and dark mode both work. Loaded with defer on every page. */
(function(){
  if(window.__ezfx)return;window.__ezfx=1;
  const css=`
#fxbar{position:fixed;left:0;top:0;height:3px;width:100%;z-index:60;pointer-events:none;transform-origin:0 50%;transform:scaleX(0);
  background:linear-gradient(90deg,var(--seal),var(--brass) 55%,var(--indigo));box-shadow:0 0 16px 2px color-mix(in srgb,var(--seal) 70%,transparent),0 0 30px color-mix(in srgb,var(--brass) 40%,transparent)}
.top{background:color-mix(in srgb,var(--bg) 80%,transparent)!important;-webkit-backdrop-filter:saturate(1.4) blur(12px);backdrop-filter:saturate(1.4) blur(12px)}
@keyframes fxenter{from{opacity:0;transform:translateY(34px) scale(.985)}60%{opacity:1}to{opacity:1;transform:none}}
.view.fx-enter{animation:fxenter .6s cubic-bezier(.2,1,.3,1)}
.fx-rv{opacity:0;transform:translateY(46px) scale(.96) rotate(.6deg);transition:opacity .7s cubic-bezier(.2,.9,.25,1),transform .8s cubic-bezier(.2,1.2,.3,1)}
.fx-rv.fx-in{opacity:1;transform:none}
@supports (animation-timeline:view()){
.fx-sv{animation:fxsin linear forwards;animation-timeline:view();animation-range:entry 0% entry 100%}   /* no fade-out on the way up: a block that is still on screen (e.g. right under the tab bar after a jump) must stay visible */
.fx-sv.fx-rv{transition:none}
@keyframes fxsin{from{opacity:0;transform:translateY(34px) scale(.97)}to{opacity:1;transform:none}}
}

@keyframes fxrise{from{opacity:0;transform:translateY(34px) scale(.94)}to{opacity:1;transform:none}}
.vhead h1,.hero h1{animation:fxrise .95s cubic-bezier(.2,1.1,.3,1) both}
.vhead p,.hero p{animation:fxrise .95s .16s cubic-bezier(.2,1.1,.3,1) both}
.fx-typing::after{content:"";display:inline-block;width:.55em;height:1.05em;margin-left:3px;vertical-align:-2px;background:currentColor;animation:fxcaret .8s steps(1) infinite}
@keyframes fxcaret{50%{opacity:0}}
.fx-host{position:relative}
.fx-rip{position:absolute;inset:0;border-radius:inherit;overflow:hidden;pointer-events:none;z-index:0}
.fx-rip i{position:absolute;border-radius:50%;transform:scale(.15);opacity:.34;background:currentColor;animation:fxrip .85s cubic-bezier(.1,.7,.3,1) forwards}
@keyframes fxrip{to{transform:scale(1);opacity:0}}
.btn,.opt,.ezout,.syncchip,.themebtn,#tabs [data-go]{transition:transform .12s ease,box-shadow .2s ease,border-color .15s,background .15s,color .15s}
.btn:active:not([disabled]),.opt:active:not([disabled]),.ezout:active,.syncchip:active,.themebtn:active{transform:translateY(2px) scale(.95)}
@media (hover:hover){.btn:hover:not([disabled]),.ezout:hover,.themebtn:hover{transform:translateY(-2px) scale(1.04)}}
.btn:hover:not([disabled]){box-shadow:0 3px 10px -4px color-mix(in srgb,var(--ink) 35%,transparent)}
@media (hover:hover){.opt:hover:not([disabled]){transform:translateX(9px);box-shadow:-5px 0 0 var(--brass)}}
.opt:hover:not([disabled]) .ab{border-color:var(--brass);color:var(--seal)}
.opt .ab{transition:background .2s,border-color .2s,color .2s,transform .25s cubic-bezier(.3,1.6,.5,1)}
#tabs [data-go]:hover{transform:translateY(-3px) scale(1.06)}
.qitem,.exq,.rvsec,.syncbox,.plan .day,.next{--mx:-999px;--my:-999px}
.qitem,.rvsec{transition:border-color .2s,box-shadow .25s,transform .25s}
.qitem:hover,.rvsec:hover{border-color:var(--line-strong);box-shadow:0 10px 26px -18px color-mix(in srgb,var(--ink) 55%,transparent)}
.qitem,.rvsec,.syncbox{background-image:radial-gradient(420px circle at var(--mx) var(--my),color-mix(in srgb,var(--indigo) 8%,transparent),transparent 62%)}
@keyframes fxpop{0%{transform:scale(1)}30%{transform:scale(1.09) rotate(-.8deg)}55%{transform:scale(.98) rotate(.5deg)}100%{transform:scale(1)}}
@keyframes fxabpop{0%{transform:scale(.3) rotate(-90deg)}55%{transform:scale(1.7) rotate(12deg)}100%{transform:scale(1)}}
@keyframes fxring{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--ok) 70%,transparent),0 0 0 0 color-mix(in srgb,var(--ok) 40%,transparent)}100%{box-shadow:0 0 0 26px transparent,0 0 0 52px transparent}}
@keyframes fxshake{10%{transform:translateX(-16px) rotate(-1.6deg)}25%{transform:translateX(14px) rotate(1.3deg)}40%{transform:translateX(-11px) rotate(-1deg)}55%{transform:translateX(8px)}70%{transform:translateX(-4px)}85%{transform:translateX(2px)}}
@keyframes fxbad{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--seal) 70%,transparent)}100%{box-shadow:0 0 0 22px transparent}}
.opt.fx-good{animation:fxpop .6s cubic-bezier(.3,1.5,.5,1),fxring 1s ease-out}
.opt.fx-good .ab{animation:fxabpop .6s cubic-bezier(.3,1.6,.5,1)}
.opt.fx-bad{animation:fxshake .6s ease,fxbad .7s ease-out}
.fx-spark{position:fixed;width:var(--sz,9px);height:var(--sz,9px);border-radius:50%;pointer-events:none;z-index:70;animation:fxspark var(--t,.9s) cubic-bezier(.15,.7,.3,1) forwards}
.fx-spark.star{border-radius:0;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)}
@keyframes fxspark{from{transform:translate(-50%,-50%) scale(1.2) rotate(0);opacity:1}70%{opacity:1}to{transform:translate(calc(-50% + var(--dx)),calc(-50% + var(--dy) + 46px)) scale(.2) rotate(var(--rot,200deg));opacity:0}}
.fx-pts{position:fixed;z-index:71;pointer-events:none;font:700 17px/1 var(--f-mono);color:var(--ok);text-shadow:0 2px 10px color-mix(in srgb,var(--ok) 50%,transparent);animation:fxpts 1.1s cubic-bezier(.2,.8,.3,1) forwards}
@keyframes fxpts{from{transform:translate(-50%,0) scale(.4);opacity:0}20%{transform:translate(-50%,-14px) scale(1.4);opacity:1}to{transform:translate(-50%,-70px) scale(1);opacity:0}}
.ticket.fx-tilt{transform-style:preserve-3d;will-change:transform}   /* only while tilting: a resting card stays a flat layer, so its text is drawn sharp */
.ticket.fx-tilt{transition:transform .08s linear,box-shadow .2s}
.ticket.fx-tilt{animation:none!important;opacity:1}   /* a short ticket also carries the scroll-in animation (fx-sv), whose transform would override the tilt */
.ticket .fx-shine{position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:2;opacity:0;transition:opacity .25s;
  background:radial-gradient(360px circle at var(--mx) var(--my),color-mix(in srgb,#fff 48%,transparent),transparent 60%);mix-blend-mode:soft-light}
.ticket:hover .fx-shine{opacity:1}
.totop{transition:transform .2s,opacity .25s}
.totop .fx-ring{position:absolute;inset:-5px;pointer-events:none}
.totop .fx-ring path{fill:none;stroke:var(--seal);stroke-width:2.5;stroke-linecap:round}
@media print{#fxbar{display:none}.fx-rv{opacity:1;transform:none}}`;
  const st=document.createElement("style");st.id="ezfx-css";st.textContent=css;document.head.appendChild(st);
  const raf=f=>{let q=false;return(...a)=>{if(q)return;q=true;requestAnimationFrame(()=>{q=false;f(...a);});};};
  const tok=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();

  /* reading progress */
  const bar=document.createElement("div");bar.id="fxbar";document.body.appendChild(bar);
  /* progress counts the lecture notes only: it runs from the top of the page to where the questions start (score bar, Part 1 or first quiz box) */
  const notesEnd=()=>{let best=Infinity;document.querySelectorAll(".mcscore,h2.part,[data-quiz]").forEach(e=>{if(!e.offsetParent&&getComputedStyle(e).position!=="fixed")return;const t=e.getBoundingClientRect().top+scrollY;if(t<best)best=t;});return best;};
  const onScroll=raf(()=>{const h=document.documentElement,qs=notesEnd(),max=(qs<Infinity&&qs>innerHeight?qs-innerHeight*0.6:h.scrollHeight-innerHeight),p=max>0?Math.min(1,scrollY/max):0;
    bar.style.transform="scaleX("+p+")";ring(p);});
  addEventListener("scroll",onScroll,{passive:true});addEventListener("resize",onScroll);
  /* safety net: anything armed for reveal that is on screen (or already scrolled past) but was never revealed by the
     observer (tab switches, layout shifts, iOS pausing observers) is shown, so notes never stay blank */
  const sweep=()=>{const vh=innerHeight;document.querySelectorAll(".fx-sv").forEach(el=>{const q=el.getBoundingClientRect();if(q.height>=vh*.7||(q.top>=0&&q.bottom<=vh&&+getComputedStyle(el).opacity<.95))el.classList.remove("fx-sv");});document.querySelectorAll(".fx-rv:not(.fx-in)").forEach(el=>{const r=el.getBoundingClientRect();if(!r.height&&!r.width)return;if(r.top<vh*0.98){el.classList.add("fx-in");try{io&&io.unobserve(el);}catch(e){}}});};
  addEventListener("scroll",raf(sweep),{passive:true});addEventListener("pageshow",sweep);document.addEventListener("visibilitychange",()=>{if(!document.hidden)sweep();});
  setInterval(sweep,1500);

  /* back-to-top ring */
  let ringC=null;
  /* drawn in real pixels (the button's own size), so the share of the ring that is filled matches how far down
     the page you are; the ring starts at the top middle and runs clockwise */
  let ringS=null,ringLen=0,ringWH="";
  function ring(p){
    const t=document.getElementById("toTop");if(!t)return;
    const NS="http://www.w3.org/2000/svg";
    if(!ringC){ringS=document.createElementNS(NS,"svg");ringS.setAttribute("class","fx-ring");ringC=document.createElementNS(NS,"path");ringS.appendChild(ringC);t.appendChild(ringS);}
    const W=t.offsetWidth+10,H=t.offsetHeight+10;if(W<12||H<12)return;
    if(ringWH!==W+"x"+H){ringWH=W+"x"+H;
      ringS.setAttribute("viewBox","0 0 "+W+" "+H);ringS.setAttribute("width",W);ringS.setAttribute("height",H);
      const x=1.5,y=1.5,w=W-3,h=H-3,r=Math.min(11,w/2,h/2),cx=x+w/2;
      ringC.setAttribute("d","M"+cx+" "+y+"H"+(x+w-r)+"A"+r+" "+r+" 0 0 1 "+(x+w)+" "+(y+r)+"V"+(y+h-r)+"A"+r+" "+r+" 0 0 1 "+(x+w-r)+" "+(y+h)+
        "H"+(x+r)+"A"+r+" "+r+" 0 0 1 "+x+" "+(y+h-r)+"V"+(y+r)+"A"+r+" "+r+" 0 0 1 "+(x+r)+" "+y+"Z");
      ringLen=ringC.getTotalLength();ringC.setAttribute("stroke-dasharray",String(ringLen));}
    ringC.setAttribute("stroke-dashoffset",String(ringLen*(1-p)));
  }

  /* typed prompt lines ($ ls ~/exams, $ Operating Systems · Midterm, ...) */
  function type(el){
    if(!el||el.dataset.fxTyped)return;el.dataset.fxTyped=1;
    if(window.EZDATES)EZDATES.fill(el);   /* an exam date inside the line is filled in before it is typed out */
    const full=el.textContent;if(!full.trim()||full.length>60)return;
    el.textContent="";el.classList.add("fx-typing");let i=0;
    /* about a person's typing pace: 90–170 ms a key, a short pause after a space or punctuation, the caret
       blinking a moment before and after */
    const gap=ch=>90+Math.random()*80+(/[\s·,.:/~-]/.test(ch)?110:0);
    const step=()=>{el.textContent=full.slice(0,++i);if(i<full.length)setTimeout(step,gap(full[i-1]));else setTimeout(()=>el.classList.remove("fx-typing"),1200);};
    setTimeout(step,500);
  }
  document.querySelectorAll(".hero .prompt").forEach(type);

  /* scroll reveal: blocks below the fold rise in when they arrive */
  const SEL=".view>*:not(.vhead):not(script):not(style),.view .note>*,.qitem,.exq,.rvchh,.ticket,.tickets>*,main>section>*,.wrap>section>*";
  const io="IntersectionObserver" in window?new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("fx-in");io.unobserve(e.target);}});},{rootMargin:"0px 0px -6% 0px",threshold:.04}):null;
  /* only the tab on screen, and only blocks within a few screens below: farther ones just appear normally.
     All positions are read first and the classes written after, so the browser lays the page out once. */
  function arm(root){
    const vh=innerHeight,scope=root===document?[...document.querySelectorAll("section.view:not([hidden])")]:[root];
    const roots=scope.length?scope:[document];
    if(false){   /* scroll-position fade (view() timeline) disabled: with the page zoom it could leave blocks stuck invisible mid-screen */      /* every block fades in and out as it crosses the screen edges while scrolling (only blocks that fit on screen; nested ones fade with their parent) */
      const cand=[];roots.forEach(r=>r.querySelectorAll(SEL).forEach(el=>{if(!el.dataset.fxSv&&el.tagName!=="PRE"&&!el.closest("#ezgate,.ezs-panel,.wcard,details:not([open])"))cand.push(el);   /* code blocks (pre) are never revealed: they show in full at once */}));
      const rc=cand.map(el=>el.getBoundingClientRect());
      cand.forEach((el,i)=>{if(!rc[i].height)return;el.dataset.fxSv=1;if(rc[i].height<vh*.7&&!el.parentElement.closest(".fx-sv"))el.classList.add("fx-sv");});
    }
    if(!io)return;
    const els=[];roots.forEach(r=>r.querySelectorAll(SEL).forEach(el=>{if(!el.dataset.fxRv&&el.tagName!=="PRE"&&!el.closest("#ezgate,.ezs-panel,.wcard,details:not([open])"))els.push(el);}));
    const rects=els.map(el=>el.getBoundingClientRect());
    els.forEach((el,i)=>{const r=rects[i];if(!r.height)return;el.dataset.fxRv=1;   /* hidden: armed again when its tab opens */
      if(r.top<vh*.92||r.top>vh*4)return;                             /* on screen already, or far below: no animation */
      el.classList.add("fx-rv");io.observe(el);});
  }
  /* an element something wants to scroll to (jump, search, glow) must not be invisible */
  /* (and must already sit where it will end up: a box still mid-slide would make the scroll land a little off) */
  const unhide=el=>{for(let n=el;n&&n!==document.body;n=n.parentElement){const c=n.classList;if(!c)continue;
    if(c.contains("fx-rv")&&!c.contains("fx-in")){n.style.transition="none";c.add("fx-in");void n.offsetWidth;setTimeout(()=>n.style.transition="",50);}
    if(c.contains("fx-enter"))c.remove("fx-enter");}};
  const sv=Element.prototype.scrollIntoView;Element.prototype.scrollIntoView=function(){try{unhide(this);}catch(e){}return sv.apply(this,arguments);};

  /* a tab slides in when it opens */
  const views=[...document.querySelectorAll(".view")];
  if(views.length){
    const mo=new MutationObserver(ms=>ms.forEach(m=>{const v=m.target;if(m.attributeName==="hidden"&&!v.hidden){
      v.classList.remove("fx-enter");void v.offsetWidth;v.classList.add("fx-enter");
      v.querySelectorAll("[data-fx-rv]").forEach(el=>{if(!el.classList.contains("fx-rv"))delete el.dataset.fxRv;});
      setTimeout(()=>arm(v),60);
      const eb=v.querySelector(".vhead .eyebrow");if(eb&&!eb.dataset.fxTyped)type(eb);}}));
    views.forEach(v=>mo.observe(v,{attributes:true,attributeFilter:["hidden"]}));
    const v=views.find(x=>!x.hidden);const e0=v&&v.querySelector(".vhead .eyebrow");if(e0)type(e0);
  }
  setTimeout(()=>arm(document),120);

  /* ripple */
  const RIP=".btn,.opt,.ezout,.syncchip,.themebtn,#tabs [data-go],.eg-go,.rvgo,.missbadge,.ticket";
  const calm=()=>false;
  document.addEventListener("pointerdown",e=>{
    if(calm())return;const b=e.target.closest&&e.target.closest(RIP);if(!b||b.disabled)return;
    if(getComputedStyle(b).position==="static")b.classList.add("fx-host");
    let h=b.querySelector(":scope > .fx-rip");if(!h){h=document.createElement("span");h.className="fx-rip";b.appendChild(h);}
    const r=b.getBoundingClientRect(),d=Math.max(r.width,r.height)*2.2,i=document.createElement("i");
    i.style.cssText="width:"+d+"px;height:"+d+"px;left:"+(e.clientX-r.left-d/2)+"px;top:"+(e.clientY-r.top-d/2)+"px";
    h.appendChild(i);setTimeout(()=>i.remove(),650);
  },true);

  /* cursor spotlight on cards, tilt + shine on the home tickets */
  const mv=raf(e=>{
    const c=e.target.closest&&e.target.closest(".qitem,.rvsec,.syncbox,.ticket");if(!c)return;
    const r=c.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
    c.style.setProperty("--mx",x+"px");c.style.setProperty("--my",y+"px");
    if(c.classList.contains("ticket")&&matchMedia("(hover:hover)").matches){
      if(!c.querySelector(".fx-shine")){const s=document.createElement("span");s.className="fx-shine";c.appendChild(s);}
      /* the same small angle for every card: a tall card (long notes) must not swing more than a short one */
      const rx=((y/r.height)-.5)*-6,ry=((x/r.width)-.5)*8;
      c.classList.add("fx-tilt");c.style.transform="perspective(900px) rotateX("+rx+"deg) rotateY("+ry+"deg) translate(-4px,-8px) scale(1.03)";
    }
  });
  document.addEventListener("pointermove",mv,{passive:true});
  document.addEventListener("pointerout",e=>{const c=e.target.closest&&e.target.closest(".ticket");if(c&&!c.contains(e.relatedTarget)){c.classList.remove("fx-tilt");c.style.transform="";}},true);
  /* scrolling moves the card away from a still cursor: let it rest flat */
  addEventListener("scroll",()=>document.querySelectorAll(".ticket.fx-tilt").forEach(c=>{c.classList.remove("fx-tilt");c.style.transform="";}),{passive:true});

  /* answering: pop + burst when right, shake when wrong */
  let lastPick=null;
  document.addEventListener("click",e=>{
    const o=e.target.closest&&e.target.closest(".opt");if(!o||o.disabled)return;
    const q=o.closest(".qitem");
    lastPick={q,at:Date.now()};
    if(window.EZwhenMarked)setTimeout(()=>EZwhenMarked(q,el=>react({q:el})),30);else setTimeout(()=>react(lastPick),30);
  },true);
  function react(p){
    if(!p||!p.q)return;
    const right=p.q.querySelector(".opt.right"),wrong=p.q.querySelector(".opt.wrong");
    if(right){right.classList.remove("fx-good");void right.offsetWidth;right.classList.add("fx-good");setTimeout(()=>right.classList.remove("fx-good"),800);}
    if(wrong){wrong.classList.remove("fx-bad");void wrong.offsetWidth;wrong.classList.add("fx-bad");setTimeout(()=>wrong.classList.remove("fx-bad"),600);}
    else if(right){const ab=right.querySelector(".ab")||right,r=ab.getBoundingClientRect();burst(r.left+r.width/2,r.top+r.height/2);}
  }
  function burst(x,y){
    if(window.EZwowBusy)EZwowBusy(1500);
    const cols=[tok("--ok"),tok("--brass"),tok("--indigo"),tok("--seal"),tok("--warn")];
    for(let i=0;i<30;i++){const s=document.createElement("span");s.className="fx-spark"+(i%3===0?" star":"");const a=i/30*Math.PI*2+Math.random()*.3,d=50+Math.random()*90;
      s.style.cssText="left:"+x+"px;top:"+y+"px;background:"+cols[i%cols.length]+";--dx:"+Math.cos(a)*d+"px;--dy:"+(Math.sin(a)*d-20)+"px;--sz:"+(6+Math.random()*9)+"px;--t:"+(.7+Math.random()*.6)+"s;--rot:"+((Math.random()-.5)*600)+"deg";
      document.body.appendChild(s);setTimeout(()=>s.remove(),1500);}
    const p=document.createElement("span");p.className="fx-pts";p.textContent="✓";p.style.cssText="left:"+x+"px;top:"+(y-10)+"px";document.body.appendChild(p);setTimeout(()=>p.remove(),1200);
  }
  onScroll();
})();

/* ---------- phone top bar: sync, sign out and the theme button fold into one ⋯ menu; search stays a button left of it ---------- */
(function(){
  const css=`.ezmore{display:contents}.ezmore-btn{display:none}.ezmore-panel{display:contents}
@media (max-width:640px){
  .ezmore{display:block;position:relative;flex:0 0 auto}
  .ezmore-btn{display:grid;place-items:center;width:34px;height:34px;border:1.5px solid var(--ink);border-radius:8px;background:var(--paper);color:var(--ink);cursor:pointer;font:700 18px/1 var(--f-body);letter-spacing:1px;padding:0 0 6px}
  .ezmore.open .ezmore-btn{background:var(--ink);color:var(--bg)}
  .ezmore-panel{display:none;position:absolute;right:0;top:44px;z-index:30;min-width:190px;flex-direction:column;align-items:stretch;gap:8px;padding:10px;
    background:var(--paper);border:1.5px solid var(--ink);border-radius:10px;box-shadow:4px 4px 0 var(--hard);animation:fxmenu .18s ease-out}
  .ezmore.open .ezmore-panel{display:flex}
  @keyframes fxmenu{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
  .ezmore-panel>*{width:100%!important;height:38px!important;justify-content:flex-start!important;padding:0 12px!important;gap:8px!important}
  .ezmore-panel .ezs-btn{display:flex!important;align-items:center}
  .ezmore-panel .ezs-btn::after{content:"Search";font:600 13px var(--f-body)}
  .ezmore-panel .ezout span,.ezmore-panel .syncchip .synclab{display:inline!important}
  .ezmore-panel .theme{display:block;padding:0!important}
  .ezmore-panel .theme .themebtn{width:100%!important;height:38px!important;display:flex!important;align-items:center;justify-content:flex-start;gap:8px;padding:0 12px}
  .ezmore-panel .theme .themebtn::after{content:"Theme";font:600 13px var(--f-body)}
}`;
  function build(){
    const bar=document.querySelector(".top .bar");if(!bar||document.querySelector(".ezmore"))return;
    const items=["#syncChip","#ezOut",".theme"].map(s=>bar.querySelector(":scope > "+s)).filter(Boolean);
    if(items.length<2)return;
    const st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
    const box=document.createElement("div");box.className="ezmore";
    box.innerHTML='<button type="button" class="ezmore-btn" aria-label="More" aria-expanded="false">⋯</button><div class="ezmore-panel" role="menu"></div>';
    bar.insertBefore(box,items[0]);
    const sb=bar.querySelector(":scope > .ezs-btn");if(sb)bar.insertBefore(sb,box);
    const panel=box.lastElementChild,btn=box.firstElementChild;
    items.forEach(x=>panel.appendChild(x));
    const setOpen=o=>{box.classList.toggle("open",o);btn.setAttribute("aria-expanded",o);};
    btn.addEventListener("click",e=>{e.stopPropagation();setOpen(!box.classList.contains("open"));});
    document.addEventListener("click",e=>{if(!box.classList.contains("open"))return;
      if(!box.contains(e.target)||(e.target.closest("#syncChip,#ezOut")))setOpen(false);});
    document.addEventListener("keydown",e=>{if(e.key==="Escape")setOpen(false);});
  }
  addEventListener("load",()=>setTimeout(build,160));
})();

/* ---------- first visit: a short tour of the subject page (once per browser) ---------- */
(function(){
  /* a page can bring its own tour: window.EZTOUR={key:"…",steps:()=>[{el,t,d}]} (set before this script runs) */
  const OWN=window.EZTOUR&&window.EZTOUR.steps?window.EZTOUR:null;
  const KEY=OWN&&OWN.key?OWN.key:"eztour-v1";
  let done=false;try{done=!!localStorage.getItem(KEY);}catch(e){done=true;}
  if(done)return;
  const css=`#eztour{position:fixed;inset:0;z-index:950;pointer-events:none}
#eztour .hole{position:fixed;border-radius:10px;box-shadow:0 0 0 9999px rgba(6,20,27,.62);outline:2px solid var(--brass);transition:top .28s cubic-bezier(.23,1,.32,1),left .28s cubic-bezier(.23,1,.32,1),width .28s cubic-bezier(.23,1,.32,1),height .28s cubic-bezier(.23,1,.32,1)}
#eztour .tip{position:fixed;pointer-events:auto;width:min(320px,calc(100vw - 32px));background:var(--paper);color:var(--ink);border:1.5px solid var(--ink);border-radius:12px;
  box-shadow:5px 5px 0 var(--hard);padding:16px 18px 14px;font:15px/1.7 var(--f-body);transition:top .35s cubic-bezier(.2,.8,.2,1),left .35s cubic-bezier(.2,.8,.2,1)}
#eztour .tip b{display:block;font-size:16px;margin-bottom:4px}
#eztour .row{display:flex;justify-content:space-between;align-items:center;margin-top:12px;font-family:var(--f-mono);font-size:12px;color:var(--muted)}
#eztour .row>span:last-child{display:flex;gap:8px;align-items:center}#eztour .row button{display:inline-block;width:auto;font:600 13.5px var(--f-body);border-radius:8px;padding:6px 14px;cursor:pointer;white-space:nowrap}
#eztour .skip{border:0;background:none;color:var(--muted)}
#eztour .next{border:1.5px solid var(--ink);background:var(--ink);color:var(--bg)}`;
  function steps(){
    if(OWN)return (OWN.steps()||[]).filter(x=>x&&x.el&&x.el.getBoundingClientRect().width>0);
    const tabsEl=document.querySelector("nav.tabs")||document.getElementById("tabs");
    const rv=document.querySelector('#tabs [data-go="review"],#tabs [data-go="sheet"]');
    const prog=document.querySelector("#progTable");
    const more=document.querySelector(".ezmore-btn");const right=(more&&more.offsetParent)?more:document.querySelector(".ezs-btn");
    return [
      tabsEl&&{el:tabsEl,t:"Chapter tabs",d:"Read each chapter's notes first. The chapter exercises are at the bottom: multiple-choice answers are checked right away, and written answers are graded when you press Grade."},
      prog&&{el:prog,t:"Progress",d:"Each chapter's score and completion are shown here. Click a chapter's exercises to jump to the first unanswered question."},
      rv&&{el:rv,t:"Review",d:"One key-point card per section, in lecture order. Questions you got wrong are added after their section, so this page is all you need before the exam."},
      right&&{el:right,t:more&&more.offsetParent?"More":"Search",d:"Search the whole subject (shortcut /). The top right also has the sync status, sign-out, and the light/dark switch."}
    ].filter(x=>x&&x.el.getBoundingClientRect().width>0);
  }
  function start(){
    if(document.getElementById("eztour"))return;
    const g=document.getElementById("ezgate");if(g&&!g.hidden&&!g.classList.contains("out"))return setTimeout(start,1500);
    const S=steps();if(S.length<2)return;
    try{localStorage.setItem(KEY,"1");}catch(e){}   /* counts as seen as soon as it opens: closing the tab or reloading mid-tour must not bring it back */
    const st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
    const root=document.createElement("div");root.id="eztour";root.setAttribute("role","dialog");root.setAttribute("aria-label","Site tour");
    root.innerHTML='<div class="hole"></div><div class="tip"><div class="body"></div><div class="row"><span class="cnt"></span><span><button type="button" class="skip">Skip</button> <button type="button" class="next">Next</button></span></div></div>';
    document.body.appendChild(root);
    const hole=root.querySelector(".hole"),tip=root.querySelector(".tip");let i=0;
    const finish=()=>{try{localStorage.setItem(KEY,"1");}catch(e){}root.remove();removeEventListener("resize",place);removeEventListener("scroll",place,true);};
    function place(){
      const s=S[i];const r=s.el.getBoundingClientRect(),p=6;
      hole.style.cssText="left:"+(r.left-p)+"px;top:"+(r.top-p)+"px;width:"+(r.width+p*2)+"px;height:"+(r.height+p*2)+"px";
      const tw=tip.offsetWidth,th=tip.offsetHeight;
      let top=r.bottom+14;if(top+th>innerHeight-10)top=Math.max(10,r.top-th-14);
      const left=Math.min(innerWidth-tw-16,Math.max(16,r.left+r.width/2-tw/2));
      tip.style.top=top+"px";tip.style.left=left+"px";
    }
    function go(){
      const s=S[i];
      tip.querySelector(".body").innerHTML="<b>"+s.t+"</b>"+s.d;
      tip.querySelector(".cnt").textContent=(i+1)+" / "+S.length;
      tip.querySelector(".next").textContent=i===S.length-1?"Get started":"Next";
      const r=s.el.getBoundingClientRect();if(r.top<60||r.bottom>innerHeight-60)s.el.scrollIntoView({block:"center"});
      requestAnimationFrame(place);
    }
    tip.querySelector(".next").addEventListener("click",()=>{if(++i>=S.length)finish();else go();});
    tip.querySelector(".skip").addEventListener("click",finish);
    addEventListener("resize",place);addEventListener("scroll",place,true);
    go();
  }
  /* subject pages only (they have chapter tabs), once the gate is gone */
  addEventListener("load",()=>{if(document.getElementById("tabs"))setTimeout(start,1200);});
})();
