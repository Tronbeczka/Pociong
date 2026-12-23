# Wersja 435: podgląd trasy w planerze (przed „Jedź”) i nieudane wyznaczenie nowej trasy (np. „jedź do …” głosem, cel bez drogi dojazdu):
# poprzednia trasa zostaje podglądem – zamknięcie planera ją porzuca, jak dotąd; dotąd po błędzie stawała się trasą prowadzenia (po zamknięciu
# planera aplikacja prowadziła do poprzedniego celu, choć kierowca go nie wybrał „Jedź”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function planRoute(){window.planPend=false;const seq=planRoute.seq=(planRoute.seq||0)+1;const p=planRouteRun(seq);planRoute.cur=p;return p}""",
"""function planRoute(){const pp=window.planPend,r0=route;window.planPend=false;const seq=planRoute.seq=(planRoute.seq||0)+1;const p=planRouteRun(seq);planRoute.cur=p;
  if(pp)p.then(ok=>{if(ok===false&&seq===planRoute.seq&&route&&route===r0&&!window.planPend){window.planPend=true;try{pkMapUpd()}catch(e){}}}).catch(()=>{});   /* Wersja 435: błąd – poprzedni podgląd zostaje podglądem */
  return p}""")
rep('<span id="ver">wersja 434<','<span id="ver">wersja 435<')
open(dst,'w').write(s);print('zapisano',dst)
