var carTopN=0;
function carTopSvg(k){   // auto z góry: przód u góry; jednostka 5 cm (W×20 na L×20), margines m na lusterka i cień
  // Wersja 233: dopracowany rysunek – miękki cień pod autem (jak cień auta na zdjęciu lotniczym), nadwozie zaokrąglone cieniowaniem (ciemniejsze boki, jaśniejszy środek),
  // szyby z odbiciem nieba, przetłoczenia maski, szczeliny drzwi, reflektory i lampy z kloszem, obrys. Kolory: lakier (b, r) i półprzezroczysta biel i czerń.
  const o=CTOP[k]||CTOP.sedan,cr=CARS[k]||CARS.sedan,cc=cr.c?(CCOLS[colOf(k)]||cr.c):null,b=cc?cc[0]:(o.b||'#2b6cb0'),r=cc?cc[1]:(o.r||b);
  const W=Math.round(o.W*20),L=Math.round(o.L*20),m=Math.max(3,Math.round(W*.12)),G='#14202e',f=v=>String(Math.round(v*10)/10),dk=shadeC(b,.7),kind=o.k||'car',I='t'+(++carTopN);
  const R=(x,y,w,h,rx,fill,ex)=>'<rect x="'+f(x)+'" y="'+f(y)+'" width="'+f(w)+'" height="'+f(h)+'" rx="'+f(rx||0)+'" fill="'+fill+'"'+(ex||'')+'/>';
  const u=id=>'url(#'+id+I+')',P=(d,fill,ex)=>'<path d="'+d+'" fill="'+fill+'"'+(ex||'')+'/>';
  const lg=(id,x2,y2,st)=>'<linearGradient id="'+id+I+'" x1="0" y1="0" x2="'+x2+'" y2="'+y2+'">'+st.map(q=>'<stop offset="'+q[0]+'" stop-color="'+q[1]+'" stop-opacity="'+q[2]+'"/>').join('')+'</linearGradient>';
  const defs='<defs>'+lg('x',1,0,[[0,'#000',.42],[.1,'#000',.14],[.24,'#000',0],[.5,'#fff',.14],[.76,'#000',0],[.9,'#000',.14],[1,'#000',.42]])   // boki ciemniejsze, środek jaśniejszy
    +lg('y',0,1,[[0,'#000',.22],[.06,'#000',0],[.94,'#000',0],[1,'#000',.26]])   // zaokrąglony przód i tył
    +lg('g',0,1,[[0,'#46607a',1],[.45,'#1c2733',1],[1,'#0d1319',1]])+lg('h',0,1,[[0,'#0d1319',1],[.55,'#1c2733',1],[1,'#3c5269',1]])   // szyba przednia i tylna (odbicie nieba)
    +lg('r',1,0,[[0,'#000',.3],[.2,'#000',0],[.5,'#fff',.16],[.8,'#000',0],[1,'#000',.3]])+'</defs>';
  const shadow=(x,y,w,h,rx)=>{let s='';for(const [e,a] of [[1,.07],[.7,.09],[.42,.12],[.16,.16]])s+=R(x-m*e,y-m*e,w+2*m*e,h+2*m*e,rx+m*e,'#000',' opacity="'+a+'"');return s};   // miękki cień: trzy warstwy
  const bodyD=(rf,rb)=>{const ry=rf*1.25,rq=rb*1.15;return 'M'+f(rf)+' 0H'+f(W-rf)+'C'+f(W-rf*.42)+' 0 '+W+' '+f(ry*.45)+' '+W+' '+f(ry)+'V'+f(L-rq)+'C'+W+' '+f(L-rq*.45)+' '+f(W-rb*.42)+' '+L+' '+f(W-rb)+' '+L
    +'H'+f(rb)+'C'+f(rb*.42)+' '+L+' 0 '+f(L-rq*.45)+' 0 '+f(L-rq)+'V'+f(ry)+'C0 '+f(ry*.45)+' '+f(rf*.42)+' 0 '+f(rf)+' 0Z'};
  const shade=d=>P(d,u('x'))+P(d,u('y')),edge=d=>P(d,'none',' stroke="#000" stroke-opacity=".5" stroke-width=".7"');
  const lights=(yf,yr,wf)=>{const lw=(wf||.22)*W,lh=Math.max(1.4,.024*L);let s='';
    for(const sg of [0,1]){const x0=sg?W-.09*W-lw:.09*W;
      s+=R(x0,yf,lw,lh,.7,'#dfe6ee',' stroke="#000" stroke-opacity=".35" stroke-width=".4"')+R(x0+lw*.18,yf+lh*.22,lw*.64,lh*.42,.4,'#fffbe6');   // reflektor
      s+=R(sg?W-.08*W-lw:.08*W,yr-lh,lw,lh,.7,'#5e0a0e')+R((sg?W-.08*W-lw:.08*W)+.5,yr-lh+.45,lw-1,lh-.9,.5,'#b8121a',' class="tl"')}   // lampa (stop – klasa tl)
    return s};
  let s='';
  if(kind==='arrow')s=P('M'+f(W/2)+' '+f(L*.06)+'L'+f(W*.92)+' '+f(L*.96)+'L'+f(W/2)+' '+f(L*.76)+'L'+f(W*.08)+' '+f(L*.96)+'Z','#000',' opacity=".25" transform="translate(0 '+f(m*.4)+')"')
    +'<polygon points="'+f(W/2)+',0 '+W+','+L+' '+f(W/2)+','+f(L*.78)+' 0,'+L+'" fill="#4285f4" stroke="#fff" stroke-width="'+f(W*.08)+'" stroke-linejoin="round"/>'
    +'<polygon points="'+f(W/2)+',0 '+W+','+L+' '+f(W/2)+','+f(L*.78)+'" fill="#000" opacity=".16"/>';
  else if(kind==='moto'){
    s=shadow(.3*W,0,.4*W,L,.2*W)+R(.36*W,.01*L,.28*W,.24*L,.14*W,'#111')+R(.36*W,.73*L,.28*W,.26*L,.14*W,'#111')
     +P('M'+f(.5*W)+' '+f(.08*L)+'Q'+f(.8*W)+' '+f(.2*L)+' '+f(.74*W)+' '+f(.42*L)+'L'+f(.64*W)+' '+f(.86*L)+'Q'+f(.5*W)+' '+f(.92*L)+' '+f(.36*W)+' '+f(.86*L)+'L'+f(.26*W)+' '+f(.42*L)+'Q'+f(.2*W)+' '+f(.2*L)+' '+f(.5*W)+' '+f(.08*L)+'Z','#26282d',' stroke="#ff9800" stroke-width=".8"')
     +R(0,.24*L,W,.045*L,.6,'#1b1f25')+'<ellipse cx="'+f(.5*W)+'" cy="'+f(.5*L)+'" rx="'+f(.42*W)+'" ry="'+f(.11*L)+'" fill="#1b1f25"/>'
     +'<circle cx="'+f(.5*W)+'" cy="'+f(.42*L)+'" r="'+f(.24*W)+'" fill="#2b2f36" stroke="#ff9800" stroke-width=".6"/>'
     +'<circle cx="'+f(.46*W)+'" cy="'+f(.39*L)+'" r="'+f(.08*W)+'" fill="#fff" opacity=".22"/>'   // odblask na kasku
     +R(.42*W,.88*L,.16*W,.025*L,.5,'#a31515',' class="tl"')+R(.42*W,.075*L,.16*W,.02*L,.5,'#fff3c4');
  }else if(kind==='truck'){   // kabina i skrzynia
    const cL=.19*L,bx=cL+.012*L;
    s=shadow(0,0,W,L,1.2)+R(0,0,W,cL,.12*W,r)+R(0,0,W,cL,.12*W,u('x'))+R(0,0,W,cL,.12*W,u('y'))
     +R(.07*W,.015*L,.86*W,.035*L,1,u('g'))+R(-.08*W,.035*L,.08*W,.04*L,.8,'#333')+R(W,.035*L,.08*W,.04*L,.8,'#333')
     +R(.1*W,.065*L,.8*W,.09*L,1,'#000',' opacity=".08"')   // owiewka na dachu kabiny
     +R(0,bx,W,L-bx,1.2,b)+R(0,bx,W,L-bx,1.2,u('x'))+R(0,bx,W,L-bx,1.2,'none',' stroke="#9aa3ae" stroke-width="1"');
    for(let i=1;i<8;i++)s+=R(.02*W,bx+i*(L-bx)/8,.96*W,.5,0,'#9aa3ae');
    s+=R(0,0,W,cL,.12*W,'none',' stroke="#000" stroke-opacity=".45" stroke-width=".7"')+lights(.6,L-.4,.2);
  }else if(kind==='bus'){
    const d=bodyD(.1*W,.08*W);
    s=shadow(0,0,W,L,.1*W)+P(d,b)+shade(d)+R(.06*W,.008*L,.88*W,.032*L,1.2,u('g'))+R(.07*W,.05*L,.86*W,.92*L,2,r)+R(.07*W,.05*L,.86*W,.92*L,2,u('r'))
     +R(.01*W,.06*L,.05*W,.88*L,.6,G,' opacity=".8"')+R(.94*W,.06*L,.05*W,.88*L,.6,G,' opacity=".8"')
     +R(.3*W,.18*L,.4*W,.05*L,1,'#9aa3ae')+R(.25*W,.4*L,.5*W,.13*L,2,'#cfd5dc',' stroke="#9aa3ae" stroke-width=".8"')+R(.3*W,.7*L,.4*W,.05*L,1,'#9aa3ae')+edge(d)+lights(.6,L-.6,.2);
  }else if(kind==='camper'){
    const d=bodyD(.2*W,.08*W);
    s=shadow(0,0,W,L,.15*W)+P(d,b)+shade(d)+P('M'+f(.14*W)+' '+f(.09*L)+'Q'+f(W/2)+' '+f(.075*L)+' '+f(.86*W)+' '+f(.09*L)+'L'+f(.84*W)+' '+f(.14*L)+'L'+f(.16*W)+' '+f(.14*L)+'Z',u('g'))
     +R(.04*W,.16*L,.92*W,.81*L,2,r,' stroke="#9aa3ae" stroke-width=".8"')+R(.04*W,.16*L,.92*W,.81*L,2,u('r'))+R(.3*W,.3*L,.4*W,.09*L,1,'#9fd3ff',' opacity=".85"')+R(.32*W,.6*L,.36*W,.1*L,1.5,'#cfd5dc',' stroke="#9aa3ae" stroke-width=".6"')
     +R(-.06*W,.12*L,.06*W,.04*L,.8,'#333')+R(W,.12*L,.06*W,.04*L,.8,'#333')+edge(d)+lights(.6,L-.5,.2);
  }else{   // osobowe (także kabriolet i pickup)
    const rf=(o.rr||.22)*W,rb=(o.rr?o.rr*.85:.16)*W,y0=o.h*L,y1=y0+.1*L,yt=L*(1-(o.t||0)),y3=kind==='pickup'?y0+.36*L:yt,y2=y3-.085*L,d=bodyD(rf,rb);
    s=shadow(0,0,W,L,rf);
    for(const X of [-.07*W,.99*W])s+=R(X,y0+.015*L,.08*W,.035*L,1,b)+R(X,y0+.015*L,.08*W,.035*L,1,'#000',' opacity=".25"');   // lusterka
    s+=P(d,b)+shade(d);   // nadwozie
    for(const sg of [0,1]){const X=v=>sg?W-v:v;   // przetłoczenia maski (cień i odblask)
      s+=P('M'+f(X(.31*W))+' '+f(y0-.012*L)+'Q'+f(X(.27*W))+' '+f(y0*.5)+' '+f(X(.25*W))+' '+f(.035*L),'none',' stroke="#000" stroke-opacity=".16" stroke-width=".7"')
        +P('M'+f(X(.335*W))+' '+f(y0-.012*L)+'Q'+f(X(.295*W))+' '+f(y0*.5)+' '+f(X(.275*W))+' '+f(.035*L),'none',' stroke="#fff" stroke-opacity=".13" stroke-width=".6"')}
    s+=P('M'+f(.14*W)+' '+f(y0)+'Q'+f(W/2)+' '+f(y0-.025*L)+' '+f(.86*W)+' '+f(y0)+'L'+f(.82*W)+' '+f(y1)+'Q'+f(W/2)+' '+f(y1-.012*L)+' '+f(.18*W)+' '+f(y1)+'Z',u('g'));   // przednia szyba
    s+=P('M'+f(.24*W)+' '+f(y0+.012*L)+'L'+f(.38*W)+' '+f(y0+.004*L)+'L'+f(.3*W)+' '+f(y1-.008*L)+'L'+f(.21*W)+' '+f(y1-.004*L)+'Z','#fff',' opacity=".14"');   // odbicie nieba
    if(kind==='open'){   // kabriolet: fotele i dwie głowy
      s+=R(.14*W,y1-.01*L,.72*W,yt-y1-.03*L,.1*W,'#2a2f37')+R(.19*W,y1+.05*L,.27*W,.13*L,2,r)+R(.54*W,y1+.05*L,.27*W,.13*L,2,r)+R(.19*W,y1+.24*L,.62*W,.1*L,2,r)
        +R(.19*W,y1+.05*L,.27*W,.13*L,2,u('r'))+R(.54*W,y1+.05*L,.27*W,.13*L,2,u('r'))
        +'<circle cx="'+f(.325*W)+'" cy="'+f(y1+.09*L)+'" r="'+f(.11*W)+'" fill="#f1c9a5"/><circle cx="'+f(.675*W)+'" cy="'+f(y1+.09*L)+'" r="'+f(.11*W)+'" fill="#f1c9a5"/>'
        +'<circle cx="'+f(.325*W)+'" cy="'+f(y1+.08*L)+'" r="'+f(.11*W)+'" fill="#3b2a1e" opacity=".55"/><circle cx="'+f(.675*W)+'" cy="'+f(y1+.08*L)+'" r="'+f(.11*W)+'" fill="#3b2a1e" opacity=".55"/>';   // włosy
    }else{
      s+=R(.105*W,y0+.03*L,.05*W,Math.max(1,y3-y0-.06*L),.5,'#1a2430',' opacity=".9"')+R(.845*W,y0+.03*L,.05*W,Math.max(1,y3-y0-.06*L),.5,'#1a2430',' opacity=".9"');   // szyby boczne
      s+=R(.18*W,y1,.64*W,Math.max(1,y2-y1),.07*W,r)+R(.18*W,y1,.64*W,Math.max(1,y2-y1),.07*W,u('r'))+R(.18*W,y1,.64*W,Math.max(1,y2-y1),.07*W,'none',' stroke="#000" stroke-opacity=".22" stroke-width=".5"');   // dach
      s+=P('M'+f(.18*W)+' '+f(y2)+'L'+f(.82*W)+' '+f(y2)+'L'+f(.85*W)+' '+f(y3)+'Q'+f(W/2)+' '+f(y3+.015*L)+' '+f(.15*W)+' '+f(y3)+'Z',u('h'));   // tylna szyba
      s+=P('M'+f(.62*W)+' '+f(y2+.006*L)+'L'+f(.74*W)+' '+f(y2+.006*L)+'L'+f(.8*W)+' '+f(y3-.006*L)+'L'+f(.7*W)+' '+f(y3-.004*L)+'Z','#fff',' opacity=".1"');
    }
    for(const yy of [y0+.035*L,(y1+y2)/2,y3-.02*L])for(const sg of [0,1])s+=R(sg?W-.1*W:.015*W,yy,.085*W,.35,0,'#000',' opacity=".25"');   // szczeliny drzwi
    if((o.t||0)>=.1){const yy=yt+.38*(L-yt);s+=P('M'+f(.17*W)+' '+f(yy)+'Q'+f(W/2)+' '+f(yy+.01*L)+' '+f(.83*W)+' '+f(yy),'none',' stroke="#000" stroke-opacity=".18" stroke-width=".6"')}   // klapa bagażnika
    if(kind==='pickup'){const bl=L-y3-.06*L;s+=R(.09*W,y3+.03*L,.82*W,bl,1.5,dk)+R(.09*W,y3+.03*L,.82*W,bl,1.5,'#000',' opacity=".18"');for(let i=1;i<5;i++)s+=R(.12*W,y3+.03*L+i*bl/5,.76*W,.5,0,'#0005')}   // skrzynia
    s+=edge(d)+lights(.012*L,L-.012*L);
    const x=o.x,cy=(y1+y2)/2;
    if(x==='rails')s+=R(.2*W,y1+.01*L,.035*W,Math.max(1,y2-y1-.02*L),.5,'#2a2e34')+R(.765*W,y1+.01*L,.035*W,Math.max(1,y2-y1-.02*L),.5,'#2a2e34')+R(.205*W,y1+.012*L,.012*W,Math.max(1,y2-y1-.024*L),.3,'#fff',' opacity=".25"')+R(.77*W,y1+.012*L,.012*W,Math.max(1,y2-y1-.024*L),.3,'#fff',' opacity=".25"');
    else if(x==='rack'){s+=R(.21*W,y1+.02*L,.58*W,Math.max(2,(y2-y1)*.7),1,'none',' stroke="#222" stroke-width="1.2"');for(let i=1;i<4;i++)s+=R(.21*W,y1+.02*L+i*(y2-y1)*.7/4,.58*W,.6,0,'#222')}
    else if(x==='spoiler')s+=R(.05*W,L-.075*L,.9*W,.03*L,1,b)+R(.05*W,L-.075*L,.9*W,.03*L,1,'#000',' opacity=".3"');
    else if(x==='taxi')s+=R(.34*W,cy-.03*L,.32*W,.06*L,1,'#fff',' stroke="#222" stroke-width=".8"');
    else if(x==='patrol')s+=R(.2*W,y1+.012*L,.29*W,.035*L,1,'#ff3b30')+R(.51*W,y1+.012*L,.29*W,.035*L,1,'#1a73e8')+R(0,.2*L,.05*W,.6*L,0,'#1a73e8')+R(.95*W,.2*L,.05*W,.6*L,0,'#1a73e8');
    else if(x==='neon')s+=R(.012*W,.12*L,.03*W,.76*L,.5,'#00e5ff')+R(.958*W,.12*L,.03*W,.76*L,.5,'#00e5ff');
    else if(x==='ev'){const X=W/2,Y=y0*.5,uu=W*.07;s+=P('M'+f(X+uu)+' '+f(Y-2.4*uu)+'L'+f(X-uu)+' '+f(Y+.3*uu)+'L'+f(X+.2*uu)+' '+f(Y+.3*uu)+'L'+f(X-.6*uu)+' '+f(Y+2.4*uu)+'L'+f(X+1.3*uu)+' '+f(Y-.5*uu)+'L'+f(X+.1*uu)+' '+f(Y-.5*uu)+'Z','#19c37d')}
    else if(x==='crown'){const X=W/2,uu=W*.06;s+=P('M'+f(X-2.5*uu)+' '+f(cy+uu)+'L'+f(X-2.5*uu)+' '+f(cy-1.5*uu)+'L'+f(X-1.2*uu)+' '+f(cy-.2*uu)+'L'+f(X)+' '+f(cy-2*uu)+'L'+f(X+1.2*uu)+' '+f(cy-.2*uu)+'L'+f(X+2.5*uu)+' '+f(cy-1.5*uu)+'L'+f(X+2.5*uu)+' '+f(cy+uu)+'Z','#fff0a0',' stroke="#b8860b" stroke-width=".6"')}
    else if(x==='cargo')s+=R(.07*W,y1+.015*L,.86*W,L-y1-.05*L,2,r,' stroke="#0007" stroke-width=".8"')+R(.07*W,y1+.015*L,.86*W,L-y1-.05*L,2,u('r'))+R(.07*W,(y1+L)/2-.04*L,.86*W,.08*L,0,'#e04a2a');
  }
  return {svg:'<svg viewBox="'+(-m)+' '+(-m)+' '+(W+2*m)+' '+(L+2*m)+'" preserveAspectRatio="none">'+defs+s+'</svg>',W:o.W,L:o.L,Wu:W,Lu:L,m};
}
