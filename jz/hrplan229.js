function hrPlan(cam,s,S,kx,sh,kN){   // zdjęcia wysokiej rozdzielczości: {H – do rysowania, st(lat,lon) – stan w tym miejscu (dla zwykłych zdjęć), req() – zamówienie brakujących}
  // Wersja 224: ostre zdjęcia są BAZĄ całej mapy. Dwie warstwy z tej samej ortofotomapy wysokiej rozdzielczości:
  //  • bazowa – całe płótno najwyżej 16 kafelkami (poziom tak dobrany; grubszy niż szczegółowy),
  //  • szczegółowa – okno 4×4 kafelki przy aucie i przed nim (w widoku z góry – wokół środka ekranu); wczytane kafelki rysowane dalej po ruszeniu mapy.
  // Zwykłe zdjęcia (StandardResolution) już nie są podkładem: używamy ich tylko tam, gdzie zdjęć wysokiej rozdzielczości nie ma (puste kafelki – zwykle wieś),
  // gdzie się nie wczytały (błąd albo ponad 4 s) i gdy Geoportal w ogóle nie pozwala ich używać.
  // Wersja 229: pod bazową – warstwa zapasowa, dwa poziomy grubsza (zwykle 1–4 kafelki, każdy kilka razy większy niż bazowy): przy przesuwaniu mapy nowe miejsce
  // ma już (rozmytą) ostrą fotografię, zanim wczytają się kafelki bazowe. Rysowanej mapy pod zdjęciami nie ma – gdzie nic jeszcze nie przyszło, jest gładkie tło.
  const out={H:[],z:0,zb:0,st:null,req(){}};
  if(HR.mode<0)return out;
  const needM=1/(s*vq*kN),sp=(gpsOk&&gpsOk.speed)||0,now=performance.now();
  const px=(E,N)=>{const q=PL92.inv(E,N);return [S/2+s*(q[1]-cam.lon)*kx,S/2-s*(q[0]-cam.lat)*111195]};
  const quad=(z,r,c)=>{const T=512*HR_RES[z],E=HR_E0+c*T,N=HR_N0-r*T;return [px(E,N),px(E+T,N),px(E,N-T),px(E+T,N-T)]};
  const vis=Q=>!(Math.max(Q[0][0],Q[1][0],Q[2][0],Q[3][0])<0||Math.min(Q[0][0],Q[1][0],Q[2][0],Q[3][0])>S||Math.max(Q[0][1],Q[1][1],Q[2][1],Q[3][1])<0||Math.min(Q[0][1],Q[1][1],Q[2][1],Q[3][1])>S);
  const she=sh?sh[0]:0,shn=sh?sh[1]:0,carX=S/2-she,carY=S/2+shn,top=!(tiltDeg>8);let cx=S/2-she/2,cy=S/2+shn/2;   // auto (kamera) i środek okna: w 3D w połowie drogi do środka płótna (przed autem)
  if(top){const b=rad(-rotV()),d=(cyCur-.5)*window.innerHeight;cx=carX+d*Math.sin(b);cy=carY-d*Math.cos(b)}   // w widoku z góry – środek ekranu (auto jest niżej)
  const geo=(x,y)=>[cam.lat-(y-S/2)/s/111195,cam.lon+(x-S/2)/s/kx];
  {const g=geo(cx,cy);if(g[0]<ORTO_BB[1]||g[0]>ORTO_BB[3]||g[1]<ORTO_BB[0]||g[1]>ORTO_BB[2])return out}   // poza Polską – zwykłe zdjęcia (i mapa)
  let e0=1e18,e1=-1e18,n0=1e18,n1=-1e18;   // płótno w układzie PL-1992 (prostokąt opisany)
  for(const [x,y] of [[0,0],[S/2,0],[S,0],[S,S/2],[S,S],[S/2,S],[0,S],[0,S/2]]){const g=geo(x,y),q=PL92.fwd(g[0],g[1]);if(q[0]<e0)e0=q[0];if(q[0]>e1)e1=q[0];if(q[1]<n0)n0=q[1];if(q[1]>n1)n1=q[1]}
  const rng=L=>{const T=512*HR_RES[L];return [Math.max(0,Math.floor((e0-HR_E0)/T)),Math.floor((e1-HR_E0)/T),Math.max(0,Math.floor((HR_N0-n1)/T)),Math.floor((HR_N0-n0)/T)]};   // [kol. od, do, wiersz od, do]
  // poziom szczegółowy (z histerezą: zmiana dopiero 12% za progiem)
  const lvl=m=>m<.115?16:m<.23?15:m<.46?14:m<1.15?13:m<2.3?12:m<5.75?11:10;   // piksel zdjęcia najwyżej ok. 1,15 piksela płótna
  const act=needM<=(HR.on?6.6:6);HR.on=act;
  let z=0;
  if(act){z=lvl(needM);if(HR.lz&&z!==HR.lz&&lvl(z>HR.lz?needM*1.12:needM/1.12)===HR.lz)z=HR.lz;
    if(sp>22&&z>14)z=14;   // szybka jazda: bez najdrobniejszych kafelków (szkoda danych)
    HR.lz=z}
  // poziom bazowy: najdrobniejszy, przy którym całe płótno pokrywa najwyżej 16 kafelków; grubszy niż szczegółowy
  let zb=0,RB=null;for(const L of [15,14,13,12,11,10,9,8]){if(z&&L>=z)continue;const R=rng(L);if((R[1]-R[0]+1)*(R[3]-R[2]+1)<=16){zb=L;RB=R;break}}
  const zf=zb>=10?zb-2:zb===9?8:0,RF=zf?rng(zf):null,fOk=RF&&(RF[1]-RF[0]+1)*(RF[3]-RF[2]+1)<=6;   // Wersja 229: warstwa zapasowa (najwyżej 6 kafelków)
  out.z=z;out.zb=zb;out.zf=fOk?zf:0;HR.zf=fOk?zf:0;
  // stan w punkcie dla zwykłych zdjęć: 2 – leży tam pełny kafelek bazowy (zwykłe zdjęcie niepotrzebne; także poza płótnem), 1 – kafelek bazowy się wczytuje (do 4 s)
  // albo zaraz będzie zamówiony (zwykłego nie zamawiamy ani nie rysujemy), 0 – zdjęć wysokiej rozdzielczości tu nie ma (pusty kafelek, z dziurą, błąd) – zwykłe zdjęcie
  const pend=()=>HR.mode===1||(HR.mode===0&&(HR.errN||0)<2&&Date.now()-(HR.t0||Date.now())<4000);   // zanim wiadomo, czy warstwa działa – czekamy najwyżej 4 s
  const LV=[8,9,10,11,12,13,14,15,16];
  const none=(E,N)=>{for(const L of LV){if(L===zb)continue;const T=512*HR_RES[L],o=ORTO.get('h'+L+'/'+Math.floor((HR_N0-N)/T)+'/'+Math.floor((E-HR_E0)/T));
    if(o&&(o.st===3||o.st===2||(o.st===1&&o.m)))return true}return false};   // inny poziom już pokazał, że tu (w pobliżu) ostrych zdjęć nie ma – bez mrugania przy zmianie poziomu
  out.st=(lat,lon)=>{if(!zb)return 0;const q=PL92.fwd(lat,lon),T=512*HR_RES[zb],c=Math.floor((q[0]-HR_E0)/T),r=Math.floor((HR_N0-q[1])/T);
    if(r<RB[2]||r>RB[3]||c<RB[0]||c>RB[1])return 2;   // poza płótnem – nieważne
    const o=ORTO.get('h'+zb+'/'+r+'/'+c);
    if(o&&o.st===1)return o.m?0:2;
    if(o&&o.st!==0)return 0;   // pusty albo błąd
    if(fOk){const Tf=512*HR_RES[zf],f=ORTO.get('h'+zf+'/'+Math.floor((HR_N0-q[1])/Tf)+'/'+Math.floor((q[0]-HR_E0)/Tf));   // Wersja 229: bazowy się wczytuje – zapasowy
      if(f&&f.st===1&&!f.m)return 2;   // pełny zapasowy – miejsce pokryte (zwykłe zdjęcie niepotrzebne)
      if(f&&(f.st===3||f.st===2))return 0}   // pusty zapasowy – ostrych tu nie ma
    if(none(q[0],q[1]))return 0;
    if(!o)return pend()?1:0;
    return !o.rt&&Date.now()-o.t<4000?1:0};   // wczytuje się (ponowna próba po błędzie – od razu zwykłe)
  // rysowanie: wczytane kafelki widoczne na płótnie – bazowe (wszystkie) i pozostałe (najpierw okna, potem najbliższe jego środka; razem najwyżej 16); pozostały kafelek,
  // który w całości leży pod pełnymi kafelkami okna albo bazowymi drobniejszymi od niego, pomijamy (niewidoczny); grubsze pod spodem, ostrzejsze na wierzchu
  const full=(zz,r,c)=>{const o=ORTO.get('h'+zz+'/'+r+'/'+c);return !!(o&&o.st===1&&!o.m)};
  const under=(o,L)=>{if(!L||o.z>=L)return false;const T=512*HR_RES[o.z],t=512*HR_RES[L],E=HR_E0+o.c*T,N=HR_N0-o.r*T;   // kafelek o w całości pod pełnymi kafelkami poziomu L
    const ca=Math.floor((E-HR_E0)/t+1e-9),cb=Math.floor((E+T-HR_E0)/t-1e-9),ra=Math.floor((HR_N0-N)/t+1e-9),rb=Math.floor((HR_N0-(N-T))/t-1e-9);
    if((cb-ca+1)*(rb-ra+1)>36)return false;
    for(let r=ra;r<=rb;r++)for(let c=ca;c<=cb;c++)if(!full(L,r,c))return false;return true};
  const BT=[],BM=[];let bOk=0,b1=0;   // BM – widoczne kafelki bazowe jeszcze niewczytane (tylko tam rysujemy zapasowe)
  if(zb)for(let r=RB[2];r<=RB[3];r++)for(let c=RB[0];c<=RB[1];c++){const Q=quad(zb,r,c);if(!vis(Q))continue;BT.push({r,c,Q});const o=ORTO.get('h'+zb+'/'+r+'/'+c);if(o&&(o.st===1||o.st===3))bOk++;if(o&&o.st===1)b1++;if(!o||o.st===0)BM.push(Q)}
  out.nb=BT.length;out.nb1=b1;
  const FT=[];if(fOk)for(let r=RF[2];r<=RF[3];r++)for(let c=RF[0];c<=RF[1];c++){const Q=quad(zf,r,c);if(vis(Q))FT.push({r,c,Q})}
  const fNeed=BM.length>0;   // część bazowej jeszcze się wczytuje – tam (i tylko tam) rysujemy zapasową; w pustych miejscach wczytanych bazowych – zwykłe zdjęcia, jak dotąd
  const grow=Q=>{const cx=(Q[0][0]+Q[1][0]+Q[2][0]+Q[3][0])/4,cy=(Q[0][1]+Q[1][1]+Q[2][1]+Q[3][1])/4,R=[];for(const [x,y] of [Q[0],Q[1],Q[3],Q[2]]){const dx=x-cx,dy=y-cy,l=Math.hypot(dx,dy)||1;R.push(x+dx/l*2,y+dy/l*2)}return R};   // czworokąt kafelka o 2 px większy (bez szczelin)
  const FC=fNeed?BM.map(grow):null;
  const isF=o=>fOk&&o.z===zf&&o.r>=RF[2]&&o.r<=RF[3]&&o.c>=RF[0]&&o.c<=RF[1];
  const B=[],C=[],F=[];
  for(const o of ORTO.values()){if(!o.hr||o.st!==1||o.z==null)continue;
    const isB=o.z===zb&&RB&&o.r>=RB[2]&&o.r<=RB[3]&&o.c>=RB[0]&&o.c<=RB[1];
    if(isF(o)){if(fNeed){const Q=quad(o.z,o.r,o.c);if(vis(Q)){o.u=now;F.push({o,Q})}}else o.u=now;continue}   // zapasowy: rysowany tylko, gdy potrzebny; w pamięci zostaje
    if(!isB&&512*HR_RES[o.z]*s<64)continue;   // kafelek mniejszy niż 64 px na płótnie – niepotrzebny (a duży obrazek w małym miejscu kosztuje)
    if(!isB&&(under(o,z)||under(o,zb)))continue;   // bazowe rysujemy zawsze (pod nimi kafelki okna mogą nie zmieścić się w limicie – byłaby dziura)
    const Q=quad(o.z,o.r,o.c);if(!vis(Q))continue;o.u=now;
    (isB?B:C).push({o,Q,d:Math.hypot((Q[0][0]+Q[3][0])/2-cx,(Q[0][1]+Q[3][1])/2-cy)})}
  C.sort((p,q)=>(p.o.z===z?0:1)-(q.o.z===z?0:1)||p.d-q.d);{const cap=bOk<BT.length?Math.max(16,32-B.length-F.length):16;if(C.length>cap)C.length=cap}   // razem najwyżej 32; dopóki warstwa bazowa się wczytuje (np. po zmianie przybliżenia) – więcej wcześniejszych kafelków
  out.nf=F.length;
  for(const {o,Q} of F.concat(B,C)){const a=Q[0],b=Q[1],d=Q[2],e=Q[3];out.H.push({z:o.z,img:o.img,m:o.m,fc:isF(o)?FC:null,T:[(b[0]-a[0])/512,(b[1]-a[1])/512,(d[0]-a[0])/512,(d[1]-a[1])/512,a[0],a[1]],Q:[a[0],a[1],b[0],b[1],e[0],e[1],d[0],d[1]]})}   // fc – zapasowy przycięty do niewczytanych bazowych
  out.H.sort((p,q)=>p.z-q.z);
  // zamówienia: najpierw zapasowe (mało i duże), potem bazowe (od auta), potem okno szczegółowe
  const want=[];
  for(const {r,c,Q} of FT)want.push({z:zf,r,c,d:-1e6+Math.hypot((Q[0][0]+Q[3][0])/2-carX,(Q[0][1]+Q[3][1])/2-carY)});
  for(const {r,c,Q} of BT)want.push({z:zb,r,c,d:Math.hypot((Q[0][0]+Q[3][0])/2-carX,(Q[0][1]+Q[3][1])/2-carY)});
  if(z){const T=512*HR_RES[z],g=geo(cx,cy),EN=PL92.fwd(g[0],g[1]),c0=Math.round((EN[0]-HR_E0)/T-2),r0=Math.round((HR_N0-EN[1])/T-2);
    for(let r=r0;r<r0+4;r++)for(let c=c0;c<c0+4;c++){if(r<0||c<0)continue;const Q=quad(z,r,c);if(vis(Q))want.push({z,r,c,d:1e6+Math.hypot((Q[0][0]+Q[3][0])/2-carX,(Q[0][1]+Q[3][1])/2-carY)})}}
  out.req=()=>{want.sort((p,q)=>p.d-q.d);let k=0;for(const q of want){if(HR.mode===0&&k>=2)break;const o=hrTile(q.z,q.r,q.c,true);if(o&&(o.st===0||o.st===2))k++}};   // dopóki nie wiadomo, czy warstwa działa – najwyżej 2 kafelki (wczytywane albo z błędem)
  return out;
}
