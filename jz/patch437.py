# Wersja 437: historia przejazdów – przy każdej podróży liczba minionych przejazdów kolejowych i czas czekania na nich (od tej wersji;
# wcześniejsze wpisy bez zmian)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""h.unshift({t:trip.t0,to:trip.to,km:+trip.km.toFixed(1),min:Math.round(dur/60),est:Math.round(trip.est/60)});""",
"""h.unshift({t:trip.t0,to:trip.to,km:+trip.km.toFixed(1),min:Math.round(dur/60),est:Math.round(trip.est/60),x:trip.xs?trip.xs.size:0,xw:Math.round(trip.xw||0)});/* Wersja 437: przejazdy kolejowe i czekanie */""")
rep("""+' · '+pl1(x.km)+' km · '+fmtMin(x.min)+(x.est!=null?' (plan '+fmtMin(x.est)+')':'');""","""+' · '+pl1(x.km)+' km · '+fmtMin(x.min)+(x.est!=null?' (plan '+fmtMin(x.est)+')':'')+
      (x.x>0?' · przejazdy kolejowe: '+x.x+(x.xw>=60?', czekanie '+fmtMin(x.xw/60):''):'');   // Wersja 437""")
rep('<span id="ver">wersja 436<','<span id="ver">wersja 437<')
open(dst,'w').write(s);print('zapisano',dst)
