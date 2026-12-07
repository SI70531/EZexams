/* EZexams core: shared by every page. Load it in <head> (not deferred):
     <script src="assets/ezcore.js"></script>            (home)
     <script src="../../assets/ezcore.js"></script>      (subject pages)
   - Theme (system / light / dark): the saved choice is applied immediately so the page never flashes the wrong theme;
     the menu (#themeBtn / #themeMenu) is wired once the DOM is ready.
   - Offline: registers sw.js at the site root so pages you have opened keep working without a network. */
(function(){
  if(location.hash==="#wrong")window.EZ_WANT_WRONG=1;   /* the 錯題區 now lives in 總複習; ezwrong.js opens it */
})();
(function(){
  const TK="ezexams-theme",root=document.documentElement,host=root.getAttribute("data-theme");
  const NAME={system:"System",light:"Light",dark:"Dark"};
  /* Text size (Small / Medium / Large): the page body (main) is zoomed, so text, figures and tables grow together.
     Medium is 1.2x the original size, Large twice Medium, Small half of Medium. Kept per device. */
  const FK="ezexams-fz",FZ={s:.6,m:1.2,l:2.4},FNAME={s:"Small",m:"Medium",l:"Large"};
  let fz="m";try{const t=localStorage.getItem(FK);if(FZ[t])fz=t;}catch(e){}
  const applyFz=()=>{root.style.setProperty("--fz",String(FZ[fz]));root.dataset.fz=fz;};
  applyFz();
  window.EZfz=()=>FZ[fz];
  let mode="system";try{const t=localStorage.getItem(TK);if(t==="light"||t==="dark")mode=t;}catch(e){}
  /* Theme colour (主題色, like TWstock): "site" (default) or the user's own colour (HEX or RGB). The accent (--seal and
     its soft / line tints) takes its hue and colourfulness; the lightness is set per light / dark theme so text on it
     stays readable. Kept in this browser (localStorage "ezexams-acc"). */
  const AK="ezexams-acc",mq=matchMedia("(prefers-color-scheme: dark)");
  const accParse=t=>{t=String(t||"").trim().toLowerCase();let m;
    if((m=t.match(/^#?([0-9a-f]{3}|[0-9a-f]{6})$/))){let h=m[1];if(h.length===3)h=[...h].map(c=>c+c).join("");return "#"+h;}
    if((m=t.match(/^(?:rgb\s*\()?\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*\)?$/))){const v=m.slice(1,4).map(Number);if(v.some(x=>x>255))return null;return "#"+v.map(x=>x.toString(16).padStart(2,"0")).join("");}
    return null;};
  let acc=null;try{acc=accParse(localStorage.getItem(AK));}catch(e){}
  {const st=document.createElement("style");st.id="ezacc";
   const L=(l,c)=>"oklch(from var(--acc-src) "+l+" clamp(.07,c,"+c+") h",B=(l,c)=>"oklch(from var(--acc-src) "+l+" min(c,"+c+") h";
   st.textContent=':root[data-acc="c"][data-acct="light"]{--seal:'+L("55%",".19")+')!important;--seal-soft:'+L("55%",".19")+' / .07)!important;--seal-line:'+L("55%",".19")+' / .3)!important}'+
     ':root[data-acc="c"][data-acct="dark"]{--seal:'+L("75%",".17")+')!important;--seal-soft:'+L("75%",".17")+' / .09)!important;--seal-line:'+L("75%",".17")+' / .34)!important;'+
     '--lit-ff7d5a:'+L("75%",".17")+')!important;--lit-rgba-255-125-90-08:'+L("75%",".17")+' / .08)!important;--lit-rgba-255-125-90-34:'+L("75%",".17")+' / .34)!important}'+
     /* the background follows the chosen colour too: page, cards, lines and the two glow blobs */
     ':root[data-acc="c"][data-acct="light"]{--bg:'+B("91%",".016")+')!important;--paper:'+B("97%",".006")+')!important;--paper2:'+B("94%",".01")+')!important;--line:'+B("83%",".014")+')!important;--line-strong:'+B("70%",".022")+')!important;--blob-a:'+L("60%",".19")+' / .11)!important;--blob-b:'+B("50%",".04")+' / .12)!important}'+
     ':root[data-acc="c"][data-acct="dark"]{--bg:'+B("21%",".018")+')!important;--paper:'+B("27%",".016")+')!important;--paper2:'+B("24%",".016")+')!important;--line:'+B("36%",".02")+')!important;--line-strong:'+B("46%",".025")+')!important;--blob-a:'+L("65%",".17")+' / .09)!important;--blob-b:'+B("70%",".04")+' / .08)!important}'+
     /* the opening intro uses the chosen colour too: dark backdrop and glow in its hue, rings in the colour itself */
     ':root[data-acc="c"][data-acct="dark"] .wow-intro{--wi-bg:'+B("19%",".022")+');--wi-glow:'+B("30%",".045")+');--wi-ring:'+L("74%",".16")+');--wi-ink:'+B("96%",".012")+');--wi-sub:'+B("78%",".03")+');--wi-dim:'+B("66%",".03")+')}'+
     ':root[data-acc="c"][data-acct="light"] .wow-intro{--wi-bg:'+B("90%",".018")+');--wi-glow:'+B("98%",".008")+');--wi-ring:'+L("58%",".17")+');--wi-ink:'+B("20%",".03")+');--wi-sub:'+B("45%",".03")+');--wi-dim:'+B("55%",".03")+')}';
   (document.head||root).appendChild(st);}
  function applyAcc(){
    if(acc){root.dataset.acc="c";root.style.setProperty("--acc-src",acc);}else{delete root.dataset.acc;root.style.removeProperty("--acc-src");}
    const t=root.getAttribute("data-theme");root.dataset.acct=t==="dark"||t==="light"?t:(mq.matches?"dark":"light");
    requestAnimationFrame(accBar);
  }
  /* the browser / app title bar (meta theme-color) takes the page colour of the custom theme; back to the site's own values otherwise */
  function accBar(){
    const ms=document.querySelectorAll('meta[name="theme-color"]');if(!ms.length)return;
    ms.forEach(m=>{if(m.dataset.orig==null)m.dataset.orig=m.content;});
    if(!acc){ms.forEach(m=>{m.content=m.dataset.orig;});return;}
    let hex=null;try{
      const d=document.createElement("i");d.style.cssText="position:absolute;width:0;height:0;background:var(--bg)";root.appendChild(d);
      const col=getComputedStyle(d).backgroundColor;d.remove();
      const cv=document.createElement("canvas");cv.width=cv.height=1;const c=cv.getContext("2d");c.fillStyle=col;c.fillRect(0,0,1,1);
      const v=c.getImageData(0,0,1,1).data;hex="#"+[v[0],v[1],v[2]].map(x=>x.toString(16).padStart(2,"0")).join("");
    }catch(e){}
    if(hex)ms.forEach(m=>{m.content=hex;});
  }
  function applyRoot(m){
    if(m==="light"||m==="dark")root.setAttribute("data-theme",m);
    else if(host)root.setAttribute("data-theme",host);else root.removeAttribute("data-theme");
    applyAcc();
  }
  applyRoot(mode);
  try{mq.addEventListener("change",applyAcc);}catch(e){}

  function wire(){
    const btn=document.getElementById("themeBtn"),menu=document.getElementById("themeMenu");
    if(!btn||!menu)return;
    function apply(m){
      applyRoot(m);
      btn.dataset.mode=m;btn.title="Theme: "+NAME[m];const lab=btn.querySelector(".lab");if(lab)lab.textContent=NAME[m];
      menu.querySelectorAll("[data-t]").forEach(b=>b.setAttribute("aria-checked",String(b.dataset.t===m)));
    }
    apply(mode);
    /* the button is now 設定 (settings, like TWstock): a gear opens the panel with mode, theme colour and text size */
    btn.innerHTML='<svg aria-hidden="true" class="i-gear" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>'+(btn.classList.contains("wide")?'<span class="lab">Settings</span>':'');
    btn.title="Settings";btn.setAttribute("aria-label","Settings");
    if(!menu.querySelector(".sethd")){
      const hd=document.createElement("div");hd.className="sethd";hd.textContent="Settings";
      const ml=document.createElement("div");ml.className="acclbl";ml.textContent="Light / dark";
      menu.prepend(hd,ml);
    }
    /* 主題色: site default / custom, with a colour well and a HEX / RGB field */
    if(!menu.querySelector(".accsec")){
      const sec=document.createElement("div");sec.className="accsec";
      sec.innerHTML='<div class="acclbl">Theme colour</div><button type="button" role="menuitemradio" data-acc="site">Site default</button><button type="button" role="menuitemradio" data-acc="c">Custom</button>'+
        '<div class="accbox"><input type="color" class="accpick" aria-label="Pick a colour"><input type="text" class="accin" placeholder="#D8A5D0 or 216,165,208" aria-label="Colour as HEX or RGB"><p class="accmsg"></p></div>';
      menu.appendChild(sec);
      const pick=sec.querySelector(".accpick"),inp=sec.querySelector(".accin"),msg=sec.querySelector(".accmsg"),box=sec.querySelector(".accbox");
      let last=acc||"#d8a5d0",custom=!!acc;
      const show=()=>{sec.querySelectorAll("[data-acc]").forEach(b=>b.setAttribute("aria-checked",String((b.dataset.acc==="c")===custom)));box.hidden=!custom;pick.value=last;if(document.activeElement!==inp)inp.value=last.toUpperCase();};
      const save=()=>{acc=custom?last:null;try{acc?localStorage.setItem(AK,acc):localStorage.removeItem(AK);}catch(e){}applyAcc();show();};
      const take=v=>{const c=accParse(v);if(!c){msg.textContent="Can't read this colour: type something like #D8A5D0 or 216,165,208.";return;}msg.textContent="";last=c;custom=true;save();};
      sec.addEventListener("click",e=>{e.stopPropagation();const b=e.target.closest("[data-acc]");if(!b)return;custom=b.dataset.acc==="c";save();});
      pick.addEventListener("input",()=>{inp.value=pick.value.toUpperCase();take(pick.value);});
      inp.addEventListener("change",()=>take(inp.value));
      inp.addEventListener("keydown",e=>{if(e.key==="Enter"){e.preventDefault();take(inp.value);}});
      show();
    }
    if(!menu.querySelector(".fzsec")){
      const sec=document.createElement("div");sec.className="accsec fzsec";
      sec.innerHTML='<div class="acclbl">Text size</div>'+["s","m","l"].map(k=>'<button type="button" role="menuitemradio" data-fz="'+k+'">'+FNAME[k]+'</button>').join("");
      menu.appendChild(sec);
      const show=()=>sec.querySelectorAll("[data-fz]").forEach(b=>b.setAttribute("aria-checked",String(b.dataset.fz===fz)));
      sec.addEventListener("click",e=>{e.stopPropagation();const b=e.target.closest("[data-fz]");if(!b)return;fz=b.dataset.fz;
        try{fz==="m"?localStorage.removeItem(FK):localStorage.setItem(FK,fz);}catch(err){}applyFz();show();dispatchEvent(new Event("resize"));});
      show();
    }
    function close(){menu.hidden=true;btn.setAttribute("aria-expanded","false");}
    btn.addEventListener("click",e=>{e.stopPropagation();const sp=document.querySelector(".ezs-panel");if(sp&&!sp.hidden&&window.EZsearchClose)window.EZsearchClose();menu.hidden=!menu.hidden;btn.setAttribute("aria-expanded",String(!menu.hidden));});
    menu.addEventListener("click",e=>{const b=e.target.closest("[data-t]");if(!b)return;e.stopPropagation();mode=b.dataset.t;apply(mode);try{mode==="system"?localStorage.removeItem(TK):localStorage.setItem(TK,mode);}catch(err){}});
    document.addEventListener("click",e=>{if(!menu.hidden&&!e.target.closest(".theme"))close();});
    document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!menu.hidden){close();btn.focus();}});
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",wire);else wire();

  /* Motion: always full. There is no motion setting any more; a saved "reduced motion" choice from earlier is cleared,
     and the system "reduce motion" setting is not followed on purpose. */
  try{localStorage.removeItem("ezexams-motion");}catch(e){}
  root.classList.remove("ezcalm");
  window.EZcalm=()=>false;

  /* EZwhenMarked(q, cb): run cb(item) once the right/wrong marking of the question q's item has appeared.
     A first answer is revealed by the Worker (up to a second or two later) and the item may be replaced by a new node,
     so wait for it (up to 20 s) instead of checking a fixed 30 ms after the click. */
  window.EZwhenMarked=function(q,cb,max){
    const box=q.closest&&q.closest(".quiz[data-quiz]"),key=box&&box.dataset.quiz,i=q.dataset?q.dataset.i:null,t0=Date.now();
    const find=()=>{if(key&&i!=null){const b=document.querySelector('.quiz[data-quiz="'+key+'"]');const el=b&&b.querySelector(':scope > .qitem[data-i="'+i+'"]');if(el)return el;}return q;};
    (function tick(){const el=find();if(el.isConnected&&el.querySelector(".opt.right,.opt.wrong")){try{cb(el);}catch(e){}return;}
      if(Date.now()-t0<(max||20000))setTimeout(tick,100);})();
  };
  /* Answer options are made with EZopt() instead of <button>: browsers never let you select text inside a
     button, so you could not copy an option. EZopt() gives a normal element that still acts like a button:
     click, Tab to focus, Enter/Space to choose, and .disabled locks it (reflected as the disabled attribute). */
  window.EZopt=function(){
    const d=document.createElement("div");
    d.setAttribute("role","button");d.tabIndex=0;
    Object.defineProperty(d,"disabled",{get(){return this.hasAttribute("disabled");},set(v){this.toggleAttribute("disabled",!!v);this.setAttribute("aria-disabled",String(!!v));this.tabIndex=v?-1:0;}});
    d.addEventListener("keydown",e=>{if((e.key==="Enter"||e.key===" ")&&e.target===d){e.preventDefault();d.click();}});
    return d;
  };
  /* text in answer options and in the home-page cards (links) can be selected and copied: dragging selects text
     instead of dragging the link, and finishing a selection does not count as a click (so it does not answer the
     question or open the page). A disabled option ignores clicks, like a disabled button. */
  const st=document.createElement("style");
  st.textContent=".opt,.opt *,.ticket,.ticket *{-webkit-user-select:text;user-select:text}.ticket{-webkit-user-drag:none}";
  document.head.appendChild(st);
  document.addEventListener("dragstart",e=>{if(e.target.closest&&e.target.closest(".ticket"))e.preventDefault();},true);
  let downX=0,downY=0;
  document.addEventListener("mousedown",e=>{downX=e.clientX;downY=e.clientY;},true);
  document.addEventListener("click",e=>{
    const el=e.target.closest&&e.target.closest(".opt,.ticket");if(!el)return;
    if(el.matches('.opt[disabled]')){e.preventDefault();e.stopImmediatePropagation();return;}
    const sel=window.getSelection&&getSelection();
    const moved=Math.abs(e.clientX-downX)+Math.abs(e.clientY-downY)>4;
    if(moved&&sel&&!sel.isCollapsed&&String(sel).trim()&&sel.containsNode(el,true)){e.preventDefault();e.stopImmediatePropagation();}
  },true);

  /* top tab bar: when the tabs do not fit, show ‹ › arrows at the edges, let the mouse wheel scroll it sideways,
     and keep the current tab in view, so the last tabs (總複習, 錯題區) can be reached without clicking through */
  const tst=document.createElement("style");
  tst.textContent="nav.tabs{position:relative}"+
    "nav.tabs .tarr{position:absolute;top:0;bottom:0;width:34px;display:flex;align-items:center;z-index:2;cursor:pointer;color:var(--ink);font:700 20px/1 var(--f-mono,monospace);user-select:none;-webkit-user-select:none}"+
    "nav.tabs .tarr[hidden]{display:none}"+
    "nav.tabs .tarr.l{left:0;justify-content:flex-start;padding-left:2px;background:linear-gradient(90deg,var(--bg) 55%,transparent)}"+
    "nav.tabs .tarr.r{right:0;justify-content:flex-end;padding-right:2px;background:linear-gradient(270deg,var(--bg) 55%,transparent)}"+
    "nav.tabs .tarr:hover{color:var(--indigo)}"+
    /* 首頁 stays pinned at the left edge while the other tabs scroll under it */
    "#tabs [data-go=\"home\"]{position:sticky;left:0;z-index:3}"+
    "#tabs.scrolled [data-go=\"home\"]{box-shadow:6px 0 8px -6px rgba(6,20,27,.45);border-right-width:1.5px!important}"+
    /* the hover tint is see-through: lay it over the paper colour so tabs scrolling under 首頁 never show through */
    "#tabs [data-go=\"home\"]:hover:not([aria-current=\"true\"]){background:linear-gradient(var(--indigo-soft),var(--indigo-soft)),var(--paper)}";
  document.head.appendChild(tst);
  function tabBar(){
    document.querySelectorAll("nav.tabs").forEach(nav=>{
      const row=nav.querySelector(".row");if(!row||nav.querySelector(".tarr"))return;
      const mk=(c,t,lab)=>{const a=document.createElement("div");a.className="tarr "+c;a.textContent=t;a.setAttribute("role","button");a.setAttribute("aria-label",lab);a.hidden=true;nav.appendChild(a);return a;};
      const L=mk("l","‹","Scroll tabs left"),R=mk("r","›","Scroll tabs right");
      const home=row.querySelector('[data-go="home"]');
      const upd=()=>{const max=row.scrollWidth-row.clientWidth;const hl=!(row.scrollLeft>2),hr=!(row.scrollLeft<max-2);if(L.hidden!==hl)L.hidden=hl;if(R.hidden!==hr)R.hidden=hr;
        row.classList.toggle("scrolled",!hl);const h=home&&home.isConnected?home:(row.querySelector('[data-go="home"]'));const lx=h?h.offsetWidth+"px":"0px";if(L.style.left!==lx)L.style.left=lx;};   /* ‹ sits just right of the pinned 首頁 */
      const by=d=>row.scrollBy({left:d*Math.max(160,row.clientWidth*0.7),behavior:"smooth"});
      L.addEventListener("click",()=>by(-1));R.addEventListener("click",()=>by(1));
      row.addEventListener("scroll",upd,{passive:true});window.addEventListener("resize",upd);
      row.addEventListener("wheel",e=>{if(row.scrollWidth<=row.clientWidth+2||Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
        e.preventDefault();row.scrollLeft+=e.deltaY;},{passive:false});
      /* bring the current tab into view whenever it changes */
      let last=null;
      const follow=()=>{const cur=row.querySelector('[aria-current="true"]');if(cur&&cur!==last){last=cur;
        const r=cur.getBoundingClientRect(),b=row.getBoundingClientRect();
        const hw=(row.querySelector('[data-go="home"]')||{offsetWidth:0}).offsetWidth;
        if(r.left<b.left+hw+30||r.right>b.right-30)row.scrollLeft+=(r.left+r.right)/2-(b.left+hw+b.right)/2;}upd();};
      new MutationObserver(follow).observe(row,{attributes:true,attributeFilter:["aria-current"],subtree:true,childList:true});
      setTimeout(follow,50);upd();
    });
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",tabBar);else tabBar();

  /* offline support */
  const me=document.currentScript;
  if(me&&("serviceWorker" in navigator)&&(location.protocol==="https:"||location.hostname==="localhost")){
    try{
      const sw=new URL("../sw.js",me.src);
      window.addEventListener("load",()=>{navigator.serviceWorker.register(sw.href).catch(()=>{});});
    }catch(e){}
  }
})();

/* page errors are reported to the EZexams Worker (message, file:line, page; no answers or PIN), at most 5 per page;
   .github/workflows/health.yml turns them into the GitHub issue 「網站錯誤回報」 */
(function(){
  let n=0;const seen=new Set();
  function send(msg,src){
    try{
      msg=String(msg||"").slice(0,300);if(!msg||/^Script error\.?$/.test(msg)||n>=5)return;
      const k=msg+"|"+src;if(seen.has(k))return;seen.add(k);n++;
      if(location.hostname!=="si70531.github.io")return;
      fetch("https://ezexams-ai.ta77199ta.workers.dev/log",{method:"POST",keepalive:true,headers:{"Content-Type":"text/plain;charset=UTF-8"},
        body:JSON.stringify({msg,src:String(src||"").slice(0,200),page:location.pathname+location.hash})}).catch(()=>{});
    }catch(e){}
  }
  addEventListener("error",e=>{if(e&&e.filename&&!/si70531\.github\.io|localhost/.test(e.filename))return;send(e&&e.message,(e.filename||"").replace(/^.*\/EZexams\//,"")+":"+(e.lineno||0));});
  addEventListener("unhandledrejection",e=>{const r=e&&e.reason;send("Unhandled: "+(r&&(r.message||r.code)||r),"promise");});
})();

/* keyboard: A–D (or 1–4) answers the multiple-choice question you are on (the focused one, else the unanswered one
   nearest the middle of the screen); ← / → on a focused chapter tab moves to the next tab */
(function(){
  const vis=el=>{const r=el.getBoundingClientRect();return r.bottom>60&&r.top<innerHeight;};
  function current(){
    const a=document.activeElement&&document.activeElement.closest&&document.activeElement.closest(".qitem");
    if(a&&vis(a))return a;
    const mid=innerHeight/2;let best=null,bd=1e9;
    document.querySelectorAll(".view:not([hidden]) .qitem").forEach(q=>{
      if(!vis(q)||!q.querySelector(".opt")||q.querySelector(".opt.right,.opt.wrong"))return;
      const r=q.getBoundingClientRect(),d=Math.abs((r.top+r.bottom)/2-mid);if(d<bd){bd=d;best=q;}
    });
    return best;
  }
  document.addEventListener("keydown",e=>{
    if(e.ctrlKey||e.metaKey||e.altKey||e.defaultPrevented)return;
    const t=e.target;if(t&&(t.isContentEditable||/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)))return;
    if(e.isComposing||document.documentElement.classList.contains("ezgate-on")||document.getElementById("eztour")||document.getElementById("ezask"))return;   /* not behind a dialog */
    if((e.key==="ArrowLeft"||e.key==="ArrowRight")&&t&&t.closest&&t.closest("#tabs")){
      const tabs=[...document.querySelectorAll("#tabs [data-go]")];const i=tabs.indexOf(t.closest("[data-go]"));if(i<0)return;
      const n=tabs[(i+(e.key==="ArrowRight"?1:-1)+tabs.length)%tabs.length];e.preventDefault();n.click();n.focus();return;
    }
    const k=e.key.toLowerCase();const idx="abcdefgh".indexOf(k)>=0&&k.length===1?"abcdefgh".indexOf(k):/^[1-8]$/.test(k)?+k-1:-1;
    if(idx<0)return;
    const q=current();if(!q)return;
    const o=[...q.querySelectorAll(".opt")][idx];if(!o||o.disabled)return;
    e.preventDefault();o.click();
  });
})();

/* DOM changes that are only decoration or side panels (ripples, sparks, the review's wrong-answer cards, AI text,
   the search panel, the tour...). Scripts that re-scan the questions after every DOM change skip these, which keeps
   the page from re-scanning itself in a loop. */
window.EZnoise=function(ms){
  const N=".fx-rip,.fx-spark,#fxbar,.fx-ring,.ezs-panel,mark.ezs-hit,.rvwrong,.wgroup,#wrongArea,.ezback,.wback,.aiexp,#eztour,#syncChip,#ezOut,.missbadge,.wnotes,.ezhere";
  const inN=n=>{const e=n&&(n.nodeType===1?n:n.parentElement);return !!(e&&e.closest&&e.closest(N));};
  return ms.every(m=>inN(m.target)||(m.type==="childList"&&[...m.addedNodes,...m.removedNodes].every(n=>n.nodeType!==1?inN(m.target):(n.matches&&n.matches(N)))&&(m.addedNodes.length+m.removedNodes.length)>0));
};
