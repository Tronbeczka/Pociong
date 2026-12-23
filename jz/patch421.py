# Wersja 421: zamknięcie planera zaraz po wyborze celu – zanim trasa się policzy – porzuca też liczoną właśnie trasę (dotąd po chwili
# pojawiała się „sama”, w stanie podglądu, bez wskazówek); usunięcie trasy („Zakończ”, zamknięcie podglądu) przerywa też trwające jeszcze
# wyznaczanie – jego spóźniony wynik nie przywraca trasy (znalezione testem „małpy” planera)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function clearRoute(){window.planPend=false;""","""function clearRoute(){window.planPend=false;try{planRoute.seq=(planRoute.seq||0)+1;planRoute.cur=Promise.resolve(false)}catch(e){}   /* Wersja 421: trwające wyznaczanie – porzucone */""")
rep("""  if(window.planPend&&route&&!window.preview){try{if(voiceGo.stop)voiceGo.stop()}catch(e){}clearRoute();""","""  if(window.planPend&&!window.preview){try{if(voiceGo.stop)voiceGo.stop()}catch(e){}clearRoute();""")
rep('<span id="ver">wersja 420<','<span id="ver">wersja 421<')
open(dst,'w').write(s);print('zapisano',dst)
