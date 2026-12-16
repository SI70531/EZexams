/* Ch4 interactive figures for the data-structures final page (inserted into the page's LABS by tools/src/ds_final_build.py) */
function stackops(el){
  frame(el,"Stack lab: push, pop and stack top","Type a value and press Push, Pop or Stack top. Switch to the array version to see overflow when count reaches stackMax.");
  const ctl=$("div","labrow");
  const inp=$("input");inp.type="text";inp.value="green";inp.className="labin";inp.id="st-val";inp.setAttribute("aria-label","value");inp.style.width="7em";
  const bP=$("button","btn primary","Push"),bO=$("button","btn","Pop"),bT=$("button","btn","Stack top"),bR=$("button","btn","Reset"),bM=$("button","btn","Array version (stackMax 5)");
  [bP,bO,bT,bR,bM].forEach(b=>b.type="button");
  ctl.append($("label","small","value"),inp,bP,bO,bT,bR,bM);el.appendChild(ctl);
  const meta=$("div","lablog");meta.style.fontFamily="var(--f-mono)";el.appendChild(meta);
  const view=$("div","cells");view.style.flexDirection="column-reverse";view.style.alignItems="flex-start";view.style.minHeight="40px";el.appendChild(view);
  const log=$("div","lablog");el.appendChild(log);
  let S=[],arr=false,last=null;const MAX=5;
  const SAMPLE=["green","blue","red","yellow","purple","white"];
  function draw(){
    view.innerHTML="";
    S.forEach((v,i)=>{const c=$("div","cell"+(i===S.length-1?" hit":"")+(last&&last.i===i&&last.k==="top"?" mid":""));c.style.minWidth="120px";
      c.innerHTML=(arr?'<span class="ci">['+i+']</span>':'')+'<b>'+esc(v)+'</b><span class="ct">'+(i===S.length-1?"← top":"")+'</span>';view.appendChild(c);});
    if(!S.length){const c=$("div","cell out");c.style.minWidth="120px";c.innerHTML="<b>(empty)</b>";view.appendChild(c);}
    meta.innerHTML=arr?("stackAry → array　count = <b>"+S.length+"</b>　stackMax = "+MAX+"　top = <b>"+(S.length?S.length-1:"−1 (empty)")+"</b> (an index)")
      :("head: count = <b>"+S.length+"</b>　top → <b>"+(S.length?esc(S[S.length-1]):"null")+"</b>　each node: data + next");
    bM.textContent=arr?"Linked list version":"Array version (stackMax 5)";
  }
  function say(s,bad){log.innerHTML=bad?'<span class="bad">'+s+'</span>':s;}
  bP.onclick=()=>{const v=inp.value.trim()||"x";
    if(arr&&S.length>=MAX){say("Overflow: count = stackMax = "+MAX+", there is no room for "+esc(v)+". pushStack returns false.",1);return;}
    S.push(v);last={i:S.length-1,k:"push"};
    say(arr?"top = top + 1 = "+(S.length-1)+"; stackAry[top] = "+esc(v)+"; count = "+S.length+".":"allocate newPtr; newPtr->data = "+esc(v)+"; newPtr->next = old top; stack.top = newPtr; count = "+S.length+".");
    inp.value=SAMPLE[S.length%SAMPLE.length];draw();};
  bO.onclick=()=>{if(!S.length){say("Underflow: the stack is empty, so popStack returns false.",1);return;}
    const v=S.pop();last=null;say("Popped <b>"+esc(v)+"</b> (dataOut = "+esc(v)+"). "+(arr?"top = top − 1; ":"dltPtr = old top; top = top->next; recycle(dltPtr); ")+"count = "+S.length+".");draw();};
  bT.onclick=()=>{if(!S.length){say("Underflow: the stack is empty, so stackTop returns false.",1);return;}
    last={i:S.length-1,k:"top"};say("stackTop returns a copy of <b>"+esc(S[S.length-1])+"</b>. The stack does not change (count is still "+S.length+").");draw();};
  bR.onclick=()=>{S=[];last=null;inp.value="green";say("Empty stack: count = 0, top = "+(arr?"−1":"null")+".");draw();};
  bM.onclick=()=>{arr=!arr;if(arr&&S.length>MAX)S=S.slice(0,MAX);say(arr?"Array version: top is an index, stackMax = "+MAX+", no next fields.":"Linked list version: head (count, top) and nodes (data, next). Full only when memory runs out.");draw();};
  say("Empty stack: count = 0, top = null. Try the example of Figure 4-5: push green, push blue, pop, push red, stack top, pop, pop.");draw();
}

function postfix(el){
  frame(el,"Infix to postfix, then evaluate","Type an infix expression with single letters or digits, + − * / and parentheses. Press Next to run Algorithm 4-12 one token at a time. With digits only, the postfix is then evaluated with Algorithm 4-13.");
  const ctl=$("div","labrow");
  const inp=txt("A*B-(C+D)+E","14em");inp.setAttribute("aria-label","infix expression");
  const bN=$("button","btn primary","Next"),bA=$("button","btn","Run all"),bR=$("button","btn","Reset");[bN,bA,bR].forEach(b=>b.type="button");
  const ex=["A*B-(C+D)+E","A+B*C-D/E","(A+B)*C+D+E*F-G","2*(4+6)","8-2+3*4"];
  const sel=$("select","labin");ex.forEach(e=>{const o=$("option",null,e);o.value=e;sel.appendChild(o);});sel.setAttribute("aria-label","examples");
  ctl.append($("label","small","infix"),inp,sel,bN,bA,bR);el.appendChild(ctl);
  const tb=$("div","labtbl");el.appendChild(tb);
  const log=$("div","lablog");el.appendChild(log);
  const PR={"*":2,"/":2,"+":1,"-":1,"(":0};
  let steps=[],k=0;
  function plan(){
    const f=inp.value.replace(/\s+/g,"").replace(/−/g,"-");steps=[];
    if(!/^[A-Za-z0-9+\-*/()]+$/.test(f)){log.innerHTML='<span class="bad">Use only letters, digits, + - * / and parentheses.</span>';return false;}
    const st=[];let out="";
    for(let i=0;i<f.length;i++){const t=f[i],rest=f.slice(i+1);let note="";
      if(t==="("){st.push(t);note='"(" is always pushed';}
      else if(t===")"){while(st.length&&st[st.length-1]!=="(")out+=st.pop();if(!st.length){log.innerHTML='<span class="bad">")" has no matching "(".</span>';return false;}st.pop();note='")" pops to the output until "(", which is discarded';}
      else if(PR[t]!==undefined){const popped=[];while(st.length&&PR[t]<=PR[st[st.length-1]]){const o=st.pop();popped.push(o);out+=o;}
        st.push(t);note=popped.length?'priority('+t+') ≤ priority of '+popped.join(", ")+' → pop '+popped.join(", ")+', then push '+t:(st.length>1?'priority('+t+') > top → push':'stack empty or "(" on top → push');}
      else{out+=t;note="operand → output directly";}
      steps.push({tok:t,rest,st:st.join(" "),out,note});}
    while(st.length){const o=st.pop();if(o==="("){log.innerHTML='<span class="bad">An "(" is never closed.</span>';return false;}out+=o;steps.push({tok:"end",rest:"",st:st.join(" "),out,note:"input empty → pop "+o+" to the output"});}
    return true;
  }
  function evalTxt(pf){
    if(!/^[0-9+\-*/]+$/.test(pf))return "";
    const s=[];let h="<br><b>Evaluate (Algorithm 4-13):</b> ";
    for(const t of pf){if(/\d/.test(t)){s.push(+t);continue;}if(s.length<2)return "";const b=s.pop(),a=s.pop();const v=t==="+"?a+b:t==="-"?a-b:t==="*"?a*b:a/b;s.push(Math.round(v*1000)/1000);h+=a+" "+t+" "+b+" = "+s[s.length-1]+"; ";}
    return h+"result = <b>"+s[0]+"</b>";
  }
  function render(){
    let h='<table><tr><th>Token</th><th class="l">Input left</th><th class="l">Stack (bottom → top)</th><th class="l">Postfix</th><th class="l">Why</th></tr>';
    steps.slice(0,k).forEach(s=>{h+='<tr><td>'+esc(s.tok)+'</td><td class="l mono">'+esc(s.rest)+'</td><td class="l mono">'+(esc(s.st)||"empty")+'</td><td class="l mono">'+esc(s.out)+'</td><td class="l">'+esc(s.note)+'</td></tr>';});
    tb.innerHTML=h+'</table>';
    if(k>=steps.length&&steps.length){const pf=steps[steps.length-1].out;log.innerHTML="Postfix: <b class=\"mono\">"+esc(pf.split("").join(" "))+"</b>"+evalTxt(pf);}
    else if(steps.length)log.textContent="Step "+k+" of "+steps.length+". Press Next.";
  }
  function reset(){k=0;if(plan())render();else tb.innerHTML="";}
  bN.onclick=()=>{if(k<steps.length){k++;render();}};
  bA.onclick=()=>{k=steps.length;render();};
  bR.onclick=reset;inp.addEventListener("change",reset);
  sel.onchange=()=>{inp.value=sel.value;reset();};
  reset();
}

