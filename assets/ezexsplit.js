/* Pseudocode + line-by-line explanation side by side (.exsplit): the code panel stays on screen (CSS sticky);
   this script follows your reading: the explanation item nearest the middle of the screen (or the one under the
   pointer) marks its line in the code and scrolls the code panel so that line is in view. */
(function(){
  "use strict";
  /* hierarchical line numbers of a pseudocode block: "4", "4.3", "4.3.2" … with the index of the text line */
  function mapLines(pre){
    const lines=pre.innerText.replace(/\n$/,"").split("\n"),map={},stack=[];
    lines.forEach((ln,i)=>{const m=ln.match(/^(\s*)(\d+)\s/);if(!m)return;const ind=m[1].length;
      while(stack.length&&stack[stack.length-1].ind>=ind)stack.pop();
      stack.push({ind,n:m[2]});const key=stack.map(x=>x.n).join(".");if(!(key in map))map[key]=i;});
    return {map,count:lines.length};
  }
  /* the line an explanation item talks about: its first code chip starting with a number, e.g. "4.3.2 loop …" or "2～3 prompt" */
  function keyOf(li){const c=li.querySelector("code");if(!c)return null;const m=c.textContent.trim().match(/^(\d+(?:\.\d+)*)/);return m?m[1]:null;}
  function setup(box){
    if(box.dataset.exs)return;box.dataset.exs="1";
    const pre=box.querySelector(":scope>pre"),ex=box.querySelector(":scope>details");if(!pre||!ex)return;
    /* the marked line is a background band on the code panel (the code animation rewrites the panel's contents, so no extra element inside it) */
    const mark={set hidden(v){pre.classList.toggle("exs-has",!v);},style:{set top(v){pre.style.setProperty("--exs-y",v);},set height(v){pre.style.setProperty("--exs-h",v);}}};
    let info=null,cur=null;
    function show(li){
      if(li===cur)return;cur=li;ex.querySelectorAll("li.exs-on").forEach(x=>x.classList.remove("exs-on"));
      const k=li&&keyOf(li);if(!k){mark.hidden=true;return;}
      if(!info||!(k in info.map))info=mapLines(pre);
      const idx=info.map[k];if(idx==null){mark.hidden=true;return;}
      li.classList.add("exs-on");
      const cs=getComputedStyle(pre),lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.6,top=parseFloat(cs.paddingTop)+idx*lh;
      mark.style.top=top+"px";mark.style.height=lh+"px";mark.hidden=false;
      const want=top-pre.clientHeight/3;
      if(top<pre.scrollTop+lh||top>pre.scrollTop+pre.clientHeight-2*lh)pre.scrollTo({top:Math.max(0,want),behavior:"smooth"});
    }
    ex.addEventListener("pointerover",e=>{const li=e.target.closest("li");if(li&&ex.contains(li))show(li);});
    box._exsTick=()=>{
      if(!ex.open||box.offsetParent===null)return;
      const r=box.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;
      const mid=innerHeight*.45;let best=null,bd=1e9;
      ex.querySelectorAll("li").forEach(li=>{if(!keyOf(li))return;const q=li.getBoundingClientRect();const d=q.top>mid?q.top-mid:(q.bottom<mid?mid-q.bottom:0);if(d<bd){bd=d;best=li;}});
      if(best)show(best);
    };
  }
  let raf=0;
  function tick(){raf=0;document.querySelectorAll(".exsplit").forEach(b=>{setup(b);b._exsTick&&b._exsTick();});}
  addEventListener("scroll",()=>{if(!raf)raf=requestAnimationFrame(tick);},{passive:true});
  addEventListener("hashchange",()=>setTimeout(tick,300));
  if(document.readyState==="loading")addEventListener("DOMContentLoaded",tick);else tick();
})();
