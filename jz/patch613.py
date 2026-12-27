# Wersja 613: po zakończeniu trasy (dojazd, „Zakończ trasę”) znika widoczna propozycja z przyciskiem „Dodaj przystanek” albo „Wróć do przystanku” –
# bez trasy te przyciski nic nie robiły (stacja „po drodze”, pominięty przystanek)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("pkGoal=null;dropResume();planRoute.alts=null;planRoute.choice=null;nav=null;",
    "pkGoal=null;dropResume();planRoute.alts=null;planRoute.choice=null;nav=null;"
    "try{const T=$('evToast'),B=[...$('evB').children].map(x=>x.textContent);if(T.style.display==='block'&&(B.includes('Dodaj przystanek')||B.includes('Wróć do przystanku')))T.style.display='none'}catch(e){}   /* Wersja 613: propozycje dla zakończonej trasy */")
rep('<span id="ver">wersja 612<','<span id="ver">wersja 613<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
