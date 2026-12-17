# Wersja 277: „Dojechaliśmy do celu” tylko przy trasie. Gdy auto było daleko od trasy (np. pozycja sprzed uruchomienia, skok GPS, start nawigacji przed pierwszym
# odczytem), jego rzut na trasę potrafił wypaść na samym końcu – aplikacja od razu ogłaszała przyjazd i kończyła prowadzenie (wyszło w teście z trasą
# narzuconą 6 km od auta). Teraz przyjazd (także na parking przy celu) – tylko, gdy auto jest do 100 m od trasy.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(rem<40&&pkGoal){   // Wersja 258: dojechaliśmy na parking obok celu""","""  const nearR=(r.off||0)<100;   // Wersja 277: przyjazd tylko przy trasie (rzut auta dalekiego od trasy potrafi wypaść na jej końcu)
  if(rem<40&&nearR&&pkGoal){   // Wersja 258: dojechaliśmy na parking obok celu""")
rep("""  if(rem<40){const cmp=finishTrip();""","""  if(rem<40&&nearR){const cmp=finishTrip();""")
rep('<span id="ver">wersja 276<','<span id="ver">wersja 277<')
open(dst,'w').write(s);print('zapisano',dst)