/* ---------- Ch5 queues ---------- */
function queueops(el){
  frame(el,"Queue lab: enqueue, dequeue, queue front and queue rear","Type a value and press a button. Enqueue adds at the rear, dequeue removes from the front. Try Figure 5-6: enqueue green, enqueue blue, dequeue, enqueue red, queue front, queue rear, dequeue, dequeue.");
  const ctl=$("div","labrow");
  const inp=$("input");inp.type="text";inp.value="green";inp.className="labin";inp.style.width="7em";inp.setAttribute("aria-label","value");
  const bE=$("button","btn primary","Enqueue"),bD=$("button","btn","Dequeue"),bF=$("button","btn","Queue front"),bR=$("button","btn","Queue rear"),bX=$("button","btn","Reset");
  [bE,bD,bF,bR,bX].forEach(b=>b.type="button");ctl.append($("label","small","value"),inp,bE,bD,bF,bR,bX);el.appendChild(ctl);
  const meta=$("div","lablog");meta.style.fontFamily="var(--f-mono)";el.appendChild(meta);
  const view=$("div","cells");el.appendChild(view);
  const log=$("div","lablog");el.appendChild(log);
  const SAMPLE=["green","blue","red","yellow","purple","white"];let Q=[],hi=-1,n=0;
  function draw(){view.innerHTML="";
    if(!Q.length){const c=$("div","cell out","<b>(empty)</b>");c.style.minWidth="110px";view.appendChild(c);}
    Q.forEach((v,i)=>{const c=$("div","cell"+(i===hi?" mid":""));c.style.minWidth="90px";c.innerHTML='<span class="ci">'+(i===0&&i===Q.length-1?"front · rear":i===0?"front":i===Q.length-1?"rear":"")+'</span><b>'+esc(v)+'</b>';view.appendChild(c);});
    meta.innerHTML="head: front → <b>"+(Q.length?esc(Q[0]):"null")+"</b>　count = <b>"+Q.length+"</b>　rear → <b>"+(Q.length?esc(Q[Q.length-1]):"null")+"</b>";}
  const say=(s,bad)=>{log.innerHTML=bad?'<span class="bad">'+s+'</span>':s;};
  bE.onclick=()=>{const v=inp.value.trim()||"x";const was=Q.length;Q.push(v);hi=Q.length-1;n++;inp.value=SAMPLE[n%SAMPLE.length];
    say(was?"rear->next = newPtr; rear = newPtr; count = "+Q.length+". front does not change.":"Empty queue (count 0): front = newPtr and rear = newPtr; count = 1.");draw();};
  bD.onclick=()=>{if(!Q.length){say("Underflow: count is 0, so dequeue returns false.",1);return;}const v=Q.shift();hi=-1;
    say("item = <b>"+esc(v)+"</b>; front = front->next; count = "+Q.length+"; recycle(deleteLoc)."+(Q.length?"":" It was the only item, so rear = null too."));draw();};
  bF.onclick=()=>{if(!Q.length){say("Underflow: the queue is empty.",1);return;}hi=0;say("queueFront returns a copy of <b>"+esc(Q[0])+"</b>; nothing is deleted.");draw();};
  bR.onclick=()=>{if(!Q.length){say("Underflow: the queue is empty.",1);return;}hi=Q.length-1;say("queueRear returns a copy of <b>"+esc(Q[Q.length-1])+"</b>; nothing is deleted.");draw();};
  bX.onclick=()=>{Q=[];hi=-1;n=0;inp.value="green";say("createQueue: front = null, rear = null, count = 0.");draw();};
  say("createQueue: front = null, rear = null, count = 0.");draw();
}

function qsim(el){
  frame(el,"Taffy store simulation (Algorithms 5-9 to 5-13)","Each minute: a customer arrives when (random mod 4) + 1 = 4, the free server starts the next customer with a random 1 to 10 minute service, and a customer finishes at start + service − 1. Change the seed or the length to get another day.");
  const ctl=$("div","labrow");
  const sd=$("input");sd.type="number";sd.value="7";sd.className="labin";sd.style.width="5em";sd.setAttribute("aria-label","seed");
  const ln=$("input");ln.type="number";ln.value="60";ln.min="10";ln.max="480";ln.className="labin";ln.style.width="5em";ln.setAttribute("aria-label","minutes");
  const bG=$("button","btn primary","Run");bG.type="button";
  ctl.append($("label","small","seed"),sd,$("label","small","endTime (minutes)"),ln,bG);el.appendChild(ctl);
  const tb=$("div","labtbl");el.appendChild(tb);const log=$("div","lablog");el.appendChild(log);
  function run(){
    let s=(+sd.value|0)||1;const rnd=()=>{s=(Math.imul(s,1103515245)+12345)>>>0;return s>>>16;};
    const end=Math.max(10,Math.min(480,+ln.value|0||60));
    const q=[];let st={num:0,arr:0,start:0,svc:0},more=false,num=0,stats={n:0,svc:0,wait:0,max:0};const rows=[];
    for(let clock=1;clock<=end||more;clock++){
      if(clock<=end&&(rnd()%4)+1===4){num++;q.push({n:num,a:clock});}
      if(clock>st.start+st.svc-1&&q.length){const c=q.shift();st={num:c.n,arr:c.a,start:clock,svc:(rnd()%10)+1};more=true;}
      if(clock===st.start+st.svc-1&&st.num){const wt=st.start-st.arr;stats.n++;stats.svc+=st.svc;stats.wait+=wt;stats.max=Math.max(stats.max,q.length);
        rows.push([st.num,st.arr,st.start,st.svc,wt,q.length]);more=false;}
      if(q.length)more=true;
      if(clock>end+2000)break;}
    let h='<table style="width:100%"><tr><th>Customer</th><th>Arrive</th><th>Start</th><th>Service</th><th>Wait</th><th>Queue size at end</th></tr>';
    rows.forEach(r=>{h+='<tr>'+r.map(x=>'<td>'+x+'</td>').join("")+'</tr>';});tb.innerHTML=h+'</table>';
    const av=(a,b)=>b?Math.round(a/b*100)/100:0;
    log.innerHTML="<b>printStats</b>: total customers "+stats.n+"; total service time "+stats.svc+"; average service time "+av(stats.svc,stats.n)+"; average wait time "+av(stats.wait,stats.n)+"; maximum queue size "+stats.max+".";
  }
  bG.onclick=run;sd.onchange=run;ln.onchange=run;run();
}

