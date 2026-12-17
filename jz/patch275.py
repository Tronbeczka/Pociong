# Wersja 275: pominięty przystanek. Dotąd przystanek, do którego kierowca nie podjechał (np. stacja 300 m od drogi, minięta), zostawał na liście
# przystanków po cichu – przy najbliższym przeliczeniu trasy (zły skręt, korek) aplikacja kazała wracać do niego, nawet z kilkunastu kilometrów.
# Teraz: auto jest już ponad 200 m za przystankiem na trasie i daleko od niego – „Pominięto przystanek. Prowadzę dalej do celu.” i pytanie
# [Wróć do przystanku] [OK]. Osiągnięcie przystanku leżącego z dala od drogi: także dojazd do końca drogi do niego (najbliższy punkt trasy).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(viaList.length&&dist(p.lat,p.lon,viaList[0].lat,viaList[0].lon)<60){viaList.shift();viaPt=viaList[0]||null;try{viaSay()}catch(e){}}   // przystanek osiągnięty – dalsze przeliczenia już bez niego""",
    """  if(viaList.length){   // Wersja 275: przystanek osiągnięty (do 60 m albo koniec drogi do niego) albo pominięty (auto już daleko za nim na trasie)
    const v=viaList[0],dv=dist(p.lat,p.lon,v.lat,v.lon),ra=route.along||0;
    let c=route.vaC;if(!c||c.v!==v){const q=projRoute(route,v.lat,v.lon,0,route.pts.length-2);c=route.vaC={v,al:q.along,off:q.off}}   // najbliższy punkt trasy
    if(dv<60||(dv<c.off+60&&Math.abs(ra-c.al)<40)){viaList.shift();viaPt=viaList[0]||null;try{viaSay()}catch(e){}}   // osiągnięty – dalsze przeliczenia już bez niego
    else if(ra>c.al+200&&dv>c.off+120){viaList.shift();viaPt=viaList[0]||null;try{viaSkip(v)}catch(e){}}   // pominięty – przeliczenia nie zawracają do niego
  }""")
rep("""function sayDist(d){   // odległość słownie – dowolna (farWords kończy się na 2 km)""","""function viaSkip(v){   // Wersja 275: przystanek pominięty – głos i możliwość powrotu
  if(window.preview||!route)return;
  say('n0s'+route.sid+'_'+viaList.length,'Pominięto przystanek. Prowadzę dalej do '+(viaList.length?'kolejnego przystanku':'celu')+'.',[80],'Przystanek pominięty');
  evToast('📍 Pominięto przystanek',String(v.label||'Przystanek po drodze').slice(0,60),[['Wróć do przystanku',()=>pdAddStop({lat:v.lat,lon:v.lon},v.label||'przystanek')],['OK',()=>{}]],20000);
}
function sayDist(d){   // odległość słownie – dowolna (farWords kończy się na 2 km)""")
rep('<span id="ver">wersja 274<','<span id="ver">wersja 275<')
open(dst,'w').write(s);print('zapisano',dst)
