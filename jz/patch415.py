# Wersja 415: nawyki (podpowiedzi „Jedziesz do …?” o zwykłej porze) liczą tylko rzeczywiste wyjazdy – nie podgląd trasy w planerze, który
# zamknięto bez „Jedź”, i nie każde ponowne przeliczenie tej samej trasy (zmiana opcji, przystanek): ten sam cel liczy się raz na 30 min;
# podgląd zatwierdzony głosem („jedziemy”) też się liczy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""est:r.duration,dist:0,stop:0,max:0,l:0,xs:new Set()};recHabit(b,trip.to)}""","""est:r.duration,dist:0,stop:0,max:0,l:0,xs:new Set()};if(!window.planPend)recHabitOnce(b,trip.to)}
// Wersja 415: nawyk – raz na wyjazd do celu (to samo miejsce najwyżej raz na 30 min), bez podglądu trasy, z którego nie ruszono
let habLast=null;
function recHabitOnce(b,label){if(habLast&&Math.abs(habLast.lat-b.lat)<.002&&Math.abs(habLast.lon-b.lon)<.003&&Date.now()-habLast.t<1800000)return;habLast={lat:b.lat,lon:b.lon,t:Date.now()};recHabit(b,label)}""")
rep("""async function startGps(quiet){window.planPend=false;""","""async function startGps(quiet){if(window.planPend&&trip&&trip.b)try{recHabitOnce(trip.b,trip.to)}catch(e){}window.planPend=false;""")
rep('<span id="ver">wersja 414<','<span id="ver">wersja 415<')
open(dst,'w').write(s);print('zapisano',dst)