function qcat(el){
  frame(el,"Categorizing data with four queues (Algorithm 5-15)","Edit the numbers and watch each one go to its queue with the elseif chain. Inside a queue the numbers keep their input order, so the result is categorized, not sorted.");
  const ctl=$("div","labrow");const inp=txt("3 22 12 6 10 34 65 29 9 30 81 4 5 19 20 57 44 99","100%");inp.setAttribute("aria-label","numbers");
  const lw=$("label","small","numbers (space-separated)");lw.style.display="block";lw.style.flex="1";lw.appendChild(inp);
  const bN=$("button","btn primary","Next"),bA=$("button","btn","Run all"),bR=$("button","btn","Reset");[bN,bA,bR].forEach(b=>b.type="button");
  ctl.append(lw,bN,bA,bR);el.appendChild(ctl);
  const grid=$("div","labgrid");el.appendChild(grid);const log=$("div","lablog");el.appendChild(log);
  const names=["q0to9 (< 10)","q10to19 (< 20)","q20to29 (< 30)","qOver29 (else)"];let nums=[],k=0;
  function draw(){const Qs=[[],[],[],[]];const g=x=>x<10?0:x<20?1:x<30?2:3;nums.slice(0,k).forEach(x=>Qs[g(x)].push(x));
    grid.innerHTML="";Qs.forEach((q,i)=>{const b=$("div","lablog");b.style.marginTop="0";b.innerHTML="<b>"+names[i]+"</b><br><span class=\"mono\">"+(q.join(" ")||"(empty)")+"</span>";grid.appendChild(b);});
    if(k===0)log.textContent="Press Next to read the first number.";
    else if(k<nums.length){const x=nums[k-1];log.textContent="read "+x+" → "+(x<10?"number < 10 → enqueue (q0to9)":x<20?"not < 10, but < 20 → enqueue (q10to19)":x<30?"not < 20, but < 30 → enqueue (q20to29)":"else → enqueue (qOver29)");}
    else log.innerHTML="printQueues: <span class=\"mono\">| "+Qs.map(q=>q.join(" ")).join(" | ")+" |</span>";}
  function reset(){nums=inp.value.trim().split(/[\s,]+/).map(Number).filter(x=>!isNaN(x));k=0;draw();}
  bN.onclick=()=>{if(k<nums.length){k++;draw();}};bA.onclick=()=>{k=nums.length;draw();};bR.onclick=reset;inp.addEventListener("change",reset);reset();
}

/* ---------- Ch7 trees ---------- */
/* a tree drawn as SVG inside a .fig box (so dark mode inverts it like the other figures). nodes: [{id,label,x,y,cls}], edges: [[a,b,label]] */
function treeSvg(nodes,edges,w,h,opt){
  opt=opt||{};const by={};nodes.forEach(n=>by[n.id]=n);
  const col={n:"#dbe8fb",hit:"#cfe9d4",cur:"#ffd98a",op:"#ffffff",leaf:"#e3e6ec",hf:"#7fc8d8",dim:"#f2f4f8"};
  let s='<div class="fig" style="margin:8px 0"><svg viewBox="0 0 '+w+' '+h+'" width="'+w+'" style="max-width:100%;height:auto" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans TC, Liberation Sans, sans-serif" font-size="13">';
  edges.forEach(([a,b,lab,c])=>{const p=by[a],q=by[b];if(!p||!q)return;
    s+='<line x1="'+p.x+'" y1="'+(p.y+12)+'" x2="'+q.x+'" y2="'+(q.y-12)+'" stroke="'+(c||"#1d2433")+'" stroke-width="1.5"/>';
    if(lab)s+='<text x="'+((p.x+q.x)/2+(q.x<p.x?-9:9))+'" y="'+((p.y+q.y)/2)+'" text-anchor="middle" font-size="12" font-weight="700" fill="#d64933">'+lab+'</text>';});
  nodes.forEach(n=>{const f=col[n.cls||"n"]||col.n;
    if(n.shape==="rect")s+='<rect x="'+(n.x-15)+'" y="'+(n.y-12)+'" width="30" height="24" rx="2" fill="'+f+'" stroke="#1d2433" stroke-width="1.3"/>';
    else if(n.shape==="circle")s+='<circle cx="'+n.x+'" cy="'+n.y+'" r="13" fill="'+f+'" stroke="#1d2433" stroke-width="1.3"/>';
    else s+='<ellipse cx="'+n.x+'" cy="'+n.y+'" rx="'+Math.max(18,8+String(n.label).length*5)+'" ry="12" fill="'+f+'" stroke="#1d2433" stroke-width="1.3"/>';
    s+='<text x="'+n.x+'" y="'+(n.y+4.5)+'" text-anchor="middle" font-size="'+(String(n.label).length>3?10:13)+'" font-weight="600" fill="#1d2433">'+esc(n.label)+'</text>';
    if(n.tag)s+='<text x="'+n.x+'" y="'+(n.y-17)+'" text-anchor="middle" font-size="11" font-weight="700" fill="#d64933">'+n.tag+'</text>';
    if(n.sub)s+='<text x="'+n.x+'" y="'+(n.y+27)+'" text-anchor="middle" font-size="10" fill="#8a93a6">'+n.sub+'</text>';});
  return s+'</svg></div>';
}
/* binary tree {v,l,r} → positions by inorder index */
function binLayout(t,gap,dy){const nodes=[],edges=[];let k=0;let maxd=0;
  (function walk(n,d,par){if(!n)return;walk(n.l,d+1,n);n.x=30+k*gap;n.y=26+d*dy;n.d=d;k++;maxd=Math.max(maxd,d);walk(n.r,d+1,n);})(t,0,null);
  (function list(n){if(!n)return;nodes.push(n);if(n.l){edges.push([n.id,n.l.id]);list(n.l);}if(n.r){edges.push([n.id,n.r.id]);list(n.r);}})(t);
  return {nodes,edges,w:Math.max(200,60+(k-1)*gap),h:52+maxd*dy};}
let _tid=0;const B=(v,l,r)=>({id:"n"+(_tid++),label:v,v,l:l||null,r:r||null});

