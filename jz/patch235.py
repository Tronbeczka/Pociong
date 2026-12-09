# Wersja 235: światła auta nocą – snop reflektorów na drodze przed autem i czerwona poświata lamp za autem (rysowane na ziemi: w 3D skrócone jak droga),
# lampy tylne świecą (jaśniej przy hamowaniu – jak dotąd). Tylko nocą, gdy auto ma pozycję (bez szarego auta bez GPS) i poza podglądem trasy.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) lampy tylne nocą (pozycyjne): jaśniejszy klosz z poświatą; hamowanie i ostrzeżenie – jak dotąd (silniejsze)
rep("#carTop.brk .tl,#carTop.bad .tl{fill:#ff3030}\n","""#carTop.brk .tl,#carTop.bad .tl{fill:#ff3030}
body.night #carIcon .tl{fill:#e8222b;filter:drop-shadow(0 0 2.5px rgba(255,40,40,.85))}   /* Wersja 235: nocą lampy tylne świecą */
body.night #carTop .tl{fill:#e8222b}
body.night #carIcon.brk .tl{fill:#ff3030;filter:drop-shadow(0 0 5px #f00)}
body.night #carIcon.bad .tl{fill:#ff3030;filter:drop-shadow(0 0 6px #f00)}
body.night #carTop.brk .tl,body.night #carTop.bad .tl{fill:#ff3030}
""")
# 2) snop reflektorów i poświata lamp – na nakładce mapy, pod trasą i śladem
rep("  updCarSnap();carShadow();\n","  updCarSnap();carShadow();try{carBeams()}catch(e){errNote('światła auta',e)}\n")
a="// ostrzeżenie z wyprzedzeniem: według rozkładu pociąg minie przejazd mniej więcej wtedy, gdy tam dojedziemy\n"
rep(a,"""// Wersja 235: nocą światła auta na ziemi – snop reflektorów przed autem (dwa stożki od reflektorów, mijania: szerzej w prawo, łagodnie gasnące) i czerwona poświata
// lamp za autem (mocniejsza przy hamowaniu). Wymiary jak auto na mapie (długość jak szerokość ikony), więc przy każdym przybliżeniu snop ma ok. 2,6 długości auta.
var carBeamOn=false;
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
  mx.save();
  const f0=Lm*.47,L=Lm*2.6,tr=Math.tan(rad(19)),tl=Math.tan(rad(12)),w0=Wm*.12;
  const g=grad(f0,f0+L,[[0,'rgba(255,244,214,.55)'],[.3,'rgba(255,244,214,.3)'],[.7,'rgba(255,244,214,.1)'],[1,'rgba(255,244,214,0)']]);
  if(g)for(const r0 of [-Wm*.32,Wm*.32])   // dwa stożki – od lewego i prawego reflektora (w środku nakładają się i są jaśniejsze)
    poly([[f0,r0-w0],[f0,r0+w0],[f0+L*.92,r0+w0+L*.92*tr],[f0+L,r0+(w0+L*tr)*.35],[f0+L,r0-(w0+L*tl)*.35],[f0+L*.92,r0-w0-L*.92*tl]],g);
  const brk=el.classList.contains('brk')||el.classList.contains('bad'),b0=-Lm*.48,Lb=Lm*(brk?.75:.5);
  const g2=grad(b0,b0-Lb,[[0,'rgba(255,36,36,'+(brk?.5:.3)+')'],[1,'rgba(255,36,36,0)']]);
  if(g2)poly([[b0,-Wm*.46],[b0,Wm*.46],[b0-Lb,Wm*.62],[b0-Lb,-Wm*.62]],g2);   // poświata lamp tylnych na drodze za autem
  mx.restore();carBeamOn=true;
}
"""+a)
rep('<span id="ver">wersja 234<','<span id="ver">wersja 235<')
open(dst,'w').write(s);print('zapisano',dst)
