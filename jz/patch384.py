# Wersja 384: „Wstecz” – gdy po komunikacie „Naciśnij Wstecz jeszcze raz, aby zamknąć aplikację” otworzysz okno (np. wyszukiwarkę) i zamkniesz
# je przyciskiem Wstecz, następne Wstecz znów tylko pokazuje komunikat (dotąd przez resztę z 3 sekund zamykało aplikację – znalezione testem
# „małpy”); komunikat znika, gdy Wstecz zamyka okno
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    if(p){try{p[1]()}catch(er){}}
    else{exitT=Date.now()+3000;""","""    if(p){try{p[1]()}catch(er){}
      if(exitT){exitT=0;try{if(/Wstecz jeszcze raz/.test($('evT1').textContent))$('evToast').style.display='none'}catch(er){}}}   // Wersja 384: Wstecz zamknęło okno – wyjście znów dopiero po komunikacie
    else{exitT=Date.now()+3000;""")
rep('<span id="ver">wersja 383<','<span id="ver">wersja 384<')
open(dst,'w').write(s);print('zapisano',dst)