/* 1. parenthetical listing → general tree, its terms, and (mode bin) the binary-tree form */
function gtree(el){
  const bin=el.dataset.mode==="bin";
  frame(el,bin?"General tree → binary tree":"Parenthetical listing → tree",bin?"Type a general tree in parenthetical notation. The binary form takes each node's leftmost child as its left subtree and its next sibling as its right subtree.":"Type a tree in parenthetical notation (Algorithm 7-1's format). The page draws it and lists every term of slides 7 to 11.");
  const ctl=$("div","labrow");const inp=txt("A (B (C D) E F (G H I))","20em");inp.setAttribute("aria-label","parenthetical listing");
  const ex=["A (B (C D) E F (G H I))","Computer (Case CPU (Controller ALU ROM) Disk CD)","A (B (D E (H)) C (F G))","R (S T (U V W) X)"];
  const sel=$("select","labin");ex.forEach(e=>{const o=$("option",null,e);o.value=e;sel.appendChild(o);});sel.setAttribute("aria-label","examples");
  const bD=$("button","btn primary","Draw");bD.type="button";ctl.append($("label","small","tree"),inp,sel,bD);el.appendChild(ctl);
  const view=$("div");el.appendChild(view);const log=$("div","lablog");el.appendChild(log);
  function parse(s){const tk=s.replace(/\(/g," ( ").replace(/\)/g," ) ").trim().split(/\s+/).filter(Boolean);let i=0;
    function node(){const t=tk[i++];if(!t||t==="("||t===")")throw "a name is expected where "+(t||"the end")+" is";const n={label:t,kids:[]};
      if(tk[i]==="("){i++;while(tk[i]!==")"){if(i>=tk.length)throw "a \")\" is missing";n.kids.push(node());}i++;if(!n.kids.length)throw "\"( )\" with nothing inside after "+t;}return n;}
    const r=node();if(i<tk.length)throw "there is more than one root (\""+tk[i]+"\" is left over); put every node under one root";return r;}
  function draw(){let r;try{r=parse(inp.value);}catch(e){view.innerHTML="";log.innerHTML='<span class="bad">Can\'t read this: '+esc(e)+'.</span>';return;}
    let id=0,leafX=0;const nodes=[],edges=[],all=[];let H=0;
    (function lay(n,d,p){n.id="g"+(id++);n.d=d;n.p=p;H=Math.max(H,d+1);all.push(n);
      if(!n.kids.length){n.x=40+leafX*70;leafX++;}else{n.kids.forEach(k=>lay(k,d+1,n));n.x=(n.kids[0].x+n.kids[n.kids.length-1].x)/2;}n.y=26+d*62;})(r,0,null);
    all.forEach(n=>{nodes.push({id:n.id,label:n.label,x:n.x,y:n.y,cls:!n.kids.length?"hit":"n"});n.kids.forEach(k=>edges.push([n.id,k.id]));});
    let html=treeSvg(nodes,edges,Math.max(240,leafX*70+10),H*62+12);
    if(bin){let bid=0;const map=new Map();
      const conv=n=>{if(!n)return null;const b={id:"b"+(bid++),label:n.label};map.set(n,b);return b;};
      (function link(n){const b=map.get(n)||conv(n);if(n.kids.length){b.l=conv(n.kids[0]);link(n.kids[0]);}
        const sib=n.p?n.p.kids[n.p.kids.indexOf(n)+1]:null;if(sib){b.r=conv(sib);link(sib);}})(r);
      const t=map.get(r);const L=binLayout(t,48,52);L.edges=L.edges.map(([a,b])=>{const nb=L.nodes.find(x=>x.id===b);const na=L.nodes.find(x=>x.id===a);return [a,b,na.l===nb?"L":"R",na.l===nb?"#1d2433":"#d64933"];});
      html+='<p class="small">Binary form (black L = leftmost child, red R = next sibling):</p>'+treeSvg(L.nodes,L.edges,L.w,L.h);}
    view.innerHTML=html;
    const leaves=all.filter(n=>!n.kids.length).map(n=>n.label),inner=all.filter(n=>n.p&&n.kids.length).map(n=>n.label),par=all.filter(n=>n.kids.length).map(n=>n.label);
    const sibs=all.filter(n=>n.kids.length>1).map(n=>"{"+n.kids.map(k=>k.label).join(", ")+"}");
    const deg=all.map(n=>n.label+" "+((n.p?1:0)+n.kids.length)).join(", ");
    const paren=(function pr(n){return n.label+(n.kids.length?" ("+n.kids.map(pr).join(" ")+")":"");})(r);
    log.innerHTML="Root <b>"+esc(r.label)+"</b> (indegree 0). Leaves: <b>"+esc(leaves.join(", "))+"</b>. Internal nodes: <b>"+esc(inner.join(", ")||"none")+"</b>. Parents: "+esc(par.join(", ")||"none")+". Siblings: "+esc(sibs.join(", ")||"none")+
      ".<br>Degree of each node: "+esc(deg)+".<br>Height = deepest level "+(H-1)+" + 1 = <b>"+H+"</b>. Parenthetical: <span class=\"mono\">"+esc(paren)+"</span>"+(bin?"<br>The binary root has no right subtree: the root has no siblings.":"");}
  bD.onclick=draw;inp.addEventListener("change",draw);sel.onchange=()=>{inp.value=sel.value;draw();};
  if(bin){inp.value=ex[0];}draw();
}

/* 2. heights and node counts */
function hcalc(el){
  frame(el,"Height and number of nodes","Change N or H. The tree drawings show the tallest and the shortest binary tree for N nodes.");
  const ctl=$("div","labrow");const n=$("input","labin");n.type="number";n.min=1;n.max=31;n.value=7;n.style.width="5em";n.setAttribute("aria-label","N");
  const h=$("input","labin");h.type="number";h.min=1;h.max=6;h.value=3;h.style.width="5em";h.setAttribute("aria-label","H");
  ctl.append($("label","small","N nodes"),n,$("label","small","height H"),h);el.appendChild(ctl);
  const view=$("div");el.appendChild(view);const log=$("div","lablog");el.appendChild(log);
  function draw(){const N=Math.max(1,Math.min(31,+n.value||1)),Hh=Math.max(1,Math.min(6,+h.value||1));
    const hmin=Math.floor(Math.log2(N))+1;
    // shortest: nearly complete tree with N nodes (array order)
    const nodes=[],edges=[];const cols=Math.pow(2,hmin-1),W=Math.max(260,cols*34);
    for(let i=0;i<N;i++){const d=Math.floor(Math.log2(i+1)),pos=i+1-Math.pow(2,d),cnt=Math.pow(2,d);nodes.push({id:"h"+i,label:String(i+1),x:Math.round((pos+.5)*W/cnt),y:22+d*44,cls:d===hmin-1?"hit":"n",shape:"circle"});if(i)edges.push(["h"+Math.floor((i-1)/2),"h"+i]);}
    const tall=[],te=[];const M=Math.min(N,8);for(let i=0;i<M;i++){tall.push({id:"t"+i,label:i===M-1&&N>8?"…":String(i+1),x:24+i*26,y:22+i*26,shape:"circle"});if(i)te.push(["t"+(i-1),"t"+i]);}
    view.innerHTML='<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start"><div><p class="small">Shortest (nearly complete), height '+hmin+'</p>'+treeSvg(nodes,edges,W,hmin*44+10)+'</div><div><p class="small">Tallest (one direction), height '+N+'</p>'+treeSvg(tall,te,60+M*26,40+M*26)+'</div></div>';
    log.innerHTML="N = "+N+": H<sub>max</sub> = N = <b>"+N+"</b>; H<sub>min</sub> = ⌊log<sub>2</sub>"+N+"⌋ + 1 = ⌊"+(Math.log2(N)).toFixed(2)+"⌋ + 1 = <b>"+hmin+"</b>.<br>H = "+Hh+": N<sub>min</sub> = H = <b>"+Hh+"</b>; N<sub>max</sub> = 2<sup>"+Hh+"</sup> − 1 = <b>"+(Math.pow(2,Hh)-1)+"</b>"+(N===Math.pow(2,hmin)-1?". With N = "+N+" the shortest tree is complete (last level full).":".");}
  n.oninput=draw;h.oninput=draw;draw();
}

