# Wersja 445: na początku jazdy z trasą (po „Jedź”) – raz krótka zapowiedź przejazdów kolejowych na trasie: „Na trasie są 3 przejazdy kolejowe,
# w tym 1 bez zapór. Pierwszy za 1,6 kilometra.” (krótkie komunikaty: „3 przejazdy kolejowe na trasie.”); bez przejazdów, w podglądzie, po
# zmianie trasy w czasie jazdy, gdy trasa nie zaczyna się przy aucie, gdy pierwszy przejazd jest bliżej niż 600 m albo komunikaty o pociągach
# są wyłączone – bez zapowiedzi;
# każde ostrzeżenie przerywa ją od razu (jak komunikaty o nagrodach)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""async function startGps(quiet){if(window.planPend&&trip&&trip.b)try{recHabitOnce(trip.b,trip.to)}catch(e){}window.planPend=false;""",
"""async function startGps(quiet){if(window.planPend&&trip&&trip.b)try{recHabitOnce(trip.b,trip.to)}catch(e){}window.planPend=false;
  try{if(route&&!route.t0s){route.t0s=Date.now();setTimeout(()=>{try{xSumSay()}catch(e){}},2500)}}catch(e){}   /* Wersja 445: początek jazdy z trasą – zapowiedź przejazdów */""")
rep("""    R.xs=xs;try{if(planRoute.r&&!planRoute.alts)renderAlts()}catch(e){}""","""    R.xs=xs;try{if(planRoute.r&&!planRoute.alts)renderAlts()}catch(e){}
    try{if(R.t0s&&!R.xsSaid)setTimeout(()=>{try{if(route===R)xSumSay()}catch(e){}},1500)}catch(e){}   // Wersja 445: przejazdy wczytane już po ruszeniu""")
rep("""function rxListUpd(){""","""function xSumSay(){   /* Wersja 445: raz na początku jazdy z trasą – ile przejazdów kolejowych na trasie (ile bez zapór) i za ile pierwszy */
  const R=route;if(!R||!Array.isArray(R.xs)||R.xsSaid||!R.t0s||window.planPend||window.preview||window.browse||demo||sim)return;
  if(!last||Date.now()-(last.t||0)>15000){if((R.xsTry=(R.xsTry||0)+1)<4)setTimeout(()=>{try{if(route===R)xSumSay()}catch(e){}},3000);return}   // czekamy na odczyt GPS
  R.xsSaid=true;if(Date.now()-R.t0s>120000||(R.along||0)>500)return;   // tylko na początku jazdy
  if(dist(last.lat,last.lon,R.pts[0][0],R.pts[0][1])>400)return;   // trasa nie zaczyna się przy aucie (np. podgląd z wybranego startu) – zaraz będzie nowa
  const al=R.along||0,L=[];for(const c of R.xs){let m=null;try{m=routeCross(c)}catch(e){}if(m&&m.off<40&&m.along>al+30)L.push({c,d:m.along-al})}
  if(!L.length||vcOff.Train||vbose==='beep'||bannerLv!=='ok')return;
  L.sort((a,b)=>a.d-b.d);if(L[0].d<600)return;   // pierwszy tuż przed nami – zaraz będzie zwykłe ostrzeżenie
  const n=L.length,nb=L.filter(x=>x.c.nb).length,first=kmSay(L[0].d,100);
  const t=n===1?'Na trasie jest jeden przejazd kolejowy'+(nb?', bez zapór':'')+' – za '+first+'.'
    :'Na trasie '+plF(n,'jest','są','jest')+' '+plN(n,'przejazd kolejowy','przejazdy kolejowe','przejazdów kolejowych')+(nb?', w tym '+nb+' bez zapór':'')+'. Pierwszy za '+first+'.';
  chatUntil=Date.now()+7000;   // ostrzeżenie (pociąg, przejazd, manewr) przerywa zapowiedź od razu
  speak(vbose==='short'?plN(n,'przejazd kolejowy','przejazdy kolejowe','przejazdów kolejowych')+' na trasie.':t,catVol('Train'))}
function rxListUpd(){""")
rep('<span id="ver">wersja 444<','<span id="ver">wersja 445<')
open(dst,'w').write(s);print('zapisano',dst)
