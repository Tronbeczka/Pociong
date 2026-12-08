# Wersja 221: ostrzejsze zdjęcia lotnicze (ortofotomapa wysokiej rozdzielczości GUGiK – piksel 5–10 cm, układ PL-1992; płótno mapy gęstsze; poziom zdjęć
# dobrany z zapasem) i bez modeli budynków na zdjęciach
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)

# --- gęstsze płótno mapy przy zdjęciach (do 2,2× rozdzielczości ekranu, najwyżej ok. 3600 px na bok – limit płócien w Safari) ---
rep("""function sizeV(){const c=$('vmap'),S=$('rot').clientWidth;if(!S)return;vq=Math.min(vqCap,window.devicePixelRatio||1);""",
"""function vqPh(S){return (window.ortoOn&&vec&&vqCap>=1.8&&!vqPhBad)?Math.max(vqCap,Math.min(2.2,3600/S)):vqCap}   // Wersja 221: przy zdjęciach lotniczych płótno gęstsze (wolny telefon – jak dotąd)
function sizeV(){const c=$('vmap'),S=$('rot').clientWidth;if(!S)return;vq=Math.min(vqPh(S),window.devicePixelRatio||1);""")

rep("if(ms>110&&vq>1.15){if(++slowN>=3){slowN=0;vqCap=Math.max(1.1,vq-.35);sizeV()}}",
    "if(ms>110&&vq>1.15&&!(ortoOn&&!ortoFull)){if(++slowN>=3){slowN=0;if(vq>1.81&&!vqPhBad)vqPhBad=true;else vqCap=Math.max(1.1,vq-.35);sizeV()}}")   # Wersja 221: wolne malowanie – najpierw rezygnujemy z gęstszego płótna przy zdjęciach; malowanie w trakcie wczytywania zdjęć (mapa pod spodem) się nie liczy   # Wersja 221: wolne malowanie – najpierw rezygnujemy z gęstszego płótna przy zdjęciach
rep("let vctx=null,vq=1,lastVt=0,vd=null,vqCap=1.8,slowN=0;","let vctx=null,vq=1,lastVt=0,vd=null,vqCap=1.8,slowN=0,vqPhBad=false;")

# --- bez budynków na zdjęciach (także gdy zdjęcia jeszcze się wczytują) ---
rep("    if(P.bld&&s>=.5){","    if(P.bld&&s>=.5&&!ortoOn){   // Wersja 221: przy zdjęciach lotniczych bez budynków")
rep("  if(!(vec&&ortoOn&&ortoFull))try{drawZebras()}catch(e){errNote('pasy dla pieszych',e)}","  if(!(vec&&ortoOn))try{drawZebras()}catch(e){errNote('pasy dla pieszych',e)}   // Wersja 221: zdjęcia pokazują prawdziwe przejścia")
rep("  if(!(vec&&ortoOn&&ortoFull))drawBuildings3D();","  if(!(vec&&ortoOn))drawBuildings3D();   // Wersja 221: na zdjęciach lotniczych bez modeli budynków i drzew")

# --- linie pasów liczone dalej także pod zdjęciami (plan pasa trasy, powiększenie skrzyżowania) ---
rep("""    if(OT){ortoPaint(c,OT,night);   // zdjęcia; na nich tory (przejazdy kolejowe) i nazwy ulic""",
"""    if(OF)try{llWant(D,cam)}catch(e){}   // Wersja 221: przy zdjęciach linie pasów nie są rysowane, ale liczymy je dalej (plan pasa trasy, okienko skrzyżowania)
    if(OT){ortoPaint(c,OT,night);   // zdjęcia; na nich tory (przejazdy kolejowe) i nazwy ulic""")

# --- poziom zdjęć: z zapasem (w 3D mapa przy aucie jest powiększona przez perspektywę) ---
rep("""  const zt=Math.max(6,Math.min(19,Math.round(Math.log2(156543.03*cl*s*vq))));   // piksel zdjęcia ≈ piksel ekranu""",
"""  const kN=tiltDeg>8?1.25:1,zt=Math.max(6,Math.min(19,Math.ceil(Math.log2(156543.03*cl*s*vq*kN)-.15)));   // Wersja 221: piksel zdjęcia nie większy niż piksel płótna (w 3D przy aucie perspektywa powiększa mapę ok. 1,25×)""")