/* 3. the four traversals, one node at a time */
function travlab(el){
  frame(el,"Binary tree traversals","Pick a tree and an order, then press Next: the node being processed turns yellow, finished nodes green. Depth-first shows the recursion stack; breadth-first shows the queue.");
  const trees={"Figure 7-9":()=>B("A",B("B",B("C"),B("D")),B("E",null,B("F"))),
    "Figure 7-15 (expression)":()=>B("+",B("*",B("a"),B("+",B("b"),B("c"))),B("d")),
    "Nine nodes":()=>B("A",B("B",B("D",B("H")),B("E")),B("C",B("F",null,B("I")),B("G"))),
    "Left chain (Figure 7-6 h)":()=>B("A",B("B",B("C")))};
  const ctl=$("div","labrow");const ts=$("select","labin");Object.keys(trees).forEach(k=>{const o=$("option",null,k);o.value=k;ts.appendChild(o);});ts.setAttribute("aria-label","tree");
  const os=$("select","labin");[["pre","Preorder (NLR)"],["in","Inorder (LNR)"],["post","Postorder (LRN)"],["bfs","Breadth-first"]].forEach(([v,t])=>{const o=$("option",null,t);o.value=v;os.appendChild(o);});os.setAttribute("aria-label","order");
  const bN=$("button","btn primary","Next"),bA=$("button","btn","Run all"),bR=$("button","btn","Reset");[bN,bA,bR].forEach(b=>b.type="button");
  ctl.append(ts,os,bN,bA,bR);el.appendChild(ctl);const view=$("div");el.appendChild(view);const log=$("div","lablog");el.appendChild(log);
  let T,L,steps,k;
  function plan(){_tid=0;T=trees[ts.value]();L=binLayout(T,52,56);steps=[];const o=os.value;
    if(o==="bfs"){const q=[];let p=T;while(p){const st={node:p};const add=[];if(p.l){q.push(p.l);add.push(p.l.label);}if(p.r){q.push(p.r);add.push(p.r.label);}
        st.note="process "+p.label+(add.length?"; enqueue "+add.join(", "):"; no children to enqueue");p=q.length?q.shift():null;st.box="queue (front → rear): "+(([p].concat(q)).filter(Boolean).map(x=>x.label).join(" ")||"empty")+(p?"; dequeue → "+p.label:"; empty → pointer = null, stop");steps.push(st);}}
    else{const stack=[];(function go(n){if(!n)return;stack.push(n.label);
        if(o==="pre")steps.push({node:n,stack:stack.slice(),note:"process "+n.label+" before its subtrees"});
        go(n.l);if(o==="in")steps.push({node:n,stack:stack.slice(),note:"left subtree of "+n.label+" done → process "+n.label});
        go(n.r);if(o==="post")steps.push({node:n,stack:stack.slice(),note:"both subtrees of "+n.label+" done → process "+n.label});stack.pop();})(T);}
    k=0;render();}
  function render(){const done=new Set(steps.slice(0,k).map(s=>s.node.id)),cur=k?steps[k-1].node.id:null;
    const order={};steps.slice(0,k).forEach((s,i)=>order[s.node.id]=i+1);
    const nodes=L.nodes.map(n=>({id:n.id,label:n.label,x:n.x,y:n.y,cls:n.id===cur?"cur":done.has(n.id)?"hit":"n",tag:order[n.id]||""}));
    view.innerHTML=treeSvg(nodes,L.edges,L.w,L.h+6);
    const out=steps.slice(0,k).map(s=>s.node.label).join(" ");
    if(!k){log.innerHTML="Press Next. Output: (none yet)";return;}
    const s=steps[k-1];
    log.innerHTML="Step "+k+" of "+steps.length+": "+esc(s.note)+"."+(s.stack?"<br>Recursion stack (root → current): <span class=\"mono\">"+esc(s.stack.join(" → "))+"</span>":"<br>"+esc(s.box))+"<br>Output: <b class=\"mono\">"+esc(out)+"</b>"+(k===steps.length?" (done)":"");}
  bN.onclick=()=>{if(k<steps.length){k++;render();}};bA.onclick=()=>{k=steps.length;render();};bR.onclick=()=>{k=0;render();};
  ts.onchange=plan;os.onchange=plan;plan();
}

/* 4. infix → expression tree → infix / postfix / prefix */
function exprlab(el){
  frame(el,"Expression tree","Type an infix expression with letters or digits, + − * / and parentheses. The page builds the tree (operators in circles, operands in squares) and prints it with Algorithms 7-6, 7-7 and 7-8.");
  const ctl=$("div","labrow");const inp=txt("a*(b+c)+d","14em");inp.setAttribute("aria-label","infix");
  const ex=["a*(b+c)+d","(a+b)*(c-d)","a-b-c","a/(b*c)-d+e","2*(4+6)"];const sel=$("select","labin");ex.forEach(e=>{const o=$("option",null,e);o.value=e;sel.appendChild(o);});sel.setAttribute("aria-label","examples");
  const bD=$("button","btn primary","Build");bD.type="button";ctl.append($("label","small","infix"),inp,sel,bD);el.appendChild(ctl);
  const view=$("div");el.appendChild(view);const log=$("div","lablog");el.appendChild(log);
  const PR={"+":1,"-":1,"*":2,"/":2};
  function build(){const f=inp.value.replace(/\s+/g,"").replace(/−/g,"-");_tid=0;
    if(!/^[A-Za-z0-9+\-*/()]+$/.test(f)){view.innerHTML="";log.innerHTML='<span class="bad">Use single letters or digits, + - * / and parentheses.</span>';return;}
    const ops=[],vals=[];const red=()=>{const o=ops.pop(),r=vals.pop(),l=vals.pop();if(!l||!r)throw "an operator is missing an operand";vals.push(B(o,l,r));};
    try{let want=true;for(const t of f){if(/[A-Za-z0-9]/.test(t)){if(!want)throw "two operands in a row";vals.push(B(t));want=false;}
        else if(t==="("){ops.push(t);}else if(t===")"){while(ops.length&&ops[ops.length-1]!=="(")red();if(!ops.length)throw "\")\" without \"(\"";ops.pop();}
        else{if(want)throw "an operator is missing its left operand";while(ops.length&&ops[ops.length-1]!=="("&&PR[ops[ops.length-1]]>=PR[t])red();ops.push(t);want=true;}}
      while(ops.length){if(ops[ops.length-1]==="(")throw "a \"(\" is never closed";red();}if(vals.length!==1)throw "the expression is incomplete";}
    catch(e){view.innerHTML="";log.innerHTML='<span class="bad">Can\'t build this: '+esc(e)+'.</span>';return;}
    const T=vals[0];const L=binLayout(T,44,52);const isOp=n=>!!PR[n.v];
    view.innerHTML=treeSvg(L.nodes.map(n=>({id:n.id,label:n.label,x:n.x,y:n.y,shape:isOp(n)?"circle":"rect",cls:isOp(n)?"op":"leaf"})),L.edges,L.w,L.h+4);
    const inf=n=>isOp(n)?"("+inf(n.l)+" "+n.v+" "+inf(n.r)+")":n.v,post=n=>isOp(n)?post(n.l)+" "+post(n.r)+" "+n.v:n.v,pre=n=>isOp(n)?n.v+" "+pre(n.l)+" "+pre(n.r):n.v;
    let val="";if(/^[0-9+\-*/()]+$/.test(f)){const ev=n=>isOp(n)?({"+":(a,b)=>a+b,"-":(a,b)=>a-b,"*":(a,b)=>a*b,"/":(a,b)=>a/b})[n.v](ev(n.l),ev(n.r)):+n.v;val="<br>Value: <b>"+(Math.round(ev(T)*1000)/1000)+"</b>";}
    log.innerHTML="Infix (inorder, Algorithm 7-6): <b class=\"mono\">"+esc(inf(T))+"</b><br>Postfix (postorder, 7-7): <b class=\"mono\">"+esc(post(T))+"</b><br>Prefix (preorder, 7-8): <b class=\"mono\">"+esc(pre(T))+"</b>"+val+
      "<br>Operators of equal priority group from the left: a-b-c is (a-b)-c, so the first − is lower in the tree.";}
  bD.onclick=build;inp.addEventListener("change",build);sel.onchange=()=>{inp.value=sel.value;build();};build();
}

