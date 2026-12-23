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
