# Wersja 236: poprawki z przeglądu (zrzuty mapy w wielu trybach):
# 1) nocą w widoku 3D czerwona poświata lamp leżała na drodze jako ostry prostokąt odsunięty od auta (liczona od środka auta, a w 3D na ziemi stoi tył auta) –
#    teraz miękka, owalna, tuż za zderzakiem (w 3D od tyłu auta, z góry od tylnego zderzaka); snop reflektorów ma miękkie brzegi (trzy warstwy), w 3D zaczyna się przed autem;
# 2) cień auta od słońca: przy nisko stojącym słońcu (zima, rano i wieczorem) był ciemną, przesuniętą plamą – teraz słabszy przy niskim słońcu, krótszy i miękki;
# 3) ograniczenia prędkości z OSM: gdy zapytanie się nie udało (przeciążony serwer), do zmiany obszaru mapy był tylko limit szacowany – teraz do 3 ponownych prób
#    (po 15, 30 i 60 s); po wczytaniu limit na ekranie odświeża się od razu (bez czekania na kolejny odczyt GPS, który na postoju bywa rzadki);
# 4) przyciski przeglądania mapy („Zapisz to miejsce”, „Wróć”) na zdjęciach – ciemne jak reszta;
# 5) pomiar szybkości: osobno czas rysowania zdjęć lotniczych i świateł auta.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) światła auta
a0=s.index("var carBeamOn=false;\nfunction carBeams(){");a1=s.index("// ostrzeżenie z wyprzedzeniem: według rozkładu pociąg minie przejazd",a0)
s=s[:a0]+"""var carBeamOn=false;
function carBeams(){
  carBeamOn=false;
  if(!(night&&vec&&vf&&carGeo&&!window.preview&&!window.browse&&!document.body.classList.contains('nofix')))return;
  const el=$('carIcon');if(!el||el.style.display==='none')return;
  const q0=proj(carGeo.lat,carGeo.lon),D=carTopD||carTopBuild();if(!q0||!D)return;
  const Lm=(parseFloat(el.style.width)||el.offsetWidth||96)/(vf.s*q0.k),Wm=Lm*D.W/D.L;
  const h=rad(carHdG),fE=Math.sin(h),fN=Math.cos(h),rE=Math.cos(h),rN=-Math.sin(h),cl=111195*Math.cos(rad(carGeo.lat));
  const P=(a,b)=>proj(carGeo.lat+(fN*a+rN*b)/111195,carGeo.lon+(fE*a+rE*b)/cl);
  const poly=(pts,g)=>{const Q=pts.map(p=>P(p[0],p[1]));if(Q.some(q=>!q))return false;mx.beginPath();Q.forEach((q,i)=>i?mx.lineTo(q.x,q.y):mx.moveTo(q.x,q.y));mx.closePath();mx.fillStyle=g;mx.fill();return true};
  const grad=(a0,a1,stops)=>{const p0=P(a0,0),p1=P(a1,0);if(!p0||!p1)return null;const g=mx.createLinearGradient(p0.x,p0.y,p1.x,p1.y);for(const [o,c] of stops)g.addColorStop(o,c);return g};
  // Wersja 236: auto z tyłu (widok 3D) stoi na ziemi tylnym zderzakiem (środek ikony to tył auta) – auto z góry: środkiem; stąd początek snopu i poświaty
  const rear=tiltDeg>8&&!carTopOn,fr=rear?Lm*.8:Lm*.47,bk=rear?Lm*.04:-Lm*.47;
  mx.save();
  const L=Lm*2.6,w0=Wm*.12,A=k=>[Math.tan(rad(19*k)),Math.tan(rad(12*k))];
  for(const [k,al] of [[1.35,.32],[1,.55],[.62,.45]]){   // Wersja 236: miękkie brzegi – szeroka słaba warstwa, środkowa, wąska jaśniejsza
    const [tr,tl]=A(k),g=grad(fr,fr+L,[[0,'rgba(255,244,214,'+(.62*al).toFixed(3)+')'],[.3,'rgba(255,244,214,'+(.34*al).toFixed(3)+')'],[.7,'rgba(255,244,214,'+(.11*al).toFixed(3)+')'],[1,'rgba(255,244,214,0)']]);
    if(g)for(const r0 of [-Wm*.32,Wm*.32])poly([[fr,r0-w0],[fr,r0+w0],[fr+L*.92,r0+w0+L*.92*tr],[fr+L,r0+(w0+L*tr)*.35],[fr+L,r0-(w0+L*tl)*.35],[fr+L*.92,r0-w0-L*.92*tl]],g);
  }
  // poświata lamp tylnych: miękki owal na drodze tuż za autem (mocniejszy i dłuższy przy hamowaniu)
  const brk=el.classList.contains('brk')||el.classList.contains('bad'),Lb=Lm*(brk?.7:.48),c0=P(bk-Lb*.42,0),cw=P(bk-Lb*.42,Wm*.62),cb=P(bk-Lb*.42-Lb*.62,0);
  if(c0&&cw&&cb){mx.save();mx.transform(cw.x-c0.x,cw.y-c0.y,cb.x-c0.x,cb.y-c0.y,c0.x,c0.y);
    const g2=mx.createRadialGradient(0,0,0,0,0,1);g2.addColorStop(0,'rgba(255,36,36,'+(brk?.5:.3)+')');g2.addColorStop(.55,'rgba(255,36,36,'+(brk?.24:.13)+')');g2.addColorStop(1,'rgba(255,36,36,0)');
    mx.fillStyle=g2;mx.beginPath();mx.arc(0,0,1,0,6.2832);mx.fill();mx.restore()}
  mx.restore();carBeamOn=true;
}
"""+s[a1:]
# 2) cień auta od słońca: przy niskim słońcu słabszy, krótszy, miękki
rep("""      const L=Math.min(9,4/Math.tan(rad(Math.max(sp.el,8)))),e=Math.sin(rad(sp.az+180))*L,n=Math.cos(rad(sp.az+180))*L,la=vf.cam.lat,lo=vf.cam.lon;
      const q0=proj(la,lo),q1=proj(la+n/111195,lo+e/(111195*Math.cos(rad(la))));
      if(q0&&q1)v='drop-shadow('+((q1.x-q0.x)*.5).toFixed(0)+'px '+((q1.y-q0.y)*.5).toFixed(0)+'px 3px #0007)';""",
"""      const L=Math.min(4.5,2.2/Math.tan(rad(Math.max(sp.el,12)))),e=Math.sin(rad(sp.az+180))*L,n=Math.cos(rad(sp.az+180))*L,la=vf.cam.lat,lo=vf.cam.lon;   // Wersja 236: krótszy (dotąd do 9 m)
      const q0=proj(la,lo),q1=proj(la+n/111195,lo+e/(111195*Math.cos(rad(la)))),al=.12+.3*Math.min(1,(sp.el-3)/27);   // przy niskim słońcu blady (zimą rano był ciemną plamą obok auta)
      if(q0&&q1)v='drop-shadow('+((q1.x-q0.x)*.5).toFixed(0)+'px '+((q1.y-q0.y)*.5).toFixed(0)+'px 4px rgba(0,0,0,'+al.toFixed(2)+'))';""")