/* 5. Huffman tree, one merge at a time */
function hufflab(el){
  frame(el,"Build a Huffman tree","Type characters with weights (default: Table 7-2). Next joins the two smallest weights; at the end every character gets its code (left 0, right 1) and the total length is compared with fixed-length codes.");
  const ctl=$("div","labrow");const inp=txt("E15 T12 A10 O8 R7 N6 S5 U5 I4 D4 M3 C3 G2 K2","26em");inp.setAttribute("aria-label","weights");
  const bN=$("button","btn primary","Next merge"),bA=$("button","btn","Run all"),bR=$("button","btn","Reset");[bN,bA,bR].forEach(b=>b.type="button");
  ctl.append($("label","small","weights"),inp,bN,bA,bR);el.appendChild(ctl);const view=$("div");el.appendChild(view);const log=$("div","lablog");el.appendChild(log);
  let forest,seq,total,chars;
  function reset(){const m=[...inp.value.matchAll(/([A-Za-z])\s*[=:]?\s*(\d+)/g)];
    if(m.length<2){view.innerHTML="";log.innerHTML='<span class="bad">Type at least two characters with weights, like E15 T12 A10.</span>';forest=null;return;}
    seq=0;chars=m.map(x=>({c:x[1].toUpperCase(),w:+x[2]}));forest=chars.map(x=>({ch:x.c,w:x.w,seq:seq++,l:null,r:null}));total=chars.reduce((a,b)=>a+b.w,0);
    forest.sort((a,b)=>b.w-a.w||a.seq-b.seq);render("Step 1: the characters in a row, highest weight first. Press Next merge.");}
  function merge(){if(!forest||forest.length<2)return false;
    const srt=forest.slice().sort((a,b)=>a.w-b.w||b.seq-a.seq);const a=srt[0],b=srt[1];
    const ia=forest.indexOf(a),ib=forest.indexOf(b);const L=ia<ib?a:b,R=ia<ib?b:a;
    const n={ch:null,w:a.w+b.w,seq:seq++,l:L,r:R};forest.splice(Math.min(ia,ib),1,n);forest.splice(forest.indexOf(ia<ib?b:a),1);
    render("Join the two smallest: "+lab(a)+" ("+a.w+") + "+lab(b)+" ("+b.w+") = <b>"+n.w+"</b>."+(forest.length===1?" One tree is left: done.":""));return true;}
  const lab=n=>n.ch||"["+leaves(n).join("")+"]";const leaves=n=>n.ch?[n.ch]:leaves(n.l).concat(leaves(n.r));
  function render(msg){let x=0;const nodes=[],edges=[];let id=0;let H=1;
    function lay(n,d){n.id="h"+(id++);H=Math.max(H,d+1);if(n.ch){n.x=24+x*40;x++;}else{lay(n.l,d+1);lay(n.r,d+1);n.x=(n.l.x+n.r.x)/2;edges.push([n.id,n.l.id,forest.length===1?"0":""],[n.id,n.r.id,forest.length===1?"1":""]);}n.d=d;}
    forest.forEach(t=>lay(t,0));const all=[];const coll=n=>{all.push(n);if(!n.ch){coll(n.l);coll(n.r);}};forest.forEach(coll);
    // leaves sit on the bottom row like the slides; internal nodes by depth from their own root
    const depth=n=>n.ch?0:1+Math.max(depth(n.l),depth(n.r));const maxD=Math.max(...forest.map(depth));
    const yOf=n=>{return 20+(maxD-depth(n))*44;};
    all.forEach(n=>nodes.push({id:n.id,label:n.ch||String(n.w),x:n.x,y:yOf(n),shape:"circle",cls:n.ch?"op":"hf",sub:n.ch?String(n.w):""}));
    view.innerHTML=treeSvg(nodes,edges,Math.max(200,x*40+10),maxD*44+62);
    let extra="";if(forest.length===1){const codes={};(function go(n,c){if(n.ch){codes[n.ch]=c||"0";return;}go(n.l,c+"0");go(n.r,c+"1");})(forest[0],"");
      let bits=0;chars.forEach(x=>bits+=x.w*codes[x.c].length);const fixed=Math.max(1,Math.ceil(Math.log2(chars.length)));
      extra="<br>Codes: <span class=\"mono\">"+chars.map(x=>x.c+"="+codes[x.c]).join("  ")+"</span><br>Total = Σ weight × length = <b>"+bits+"</b> bits for "+total+" characters ("+(bits/total).toFixed(2)+" per character). Fixed-length "+fixed+"-bit code: "+(fixed*total)+" bits; ASCII 7-bit: "+(7*total)+" bits."+
        "<br>This page always joins the two smallest weights; the slides' tree takes a few joins in another order, so some codes differ, but both totals are the same minimum (309 bits for Table 7-2).";}
    log.innerHTML=msg+extra+"<br>Root weight = total weight = "+total+".";}
  bN.onclick=()=>merge();bA.onclick=()=>{while(merge());};bR.onclick=reset;inp.addEventListener("change",reset);reset();
}


