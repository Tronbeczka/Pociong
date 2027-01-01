# Wersja 729: jazda z przyczepą – czas przejazdu: na każdym kroku trasy średnia prędkość nie większa niż limit zestawu na autostradzie w kraju kroku
# (Polska 80, Niemcy 80, Austria 100…; w krajach bez danych i na promach – bez zmian); trasy alternatywne – od nowa po kolei (najszybsza z przyczepą może
# być inna); karty tras, przyjazd, czas w czasie jazdy (profil trasy) – z poprawionych czasów; OSRM i TomTom (także sprawdzanie szybszej trasy);
# przełączenie przy otwartym planerze – trasa liczona od nowa
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""async function fetchRoute(a,b,hdg,alt){   // alt: także trasy alternatywne (planowanie; TomTom podaje je zawsze)
  if(ttKey){try{const r=await fetchTT(a,b,hdg);ttSt='trasa OK';return r}catch(e){ttErr=e.message;ttSt='błąd trasy: '+e.message}}
  return fetchRouteOsrm(a,b,hdg,alt);
}""","""async function fetchRoute(a,b,hdg,alt){   // alt: także trasy alternatywne (planowanie; TomTom podaje je zawsze)
  if(ttKey){try{const r=await fetchTT(a,b,hdg);ttSt='trasa OK';return trlDurAll(r)}catch(e){ttErr=e.message;ttSt='błąd trasy: '+e.message}}
  return trlDurAll(await fetchRouteOsrm(a,b,hdg,alt));   // Wersja 729: z przyczepą – czasy tras
}
function trlDur(r){   // Wersja 729: jazda z przyczepą – na każdym kroku średnia prędkość nie większa niż limit zestawu na autostradzie w kraju środka kroku (prom, kraj bez danych – bez zmian); d0 – czas bez poprawki
  if(!r||r.d0!=null||!Array.isArray(r.steps)||!r.geometry||!Array.isArray(r.geometry.coordinates)||r.geometry.coordinates.length<2||!(r.duration>0))return;
  const co=r.geometry.coordinates,cum=[0];for(let i=1;i<co.length;i++)cum.push(cum[i-1]+dist(co[i-1][1],co[i-1][0],co[i][1],co[i][0]));
  const k=r.distance>0&&cum[cum.length-1]>0?cum[cum.length-1]/r.distance:1;let a=0,j=0,add=0;   // k – długości kroków w skali geometrii
  for(const q of r.steps){const d=+q.dist||0,du=q.dur==null?NaN:+q.dur;
    if(d>0&&isFinite(du)&&!(q.fe||q.type==='ferry')){const m=(a+d/2)*k;while(j<cum.length-2&&cum[j+1]<m)j++;const p=co[j],cc=p&&ctryAt(p[1],p[0]),T=cc&&TRL_C[cc];
      if(T){const t=d/(((trlHv()&&T.b)||T.a)[0]/3.6);if(t>du){add+=t-du;q.dur=t}}}
    a+=d}
  r.d0=r.duration;r.duration+=add;
}
function trlDurAll(r){   // Wersja 729: z przyczepą – czasy wszystkich tras; najszybsza (po poprawce) – pierwsza, z listą alts
  try{if(!r||!trlOn())return r;
    const L=Array.isArray(r.alts)&&r.alts.length?r.alts:[r];for(const x of L)trlDur(x);
    if(L.length>1){const S=L.slice().sort((u,v)=>u.duration-v.duration);for(const x of S)delete x.alts;S[0].alts=S;return S[0]}
  }catch(e){}
  return r}""")
rep("""    const x=await fetchTT({lat:last.lat,lon:last.lon},endPt,(gpsOk&&gpsOk.speed>2)?lastH:null);""",
    """    const x=trlDurAll(await fetchTT({lat:last.lat,lon:last.lon},endPt,(gpsOk&&gpsOk.speed>2)?lastH:null));   // 729: z przyczepą""")
rep("""    const u=()=>{LSput('trlOn',a.checked);LSput('trlHv',h.checked);hl.classList.toggle('trlOff',!a.checked);try{if(planRoute&&planRoute.r)renderAlts()}catch(e){}};""",
    """    const u=()=>{LSput('trlOn',a.checked);LSput('trlHv',h.checked);hl.classList.toggle('trlOff',!a.checked);try{if(planRoute&&planRoute.r)renderAlts()}catch(e){}try{if(window.viaReplan)window.viaReplan()}catch(e){}};   // 729: otwarty planer – trasa od nowa (czasy z przyczepą)""")
rep("""Znak z przyczepką pokazuje limit dla zestawu.""","""Znak z przyczepką pokazuje limit dla zestawu, a czas przejazdu uwzględnia wolniejszą jazdę.""")
rep('<span id="ver">wersja 728<','<span id="ver">wersja 729<')
open(dst,'w').write(s);print('zapisano',dst)
