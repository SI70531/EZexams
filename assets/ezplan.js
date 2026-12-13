/* EZexams study plan (a finished chapter, i.e. its tab shows data-state="terminated", gets its button marked; a day whose buttons are all finished gets marked too): <div class="plan" data-exam="YYYY-MM-DD"> with one .day per unit.
   Re-splits the units over the days left before the exam (fixed plan, default 7 days ending the day before the exam; never reshuffled), shows dates, and redraws at midnight. */
(function(){
  function setup(box){
    const all=[...box.querySelectorAll(".day .t")].map(t=>t.innerHTML);
    if(!all.length)return;
    const goals=all.map(h=>[...h.matchAll(/data-go="([^"]+)"/g)].map(m=>m[1]));
    const done=i=>{const st=goals[i].map(g=>{const t=document.querySelector('[data-go="'+g+'"][data-state]');return t?t.dataset.state:null;}).filter(x=>x);
      return st.length>0&&st.every(x=>x==="terminated");};
    let units=all,sig="";
    const [y,m,d]=box.dataset.exam.split("-").map(Number),EXAM=new Date(y,m-1,d);
    const title=box.previousElementSibling&&/H[2-4]/.test(box.previousElementSibling.tagName)?box.previousElementSibling:null;
    function render(){
      const now=new Date(),today=new Date(now.getFullYear(),now.getMonth(),now.getDate());
      const N=+(box.dataset.days||7),U=units.length,DAY=864e5;
      /* plan days: the N days before the exam, counted back from exam-1, but the day before another subject's exam is
         skipped (that day belongs to that exam), so the plan starts earlier and still has N days */
      const pad=n=>String(n).padStart(2,"0"),isoOf=dd=>dd.getFullYear()+"-"+pad(dd.getMonth()+1)+"-"+pad(dd.getDate());
      const me=window.EZDATES&&EZDATES.here?EZDATES.here():null;
      const busy=new Set(window.EZDATES&&EZDATES.all?Object.entries(EZDATES.all).filter(([k,v])=>k!==me&&v!=="TBA").map(([k,v])=>{const [y,m,d]=v.split("-").map(Number);return isoOf(new Date(y,m-1,d-1));}):[]);
      const days=[];const cur=new Date(EXAM);
      while(days.length<N){cur.setDate(cur.getDate()-1);if(!busy.has(isoOf(cur)))days.unshift(new Date(cur));}
      const start=days[0];
      const lab=i=>(days[i].getMonth()+1)+"/"+days[i].getDate();
      /* units for each of the N days */
      const slots=[];for(let i=0;i<N;i++)slots.push([]);
      if(N>=U){for(let u=0;u<U;u++){const x=Math.floor(u*N/U),z=Math.floor((u+1)*N/U)-1;for(let i=x;i<=z;i++)slots[i].push(u);}}
      else{let k=0;for(let i=0;i<N;i++){const take=Math.floor(U/N)+(i<U%N?1:0);for(let j=0;j<take;j++)slots[i].push(k++);}}
      /* fixed plan: never reshuffled; today's box is outlined */
      const ti=days.findIndex(dd=>dd.getTime()===today.getTime());
      const rows=[];for(let i=0;i<N;i++){const last=rows[rows.length-1];
        if(last&&last.u.join()===slots[i].join())last.z=i;else rows.push({a:i,z:i,u:slots[i].slice()});}
      if(title)title.textContent=N+"-day study plan (exam "+(EXAM.getMonth()+1)+"/"+EXAM.getDate()+")";
      let h="";
      rows.forEach((r,k)=>{if(!r.u.length)return;
        h+='<div class="day'+(ti>=r.a&&ti<=r.z?' today':'')+'"><div class="d">Day '+(r.a+1)+(r.z>r.a?"–"+(r.z+1):"")+'<br><span class="small">'+lab(r.a)+(r.z>r.a?"–"+lab(r.z):"")+'</span></div><div class="t">'+r.u.map(u=>units[u]).join('<hr class="plansep">')+'</div></div>';});
      box.innerHTML=h;mark();schedule();
    }
    const isDone=g=>{const t=document.querySelector('[data-go="'+g+'"][data-state]');return !!t&&t.dataset.state==="terminated";};
    /* 總複習 has no "finished" state of its own: on a day that also has other work, it turns green with that work */
    const REVIEW=g=>g==="review"||g==="sheet";
    function mark(){box.querySelectorAll(".day").forEach(day=>{const bs=[...day.querySelectorAll("[data-go]")];
      const work=bs.filter(b=>!REVIEW(b.dataset.go)),workDone=work.length>0&&work.every(b=>isDone(b.dataset.go));let all=bs.length>0;
      bs.forEach(b=>{const ok=REVIEW(b.dataset.go)?workDone:isDone(b.dataset.go);b.classList.toggle("ezdone",ok);if(!ok)all=false;});day.classList.toggle("ezdone",all);});}
    let timer;function schedule(){clearTimeout(timer);const now=new Date(),nx=new Date(now.getFullYear(),now.getMonth(),now.getDate()+1);timer=setTimeout(render,nx-now+1000);}
    /* redraw when a chapter's state changes */
    /* only tab-state changes count (typing effects and other page changes must not keep postponing it) */
    let q=null;new MutationObserver(ms=>{if(q||!ms.some(m=>m.type==="attributes"||(m.target.closest&&m.target.closest("#tabs"))))return;q=setTimeout(()=>{q=null;mark();},200);})
      .observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:["data-state"]});
    render();
  }
  function css(){if(document.getElementById("ezplan-css"))return;const st=document.createElement("style");st.id="ezplan-css";
    st.textContent='.plan [data-go].ezdone{background:var(--ok-soft,rgba(46,160,90,.14))!important;border:1px solid var(--ok,#2e8b57)!important;color:var(--ok,#2e8b57)!important}'+
    '.plan [data-go].ezdone::before{content:"✓ "}'+
    '.plan .day.today{box-shadow:0 0 0 2px var(--accent,#2b5c9e)}.plan .day.ezdone{background:var(--ok-soft,rgba(46,160,90,.12));border-color:var(--ok-line,var(--ok,#2e8b57))}';document.head.appendChild(st);}
  function init(){css();document.querySelectorAll(".plan[data-exam]").forEach(setup);}
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
})();
