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
