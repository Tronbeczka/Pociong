function hrPlan(cam,s,S,kx,sh,kN){   // zdjęcia wysokiej rozdzielczości: {H – do rysowania, st(lat,lon) – stan kafelka okna w tym miejscu, req() – zamówienie brakujących}
  // Wersja 223: rysowane są wczytane kafelki widoczne na płótnie – nie tylko te z bieżącego okna. Dotąd po ruszeniu mapy okno przesuwało się, a już wczytane kafelki
  // spoza niego nie były rysowane – do czasu wczytania nowych było widać zwykłe, rozmyte zdjęcia; to samo przy zmianie przybliżenia (inny poziom kafelków),
  // przy oddalaniu (malowanie z wyprzedzeniem w mniejszej skali) i w szybkiej jeździe. Kafelki innego poziomu niż bieżący są rysowane tylko tam, gdzie bieżący
  // jeszcze nie leży (po wczytaniu bieżącego są niepotrzebne – i nie spowalniają malowania). Zamawiane są nadal tylko kafelki okna 4×4 wokół miejsca między autem
  // a środkiem płótna; poziom kafelków z histerezą (bez przeskoków przy drobnej zmianie przybliżenia).
  const out={H:[],z:0,st:null,req(){}};
  if(HR.mode<0)return out;
  const needM=1/(s*vq*kN),sp=(gpsOk&&gpsOk.speed)||0;
  const px=(E,N)=>{const q=PL92.inv(E,N);return [S/2+s*(q[1]-cam.lon)*kx,S/2-s*(q[0]-cam.lat)*111195]};
  const quad=(z,r,c)=>{const T=512*HR_RES[z],E=HR_E0+c*T,N=HR_N0-r*T;return [px(E,N),px(E+T,N),px(E,N-T),px(E+T,N-T)]};
  const vis=Q=>!(Math.max(Q[0][0],Q[1][0],Q[2][0],Q[3][0])<0||Math.min(Q[0][0],Q[1][0],Q[2][0],Q[3][0])>S||Math.max(Q[0][1],Q[1][1],Q[2][1],Q[3][1])<0||Math.min(Q[0][1],Q[1][1],Q[2][1],Q[3][1])>S);
  const she=sh?sh[0]:0,shn=sh?sh[1]:0,carX=S/2-she,carY=S/2+shn,cx=S/2-she/2,cy=S/2+shn/2;   // auto (kamera) i środek okna (w 3D przed autem)
  const act=needM<=(HR.on?.336:.3);HR.on=act;   // histereza włączania
  const lvl=m=>m>=.23?14:m>=.115?15:16;let z=0;
  if(act){z=lvl(needM);if(HR.lz&&z!==HR.lz&&lvl(z>HR.lz?needM*1.12:needM/1.12)===HR.lz)z=HR.lz;HR.lz=z}   // zmiana poziomu dopiero 12% za progiem
  if(needM<=1.2){
    const now=performance.now(),C=[],full=(zz,r,c)=>{const o=ORTO.get('h'+zz+'/'+r+'/'+c);return !!(o&&o.st===1&&!o.m)};
    const covered=o=>{if(!z||o.z===z)return false;const k=Math.abs(o.z-z),m=1<<k;   // kafelek innego poziomu w całości pod wczytanymi, pełnymi kafelkami bieżącego poziomu (siatki poziomów się pokrywają – połowienie)
      if(o.z<z){for(let r=o.r*m;r<(o.r+1)*m;r++)for(let c=o.c*m;c<(o.c+1)*m;c++)if(!full(z,r,c))return false;return true}
      return full(z,o.r>>k,o.c>>k)};
    for(const o of ORTO.values()){if(!o.hr||o.st!==1||o.z==null)continue;if(512*HR_RES[o.z]*s<64)continue;   // kafelek mniejszy niż 64 px na płótnie – zwykłe zdjęcia wystarczą (a duży obrazek w małym miejscu kosztuje)
      if(covered(o))continue;
      const Q=quad(o.z,o.r,o.c);if(!vis(Q))continue;o.u=now;C.push({o,Q,d:Math.hypot((Q[0][0]+Q[3][0])/2-cx,(Q[0][1]+Q[3][1])/2-cy)})}
    C.sort((p,q)=>p.d-q.d);if(C.length>16)C.length=16;   // najwyżej 16 kafelków (tyle co okno; najbliższe środka okna) – więcej (po 1 MB) spowalnia malowanie mapy
    for(const {o,Q} of C){const a=Q[0],b=Q[1],d=Q[2],e=Q[3];out.H.push({z:o.z,img:o.img,m:o.m,T:[(b[0]-a[0])/512,(b[1]-a[1])/512,(d[0]-a[0])/512,(d[1]-a[1])/512,a[0],a[1]],Q:[a[0],a[1],b[0],b[1],e[0],e[1],d[0],d[1]]})}
    out.H.sort((p,q)=>p.z-q.z)}   // grubsze pod spodem, ostrzejsze na wierzchu
  if(!act||sp>22)return out;   // nowych kafelków nie zamawiamy: zwykłe zdjęcia wystarczają (mapa oddalona) albo szybka jazda (szkoda danych)
  const res=HR_RES[z],T=512*res,nW=4;   // okno 4×4 kafelki (poziom 15: 270 m, 16: 135 m)
  const cla=cam.lat-(cy-S/2)/s/111195,clo=cam.lon+(cx-S/2)/s/kx;
  if(cla<ORTO_BB[1]||cla>ORTO_BB[3]||clo<ORTO_BB[0]||clo>ORTO_BB[2])return out;
  const EN=PL92.fwd(cla,clo),c0=Math.round((EN[0]-HR_E0)/T-nW/2),r0=Math.round((HR_N0-EN[1])/T-nW/2),want=[];
  out.z=z;
  for(let r=r0;r<r0+nW;r++)for(let c=c0;c<c0+nW;c++){
    const Q=quad(z,r,c);if(!vis(Q))continue;
    want.push({r,c,d:Math.hypot((Q[0][0]+Q[3][0])/2-carX,(Q[0][1]+Q[3][1])/2-carY)});
  }
  out.st=(lat,lon)=>{const q=PL92.fwd(lat,lon),c=Math.floor((q[0]-HR_E0)/T),r=Math.floor((HR_N0-q[1])/T);   // 2 – pełny kafelek okna (rysowany), 1 – wczytuje się krócej niż 0,8 s albo zaraz będzie zamówiony, 0 – brak (pusty, błąd, poza oknem)
    if(r<r0||r>=r0+nW||c<c0||c>=c0+nW)return 0;
    const o=hrTile(z,r,c,false);if(!o)return 1;
    return o.st===1&&!o.m?2:o.st===0&&Date.now()-o.t<800?1:0};
  out.req=()=>{want.sort((p,q)=>p.d-q.d);let k=0;for(const q of want){if(HR.mode===0&&k>=2)break;const o=hrTile(z,q.r,q.c,true);if(o&&o.st===0)k++}};   // dopóki nie wiadomo, czy warstwa działa – najwyżej 2 kafelki naraz
  return out;
}