/* 5b. the slides' Huffman tree (Figures 7-21 to 7-23), exactly the slides' 13 joins, with Back */
function huffslide(el){
  frame(el,"The slides' Huffman tree, one join at a time (Figures 7-21 to 7-23)","Back / Next walk through the 13 joins drawn in the slides. The yellow node is the one just made; the row under the picture lists the weights still waiting to be joined.");
  const W={E:15,T:12,A:10,O:8,R:7,N:6,S:5,U:5,I:4,D:4,M:3,C:3,G:2,K:2},ORDER="E T A O R N S U I D M C G K".split(" ");
  const NAME={n1:"GK",n2:"MC",n3:"ID",n4:"SU",n5:"MCGK",n6:"RN",n7:"AO",n8:"SUID",n9:"MCGKT",n10:"ERN",n11:"AOSUID",n12:"ERNMCGKT",n13:"ROOT"};
  const MG=[
    ["n1","G","K","最小的兩個是 G（2）和 K（2），合成 <b>4</b>。從這一步開始，新節點的權重是兩個孩子的和。"],
    ["n2","M","C","剩下最小的是 M（3）和 C（3），合成 <b>6</b>。"],
    ["n3","I","D","現在有三個 4：I、D 和剛做出的 GK。投影片選 I 和 D，合成 <b>8</b>（權重一樣時選哪個都行，只要最後的總位元一樣）。"],
    ["n4","S","U","S（5）和 U（5）合成 <b>10</b>。<br>注意：投影片這一步合 S + U；如果嚴格每次都取最小的兩個，這時最小是 GK（4）和 S（5）= 9，順序會不同，但最後的總位元一樣是 309。考試照投影片的圖畫。"],
    ["n5","n2","n1","MC（6）和 GK（4）合成 <b>10</b>。這個 10 的左邊是 M C、右邊是 G K。"],
    ["n6","R","N","R（7）和 N（6）合成 <b>13</b>。"],
    ["n7","A","O","A（10）和 O（8）合成 <b>18</b>。"],
    ["n8","n4","n3","SU（10）和 ID（8）合成 <b>18</b>。"],
    ["n9","n5","T","MCGK（10）和 T（12）合成 <b>22</b>。"],
    ["n10","E","n6","E（15）和 RN（13）合成 <b>28</b>。"],
    ["n11","n7","n8","AO（18）和 SUID（18）合成 <b>36</b>。"],
    ["n12","n10","n9","ERN（28）和 MCGKT（22）合成 <b>50</b>。"],
    ["n13","n11","n12","36 和 50 合成 <b>86</b>，也就是所有權重的和：只剩一棵樹，完成。"]];
  const ctl=$("div","labrow");const bB=$("button","btn","Back"),bN=$("button","btn primary","Next join"),bP=$("button","btn","▶ Play"),bE=$("button","btn","Jump to the end"),bR=$("button","btn","Reset");
  [bB,bN,bP,bE,bR].forEach(b=>b.type="button");ctl.append(bB,bN,bP,bE,bR);el.appendChild(ctl);
  const view=$("div");el.appendChild(view);const log=$("div","lablog");el.appendChild(log);
  let k=0,timer=null;
  function forestAt(n){
    const F=ORDER.map(c=>({id:c,ch:c,w:W[c]}));
    for(let i=0;i<n;i++){const [id,l,r]=MG[i];const il=F.findIndex(t=>t.id===l),ir=F.findIndex(t=>t.id===r);
      const node={id,ch:null,w:F[il].w+F[ir].w,l:F[il],r:F[ir]};const at=Math.min(il,ir);F[at]=node;F.splice(Math.max(il,ir),1);}
    return F;}
  const leavesOf=n=>n.ch?[n.ch]:leavesOf(n.l).concat(leavesOf(n.r));
  function draw(){
    const F=forestAt(k);let x=0;const nodes=[],edges=[];
    const depth=n=>n.ch?0:1+Math.max(depth(n.l),depth(n.r));const maxD=Math.max(...F.map(depth));
    const last=k>0?MG[k-1][0]:null;
    function lay(n){if(n.ch){n.x=24+x*40;x++;}else{lay(n.l);lay(n.r);n.x=(n.l.x+n.r.x)/2;}}
    F.forEach(lay);
    const fin=F.length===1;
    F.forEach(function coll(n){nodes.push({id:n.id,label:n.ch||String(n.w),x:n.x,y:20+(maxD-depth(n))*44,shape:"circle",cls:n.id===last?"cur":(n.ch?"op":"hf"),sub:n.ch?String(n.w):""});
      if(!n.ch){edges.push([n.id,n.l.id,fin?"0":""],[n.id,n.r.id,fin?"1":""]);coll(n.l);coll(n.r);}});
    view.innerHTML=treeSvg(nodes,edges,Math.max(200,x*40+10),maxD*44+62);
    const row=F.map(t=>({w:t.w,l:t.ch||"("+leavesOf(t).join("")+")"})).sort((a,b)=>a.w-b.w).map(t=>t.l+" "+t.w).join("　");
    let msg;
    if(k===0)msg="第 1 步（圖 7-21 最上面一列）：把所有字元排成一列，依權重由高到低：E15 T12 A10 O8 R7 N6 S5 U5 I4 D4 M3 C3 G2 K2。接著按「Next join」，每次把<b>權重最小的兩個節點</b>合成一個新節點。";
    else msg="第 "+k+" / 13 次合併："+MG[k-1][3];
    let extra="";
    if(fin){const codes={};(function go(n,c){if(n.ch){codes[n.ch]=c;return;}go(n.l,c+"0");go(n.r,c+"1");})(F[0],"");
      let bits=0;Object.keys(W).forEach(c=>bits+=W[c]*codes[c].length);
      extra="<br>左分支 0、右分支 1（圖 7-24）：<span class=\"mono\">"+"A O S U I D E R N M C G K T".split(" ").map(c=>c+"="+codes[c]).join("  ")+"</span><br>總位元 = Σ 權重 × 碼長 = <b>"+bits+"</b>；也等於 13 個新節點的權重加起來（4+6+8+10+10+13+18+18+22+28+36+50+86 = "+(4+6+8+10+10+13+18+18+22+28+36+50+86)+"）。";}
    log.innerHTML=msg+(fin?"":"<br>目前還沒合併的節點（由小到大）：<span class=\"mono\">"+row+"</span>")+extra;
    bB.disabled=k===0;bN.disabled=k===MG.length;
  }
  function stop(){if(timer){clearInterval(timer);timer=null;bP.textContent="▶ Play";}}
  bN.onclick=()=>{stop();if(k<MG.length){k++;draw();}};bB.onclick=()=>{stop();if(k>0){k--;draw();}};
  bE.onclick=()=>{stop();k=MG.length;draw();};bR.onclick=()=>{stop();k=0;draw();};
  bP.onclick=()=>{if(timer){stop();return;}if(k>=MG.length)k=0;draw();bP.textContent="⏸ Pause";timer=setInterval(()=>{if(k>=MG.length){stop();return;}k++;draw();},1400);};
  draw();
}

