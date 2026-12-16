# Wersja 258: parking przy celu (jak „Znajdź parking” w Mapach Google): 1,5 km–300 m przed celem raz na trasę propozycja najbliższego parkingu
# (odległość od celu, płatny / bezpłatny, liczba miejsc) z przyciskiem „Prowadź do parkingu” – nowa trasa do parkingu; po dojechaniu: ile pieszo do celu.
# Bez propozycji, gdy celem jest dom lub praca albo sam cel jest parkingiem, i na krótkiej trasie (do 2,5 km).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function tollCheck(p){""","""// ---- Wersja 258: parking przy celu ----
var pkGoal=null,pkOffered='';   // pkGoal: prawdziwy cel, gdy prowadzimy do parkingu obok niego; pkOffered: cel, dla którego propozycja już była
function parkCand(){   // najbliższy parking przy celu (do 450 m od celu) albo null; null także wtedy, gdy sam cel jest parkingiem
  if(!endPt||!poi.length)return null;
  let b=null;for(const o of poi){if(o.kind!=='parking')continue;const d=dist(endPt.lat,endPt.lon,o.lat,o.lon);if(d<40)return null;if(d<=450&&(!b||d<b.d))b={o,d}}
  return b;
}
function parkCheck(p){
  if(!route||window.preview||demo||!endPt||pkGoal||rerouting||!(route.len>2500))return;
  const rem=route.len-(route.along||0);if(rem>1500||rem<300)return;
  const key=endPt.lat.toFixed(5)+','+endPt.lon.toFixed(5);if(pkOffered===key)return;
  const near=pl=>pl&&dist(pl.lat,pl.lon,endPt.lat,endPt.lon)<60;if(near(places.home)||near(places.work)){pkOffered=key;return}
  const c=parkCand();if(!c)return;pkOffered=key;
  const o=c.o,d=Math.max(10,Math.round(c.d/10)*10);
  const t2=(o.name?o.name+' · ':'')+d+' m od celu'+(o.fee==='yes'?' · płatny':o.fee==='no'?' · bezpłatny':'')+(o.cap&&/^\\d+$/.test(o.cap)?' · '+o.cap+' miejsc':'');
  evToastQ('🅿️ Parking przy celu',t2,[['Prowadź do parkingu',()=>parkGo(o)],['Nie',()=>{}]],15000);
}
function parkGo(o){   // nowa trasa do parkingu; prawdziwy cel zostaje zapamiętany (po dojechaniu – ile pieszo)
  const p=last;if(!route||!endPt||rerouting||!p)return;
  pkGoal={lat:endPt.lat,lon:endPt.lon};endPt={lat:o.lat,lon:o.lon};
  const old=route;old.lastRr=Date.now();rerouting=true;navUpdate();
  fetchRoute({lat:p.lat,lon:p.lon},endPt,(p.speed||0)>2?lastH:null).then(x=>{
    if(route===old){setRoute(x.geometry.coordinates,x.duration,x.steps,x.jam,x.delay,x.inc);route.lastRr=Date.now();say('park','Prowadzę do parkingu',[60])}
  }).catch(()=>{if(route===old){endPt={lat:pkGoal.lat,lon:pkGoal.lon};pkGoal=null;try{note('Nie mogę wyznaczyć trasy do parkingu','Brak połączenia z serwerem tras – prowadzę dalej do celu')}catch{}}}).finally(()=>{rerouting=false;if(route)navUpdate()});
}
function tollCheck(p){""")
rep("""  try{tollCheck(p)}catch(e){}   // Wersja 257: punkt poboru opłat""","""  try{tollCheck(p)}catch(e){}   // Wersja 257: punkt poboru opłat
  try{parkCheck(p)}catch(e){}   // Wersja 258: parking przy celu""")
# po dojechaniu na parking: ile pieszo do celu
rep("""  if(rem<40){const cmp=finishTrip();try{arriveSay()}catch(e){}arrivedAt=Date.now();arrivedSub='Jesteśmy u celu'+cmp;""",
"""  if(rem<40&&pkGoal){   // Wersja 258: dojechaliśmy na parking obok celu
    const w=Math.max(10,Math.round(dist(p.lat,p.lon,pkGoal.lat,pkGoal.lon)/10)*10);pkGoal=null;
    const cmp=finishTrip();say('n'+((route.steps&&route.steps.length)||1)+'z','Dojechaliśmy na parking. Do celu jest około '+w+' metrów pieszo.',[120],'Parking · do celu '+w+' m');
    arrivedAt=Date.now();arrivedSub='Parking – do celu ok. '+w+' m pieszo'+cmp;setBanner('ok','Dojechaliśmy',arrivedSub);clearRoute();
    setTimeout(()=>{try{evToast('🅿️ Zaparkowałeś przy celu','Zapisać miejsce parkowania?',[['Zapisz',saveParking],['Nie',()=>{}]],20000)}catch(e){}},2500);return}
  if(rem<40){const cmp=finishTrip();try{arriveSay()}catch(e){}arrivedAt=Date.now();arrivedSub='Jesteśmy u celu'+cmp;""")
# nowa trasa z planowania – bez prowadzenia do parkingu z poprzedniej
rep("""function clearRoute(){dropResume();""","""function clearRoute(){pkGoal=null;dropResume();""")
rep("""    endPt=b;setRoute(r.geometry.coordinates,r.duration,r.steps,r.jam,r.delay,r.inc);""","""    pkGoal=null;endPt=b;setRoute(r.geometry.coordinates,r.duration,r.steps,r.jam,r.delay,r.inc);   // Wersja 258: nowa trasa – bez prowadzenia do parkingu z poprzedniej""")
rep('<span id="ver">wersja 257<','<span id="ver">wersja 258<')
open(dst,'w').write(s);print('zapisano',dst)