# 3) ograniczenia prędkości: ponowne próby i odświeżenie ekranu
rep("""async function fetchSpeed(lat,lon,dat){   // ograniczenia prędkości: małe zapytanie w tle
  try{""","""async function fetchSpeed(lat,lon,dat,n){   // ograniczenia prędkości: małe zapytanie w tle
  n=n||0;
  try{""")
rep("""    if(vecData===dat)dat.SP=buildSP(j,lat,lon);
  }catch(e){}
}""","""    if(vecData===dat){dat.SP=buildSP(j,lat,lon);dat.spOk=true;try{if(last&&gpsOk)updLimit({lat:last.lat,lon:last.lon,speed:gpsOk.speed||0})}catch(e){}}   // Wersja 236: limit na ekranie od razu
  }catch(e){if(n<3&&vecData===dat)setTimeout(()=>{if(vecData===dat&&!dat.spOk)fetchSpeed(lat,lon,dat,n+1)},15000*Math.pow(2,n))}   // Wersja 236: do 3 ponownych prób (15, 30, 60 s); SP=[] jest od zbudowania mapy – stąd osobny znacznik spOk
}""")
# 4) przyciski przeglądania mapy na zdjęciach
rep("/* ===== END Wersja 232 ===== */","""body.orto:not(.night) #brwFav,body.orto:not(.night) #brwBack{--u-surf:rgba(25,30,37,.86);--u-ink:#f2f5f9;--u-hair:rgba(255,255,255,.14);--u-sh2:0 2px 6px rgba(0,0,0,.35),0 14px 36px rgba(0,0,0,.42)}   /* Wersja 236 */
/* ===== END Wersja 232 ===== */""")
# 5) pomiar szybkości: zdjęcia lotnicze i światła auta osobno
rep("['updCarSnap','auto'],['carShadow','auto'],","['updCarSnap','auto'],['carShadow','auto'],['carBeams','auto'],['ortoPlan','mapa: zdjęcia lotnicze'],['ortoPaint','mapa: zdjęcia lotnicze'],")
rep('<span id="ver">wersja 235<','<span id="ver">wersja 236<')
open(dst,'w').write(s);print('zapisano',dst)
