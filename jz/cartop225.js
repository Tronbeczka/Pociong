// ================= Wersja 225: auto dopasowane do drogi; auto widziane z góry zamiast strzałki =================
// Na zdjęciach lotniczych auto ma prawdziwy rozmiar (osobowe ok. 1,8 m szerokości – mieści się w pasie; najmniej 12 px, żeby było je widać).
// W widoku z góry oraz gdy mapa jest obrócona albo przesunięta tak, że auto jedzie w bok ekranu, rysujemy auto widziane z góry, leżące na drodze
// (w 3D skrócone jak droga) – dotąd w tej sytuacji ikona auta zamieniała się w strzałkę. Wymiary i kształt dla każdego modelu, lakier jak na ikonie.
var CTOP={   // L, W – długość i szerokość [m]; h – maska, t – bagażnik (ułamek długości); k – kształt; b, r – kolory nadwozia i dachu modeli bez wyboru lakieru
 sedan:{L:4.7,W:1.8,h:.28,t:.17},suv:{L:4.7,W:1.9,h:.27,t:.07,x:'rails'},silver:{L:4.6,W:1.8,h:.27,t:.06,b:'#b4bac4',r:'#d6dbe2',x:'rails'},
 arrow:{L:4.4,W:2.6,k:'arrow'},moto:{L:2.1,W:.8,k:'moto'},sport:{L:4.5,W:1.95,h:.33,t:.15,x:'spoiler'},
 truck:{L:10,W:2.5,k:'truck',b:'#e8ebef',r:'#cfd5dc'},bus:{L:12,W:2.55,k:'bus'},camper:{L:7,W:2.3,k:'camper'},pickup:{L:5.3,W:1.9,h:.27,k:'pickup'},
 taxi:{L:4.7,W:1.8,h:.28,t:.17,x:'taxi'},hatch:{L:4,W:1.75,h:.27,t:.05},kombi:{L:4.8,W:1.8,h:.26,t:.04,x:'rails'},van:{L:5,W:1.95,h:.13,t:.03},
 terenowy:{L:4.6,W:1.9,h:.27,t:.05,x:'rack'},retro:{L:3.05,W:1.38,h:.2,t:.22,rr:.32},coupe:{L:4.6,W:1.85,h:.33,t:.18},cabrio:{L:4.4,W:1.8,h:.32,t:.2,k:'open'},
 nocny:{L:4.6,W:1.85,h:.3,t:.17,b:'#15171c',r:'#23262d',x:'neon'},limuzyna:{L:6,W:1.9,h:.25,t:.15,b:'#1b1d22',r:'#2b2e35'},
 patrol:{L:4.8,W:1.85,h:.28,t:.12,b:'#f2f4f7',r:'#e2e6eb',x:'patrol'},dostawczy:{L:5.5,W:2,h:.13,t:.02,x:'cargo'},
 elektryk:{L:4.7,W:1.85,h:.27,t:.15,b:'#e6e9ee',r:'#cfd6df',x:'ev'},zloty:{L:4.6,W:1.85,h:.3,t:.17,b:'#d4a017',r:'#f5cf57',x:'crown'},
 weteran:{L:4.2,W:1.7,h:.32,t:.17,rr:.26}
};
var carTopOn=false,carAng=null,carHdG=0,carTopD=null,carFitW=0;
function carTopSvg(k){   // auto z góry: przód u góry; jednostka 5 cm (W×20 na L×20), margines m na lusterka
  const o=CTOP[k]||CTOP.sedan,cr=CARS[k]||CARS.sedan,cc=cr.c?(CCOLS[colOf(k)]||cr.c):null,b=cc?cc[0]:(o.b||'#2b6cb0'),r=cc?cc[1]:(o.r||b);
  const W=Math.round(o.W*20),L=Math.round(o.L*20),m=Math.max(3,Math.round(W*.12)),G='#14202e',f=v=>String(Math.round(v*10)/10),dk=shadeC(b,.7),kind=o.k||'car',ln=' stroke="#0007" stroke-width=".8"';
  const R=(x,y,w,h,rx,fill,ex)=>'<rect x="'+f(x)+'" y="'+f(y)+'" width="'+f(w)+'" height="'+f(h)+'" rx="'+f(rx||0)+'" fill="'+fill+'"'+(ex||'')+'/>';
  const body=(rf,rb,fill,ex)=>'<path d="M'+f(rf)+' 0H'+f(W-rf)+'Q'+W+' 0 '+W+' '+f(rf)+'V'+f(L-rb)+'Q'+W+' '+L+' '+f(W-rb)+' '+L+'H'+f(rb)+'Q0 '+L+' 0 '+f(L-rb)+'V'+f(rf)+'Q0 0 '+f(rf)+' 0Z" fill="'+fill+'"'+(ex||'')+'/>';
  const lt=(yf,yr,wf)=>{const lw=(wf||.22)*W,lh=Math.max(1.2,.02*L);return R(.1*W,yf,lw,lh,.6,'#fff3c4')+R(.9*W-lw,yf,lw,lh,.6,'#fff3c4')+R(.08*W,yr-lh,lw,lh,.6,'#a31515',' class="tl"')+R(.92*W-lw,yr-lh,lw,lh,.6,'#a31515',' class="tl"')};   // światła: przód, tył (stop)
  let s='';
  if(kind==='arrow')s='<polygon points="'+f(W/2)+',0 '+W+','+L+' '+f(W/2)+','+f(L*.78)+' 0,'+L+'" fill="#4285f4" stroke="#fff" stroke-width="'+f(W*.08)+'" stroke-linejoin="round"/>';
  else if(kind==='moto'){
    s=R(.36*W,.01*L,.28*W,.24*L,.14*W,'#111')+R(.36*W,.73*L,.28*W,.26*L,.14*W,'#111')
     +'<path d="M'+f(.5*W)+' '+f(.08*L)+'Q'+f(.8*W)+' '+f(.2*L)+' '+f(.74*W)+' '+f(.42*L)+'L'+f(.64*W)+' '+f(.86*L)+'Q'+f(.5*W)+' '+f(.92*L)+' '+f(.36*W)+' '+f(.86*L)+'L'+f(.26*W)+' '+f(.42*L)+'Q'+f(.2*W)+' '+f(.2*L)+' '+f(.5*W)+' '+f(.08*L)+'Z" fill="#26282d" stroke="#ff9800" stroke-width=".8"/>'
     +R(0,.24*L,W,.045*L,.6,'#1b1f25')+'<ellipse cx="'+f(.5*W)+'" cy="'+f(.5*L)+'" rx="'+f(.42*W)+'" ry="'+f(.11*L)+'" fill="#1b1f25"/>'
     +'<circle cx="'+f(.5*W)+'" cy="'+f(.42*L)+'" r="'+f(.24*W)+'" fill="#2b2f36" stroke="#ff9800" stroke-width=".6"/>'
     +R(.42*W,.88*L,.16*W,.025*L,.5,'#a31515',' class="tl"')+R(.42*W,.075*L,.16*W,.02*L,.5,'#fff3c4');
  }else if(kind==='truck'){   // kabina i skrzynia
    const cL=.19*L;
    s=R(0,0,W,cL,.12*W,r,ln)+R(.07*W,.015*L,.86*W,.035*L,1,G)+R(-.08*W,.035*L,.08*W,.04*L,.8,'#333')+R(W,.035*L,.08*W,.04*L,.8,'#333')
     +R(0,cL+.012*L,W,L-cL-.012*L,1.2,b,' stroke="#9aa3ae" stroke-width="1"');
    for(let i=1;i<8;i++)s+=R(.02*W,cL+.012*L+i*(L-cL)/8,.96*W,.5,0,'#9aa3ae');
    s+=lt(.6,L-.4,.2);
  }else if(kind==='bus'){
    s=body(.1*W,.08*W,b,ln)+R(.06*W,.008*L,.88*W,.032*L,1.2,G)+R(.07*W,.05*L,.86*W,.92*L,2,r)
     +R(.01*W,.06*L,.05*W,.88*L,.6,G,' opacity=".8"')+R(.94*W,.06*L,.05*W,.88*L,.6,G,' opacity=".8"')
     +R(.3*W,.18*L,.4*W,.05*L,1,'#9aa3ae')+R(.25*W,.4*L,.5*W,.13*L,2,'#cfd5dc',' stroke="#9aa3ae" stroke-width=".8"')+R(.3*W,.7*L,.4*W,.05*L,1,'#9aa3ae')+lt(.6,L-.6,.2);
  }else if(kind==='camper'){
    s=body(.2*W,.08*W,b,ln)+'<path d="M'+f(.14*W)+' '+f(.09*L)+'Q'+f(W/2)+' '+f(.075*L)+' '+f(.86*W)+' '+f(.09*L)+'L'+f(.84*W)+' '+f(.14*L)+'L'+f(.16*W)+' '+f(.14*L)+'Z" fill="'+G+'"/>'
     +R(.04*W,.16*L,.92*W,.81*L,2,r,' stroke="#9aa3ae" stroke-width=".8"')+R(.3*W,.3*L,.4*W,.09*L,1,'#9fd3ff',' opacity=".85"')+R(.32*W,.6*L,.36*W,.1*L,1.5,'#cfd5dc',' stroke="#9aa3ae" stroke-width=".6"')
     +R(-.06*W,.12*L,.06*W,.04*L,.8,'#333')+R(W,.12*L,.06*W,.04*L,.8,'#333')+lt(.6,L-.5,.2);
  }else{   // osobowe (także kabriolet i pickup)
    const rf=(o.rr||.22)*W,rb=(o.rr?o.rr*.85:.16)*W,y0=o.h*L,y1=y0+.1*L,yt=L*(1-(o.t||0)),y3=kind==='pickup'?y0+.36*L:yt,y2=y3-.085*L;
    s=body(rf,rb,b,ln)+R(-.07*W,y0+.015*L,.08*W,.035*L,1,b,ln)+R(.99*W,y0+.015*L,.08*W,.035*L,1,b,ln);   // nadwozie, lusterka
    s+='<path d="M'+f(.14*W)+' '+f(y0)+'Q'+f(W/2)+' '+f(y0-.025*L)+' '+f(.86*W)+' '+f(y0)+'L'+f(.82*W)+' '+f(y1)+'Q'+f(W/2)+' '+f(y1-.012*L)+' '+f(.18*W)+' '+f(y1)+'Z" fill="'+G+'"/>';   // przednia szyba
    if(kind==='open'){   // kabriolet: fotele i dwie głowy
      s+=R(.14*W,y1-.01*L,.72*W,yt-y1-.03*L,.1*W,'#2a2f37')+R(.19*W,y1+.05*L,.27*W,.13*L,2,r)+R(.54*W,y1+.05*L,.27*W,.13*L,2,r)+R(.19*W,y1+.24*L,.62*W,.1*L,2,r)
        +'<circle cx="'+f(.325*W)+'" cy="'+f(y1+.09*L)+'" r="'+f(.11*W)+'" fill="#f1c9a5"/><circle cx="'+f(.675*W)+'" cy="'+f(y1+.09*L)+'" r="'+f(.11*W)+'" fill="#f1c9a5"/>';
    }else{
      s+=R(.18*W,y1,.64*W,Math.max(1,y2-y1),.07*W,r);   // dach
      s+='<path d="M'+f(.18*W)+' '+f(y2)+'L'+f(.82*W)+' '+f(y2)+'L'+f(.85*W)+' '+f(y3)+'Q'+f(W/2)+' '+f(y3+.015*L)+' '+f(.15*W)+' '+f(y3)+'Z" fill="'+G+'"/>';   // tylna szyba
      s+=R(.105*W,y0+.03*L,.05*W,Math.max(1,y3-y0-.06*L),.5,G,' opacity=".7"')+R(.845*W,y0+.03*L,.05*W,Math.max(1,y3-y0-.06*L),.5,G,' opacity=".7"');   // szyby boczne
    }
    if(kind==='pickup'){const bl=L-y3-.06*L;s+=R(.09*W,y3+.03*L,.82*W,bl,1.5,dk);for(let i=1;i<5;i++)s+=R(.12*W,y3+.03*L+i*bl/5,.76*W,.5,0,'#0005')}   // skrzynia
    s+=lt(.6,L-.6);
    const x=o.x,cy=(y1+y2)/2;
    if(x==='rails')s+=R(.2*W,y1+.01*L,.035*W,Math.max(1,y2-y1-.02*L),.5,'#0006')+R(.765*W,y1+.01*L,.035*W,Math.max(1,y2-y1-.02*L),.5,'#0006');
    else if(x==='rack'){s+=R(.21*W,y1+.02*L,.58*W,Math.max(2,(y2-y1)*.7),1,'none',' stroke="#222" stroke-width="1.2"');for(let i=1;i<4;i++)s+=R(.21*W,y1+.02*L+i*(y2-y1)*.7/4,.58*W,.6,0,'#222')}
    else if(x==='spoiler')s+=R(.05*W,L-.075*L,.9*W,.03*L,1,dk);
    else if(x==='taxi')s+=R(.34*W,cy-.03*L,.32*W,.06*L,1,'#fff',' stroke="#222" stroke-width=".8"');
    else if(x==='patrol')s+=R(.2*W,y1+.012*L,.29*W,.035*L,1,'#ff3b30')+R(.51*W,y1+.012*L,.29*W,.035*L,1,'#1a73e8')+R(0,.2*L,.05*W,.6*L,0,'#1a73e8')+R(.95*W,.2*L,.05*W,.6*L,0,'#1a73e8');
    else if(x==='neon')s+=R(.012*W,.12*L,.03*W,.76*L,.5,'#00e5ff')+R(.958*W,.12*L,.03*W,.76*L,.5,'#00e5ff');
    else if(x==='ev'){const X=W/2,Y=y0*.5,u=W*.07;s+='<path d="M'+f(X+u)+' '+f(Y-2.4*u)+'L'+f(X-u)+' '+f(Y+.3*u)+'L'+f(X+.2*u)+' '+f(Y+.3*u)+'L'+f(X-.6*u)+' '+f(Y+2.4*u)+'L'+f(X+1.3*u)+' '+f(Y-.5*u)+'L'+f(X+.1*u)+' '+f(Y-.5*u)+'Z" fill="#19c37d"/>'}
    else if(x==='crown'){const X=W/2,u=W*.06;s+='<path d="M'+f(X-2.5*u)+' '+f(cy+u)+'L'+f(X-2.5*u)+' '+f(cy-1.5*u)+'L'+f(X-1.2*u)+' '+f(cy-.2*u)+'L'+f(X)+' '+f(cy-2*u)+'L'+f(X+1.2*u)+' '+f(cy-.2*u)+'L'+f(X+2.5*u)+' '+f(cy-1.5*u)+'L'+f(X+2.5*u)+' '+f(cy+u)+'Z" fill="#fff0a0" stroke="#b8860b" stroke-width=".6"/>'}
    else if(x==='cargo')s+=R(.07*W,y1+.015*L,.86*W,L-y1-.05*L,2,r,ln)+R(.07*W,(y1+L)/2-.04*L,.86*W,.08*L,0,'#e04a2a');
  }
  return {svg:'<svg viewBox="'+(-m)+' '+(-m)+' '+(W+2*m)+' '+(L+2*m)+'" preserveAspectRatio="none">'+s+'</svg>',W:o.W,L:o.L,Wu:W,Lu:L,m};
}
function carTopBuild(){   // przy zmianie modelu albo lakieru
  const t=$('carTop');if(!t)return null;
  const D=carTopSvg(carKind);t.innerHTML=D.svg;t.style.width=(D.Wu+2*D.m)+'px';t.style.height=(D.Lu+2*D.m)+'px';carTopD=D;return D;
}
function carAccFit(el,ph){   // na zdjęciach ikona bywa mała: dodatek (choinka itp.) proporcjonalnie mniejszy, tablica rejestracyjna dopiero od 40 px
  const ac=$('carAcc'),w=parseFloat(el.style.width)||96;
  if(ac){if(ph){const fs=Math.max(7,Math.min(19,w*.2));ac.style.fontSize=fs.toFixed(1)+'px';ac.style.top=(-10*fs/19).toFixed(1)+'px'}else if(ac.style.fontSize){ac.style.fontSize='';ac.style.top=''}}
  const sm=ph&&w<40;if(el.classList.contains('sm')!==sm)el.classList.toggle('sm',sm);
  if(!sm&&plate&&Math.abs(w-carFitW)>carFitW*.15){carFitW=w;try{fitPlate()}catch(e){}}
}
function carFit(){   // po ustawieniu ikony auta (updCarSnap0): rozmiar na zdjęciach i auto z góry
  const el=$('carIcon'),tw=$('carTopW');if(!el||!tw)return;
  if(carAng==null)carTopOn=false;else{const A=Math.abs(carAng);carTopOn=carTopOn?A>48:A>62}   // auto w bok ekranu – z histerezą, bez migania na granicy
  const ph=!!(vec&&ortoShow),q0=(vec&&vf&&carGeo&&!window.preview&&el.style.display!=='none')?proj(carGeo.lat,carGeo.lon):null,D=carTopD||carTopBuild();
  const hide=()=>{if(tw.style.display!=='none')tw.style.display='none';if(el.style.visibility)el.style.visibility=''};
  if(q0&&ph&&D){const w=Math.max(12,D.W*vf.s*q0.k)/.76;el.style.width=w.toFixed(1)+'px';el.style.height=(w*.8).toFixed(1)+'px'}   // prawdziwa szerokość auta w jego miejscu (w 3D z perspektywą); koła ikony – ok. 76% jej szerokości
  carAccFit(el,ph);
  if(!(q0&&D&&(!(tiltDeg>8)||carTopOn))){hide();return}
  // auto z góry: prostokąt auta na ziemi rzutowany na ekran (w 3D skrócony jak droga)
  const h=rad(carHdG),fE=Math.sin(h),fN=Math.cos(h),rE=Math.cos(h),rN=-Math.sin(h),cl=111195*Math.cos(rad(carGeo.lat));
  let Lm=D.L,Wm=D.W;
  if(!ph){Lm=(parseFloat(el.style.width)||el.offsetWidth||96)/(vf.s*q0.k);Wm=Lm*D.W/D.L}   // na rysowanej mapie: auto tak długie, jak szeroka byłaby ikona (na skalę rysowanych dróg)
  const P=(a,b)=>proj(carGeo.lat+(fN*a+rN*b)/111195,carGeo.lon+(fE*a+rE*b)/cl);
  const a=P(Lm/2,-Wm/2),b=P(Lm/2,Wm/2),c=P(-Lm/2,-Wm/2);
  if(!a||!b||!c){hide();return}
  let ax=a.x,ay=a.y,ux=b.x-a.x,uy=b.y-a.y,vx=c.x-a.x,vy=c.y-a.y;
  const wp=Math.hypot(ux,uy);if(ph&&wp>0&&wp<12){const k=12/wp;ax=q0.x+(a.x-q0.x)*k;ay=q0.y+(a.y-q0.y)*k;ux*=k;uy*=k;vx*=k;vy*=k}   // najmniej 12 px szerokości
  const rc=$('carWrap').getBoundingClientRect(),m=D.m,A=ux/D.Wu,B=uy/D.Wu,C=vx/D.Lu,E=vy/D.Lu;
  const t=$('carTop'),tr='matrix('+A.toFixed(5)+','+B.toFixed(5)+','+C.toFixed(5)+','+E.toFixed(5)+','+(ax-rc.left-m*(A+C)).toFixed(2)+','+(ay-rc.top-m*(B+E)).toFixed(2)+')';
  if(t.style.transform!==tr)t.style.transform=tr;
  if(tw.style.display!=='block')tw.style.display='block';if(el.style.visibility!=='hidden')el.style.visibility='hidden';
  const br=el.classList.contains('brk'),bd=el.classList.contains('bad');if(t.classList.contains('brk')!==br)t.classList.toggle('brk',br);if(t.classList.contains('bad')!==bd)t.classList.toggle('bad',bd);
  const ac=$('carTopAcc'),at=(($('carAcc')||{}).textContent)||'';if(ac.textContent!==at)ac.textContent=at;
  if(at){ac.style.fontSize=Math.max(8,Math.min(19,Math.hypot(ux,uy)*.9)).toFixed(1)+'px';ac.style.left=(q0.x-rc.left).toFixed(1)+'px';ac.style.top=(q0.y-rc.top).toFixed(1)+'px'}
}