# --- warstwa wysokiej rozdzielczości w planie zdjęć ---
rep("""  tiles(z,R,false);
  if(zt>z){   // okno ostrzejszych zdjęć""","""  const HP=hrPlan(cam,s,S,kx,sh,kN);   // Wersja 221: najostrzejsze zdjęcia przy aucie (gdzie są)
  tiles(z,R,false);
  if(zt>z){   // okno ostrzejszych zdjęć""")
rep("""      want.push({z,x,y,d:Math.hypot(dx+dw/2-S/2,dy+dh/2-S/2)+(fine?1e6:0)});""",
"""      if(HP.st){const s1=HP.st(n0,w0),s2=HP.st(n0,w1),s3=HP.st(n1,w0),s4=HP.st(n1,w1);   // Wersja 221: zwykły kafelek pod zdjęciami wysokiej rozdzielczości
        if(s1===2&&s2===2&&s3===2&&s4===2)continue;   // w całości pod pełnymi – niepotrzebny (miejsce i tak pokryte)
        if(fine&&(s1===1||s2===1||s3===1||s4===1)){const o=ortoTile(z,x,y,false);if(o&&o.st===1)L.push({img:o.img,sx:0,sy:0,sw:256,sh:256,dx,dy,dw,dh});continue}}   // tamte jeszcze się wczytują – zamówimy go dopiero, gdy okażą się puste
      want.push({z,x,y,d:Math.hypot(dx+dw/2-S/2,dy+dh/2-S/2)+(fine?1e6:0)});""")
rep("""  want.sort((a,b)=>a.d-b.d);for(const q of want)ortoTile(q.z,q.x,q.y,true);   // najpierw pokrycie całego płótna (od środka), potem ostrzejsze
  if(ORTO.size>300)ortoTrim();
  return {L,full,z,zt};""","""  want.sort((a,b)=>a.d-b.d);for(const q of want)ortoTile(q.z,q.x,q.y,true);   // najpierw pokrycie całego płótna (od środka), potem ostrzejsze
  HP.req();
  if(ORTO.size>300||HR.n>44)ortoTrim();
  return {L,full,z,zt,H:HP.H,hz:HP.z};""")
rep("""function ortoTrim(){   // najdawniej używane kafelki wyrzucamy (wczytywane – przerywamy)
  const a=[...ORTO.entries()].sort((p,q)=>p[1].u-q[1].u);
  for(let i=0;i<a.length-220;i++){const o=a[i][1];o.dead=true;if(o.st===0)try{o.img.src=''}catch(e){}ORTO.delete(a[i][0])}
}""","""function ortoTrim(){   // najdawniej używane kafelki wyrzucamy (wczytywane – przerywamy); Wersja 221: kafelków wysokiej rozdzielczości (512 px) najwyżej 36
  const a=[...ORTO.entries()].sort((p,q)=>p[1].u-q[1].u),drop=i=>{const o=a[i][1];o.dead=true;if(o.st===0)try{o.img.src=''}catch(e){}ORTO.delete(a[i][0])};
  let nh=0;for(const e of a)if(e[1].hr)nh++;
  for(let i=0;i<a.length&&nh>36;i++)if(a[i][1].hr&&ORTO.has(a[i][0])){drop(i);nh--}
  const b=[...ORTO.entries()].sort((p,q)=>p[1].u-q[1].u);for(let i=0;i<b.length-220;i++){const o=b[i][1];o.dead=true;if(o.st===0)try{o.img.src=''}catch(e){}ORTO.delete(b[i][0])}
  HR.n=0;for(const o of ORTO.values())if(o.hr)HR.n++;
}""")
rep("""function ortoPaint(c,OT,night){
  if(!OT.L.length)return;
  c.save();c.imageSmoothingEnabled=true;
  for(const t of OT.L){try{c.drawImage(t.img,t.sx,t.sy,t.sw,t.sh,t.dx-.3,t.dy-.3,t.dw+.6,t.dh+.6)}catch(e){}}   // 0,3 px zakładki – bez szczelin między kafelkami
  if(night){c.fillStyle='rgba(6,10,26,.45)';c.beginPath();for(const t of OT.L)c.rect(t.dx-.3,t.dy-.3,t.dw+.6,t.dh+.6);c.fill()}   // nocą przyciemnione
  c.restore();
}""","""function ortoPaint(c,OT,night){
  const H=OT.H||[];if(!OT.L.length&&!H.length)return;
  c.save();c.imageSmoothingEnabled=true;try{c.imageSmoothingQuality='high'}catch(e){}
  for(const t of OT.L){try{c.drawImage(t.img,t.sx,t.sy,t.sw,t.sh,t.dx-.3,t.dy-.3,t.dw+.6,t.dh+.6)}catch(e){}}   // 0,3 px zakładki – bez szczelin między kafelkami
  for(const t of H){   // Wersja 221: zdjęcia wysokiej rozdzielczości (kafelki układu PL-1992 – lekko obrócone względem mapy); puste miejsca kafelka wycięte maską
    c.save();c.setTransform(vq*t.T[0],vq*t.T[1],vq*t.T[2],vq*t.T[3],vq*t.T[4],vq*t.T[5]);
    if(t.m)c.clip(t.m);
    try{c.drawImage(t.img,-.6,-.6,513.2,513.2)}catch(e){}
    c.restore();
  }
  if(night){c.fillStyle='rgba(6,10,26,.45)';c.beginPath();for(const t of OT.L)c.rect(t.dx-.3,t.dy-.3,t.dw+.6,t.dh+.6);
    for(const t of H){const q=t.Q;c.moveTo(q[0],q[1]);c.lineTo(q[2],q[3]);c.lineTo(q[4],q[5]);c.lineTo(q[6],q[7]);c.closePath()}c.fill('nonzero')}   // nocą przyciemnione
  c.restore();
}""")