/* ---------- Ch4 Algorithm 4-15 queens8, step by step ---------- */
function queens(el){
  frame(el,"Eight queens, step by step (Algorithm 4-15)","Each step is one line of the pseudocode. Yellow = the square being tried; red line = the queen that guards it; the stack on the right holds the queens placed so far, top first. Play runs it, Next / Back go one step.");
  const ctl=$("div","labrow");
  const nsel=$("select","labin");[4,5,6,8].forEach(n=>{const o=$("option",null,n+" × "+n);o.value=n;nsel.appendChild(o);});nsel.setAttribute("aria-label","board size");
  const bB=$("button","btn","Back"),bN=$("button","btn primary","Next"),bP=$("button","btn","▶ Play"),bE=$("button","btn","Jump to the end"),bR=$("button","btn","Reset");
  [bB,bN,bP,bE,bR].forEach(b=>b.type="button");
  const sp=$("input","labin");sp.type="range";sp.min=1;sp.max=30;sp.value=5;sp.setAttribute("aria-label","speed");
  ctl.append($("label","small","board"),nsel,bB,bN,bP,bE,bR,$("label","small","speed"),sp);el.appendChild(ctl);
  const wrap=$("div");wrap.style.cssText="display:flex;flex-wrap:wrap;gap:18px;align-items:flex-start";el.appendChild(wrap);
  const boardBox=$("div");const side=$("div");side.style.cssText="flex:1;min-width:230px";wrap.append(boardBox,side);
  const code=$("div","lablog");code.style.cssText="font-family:var(--f-mono,monospace);margin:0 0 8px";
  const stk=$("div");side.append(code,stk);
  const log=$("div","lablog");el.appendChild(log);
  const LINES={"2":"2 set row to 1","3":"3 set col to 0","4.1.1":"4.1.1 add 1 to col","4.1.2":"4.1.2 if (not guarded (row, col))","4.1.2.1":"4.1.2.1 place queen at board [row][col]",
    "4.1.2.2":"4.1.2.2 pushStack (stack, [row, col])","4.1.2.3":"4.1.2.3 add 1 to row","4.1.2.4":"4.1.2.4 set col to 0","4.1.4":"4.1.4 loop (col >= boardSize)",
    "4.1.4.1":"4.1.4.1 popStack (stack, [row, col])","4.1.4.2":"4.1.4.2 remove queen at board[row][col]","6":"6 printBoard (stack)"};
  let N,T,k,timer=null;
  /* run the pseudocode once and record every step */
  function trace(n){
    const st=[],S=[];let row=1,col=0;
    const snap=(line,msg,extra)=>S.push(Object.assign({line,msg,stack:st.map(q=>q.slice()),row,col},extra||{}));
    snap("2","row = 1：從第 1 列開始放。");snap("3","col = 0：這一列還沒試任何一格（下一步加 1 才從第 1 行開始）。");
    const guard=(r,c)=>st.find(([qr,qc])=>qc===c||Math.abs(qr-r)===Math.abs(qc-c));
    let guardCount=0;
    while(row<=n){
      while(col<=n&&row<=n){
        col++;
        if(col>n){snap("4.1.1","col 加 1 變成 "+col+"，超過棋盤了：第 "+row+" 列每一格都試過，都不能放。");break;}
        snap("4.1.1","col 加 1：試第 "+row+" 列第 "+col+" 行。",{tr:row,tc:col});
        const g=guard(row,col);
        if(g){guardCount++;snap("4.1.2","("+row+","+col+") 被 ("+g[0]+","+g[1]+") 的皇后攻擊（"+(g[1]===col?"同一行":"同一條斜線")+"），不能放 → 回到 4.1 再試下一格。",{tr:row,tc:col,att:g});continue;}
        snap("4.1.2","("+row+","+col+") 沒有被任何皇后攻擊，可以放。",{tr:row,tc:col,ok:1});
        st.push([row,col]);snap("4.1.2.1","在 ("+row+","+col+") 放一個皇后。",{tr:row,tc:col,ok:1});
        snap("4.1.2.2","push [ "+row+", "+col+" ]：記下這個皇后的位置，之後走不下去時才能回到這裡改放。",{tr:row,tc:col,ok:1,pushed:1});
        row++;snap("4.1.2.3","row 加 1：換第 "+row+" 列"+(row>n?"（已經超過最後一列：全部放好了）":"")+"。");
        col=0;snap("4.1.2.4","col = 0：新的一列從頭開始試。");
        if(row>n)break;
      }
      if(row>n)break;
      while(col>=n){
        snap("4.1.4","col = "+col+" ≥ "+n+"：第 "+row+" 列已經沒有格子可以試了 → 回溯（backtrack）。");
        if(!st.length){snap("4.1.4","堆疊空了：沒有解。",{});return S;}
        const q=st.pop();row=q[0];col=q[1];
        snap("4.1.4.1","pop 得到 [ "+row+", "+col+" ]：row 和 col 都變回上一個皇后的位置。",{tr:row,tc:col,popped:1});
        snap("4.1.4.2","把 ("+row+","+col+") 的皇后拿起來。回到 4.1 時 col 會加 1，也就是把它往右移一格重試"+(col>=n?"；但它已經在最後一行，所以還要再 pop 一次":"")+"。",{tr:row,tc:col});
      }
    }
    snap("6","全部 "+n+" 列都放好了：堆疊裡就是答案，印出棋盤（一共 "+(S.length+1)+" 步）。",{done:1});
    return S;
  }
  function draw(){
    const s=T[k],n=N,C=Math.min(60,Math.floor(400/n)),W=n*C+40;
    /* plain wrapper (not .fig): it is redrawn every step, so it must not replay the self-drawing animation (dark mode: see .qboard in ezbase.css) */
    let g='<div class="qboard" style="margin:0"><svg viewBox="0 0 '+W+' '+(n*C+40)+'" width="'+W+'" style="max-width:100%;height:auto" xmlns="http://www.w3.org/2000/svg" font-family="Liberation Sans, sans-serif">';
    for(let r=1;r<=n;r++){g+='<text x="14" y="'+(30+(r-.5)*C+4)+'" font-size="11" fill="#8a93a6" text-anchor="middle">'+r+'</text>';
      for(let c=1;c<=n;c++){const x=30+(c-1)*C,y=30+(r-1)*C;let f=(r+c)%2?"#e7ecf5":"#ffffff";
        if(s.tr===r&&s.tc===c)f=s.att?"#fbd5cf":s.ok?"#cfe9d4":"#ffe39a";
        g+='<rect x="'+x+'" y="'+y+'" width="'+C+'" height="'+C+'" fill="'+f+'" stroke="#1d2433" stroke-width=".8"/>';}}
    for(let c=1;c<=n;c++)g+='<text x="'+(30+(c-.5)*C)+'" y="20" font-size="11" fill="#8a93a6" text-anchor="middle">'+c+'</text>';
    if(s.row<=n&&!s.done)g+='<rect x="28" y="'+(28+(s.row-1)*C)+'" width="'+(n*C+4)+'" height="'+(C+4)+'" fill="none" stroke="#2a6fd6" stroke-width="2" stroke-dasharray="5 4"/>';
    s.stack.forEach(([r,c],i)=>{const top=i===s.stack.length-1;g+='<text x="'+(30+(c-.5)*C)+'" y="'+(30+(r-.5)*C+C*.22)+'" font-size="'+Math.round(C*.62)+'" text-anchor="middle" font-weight="700" fill="'+(top&&s.pushed?"#2f8a5b":"#d64933")+'">Q</text>';});
    if(s.att){const [ar,ac]=s.att;g+='<line x1="'+(30+(ac-.5)*C)+'" y1="'+(30+(ar-.5)*C)+'" x2="'+(30+(s.tc-.5)*C)+'" y2="'+(30+(s.tr-.5)*C)+'" stroke="#d64933" stroke-width="2.5"/>';}
    if(s.popped)g+='<text x="'+(30+(s.tc-.5)*C)+'" y="'+(30+(s.tr-.5)*C+C*.22)+'" font-size="'+Math.round(C*.62)+'" text-anchor="middle" font-weight="700" fill="#d64933" opacity=".35">Q</text>';
    boardBox.innerHTML=g+'</svg></div>';
    code.innerHTML="<b>"+esc(LINES[s.line]||s.line)+"</b><br>row = "+s.row+"，col = "+s.col;
    let h='<div class="small">stack (top first)</div><div style="display:flex;flex-direction:column;gap:4px;margin-top:4px">';
    if(!s.stack.length)h+='<div class="small">(empty)</div>';
    s.stack.slice().reverse().forEach((q,i)=>{h+='<div style="font-family:var(--f-mono,monospace);border:1px solid var(--line);border-radius:6px;padding:3px 10px;'+(i===0?'background:var(--seal-soft);border-color:var(--seal-line);font-weight:700':'')+'">[ '+q[0]+', '+q[1]+' ]'+(i===0?'  ← top':'')+'</div>';});
    stk.innerHTML=h+'</div>';
    log.innerHTML="Step "+(k+1)+" / "+T.length+"："+esc(s.msg);
    bB.disabled=k===0;bN.disabled=k===T.length-1;
  }
  function stop(){if(timer){clearInterval(timer);timer=null;bP.textContent="▶ Play";}}
  function play(){if(timer){stop();return;}if(k>=T.length-1)k=0;bP.textContent="❚❚ Pause";
    timer=setInterval(()=>{if(k>=T.length-1){stop();return;}k++;draw();},Math.round(1400/ +sp.value));}
  function reset(){stop();N=+nsel.value;T=trace(N);k=0;draw();}
  bN.onclick=()=>{stop();if(k<T.length-1){k++;draw();}};bB.onclick=()=>{stop();if(k>0){k--;draw();}};
  bE.onclick=()=>{stop();k=T.length-1;draw();};bR.onclick=reset;bP.onclick=play;nsel.onchange=reset;
  sp.oninput=()=>{if(timer){stop();play();}};
  reset();
}
