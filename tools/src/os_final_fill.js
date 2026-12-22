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