NEW=r"""
// ================= Wersja 221: ostrzejsze zdjęcia – ortofotomapa wysokiej rozdzielczości (GUGiK) =================
// Zwykła warstwa zdjęć Geoportalu (StandardResolution, siatka map internetowych) ma piksel ok. 0,2 m i jest mocno skompresowana – drogi i linie na jezdni
// są rozmyte. Geoportal udostępnia też ortofotomapę wysokiej rozdzielczości (piksel 5–10 cm; w miastach zwykle zdjęcia z ostatnich lat), ale tylko w układzie
// PL-1992 (EPSG:2180, kafelki 512 px). Przy aucie i przed nim (przy dużym przybliżeniu) rysujemy ją na zwykłych zdjęciach: rogi każdego kafelka przeliczamy
// z układu PL-1992 na współrzędne geograficzne (odwzorowanie Gaussa-Krügera, szeregi Krügera), a kafelek rysujemy przekształceniem afinicznym – leży dokładnie
// tam, gdzie zwykłe zdjęcia i mapa. Siatkę kafelków (początek 100 000 / 850 000 m, rozmiar piksela z opisu usługi) sprawdziliśmy zapytaniami GetFeatureInfo
// o arkusze ortofotomapy po obu stronach ich granic (±2 m) we Wrocławiu i w Lublinie.
// Tam, gdzie zdjęć wysokiej rozdzielczości nie ma (zwykle poza miastami), usługa zwraca jednolite tło – rozpoznajemy je w pikselach kafelka i wycinamy maską,
// pod spodem zostają zwykłe zdjęcia. Odczyt pikseli wymaga zgody serwera (CORS); jeśli jej nie ma, warstwa wyłącza się sama i zostają zwykłe zdjęcia.
var HR_URL='https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMTS/HighResolution?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=ORTOFOTOMAPA&STYLE=default&FORMAT=image/jpeg&TILEMATRIXSET=EPSG:2180&TILEMATRIX=EPSG:2180:{z}&TILEROW={y}&TILECOL={x}';
var HR_RES={14:944.9423660714286*.00028,15:472.4711830357143*.00028,16:236.23559151785716*.00028},HR_E0=1e5,HR_N0=85e4;   // m/piksel (ScaleDenominator·0,28 mm), lewy górny róg siatki [m]
var HR={mode:0,prb:0,cv:null,g:null,n:0,bg:null};   // mode: 0 – jeszcze nie wiadomo, 1 – działa, -1 – wyłączona (serwer nie pozwala odczytać pikseli)
// PL-1992 (EPSG:2180): Gauss-Krüger na elipsoidzie GRS80, południk 19°, skala 0,9993, przesunięcia 500 000 / -5 300 000 m (szeregi Krügera 6. rzędu; zgodne z PROJ co do milimetra)
var PL92=(()=>{const a=6378137,f=1/298.257222101,n=f/(2-f),n2=n*n,n3=n2*n,n4=n3*n,n5=n4*n,n6=n5*n,e=Math.sqrt(f*(2-f)),k0=.9993,FE=5e5,FN=-53e5,L0=19*Math.PI/180;
  const A=a/(1+n)*(1+n2/4+n4/64+n6/256),kA=k0*A;
  const al=[0,n/2-2*n2/3+5*n3/16+41*n4/180-127*n5/288+7891*n6/37800,13*n2/48-3*n3/5+557*n4/1440+281*n5/630-1983433*n6/1935360,61*n3/240-103*n4/140+15061*n5/26880+167603*n6/181440,49561*n4/161280-179*n5/168+6601661*n6/7257600,34729*n5/80640-3418889*n6/1995840,212378941*n6/319334400];
  const be=[0,n/2-2*n2/3+37*n3/96-n4/360-81*n5/512+96199*n6/604800,n2/48+n3/15-437*n4/1440+46*n5/105-1118711*n6/3870720,17*n3/480-37*n4/840-209*n5/4480+5569*n6/90720,4397*n4/161280-11*n5/504-830251*n6/7257600,4583*n5/161280-108847*n6/3991680,20648693*n6/638668800];
  const de=[0,2*n-2*n2/3-2*n3+116*n4/45+26*n5/45-2854*n6/675,7*n2/3-8*n3/5-227*n4/45+2704*n5/315+2323*n6/945,56*n3/15-136*n4/35-1262*n5/105+73814*n6/2835,4279*n4/630-332*n5/35-399572*n6/14175,4174*n5/315-144838*n6/6237,601676*n6/22275];
  const fwd=(lat,lon)=>{const p=lat*Math.PI/180,l=lon*Math.PI/180-L0,sn=Math.sin(p),t=Math.sinh(Math.atanh(sn)-e*Math.atanh(e*sn)),xi=Math.atan2(t,Math.cos(l)),et=Math.atanh(Math.sin(l)/Math.sqrt(1+t*t));
    let X=xi,Y=et;for(let j=1;j<=6;j++){X+=al[j]*Math.sin(2*j*xi)*Math.cosh(2*j*et);Y+=al[j]*Math.cos(2*j*xi)*Math.sinh(2*j*et)}
    return [FE+kA*Y,FN+kA*X]};   // [E, N] w metrach
  const inv=(E,N)=>{const xi=(N-FN)/kA,et=(E-FE)/kA;let X=xi,Y=et;for(let j=1;j<=6;j++){X-=be[j]*Math.sin(2*j*xi)*Math.cosh(2*j*et);Y-=be[j]*Math.cos(2*j*xi)*Math.sinh(2*j*et)}
    const ch=Math.asin(Math.sin(X)/Math.cosh(Y));let p=ch;for(let j=1;j<=6;j++)p+=de[j]*Math.sin(2*j*ch);
    return [p*180/Math.PI,(L0+Math.atan2(Math.sinh(Y),Math.cos(X)))*180/Math.PI]};   // [lat, lon]
  return {fwd,inv};
})();
function hrClass(img){   // puste miejsca kafelka (brak zdjęć wysokiej rozdzielczości). Wynik: {b} – cały pusty, {m} – maska części ze zdjęciem (null = cały ze zdjęciem); null – nie da się odczytać pikseli
  // Cały kafelek jednolity (dowolny kolor) – pusty; jego kolor zapamiętujemy jako kolor tła. Na kafelku częściowo pustym pustą komórką (8×8 px) jest jednolita komórka
  // w kolorze tła (albo białym / czarnym) z takim samym sąsiedztwem 3×3 – gładki asfalt czy dach na zdjęciu (po kompresji JPEG też bywają jednolite) mają inny kolor.
  const N=128,C=64;
  if(!HR.cv){HR.cv=document.createElement('canvas');HR.cv.width=HR.cv.height=N;HR.g=HR.cv.getContext('2d',{willReadFrequently:true})}
  const g=HR.g;let d;
  try{g.clearRect(0,0,N,N);g.imageSmoothingEnabled=true;try{g.imageSmoothingQuality='high'}catch(e){}g.drawImage(img,0,0,N,N);d=g.getImageData(0,0,N,N).data}catch(e){return null}
  const fl=new Uint8Array(C*C),mr=new Float32Array(C*C),mg=new Float32Array(C*C),mb=new Float32Array(C*C);   // komórka 8×8 px kafelka = 2×2 próbki
  let allFlat=true;
  for(let y=0;y<C;y++)for(let x=0;x<C;x++){let r0=255,r1=0,g0=255,g1=0,b0=255,b1=0,sr=0,sg=0,sb=0;
    for(const o of [(2*y*N+2*x)*4,(2*y*N+2*x+1)*4,((2*y+1)*N+2*x)*4,((2*y+1)*N+2*x+1)*4]){const r=d[o],gg=d[o+1],b=d[o+2];if(r<r0)r0=r;if(r>r1)r1=r;if(gg<g0)g0=gg;if(gg>g1)g1=gg;if(b<b0)b0=b;if(b>b1)b1=b;sr+=r;sg+=gg;sb+=b}
    const i=y*C+x;mr[i]=sr/4;mg[i]=sg/4;mb[i]=sb/4;fl[i]=(r1-r0<=2&&g1-g0<=2&&b1-b0<=2)?1:0;if(!fl[i])allFlat=false}
  if(allFlat){let ok=true;for(let i=1;i<C*C&&ok;i++)if(Math.abs(mr[i]-mr[0])>3||Math.abs(mg[i]-mg[0])>3||Math.abs(mb[i]-mb[0])>3)ok=false;
    if(ok){HR.bg=[mr[0],mg[0],mb[0]];return {b:true,m:null}}}
  const bg=HR.bg,isBg=i=>(mr[i]>=250&&mg[i]>=250&&mb[i]>=250)||(mr[i]<=5&&mg[i]<=5&&mb[i]<=5)||(bg&&Math.abs(mr[i]-bg[0])<=3&&Math.abs(mg[i]-bg[1])<=3&&Math.abs(mb[i]-bg[2])<=3);
  const cand=new Uint8Array(C*C);for(let i=0;i<C*C;i++)cand[i]=fl[i]&&isBg(i)?1:0;
  const bl=new Uint8Array(C*C);let nb=0;
  for(let y=0;y<C;y++)for(let x=0;x<C;x++){const i=y*C+x;if(!cand[i])continue;let ok=true;
    for(let v=-1;v<=1&&ok;v++)for(let u=-1;u<=1;u++){const X=x+u,Y=y+v;if(X<0||Y<0||X>=C||Y>=C)continue;if(!cand[Y*C+X]){ok=false;break}}
    if(ok){bl[i]=1;nb++}}
  if(nb===0)return {b:false,m:null};
  if(nb>=C*C-4)return {b:true,m:null};
  const P=new Path2D(),cs=512/C;
  for(let y=0;y<C;y++){let x=0;while(x<C){while(x<C&&bl[y*C+x])x++;const x0=x;while(x<C&&!bl[y*C+x])x++;if(x>x0)P.rect(x0*cs,y*cs,(x-x0)*cs,cs)}}
  return {b:false,m:P};
}
function hrTile(z,r,c,load){
  const k='h'+z+'/'+r+'/'+c,now=performance.now();let o=ORTO.get(k);
  if(o){if(o.st===2&&load&&Date.now()-o.t>45000){ORTO.delete(k);o=null}else{o.u=now;return o}}
  if(!load||HR.mode<0)return null;
  const img=new Image();img.crossOrigin='anonymous';o={img,st:0,t:Date.now(),u:now,dead:false,hr:1,m:null};ORTO.set(k,o);HR.n++;
  const url=HR_URL.replace('{z}',z).replace('{x}',c).replace('{y}',r);
  img.onload=()=>{if(o.dead)return;if(!(img.naturalWidth>0)){o.st=2;o.t=Date.now();ortoBump();return}
    const q=hrClass(img);
    if(!q){HR.mode=-1;o.st=2;o.t=Date.now()}   // pikseli nie da się odczytać – warstwa wyłączona, zostają zwykłe zdjęcia
    else{o.st=q.b?3:1;o.m=q.m;if(HR.mode===0)HR.mode=1}
    ortoBump()};
  img.onerror=()=>{if(o.dead)return;o.st=2;o.t=Date.now();
    if(HR.mode===0&&!HR.prb){HR.prb=1;const p=new Image();p.onload=()=>{if(HR.mode===0)HR.mode=-1;HR.prb=2;ortoBump()};p.onerror=()=>{HR.prb=0};p.src=url}   // ten sam kafelek wczytany bez CORS: serwer działa, ale nie pozwala odczytać pikseli
    ortoBump()};
  img.src=url;return o;
}
function hrPlan(cam,s,S,kx,sh,kN){   // okno zdjęć wysokiej rozdzielczości wokół miejsca między autem a środkiem płótna: {H – do rysowania, st(lat,lon) – stan kafelka w tym miejscu, req() – zamówienie brakujących}
  const out={H:[],z:0,st:null,req(){}};
  if(HR.mode<0)return out;
  const needM=1/(s*vq*kN),sp=(gpsOk&&gpsOk.speed)||0;
  if(!(needM<=.3)||sp>22)return out;   // zwykłe zdjęcia wystarczają (mapa oddalona) albo szybka jazda (szkoda danych)
  const z=needM>=.23?14:needM>=.115?15:16,res=HR_RES[z],T=512*res,nW=4;   // okno 4×4 kafelki (poziom 15: 270 m, 16: 135 m)
  const she=sh?sh[0]:0,shn=sh?sh[1]:0,cx=S/2-she/2,cy=S/2+shn/2,cla=cam.lat-(cy-S/2)/s/111195,clo=cam.lon+(cx-S/2)/s/kx;
  if(cla<ORTO_BB[1]||cla>ORTO_BB[3]||clo<ORTO_BB[0]||clo>ORTO_BB[2])return out;
  const EN=PL92.fwd(cla,clo),c0=Math.round((EN[0]-HR_E0)/T-nW/2),r0=Math.round((HR_N0-EN[1])/T-nW/2);
  const px=(E,N)=>{const q=PL92.inv(E,N);return [S/2+s*(q[1]-cam.lon)*kx,S/2-s*(q[0]-cam.lat)*111195]};
  const carX=S/2-she,carY=S/2+shn,want=[];
  out.z=z;
  for(let r=r0;r<r0+nW;r++)for(let c=c0;c<c0+nW;c++){
    const E=HR_E0+c*T,N=HR_N0-r*T,a=px(E,N),b=px(E+T,N),d=px(E,N-T),e=px(E+T,N-T);
    if(Math.max(a[0],b[0],d[0],e[0])<0||Math.min(a[0],b[0],d[0],e[0])>S||Math.max(a[1],b[1],d[1],e[1])<0||Math.min(a[1],b[1],d[1],e[1])>S)continue;
    want.push({r,c,d:Math.hypot((a[0]+e[0])/2-carX,(a[1]+e[1])/2-carY)});
    const o=hrTile(z,r,c,false);
    if(o&&o.st===1)out.H.push({img:o.img,m:o.m,T:[(b[0]-a[0])/512,(b[1]-a[1])/512,(d[0]-a[0])/512,(d[1]-a[1])/512,a[0],a[1]],Q:[a[0],a[1],b[0],b[1],e[0],e[1],d[0],d[1]]});
  }
  out.st=(lat,lon)=>{const q=PL92.fwd(lat,lon),c=Math.floor((q[0]-HR_E0)/T),r=Math.floor((HR_N0-q[1])/T);   // 2 – pełny kafelek (rysowany), 1 – wczytuje się (najwyżej 4 s) albo zaraz będzie zamówiony, 0 – brak (pusty, błąd, poza oknem)
    if(r<r0||r>=r0+nW||c<c0||c>=c0+nW)return 0;   // tylko kafelki z okna – tylko one są rysowane
    const o=hrTile(z,r,c,false);if(!o)return 1;
    return o.st===1&&!o.m?2:o.st===0&&Date.now()-o.t<4000?1:0};
  out.req=()=>{want.sort((p,q)=>p.d-q.d);let k=0;for(const q of want){if(HR.mode===0&&k>=2)break;const o=hrTile(z,q.r,q.c,true);if(o&&o.st===0)k++}};   // dopóki nie wiadomo, czy warstwa działa – najwyżej 2 kafelki naraz
  return out;
}
"""
i=s.rindex('// ================= Wersja 219: zdjęcia lotnicze');s=s[:i]+NEW+s[i:]   # przed blokiem z wersji 219 (ORTO, ortoTile – używane dopiero w czasie działania)
# przełącznik: gęstość płótna zależy od zdjęć
rep("""  ortoOn=e.checked;LSput('ortoOn',ortoOn);ortoWarned=false;ortoErrN=0;ortoOkN=0;ortoFull=false;ortoVer++;vd=null;""",
"""  ortoOn=e.checked;LSput('ortoOn',ortoOn);ortoWarned=false;ortoErrN=0;ortoOkN=0;ortoFull=false;ortoVer++;vd=null;if(vec)sizeV();""")
rep('<span id="ver">wersja 220<','<span id="ver">wersja 221<')
open(dst,'w').write(s);print('zapisano',dst)
