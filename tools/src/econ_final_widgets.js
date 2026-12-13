/* ---------- final-exam interactive figures (tools/src/econ_final_widgets.js) ---------- */
(function(){
const $=(r,s)=>r.querySelector(s),$$=(r,s)=>[...r.querySelectorAll(s)];
const f=(x,d=1)=>(Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d});
const W=380,H=292,L=46,B=240,R=360,T=18;
const X=q=>L+(R-L)*q/100,Y=p=>B-(B-T)*p/100;
const line=(cls,q1,p1,q2,p2)=>'<line class="'+cls+'" x1="'+X(q1).toFixed(1)+'" y1="'+Y(p1).toFixed(1)+'" x2="'+X(q2).toFixed(1)+'" y2="'+Y(p2).toFixed(1)+'"/>';
const txt=(cls,q,p,s,a)=>'<text class="'+cls+'" x="'+X(q).toFixed(1)+'" y="'+Y(p).toFixed(1)+'"'+(a?' text-anchor="'+a+'"':'')+'>'+s+'</text>';
const axes=(xl,yl)=>'<line class="ax" x1="'+L+'" y1="'+B+'" x2="'+R+'" y2="'+B+'"/><line class="ax" x1="'+L+'" y1="'+B+'" x2="'+L+'" y2="'+T+'"/><text x="'+R+'" y="'+(B+38)+'" text-anchor="end">'+xl+'</text><text x="'+(L+6)+'" y="'+(T+4)+'">'+yl+'</text>';

/* Ch28 labor force statistics: three groups, rates, and what each event does to them */
(function(){const el=document.getElementById("w-lf");if(!el)return;
 const [E,U,N]=[".lf-e",".lf-u",".lf-n"].map(k=>$(el,k));
 const BASE=[151.1,7.8,94.5];
 const EV={lose:[-1,1,0,"Someone loses a job and starts looking: employed → unemployed. The u-rate rises and it shows the market getting worse."],
  disc:[0,-1,1,"A discouraged worker stops looking: unemployed → not in the labor force. The u-rate FALLS even though nothing got better."],
  part:[0,0,0,"A full-time worker is cut to part time: still employed. Nothing changes, so the u-rate misses it."],
  find:[1,-1,0,"An unemployed person finds a job: unemployed → employed. The u-rate falls; the participation rate is unchanged."],
  quit:[-1,0,1,"Someone quits to stay home: employed → not in the labor force. The u-rate rises (smaller labor force) and participation falls."],
  adult:[0,1,0,"A new adult starts looking: joins as unemployed. Both the u-rate and the participation rate rise."]};
 let prev=null,note="";
 function rates(){const e=Math.max(0,+E.value||0),u=Math.max(0,+U.value||0),n=Math.max(0,+N.value||0);const lf=e+u,pop=lf+n;return {e,u,n,lf,pop,ur:lf?100*u/lf:0,pr:pop?100*lf/pop:0};}
 function draw(){
  const r=rates(),tot=r.pop||1,w=300,x0=40;
  const seg=(v,cls,lab,x)=>{const ww=w*v/tot;return '<rect class="'+cls+'" x="'+x.toFixed(1)+'" y="70" width="'+Math.max(0,ww).toFixed(1)+'" height="46"/>'+(ww>34?'<text x="'+(x+ww/2).toFixed(1)+'" y="98" text-anchor="middle">'+lab+'</text>':'');};
  let x=x0,g='<svg viewBox="0 0 380 190" role="img">';
  g+='<text x="'+x0+'" y="56">Adult population '+f(r.pop)+' million</text>';
  g+=seg(r.e,"cs","E",x);x+=w*r.e/tot;
  g+=seg(r.u,"dwl","U",x);x+=w*r.u/tot;
  g+=seg(r.n,"rev","NILF",x);
  const lfx=x0+w*r.lf/tot;
  g+='<line class="gl" x1="'+x0+'" y1="128" x2="'+lfx.toFixed(1)+'" y2="128"/><text x="'+((x0+lfx)/2).toFixed(1)+'" y="146" text-anchor="middle">labor force '+f(r.lf)+'</text>';
  g+='<text x="'+x0+'" y="176">u-rate '+f(r.ur)+'%   ·   participation '+f(r.pr)+'%</text></svg>';
  $(el,".lf-svg").innerHTML=g;
  const ar=(v,o)=>o==null?"":Math.abs(v-o)<0.005?" (unchanged)":v>o?" (↑ from "+f(o,2)+"%)":" (↓ from "+f(o,2)+"%)";
  $(el,".lf-out").textContent=(note?note+"\n":"")+"Labor force = "+f(r.e)+" + "+f(r.u)+" = "+f(r.lf)+" million\nU-rate = 100 × "+f(r.u)+" ÷ "+f(r.lf)+" = "+f(r.ur,2)+"%"+ar(r.ur,prev&&prev.ur)+"\nParticipation rate = 100 × "+f(r.lf)+" ÷ "+f(r.pop)+" = "+f(r.pr,2)+"%"+ar(r.pr,prev&&prev.pr)+"\nEach event button moves 1 million people.";
 }
 [E,U,N].forEach(i=>i.addEventListener("input",()=>{prev=null;note="";draw();}));
 $$(el,".lf-ev").forEach(b=>b.addEventListener("click",()=>{const k=b.dataset.e;prev=rates();
  if(k==="reset"){[E,U,N].forEach((i,j)=>i.value=BASE[j]);prev=null;note="";draw();return;}
  const e=EV[k];[E,U,N].forEach((i,j)=>i.value=Math.max(0,Math.round(((+i.value||0)+e[j])*10)/10));note=e[3];draw();}));
 draw();
})();

/* Ch28 a wage above equilibrium: D: W = 100 − L, S: W = L (equilibrium 50, 50) */
(function(){const el=document.getElementById("w-wage");if(!el)return;
 const w=$(el,".wg-w"),why=$$(el,"input[name=wgwhy]");
 const WHY={min:"Minimum-wage law: binding only for the least skilled, so it explains only a small part of unemployment.",
  union:"Union: insiders keep the higher wage; outsiders who lose their jobs may move to non-union markets, raising labor supply and lowering wages there.",
  eff:"Efficiency wage: the firm chooses to pay more, for worker health, lower turnover, better applicants or more effort (less shirking)."};
 function draw(){
  const wv=+w.value,k=(why.find(i=>i.checked)||why[0]).value,above=wv>50;
  const ld=100-wv,ls=wv;
  let g=axes("L labor","W wage")+line("line",0,100,100,0)+line("line2",0,0,100,100)+txt("t-ink",96,8,"D","middle")+txt("t-seal",96,92,"S","middle");
  g+=line("gl",0,50,50,50)+line("gl",50,0,50,50)+'<circle class="dot0" cx="'+X(50)+'" cy="'+Y(50)+'" r="4"/>';
  g+=line(above?"ctrl":"ctrl dash",0,wv,100,wv)+txt(above?"t-seal":"t-ink",99,wv+2.5,"W = $"+wv,"end");
  if(above)g+=line("gl",ld,0,ld,wv)+line("gl",ls,0,ls,wv)+line("gap",ld,wv,ls,wv)+txt("t-ink",ld,-6,"LD","middle")+txt("t-seal",ls,-6,"LS","middle")+txt("t-seal",(ld+ls)/2,wv+5,"unemployment","middle");
  $(el,".wg-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".wg-out").textContent=!above?"Wage $"+wv+" is not above the equilibrium wage $50, so it does not bind: the market clears at W = 50, L = 50 and there is no structural unemployment. (Frictional unemployment can still exist.)":
   "Wage $"+wv+" is above the equilibrium wage $50\nLabor demanded LD = "+ld+", labor supplied LS = "+ls+"\nStructural unemployment = LS − LD = "+(ls-ld)+" (workers who want a job at this wage but can't find one)\nEmployment falls from 50 to "+ld+".\n"+WHY[k];
 }
 w.addEventListener("input",draw);why.forEach(i=>i.addEventListener("change",draw));draw();
})();

/* Ch12 tax bill: 2014 federal brackets + payroll 15.3% + state 4%, or a $4,000 lump-sum tax */
(function(){const el=document.getElementById("w-tax");if(!el)return;
 const inc=$(el,".tx-i"),pay=$(el,".tx-p"),st=$(el,".tx-s"),ls=$(el,".tx-l");
 const BR=[[0,9075,.10],[9075,36900,.15],[36900,89350,.25],[89350,186350,.28],[186350,405100,.33],[405100,406750,.35],[406750,1e12,.396]];
 const m=x=>"$"+(Math.round(x*100)/100).toLocaleString("en-US",{maximumFractionDigits:2});
 function fed(y){let t=0,parts=[];BR.forEach(([a,b,r])=>{if(y>a){const amt=Math.min(y,b)-a;t+=amt*r;parts.push([a,Math.min(y,b),r,amt*r]);}});return {t,parts};}
 function draw(){
  const y=+inc.value,lump=ls.checked;
  pay.disabled=st.disabled=lump;
  let g='<svg viewBox="0 0 380 210" role="img">';
  const x0=40,w=320,sc=v=>x0+w*Math.min(v,200000)/200000;
  g+='<line class="ax" x1="'+x0+'" y1="150" x2="'+(x0+w)+'" y2="150"/>';
  [0,50000,100000,150000,200000].forEach(v=>{g+='<text x="'+sc(v)+'" y="166" text-anchor="middle">'+(v/1000)+'k</text>';});
  let out;
  if(lump){
   g+='<rect class="bar2" x="'+x0+'" y="96" width="'+(sc(Math.min(4000,y||4000))-x0).toFixed(1)+'" height="40"/><text x="'+x0+'" y="88">lump-sum $4,000 whatever the income</text>';
   g+='<line class="ctrl" x1="'+sc(y)+'" y1="40" x2="'+sc(y)+'" y2="150"/><text class="t-seal" x="'+sc(y)+'" y="34" text-anchor="middle">income '+m(y)+'</text>';
   const av=y?4000/y*100:0;
   g+='<text x="'+x0+'" y="196">average '+(y?f(av,1)+"%":"–")+'   ·   marginal 0%</text>';
   out="Lump-sum tax = $4,000 at every income\nAverage tax rate = 4,000 ÷ "+y.toLocaleString("en-US")+" = "+(y?f(av,2)+"%":"undefined")+"\nMarginal tax rate = 0%: earning one more dollar adds no tax, so it does not distort work or saving (no deadweight loss).\nBut relative to income the poor pay much more: it is regressive.";
  }else{
   const F=fed(y);
   F.parts.forEach(([a,b,r],i)=>{const h=20+r*220;g+='<rect class="'+(i%2?"bar2":"bar")+'" x="'+sc(a).toFixed(1)+'" y="'+(150-h).toFixed(1)+'" width="'+Math.max(0,sc(b)-sc(a)).toFixed(1)+'" height="'+h.toFixed(1)+'"/>';if(sc(b)-sc(a)>22)g+='<text x="'+((sc(a)+sc(b))/2).toFixed(1)+'" y="'+(144-h).toFixed(1)+'" text-anchor="middle">'+Math.round(r*1000)/10+'%</text>';});
   g+='<line class="ctrl" x1="'+sc(y)+'" y1="20" x2="'+sc(y)+'" y2="150"/><text class="t-seal" x="'+Math.min(sc(y),330)+'" y="16" text-anchor="middle">income '+m(y)+'</text>';
   const P=pay.checked?y*.153:0,S=st.checked?y*.04:0,T=F.t+P+S;
   const top=F.parts.length?F.parts[F.parts.length-1][2]:.10;
   const mr=top+(pay.checked?.153:0)+(st.checked?.04:0);
   g+='<text x="'+x0+'" y="196">average '+(y?f(100*T/y,1)+"%":"–")+'   ·   marginal '+f(100*mr,1)+'%</text>';
   out="Federal income tax = "+(F.parts.map(([a,b,r,t])=>(b-a).toLocaleString("en-US")+" × "+Math.round(r*1000)/10+"%").join(" + ")||"0")+" = "+m(F.t)+
    (pay.checked?"\nPayroll tax = "+y.toLocaleString("en-US")+" × 15.3% = "+m(P):"")+(st.checked?"\nState tax = "+y.toLocaleString("en-US")+" × 4% = "+m(S):"")+
    "\nTotal tax = "+m(T)+"\nAverage tax rate = total tax ÷ income = "+(y?f(100*T/y,2)+"%":"undefined")+"\nMarginal tax rate = rate on the next dollar = "+[Math.round(top*1000)/10+"%"].concat(pay.checked?["15.3%"]:[]).concat(st.checked?["4%"]:[]).join(" + ")+" = "+f(100*mr,1)+"%";
  }
  $(el,".tx-svg").innerHTML=g+'</svg>';$(el,".tx-out").textContent=out;
 }
 [inc,pay,st,ls].forEach(i=>i.addEventListener("input",draw));[pay,st,ls].forEach(i=>i.addEventListener("change",draw));draw();
})();

/* Ch12 deadweight loss with a few buyers (pizza p14, fencing HW #3) */
(function(){const el=document.getElementById("w-dwl3");if(!el)return;
 const vi=$(el,".dw-v"),pi=$(el,".dw-p"),ti=$(el,".dw-t");
 function draw(){
  const v=vi.value.split(/[ ,;]+/).map(Number).filter(x=>x>0).sort((a,b)=>b-a).slice(0,8),p=Math.max(0,+pi.value||0),t=+ti.value,p2=p+t;
  const n=v.length||1,mx=Math.max(p2+2,...v,1)*1.15;
  const bx=i=>L+(R-L)*i/n,by=y=>B-(B-T)*y/mx;
  let g=axes("buyers","$");
  v.forEach((x,i)=>{const buy0=x>=p,buy1=x>=p2;
   if(buy0&&buy1){g+='<rect class="cs" x="'+bx(i)+'" y="'+by(x)+'" width="'+(bx(1)-bx(0)-2)+'" height="'+(by(p2)-by(x))+'"/>';if(t)g+='<rect class="rev" x="'+bx(i)+'" y="'+by(p2)+'" width="'+(bx(1)-bx(0)-2)+'" height="'+(by(p)-by(p2))+'"/>';}
   else if(buy0)g+='<rect class="dwl" x="'+bx(i)+'" y="'+by(x)+'" width="'+(bx(1)-bx(0)-2)+'" height="'+(by(p)-by(x))+'"/>';
   g+='<line class="line" x1="'+bx(i)+'" y1="'+by(x)+'" x2="'+bx(i+1)+'" y2="'+by(x)+'"/><text x="'+((bx(i)+bx(i+1))/2)+'" y="'+(by(x)-4)+'" text-anchor="middle">$'+x+'</text>';});
  g+='<line class="line2" x1="'+L+'" y1="'+by(p)+'" x2="'+R+'" y2="'+by(p)+'"/><text class="t-seal" x="'+(L-4)+'" y="'+(by(p)+4)+'" text-anchor="end">'+p+'</text>';
  if(t)g+='<line class="ctrl" x1="'+L+'" y1="'+by(p2)+'" x2="'+R+'" y2="'+by(p2)+'"/><text class="t-brass" x="'+(L-4)+'" y="'+(by(p2)+4)+'" text-anchor="end">'+p2+'</text>';
  $(el,".dw-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const cs0=v.filter(x=>x>=p).reduce((s,x)=>s+x-p,0),k=v.filter(x=>x>=p2).length,cs1=v.filter(x=>x>=p2).reduce((s,x)=>s+x-p2,0),rev=k*t;
  const out=v.filter(x=>x>=p&&x<p2);
  $(el,".dw-out").textContent="Before the tax (price $"+p+"): consumer surplus = "+(v.filter(x=>x>=p).map(x=>(x-p)).join(" + ")||"0")+" = $"+cs0+
   "\nAfter the tax (price $"+p2+"): "+k+" buyer(s) still buy; surplus = "+(v.filter(x=>x>=p2).map(x=>(x-p2)).join(" + ")||"0")+" = $"+cs1+
   "\nConsumer surplus falls by $"+(cs0-cs1)+"; tax revenue = "+k+" × $"+t+" = $"+rev+
   "\nDeadweight loss = "+(cs0-cs1)+" − "+rev+" = $"+(cs0-cs1-rev)+(out.length?" (the surplus of the buyer(s) valued at $"+out.join(", $")+" who stop buying)":" (nobody stops buying, so no deadweight loss)");
 }
 [vi,pi,ti].forEach(i=>i.addEventListener("input",draw));
 $$(el,".dw-ex").forEach(b=>b.addEventListener("click",()=>{vi.value=b.dataset.v;pi.value=b.dataset.p;ti.value=b.dataset.t;ti.dispatchEvent(new Event("input",{bubbles:true}));draw();}));
 draw();
})();

/* Ch22 pairwise majority voting: every agenda and its winner */
(function(){const el=document.getElementById("w-vote");if(!el)return;
 const setS=$(el,".vt-set"),ordS=$(el,".vt-ord");
 const SETS={abc:{items:["A","B","C"],types:[[35,["A","B","C"]],[45,["B","C","A"]],[20,["C","A","B"]]],def:"B,C,A"},
  town:{items:["police","taxes","arts","streetlights"],types:[[14,["taxes","police","streetlights","arts"]],[40,["streetlights","arts","taxes","police"]],[28,["arts","taxes","police","streetlights"]],[18,["police","arts","streetlights","taxes"]]],def:"police,taxes,arts,streetlights"}};
 const perms=a=>a.length<2?[a]:a.flatMap((x,i)=>perms(a.slice(0,i).concat(a.slice(i+1))).map(p=>[x].concat(p)));
 function vote(S,a,b){let va=0;S.types.forEach(([w,r])=>{if(r.indexOf(a)<r.indexOf(b))va+=w;});return [va,100-va];}
 function run(S,ord){let cur=ord[0],rounds=[];for(let i=1;i<ord.length;i++){const [x,y]=vote(S,cur,ord[i]);const win=x>=y?cur:ord[i];rounds.push([cur,ord[i],x,y,win]);cur=win;}return {w:cur,rounds};}
 function fill(){const S=SETS[setS.value];const ps=perms(S.items);
  ordS.innerHTML=ps.map(p=>{const v=p.join(",");return '<option value="'+v+'"'+(v===S.def?" selected":"")+'>'+p[0]+" vs "+p[1]+(p.slice(2).length?", then "+p.slice(2).join(", then "):"")+' → '+run(S,p).w+'</option>';}).join("");draw();}
 function draw(){const S=SETS[setS.value],ord=ordS.value.split(","),R=run(S,ord);
  const n=R.rounds.length,cw=340/n;let g='<svg viewBox="0 0 380 '+(60+n*0)+'" role="img">';
  g='<svg viewBox="0 0 380 150" role="img">';
  R.rounds.forEach(([a,b,x,y,w],i)=>{const cx=20+i*cw;
   g+='<rect class="'+(w===a?"bar":"bar2")+'" x="'+cx+'" y="'+(110-x)+'" width="'+(cw/2-8)+'" height="'+x+'"/><rect class="'+(w===b?"bar":"bar2")+'" x="'+(cx+cw/2-4)+'" y="'+(110-y)+'" width="'+(cw/2-8)+'" height="'+y+'"/>';
   g+='<text x="'+(cx+cw/4-4)+'" y="'+(104-x)+'" text-anchor="middle">'+x+'%</text><text x="'+(cx+3*cw/4-8)+'" y="'+(104-y)+'" text-anchor="middle">'+y+'%</text>';
   g+='<text x="'+(cx+cw/4-4)+'" y="124" text-anchor="middle">'+a+'</text><text x="'+(cx+3*cw/4-8)+'" y="124" text-anchor="middle">'+b+'</text><text class="t-seal" x="'+(cx+cw/2-6)+'" y="142" text-anchor="middle">round '+(i+1)+': '+w+'</text>';});
  $(el,".vt-svg").innerHTML=g+'</svg>';
  const ws={};perms(S.items).forEach(p=>{const w=run(S,p).w;ws[w]=(ws[w]||0)+1;});
  $(el,".vt-out").textContent=R.rounds.map(([a,b,x,y,w],i)=>"Round "+(i+1)+": "+a+" "+x+"% vs "+b+" "+y+"% → "+w).join("\n")+"\nWinner of this agenda: "+R.w+
   "\nOver all "+perms(S.items).length+" agendas the winner is: "+Object.keys(ws).map(k=>k+" ("+ws[k]+")").join(", ")+(Object.keys(ws).length>1?"\nDifferent orders give different winners: the Condorcet paradox.":"");}
 setS.addEventListener("change",fill);ordS.addEventListener("change",draw);fill();
})();

/* Ch22 median voter: two budget proposals, each voter picks the closer one */
(function(){const el=document.getElementById("w-med");if(!el)return;
 const A=$(el,".md-a"),Bp=$(el,".md-b");
 const D=[[20,5],[30,10],[40,20],[50,25],[60,20],[70,10],[80,10]];
 function draw(){const a=+A.value,b=+Bp.value;let va=0,vb=0,tie=0;
  let g='<svg viewBox="0 0 380 200" role="img"><line class="ax" x1="30" y1="160" x2="370" y2="160"/>';
  D.forEach(([x,p],i)=>{const da=Math.abs(x-a),db=Math.abs(x-b);const who=da<db?"a":db<da?"b":"t";if(who==="a")va+=p;else if(who==="b")vb+=p;else tie+=p;
   const bx=40+i*46,h=p*4.4;g+='<rect class="'+(who==="a"?"bar":who==="b"?"bar2":"soft")+'" x="'+bx+'" y="'+(160-h)+'" width="34" height="'+h+'"/><text x="'+(bx+17)+'" y="'+(154-h)+'" text-anchor="middle">'+p+'%</text><text x="'+(bx+17)+'" y="176" text-anchor="middle">$'+x+'</text>';});
  const px=v=>40+(v-20)/10*46+17;
  g+='<line class="mk-med" x1="'+px(50)+'" y1="30" x2="'+px(50)+'" y2="160"/><text class="t-brass" x="'+px(50)+'" y="24" text-anchor="middle">median $50</text>';
  g+='<text class="t-ink" x="'+px(a)+'" y="194" text-anchor="middle">▲1</text><text class="t-seal" x="'+px(b)+'" y="194" text-anchor="middle">▲2</text></svg>';
  $(el,".md-svg").innerHTML=g;
  const win=va>vb?"Proposal 1 ($"+a+")":vb>va?"Proposal 2 ($"+b+")":"a tie";
  $(el,".md-out").textContent=a===b?"Both proposals are the same.":"Each voter votes for the proposal closer to his favorite (dark = proposal 1, red = proposal 2, light = equally close, split evenly).\nProposal 1 $"+a+": "+(va+tie/2)+"%   Proposal 2 $"+b+": "+(vb+tie/2)+"%\nWinner: "+win+".\nThe proposal closer to the median voter's $50 always wins; move one to $50 and nothing can beat it.";}
 [A,Bp].forEach(i=>i.addEventListener("input",draw));draw();
})();

/* set a range or input from an example button and update its label */
const setv=(i,v)=>{i.value=v;i.dispatchEvent(new Event("input",{bubbles:true}));};
const nums=t=>t.split(/[ ,;]+/).map(Number).filter(x=>isFinite(x)&&x>=0);

/* Ch10 externality in the gasoline market: D P = 5 − Q/10, S P = Q/10, external cost or benefit e, tax or subsidy t */
(function(){const el=document.getElementById("w-ext");if(!el)return;
 const neg=$(el,".ex-neg"),pos=$(el,".ex-pos"),E=$(el,".ex-e"),Tt=$(el,".ex-t");
 const q=Q=>Q*100/50,p=P=>P*100/7;   /* Q 0–50, P 0–7 */
 function draw(){
  const n=neg.checked,e=+E.value,t=+Tt.value;
  const Qm=n?5*(5-t):5*(5+t),Qo=n?5*(5-e):5*(5+e);
  const D=Q=>5-Q/10,S=Q=>Q/10,SC=Q=>S(Q)+e,SV=Q=>D(Q)+e;
  let g=axes("Q (gallons)","P");
  g+=line("line",q(0),p(5),q(50),p(0))+txt("t-ink",q(46),p(1),"D","start");
  g+=line("line2",q(0),p(0),q(50),p(5))+txt("t-ink",q(44),p(5),"S","start");
  if(e>0){g+=n?line("dash",q(0),p(e),q(50),p(5+e))+txt("t-seal",q(22),p(5.9),"social cost","start"):line("dash",q(0),p(5+e),q(50),p(e))+txt("t-seal",q(2),p(5.4+e),"social value","start");}
  /* deadweight loss between the market quantity and the optimum */
  if(Math.abs(Qm-Qo)>1e-9){const a=Math.min(Qm,Qo),b=Math.max(Qm,Qo);
   const top=n?SC:SV,bot=n?D:S;
   const pts=[[a,top(a)],[b,top(b)],[b,bot(b)],[a,bot(a)]].map(([Q,P])=>X(q(Q)).toFixed(1)+","+Y(p(P)).toFixed(1)).join(" ");
   g+='<polygon class="dwl" points="'+pts+'"/>';}
  const Pm=n?D(Qm):D(Qm);
  g+='<line class="gl" x1="'+X(q(Qm)).toFixed(1)+'" y1="'+Y(0)+'" x2="'+X(q(Qm)).toFixed(1)+'" y2="'+Y(p(Pm)).toFixed(1)+'"/><circle class="dot0" cx="'+X(q(Qm)).toFixed(1)+'" cy="'+Y(p(Pm)).toFixed(1)+'" r="4"/>'+txt("t-ink",q(Qm),-6,"market "+f(Qm,1),"middle");
  g+='<line class="gl" x1="'+X(q(Qo)).toFixed(1)+'" y1="'+Y(0)+'" x2="'+X(q(Qo)).toFixed(1)+'" y2="'+Y(p(n?SC(Qo):SV(Qo))).toFixed(1)+'"/><circle class="dotp" cx="'+X(q(Qo)).toFixed(1)+'" cy="'+Y(p(n?SC(Qo):SV(Qo))).toFixed(1)+'" r="4"/>'+txt("t-seal",q(Qo),-13,"optimum "+f(Qo,1),"middle");
  $(el,".ex-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const dwl=0.5*Math.abs(Qm-Qo)*Math.abs(e-t);
  $(el,".ex-out").textContent=(n?"Negative externality: social cost = private cost + $"+f(e,2)+" per gallon\n":"Positive externality: social value = private value + $"+f(e,2)+" per gallon\n")+
   "Social optimum: "+(n?"D = social cost":"social value = S")+" → Q* = 5 × (5 "+(n?"− ":"+ ")+f(e,2)+") = "+f(Qo,1)+"\n"+
   (n?"With a tax of $"+f(t,2)+": D = S + tax → Q = 5 × (5 − "+f(t,2)+") = ":"With a subsidy of $"+f(t,2)+": D + subsidy = S → Q = 5 × (5 + "+f(t,2)+") = ")+f(Qm,1)+"\n"+
   "Deadweight loss = ½ × |Q − Q*| × |external effect − "+(n?"tax":"subsidy")+"| = ½ × "+f(Math.abs(Qm-Qo),2)+" × "+f(Math.abs(e-t),2)+" = $"+f(dwl,2)+"\n"+
   (Math.abs(e-t)<1e-9?(e>0?"The "+(n?"tax":"subsidy")+" equals the external effect: the externality is internalized and the market reaches the optimum.":"No externality: the market is already efficient."):
    t<e?"The "+(n?"tax":"subsidy")+" is smaller than the external effect: the market still produces too "+(n?"much.":"little."):"The "+(n?"tax":"subsidy")+" is bigger than the external effect: now the market produces too "+(n?"little.":"much."));
 }
 [neg,pos].forEach(i=>i.addEventListener("change",draw));[E,Tt].forEach(i=>i.addEventListener("input",draw));draw();
})();

/* Ch10 regulation (equal permits, no trading) vs. tradable permits: the cheapest abaters cut first */
(function(){const el=document.getElementById("w-permit");if(!el)return;
 const Ei=$(el,".pm-e"),Ci=$(el,".pm-c"),Ti=$(el,".pm-t");
 function draw(){
  const e=nums(Ei.value),c=nums(Ci.value),n=Math.min(e.length,c.length),tgt=Math.max(0,+Ti.value||0);
  if(!n){$(el,".pm-out").textContent="Enter emissions and costs.";return;}
  const tot=e.slice(0,n).reduce((a,b)=>a+b,0),cut=Math.max(0,tot-tgt),each=tgt/n;
  const reg=e.slice(0,n).map((x,i)=>Math.max(0,x-each));
  let left=cut;const tr=new Array(n).fill(0);
  [...Array(n).keys()].sort((a,b)=>c[a]-c[b]).forEach(i=>{const k=Math.min(e[i],left);tr[i]=k;left-=k;});
  const cR=reg.reduce((a,x,i)=>a+x*c[i],0),cT=tr.reduce((a,x,i)=>a+x*c[i],0);
  const names=n===2&&c[0]===100&&c[1]===200?["Acme","USE"]:[...Array(n)].map((_,i)=>String.fromCharCode(65+i));
  /* bars: units cut by each firm under each policy */
  const mx=Math.max(...e.slice(0,n),1),bw=(R-L)/(n*2+1);
  let g=axes("","units cut");
  for(let i=0;i<n;i++){const x0=L+bw*(2*i+0.5);
   const h1=(B-T)*reg[i]/mx,h2=(B-T)*tr[i]/mx;
   g+='<rect class="bar2" x="'+x0.toFixed(1)+'" y="'+(B-h1).toFixed(1)+'" width="'+(bw*0.9).toFixed(1)+'" height="'+h1.toFixed(1)+'"/>';
   g+='<rect class="bar" x="'+(x0+bw).toFixed(1)+'" y="'+(B-h2).toFixed(1)+'" width="'+(bw*0.9).toFixed(1)+'" height="'+h2.toFixed(1)+'"/>';
   g+='<text x="'+(x0+bw).toFixed(1)+'" y="'+(B+16)+'" text-anchor="middle">'+names[i]+' ($'+c[i]+')</text>';}
  g+='<rect class="bar2" x="'+(R-150)+'" y="'+(T)+'" width="12" height="10"/><text x="'+(R-134)+'" y="'+(T+9)+'">regulation</text><rect class="bar" x="'+(R-150)+'" y="'+(T+16)+'" width="12" height="10"/><text x="'+(R-134)+'" y="'+(T+25)+'">tradable permits</text>';
  $(el,".pm-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".pm-out").textContent="Total emissions "+tot+" → target "+tgt+": cut "+cut+" units\n"+
   "Regulation / permits that cannot be traded ("+f(each,1)+" each): "+names.slice(0,n).map((nm,i)=>nm+" cuts "+f(reg[i],1)+" × $"+c[i]+" = $"+f(reg[i]*c[i],0)).join(", ")+"\n  total cost = $"+f(cR,0)+"\n"+
   "Tradable permits (cheapest cut first): "+names.slice(0,n).map((nm,i)=>nm+" cuts "+f(tr[i],1)+" = $"+f(tr[i]*c[i],0)).join(", ")+"\n  total cost = $"+f(cT,0)+" (payments for permits are transfers between firms and cancel out)\n"+
   "Trading saves $"+f(cR-cT,0)+".";
 }
 [Ei,Ci,Ti].forEach(i=>i.addEventListener("input",draw));
 $$(el,".pm-ex").forEach(b=>b.addEventListener("click",()=>{Ei.value=b.dataset.e;Ci.value=b.dataset.c;Ti.value=b.dataset.t;draw();}));draw();
})();

/* Ch11 the four kinds of goods */
(function(){const el=document.getElementById("w-goods");if(!el)return;
 const x=$(el,".gd-x"),r=$(el,".gd-r");
 const K=[["Public good","公共財","national defense, a tornado siren, an uncongested free road","free riders: the market supplies too little, so the government provides it by cost–benefit analysis"],
  ["Club good","俱樂部財","cable TV, fire protection, an uncongested toll road","the market can sell it (excludable), often a natural monopoly"],
  ["Common resource","共有資源","fish in the ocean, clean air, a congested free road","overused (tragedy of the commons): regulation, corrective taxes or tolls, permits, or make it private"],
  ["Private good","私有財","ice-cream cones, clothing, a congested toll road","the market works well"]];
 function draw(){
  const k=(x.checked?1:0)+(r.checked?2:0);
  const cell=(i,cx,cy)=>'<rect x="'+cx+'" y="'+cy+'" width="140" height="80" rx="8" class="'+(i===k?"gain":"soft")+'"'+(i===k?' stroke="currentColor" stroke-width="2"':'')+'/><text x="'+(cx+70)+'" y="'+(cy+36)+'" text-anchor="middle" class="t-ink"'+(i===k?' font-weight="700"':'')+'>'+K[i][0]+'</text><text x="'+(cx+70)+'" y="'+(cy+56)+'" text-anchor="middle" class="t-ink">'+K[i][1]+'</text>';
  let g='<svg viewBox="0 0 400 210" role="img"><text x="170" y="16" text-anchor="middle" class="t-ink">not rival</text><text x="320" y="16" text-anchor="middle" class="t-ink">rival</text>'+
   '<text x="92" y="62" text-anchor="end" class="t-ink">not</text><text x="92" y="78" text-anchor="end" class="t-ink">excludable</text><text x="92" y="160" text-anchor="end" class="t-ink">excludable</text>';
  g+=cell(0,100,26)+cell(2,250,26)+cell(1,100,116)+cell(3,250,116)+'</svg>';
  $(el,".gd-svg").innerHTML=g;
  $(el,".gd-out").textContent=(x.checked?"Excludable":"Not excludable")+", "+(r.checked?"rival":"not rival")+" → "+K[k][0]+" ("+K[k][1]+")\nExamples: "+K[k][2]+"\nWhat happens: "+K[k][3];
 }
 [x,r].forEach(i=>i.addEventListener("change",draw));
 $$(el,".gd-ex").forEach(b=>b.addEventListener("click",()=>{x.checked=b.dataset.x==="1";r.checked=b.dataset.r==="1";draw();}));draw();
})();

/* Ch11 cost–benefit analysis vs. majority rule with the cost split equally */
(function(){const el=document.getElementById("w-pub");if(!el)return;
 const Vi=$(el,".pb-v"),Ci=$(el,".pb-c");
 function draw(){
  const v=nums(Vi.value).slice(0,8),c=Math.max(0,+Ci.value||0),n=v.length||1,sh=c/n,tot=v.reduce((a,b)=>a+b,0);
  const yes=v.filter(x=>x>=sh).length,pass=yes>n/2;
  const mx=Math.max(sh,...v,1)*1.15,bw=(R-L)/(n*1.5+0.5);
  let g=axes("","$");
  v.forEach((x,i)=>{const x0=L+bw*(0.5+1.5*i),h=(B-T)*x/mx;g+='<rect class="'+(x>=sh?"bar":"bar2")+'" x="'+x0.toFixed(1)+'" y="'+(B-h).toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+h.toFixed(1)+'"/><text x="'+(x0+bw/2).toFixed(1)+'" y="'+(B-h-4).toFixed(1)+'" text-anchor="middle">'+x+'</text><text x="'+(x0+bw/2).toFixed(1)+'" y="'+(B+16)+'" text-anchor="middle">'+(x>=sh?"yes":"no")+'</text>';});
  const ys=B-(B-T)*sh/mx;g+='<line class="ctrl" x1="'+L+'" y1="'+ys.toFixed(1)+'" x2="'+R+'" y2="'+ys.toFixed(1)+'"/><text class="t-seal" x="'+(L+4)+'" y="'+(ys-5).toFixed(1)+'">equal share $'+f(sh,2)+'</text>';
  $(el,".pb-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".pb-out").textContent="Cost–benefit analysis: total benefit = "+v.join(" + ")+" = $"+tot+(tot>=c?" ≥ ":" < ")+"cost $"+c+" → "+(tot>=c?"provide it (efficient)":"do not provide it")+"\n"+
   "Majority rule, each pays $"+f(sh,2)+": "+yes+" of "+n+" vote yes → "+(pass?"passes":"fails")+"\n"+
   ((tot>=c)===pass?"Here the vote agrees with cost–benefit analysis.":"Here the vote gets it wrong: "+(tot>=c?"an efficient good is rejected (a few people value it a lot).":"an inefficient good is approved (most people value it a little above the share)."));
 }
 [Vi,Ci].forEach(i=>i.addEventListener("input",draw));
 $$(el,".pb-ex").forEach(b=>b.addEventListener("click",()=>{Vi.value=b.dataset.v;Ci.value=b.dataset.c;draw();}));draw();
})();

/* Ch13 cost table and curves from FC and VC */
(function(){const el=document.getElementById("w-cost");if(!el)return;
 const Fi=$(el,".co-f"),Vi=$(el,".co-v");
 function draw(){
  const F=Math.max(0,+Fi.value||0),vc=nums(Vi.value).slice(0,10),n=vc.length;
  if(!n){$(el,".co-out").textContent="Enter VC values.";return;}
  const rows=vc.map((v,i)=>{const Q=i+1,tc=F+v,mc=v-(i?vc[i-1]:0);return {Q,v,tc,afc:F/Q,avc:v/Q,atc:tc/Q,mc};});
  const best=rows.reduce((a,r)=>r.atc<a.atc?r:a,rows[0]);
  const mx=Math.max(...rows.map(r=>Math.max(r.atc,r.mc)).slice(1),rows[rows.length-1].atc)*1.1;
  const qx=Q=>L+(R-L)*Q/(n+0.5),py=c=>B-(B-T)*Math.min(c,mx)/mx;
  let g=axes("Q","$");
  const pl=(cls,pts,lab)=>{g+='<polyline class="'+cls+'" fill="none" points="'+pts.map(([Q,c])=>qx(Q).toFixed(1)+","+py(c).toFixed(1)).join(" ")+'"/>';const [Q,c]=pts[pts.length-1];g+='<text x="'+(qx(Q)+4).toFixed(1)+'" y="'+(py(c)+4).toFixed(1)+'" class="t-ink">'+lab+'</text>';};
  if(F>0)pl("dash",rows.map(r=>[r.Q,r.afc]),"AFC");
  pl("line2",rows.map(r=>[r.Q,r.avc]),"AVC");
  pl("line",rows.map(r=>[r.Q,r.atc]),"ATC");
  g+='<polyline class="ctrl" fill="none" points="'+rows.map(r=>qx(r.Q-0.5).toFixed(1)+","+py(r.mc).toFixed(1)).join(" ")+'"/><text class="t-seal" x="'+(qx(n-0.5)+4).toFixed(1)+'" y="'+(py(rows[n-1].mc)+4).toFixed(1)+'">MC</text>';
  rows.forEach(r=>{g+='<text x="'+qx(r.Q).toFixed(1)+'" y="'+(B+14)+'" text-anchor="middle">'+r.Q+'</text>';});
  g+='<circle class="dotp" cx="'+qx(best.Q).toFixed(1)+'" cy="'+py(best.atc).toFixed(1)+'" r="4.5"/>';
  $(el,".co-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const c2=x=>f(x,2).padStart(8);
  $(el,".co-out").textContent="FC = $"+F+"   (MC is drawn between quantities)\n   Q      VC      TC     AFC     AVC     ATC      MC\n"+
   rows.map(r=>String(r.Q).padStart(4)+c2(r.v)+c2(r.tc)+c2(r.afc)+c2(r.avc)+c2(r.atc)+c2(r.mc)).join("\n")+
   "\nEfficient scale (lowest ATC): Q = "+best.Q+", ATC = $"+f(best.atc,2)+"\nWhile MC < ATC, ATC falls; once MC > ATC, ATC rises.";
 }
 [Fi,Vi].forEach(i=>i.addEventListener("input",draw));
 $$(el,".co-ex").forEach(b=>b.addEventListener("click",()=>{Fi.value=b.dataset.f;Vi.value=b.dataset.v;draw();}));draw();
})();

/* Ch21 budget line and optimum: she spends a fixed share α on fish (Cobb–Douglas), so MRS = PF/PM at the optimum */
(function(){const el=document.getElementById("w-budget");if(!el)return;
 const I=$(el,".bd-i"),PF=$(el,".bd-f"),PM=$(el,".bd-m"),A=$(el,".bd-a");
 const FX=650,MX=2600,fx=F=>X(F/FX*100),my=M=>Y(M/MX*100);
 function draw(){
  const inc=+I.value,pf=+PF.value,pm=+PM.value,a=(+A.value)/100;
  const F=a*inc/pf,M=(1-a)*inc/pm,U=Math.pow(F,a)*Math.pow(M,1-a);
  let g=axes("fish","mangos");
  /* the starting budget line ($1200, $4, $1) as a reference */
  g+='<line class="gl" x1="'+fx(0).toFixed(1)+'" y1="'+my(1200).toFixed(1)+'" x2="'+fx(300).toFixed(1)+'" y2="'+my(0).toFixed(1)+'"/>';
  const ic=[];for(let i=1;i<=80;i++){const ff=FX*i/80,mm=Math.pow(U/Math.pow(ff,a),1/(1-a));if(mm<=MX)ic.push(fx(ff).toFixed(1)+","+my(mm).toFixed(1));}
  g+='<polyline class="line2" fill="none" points="'+ic.join(" ")+'"/>';
  g+='<line class="line" x1="'+fx(0).toFixed(1)+'" y1="'+my(Math.min(inc/pm,MX)).toFixed(1)+'" x2="'+fx(Math.min(inc/pf,FX)).toFixed(1)+'" y2="'+my(inc/pf>FX?inc/pm-FX*pf/pm:0).toFixed(1)+'"/>';
  g+='<line class="gl" x1="'+fx(F).toFixed(1)+'" y1="'+Y(0)+'" x2="'+fx(F).toFixed(1)+'" y2="'+my(M).toFixed(1)+'"/><line class="gl" x1="'+X(0)+'" y1="'+my(M).toFixed(1)+'" x2="'+fx(F).toFixed(1)+'" y2="'+my(M).toFixed(1)+'"/>';
  g+='<circle class="dotp" cx="'+fx(F).toFixed(1)+'" cy="'+my(M).toFixed(1)+'" r="4.5"/><text class="t-seal" x="'+(fx(F)+6).toFixed(1)+'" y="'+(my(M)-6).toFixed(1)+'">('+f(F,0)+', '+f(M,0)+')</text>';
  $(el,".bd-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  $(el,".bd-out").textContent="Budget line: "+pf+"·F + "+pm+"·M = "+inc+"   intercepts: "+f(inc/pf,0)+" fish or "+f(inc/pm,0)+" mangos\n"+
   "Slope = −PF/PM = −"+f(pf/pm,2)+" (give up "+f(pf/pm,2)+" mangos for one fish)\n"+
   "Optimum: spend "+Math.round(a*100)+"% on fish → F = "+f(a*inc,0)+" ÷ "+pf+" = "+f(F,1)+", M = "+f((1-a)*inc,0)+" ÷ "+pm+" = "+f(M,1)+"\n"+
   "At the optimum the indifference curve is tangent: MRS = PF/PM = "+f(pf/pm,2)+"\n(grey dashed line: the starting budget, $1200 with PF $4, PM $1)";
 }
 [I,PF,PM,A].forEach(i=>i.addEventListener("input",draw));
 $$(el,".bd-ex").forEach(b=>b.addEventListener("click",()=>{setv(I,b.dataset.i);setv(PF,b.dataset.f);setv(PM,b.dataset.m);}));draw();
})();
/* Ch19 discrimination by employers: share s of the demand comes from firms that hire only men.
   Each group's supply: L = W/2 (W in model units, $ = W/5). Demand per firm group: (share)·(100 − W).
   Non-discriminating firms hire whichever group is cheaper. */
(function(){const el=document.getElementById("w-disc");if(!el)return;
 const S=$(el,".dc-s"),WHO=$(el,".dc-who");let log="";
 function eq(s){
  if(s<=0.5)return {wm:50,wf:50,lm:25,lf:25,gap:false};  /* non-discriminating firms can absorb the extra women: one wage */
  const wm=100*s/(s+0.5),wf=100*(1-s)/(1.5-s);return {wm,wf,lm:wm/2,lf:wf/2,gap:true};
 }
 function panel(x0,lab,w,l,sh){
  const px=q=>x0+150*q/100,py=p=>190-160*p/100;
  let g='<line class="ax" x1="'+x0+'" y1="190" x2="'+(x0+150)+'" y2="190"/><line class="ax" x1="'+x0+'" y1="190" x2="'+x0+'" y2="25"/>';
  g+='<text x="'+(x0+150)+'" y="208" text-anchor="end">'+lab+'</text>';
  g+='<line class="line2" x1="'+px(0)+'" y1="'+py(0)+'" x2="'+px(50)+'" y2="'+py(100)+'"/>';            /* supply L = W/2 */
  g+='<line class="line" x1="'+px(0)+'" y1="'+py(sh)+'" x2="'+px(sh)+'" y2="'+py(0)+'"/>';                /* the demand this group faces */
  g+='<line class="gl" x1="'+x0+'" y1="'+py(w).toFixed(1)+'" x2="'+px(l).toFixed(1)+'" y2="'+py(w).toFixed(1)+'"/>';
  g+='<circle class="dotp" cx="'+px(l).toFixed(1)+'" cy="'+py(w).toFixed(1)+'" r="4.5"/><text class="t-seal" x="'+(px(l)+7).toFixed(1)+'" y="'+(py(w)-6).toFixed(1)+'">$'+f(w/5,2)+'</text>';
  return g;
 }
 function draw(){
  const s=(+S.value)/100,e=eq(s);
  /* each panel's demand line is drawn through its equilibrium, so the picture matches the numbers */
  const g='<svg viewBox="0 0 380 220" role="img">'+panel(30,"men",e.wm,e.lm,e.wm+e.lm)+panel(210,"women",e.wf,e.lf,e.wf+e.lf)+'</svg>';
  $(el,".dc-svg").innerHTML=g;
  const who=WHO.value;
  let why="";
  if(!e.gap)why="Discriminating firms are "+Math.round(s*100)+"% of the demand. The other firms still hire men and women and pay the same wage, so there is no gap: discrimination only shifts who works where.";
  else why="Discriminating firms are "+Math.round(s*100)+"% of the demand: too many for the other firms to absorb all the women. Men earn $"+f(e.wm/5,2)+", women $"+f(e.wf/5,2)+": a gap of $"+f((e.wm-e.wf)/5,2)+" an hour.";
  const fix=who==="emp"?"Employers: a non-discriminating firm pays women less for the same work, so it has lower costs and profits. Press “Time passes”: such firms enter and grow, the discriminating share falls and the gap closes.":
   who==="cus"?"Customers: firms that hire the group customers prefer earn more, so the profit motive keeps the discrimination going. “Time passes” changes nothing.":
   "Government: the law requires it (apartheid, segregation laws), so firms cannot compete it away. “Time passes” changes nothing.";
  $(el,".dc-out").textContent=(log?log+"\n":"")+why+"\n"+fix;
 }
 S.addEventListener("input",()=>{log="";draw();});WHO.addEventListener("change",()=>{log="";draw();});
 $(el,".dc-time").addEventListener("click",()=>{
  if(WHO.value!=="emp"){log="Time passes: nothing changes, because profits do not punish this discrimination.";draw();return;}
  const s=+S.value;if(s<=0){log="No discriminating firms left.";draw();return;}
  setv(S,Math.max(0,s-10));log="Time passes: non-discriminating firms earned profits and entered; the discriminating share fell from "+s+"% to "+S.value+"%.";draw();});
 draw();
})();

/* Ch20 minimum wage and total surplus: D: W = 10 − L/1000, S: W = L/1000 (slide 28) */
(function(){const el=document.getElementById("w-minw");if(!el)return;
 const M=$(el,".mw-w");
 function draw(){
  const w=+M.value,eqL=5000;let L,ws,es,dwl;
  if(w<=5){L=eqL;es=0.5*eqL*5;ws=0.5*eqL*5;dwl=0;}
  else{L=(10-w)*1000;const sl=L/1000;es=0.5*L*(10-w);ws=L*(w-sl)+0.5*L*sl;dwl=0.5*(eqL-L)*(w-sl);}
  const q=v=>v/100,p=v=>v*10;
  let g=axes("L (hours/day)","W ($/hour)");
  if(w>5){const sl=L/1000;
   g+='<polygon class="cs" points="'+[[0,10],[L,w],[0,w]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+='<polygon class="rev" points="'+[[0,w],[L,w],[L,sl],[0,0]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+='<polygon class="dwl" points="'+[[L,w],[eqL,5],[L,sl]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+=line("gl",0,p(w),100,p(w))+txt("t-seal",1,p(w)+2,"min wage $"+f(w,2));
  }else{
   g+='<polygon class="cs" points="'+[[0,10],[eqL,5],[0,5]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
   g+='<polygon class="rev" points="'+[[0,5],[eqL,5],[0,0]].map(a=>X(q(a[0])).toFixed(1)+","+Y(p(a[1])).toFixed(1)).join(" ")+'"/>';
  }
  g+=line("line",0,100,100,0)+line("line2",0,0,90,90)+txt("",100,4,"D","end")+txt("",90,93,"S","end");
  $(el,".mw-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const tot=es+ws;
  $(el,".mw-out").textContent=(w<=5?"$"+f(w,2)+" is not above the equilibrium wage $5: the law does not bind. ":"")+
   "Employment = "+L.toLocaleString("en-US")+" hours ("+(eqL-L).toLocaleString("en-US")+" hours of work lost)\n"+
   "Employer surplus (blue) = $"+f(es/1000,2)+"K\nWorker surplus (grey) = $"+f(ws/1000,2)+"K\nTotal surplus = $"+f(tot/1000,2)+"K (was $25K) → lost (red) $"+f(dwl/1000,2)+"K\n"+
   "Total earnings = $"+f(Math.max(w,5)*L/1000,2)+"K (was $25K)"+(w>5?(Math.max(w,5)*L>25000?": higher, because demand is inelastic enough here.":": lower: the lost hours outweigh the higher wage."):"");
 }
 M.addEventListener("input",draw);$$(el,".mw-ex").forEach(b=>b.addEventListener("click",()=>setv(M,b.dataset.w)));draw();
})();

/* Ch20 negative income tax: after-tax income = G + (1 − t) × income */
(function(){const el=document.getElementById("w-nit");if(!el)return;
 const G=$(el,".nt-g"),T=$(el,".nt-t"),I=$(el,".nt-i");
 function draw(){
  const g0=+G.value,t=(+T.value)/100,y=+I.value,be=t>0?g0/t:Infinity,after=g0+(1-t)*y;
  const MX=60,q=v=>v/MX*100;
  let g=axes("pre-tax income ($1,000s)","after-tax ($1,000s)");
  g+=line("gl",0,0,100,100)+txt("",100,97,"no tax","end");
  g+=line("line",0,q(g0),100,q(g0+(1-t)*MX));
  if(be<=MX)g+='<circle class="dotp" cx="'+X(q(be)).toFixed(1)+'" cy="'+Y(q(be)).toFixed(1)+'" r="4"/>'+txt("t-seal",q(be)+2,q(be)-6,"break-even "+f(be,1));
  g+=line("gl2",q(y),q(y),q(y),q(after))+'<circle class="dotp" cx="'+X(q(y)).toFixed(1)+'" cy="'+Y(q(after)).toFixed(1)+'" r="4.5"/>';
  $(el,".nt-svg").innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img">'+g+'</svg>';
  const net=after-y;
  $(el,".nt-out").textContent="After-tax income = "+f(g0,1)+" + (1 − "+f(t,2)+") × "+f(y,1)+" = $"+f(after,2)+"K\n"+
   (net>=0?"The family receives a transfer of $"+f(net,2)+"K.":"The family pays tax of $"+f(-net,2)+"K.")+"\n"+
   "Break-even income = G ÷ t = "+f(g0,1)+" ÷ "+f(t,2)+" = $"+(isFinite(be)?f(be,2)+"K":"∞")+"\n"+
   "Each extra $1 earned raises after-tax income by only $"+f(1-t,2)+": an effective marginal tax rate of "+Math.round(t*100)+"%. A bigger guarantee with the same break-even needs a higher rate, which weakens the incentive to work.";
 }
 [G,T,I].forEach(i=>i.addEventListener("input",draw));draw();
})();
})();