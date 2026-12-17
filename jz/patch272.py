# Wersja 272: jazda trasą „pod prąd” – zawrócenie albo druga jezdnia drogi dwujezdniowej (do 100 m od linii trasy) nie była dotąd zjechaniem z trasy:
# aplikacja dalej mówiła „Jedź prosto”, a odległość rosła. Teraz po ok. 60 m jazdy wstecz trasy z kierunkiem przeciwnym do niej (> 135°, ponad 15 km/h)
# liczy nową trasę od miejsca, w którym auto jest, w kierunku, w którym jedzie (jak Mapy Google). Nie dotyczy odcinków z zawracaniem w trasie.
# Lista „Przed nami” w poziomie – boczny panel po lewej szerokości banera, mapa po prawej widoczna; lista rośnie z ustawieniem wielkości napisów jak baner.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css="""/* ===== Wersja 272: lista „Przed nami” w poziomie – panel po lewej ===== */
@media (orientation:landscape){#stepList{right:auto;width:min(58%,560px);border-radius:0 0 28px 0}}   /* szerokość jak baner w poziomie */
body.ui1 #stepList{zoom:1.15}body.ui2 #stepList{zoom:1.3}   /* „Wielkość przycisków i napisów” – jak baner i wyszukiwarka */
@media (orientation:landscape) and (max-height:540px){body.ui1 #stepList{zoom:1.07}body.ui2 #stepList{zoom:1.14}}
/* ===== END Wersja 272 ===== */
"""
rep("""/* ===== END Wersja 268 ===== */
""","""/* ===== END Wersja 268 ===== */
"""+css)
rep("""  route.offN=(r.off>55&&!along_ok&&(p.speed||0)>2)?route.offN+1:0;
  if((route.offN>=4||(route.offN>=2&&r.off>150))&&endPt&&!rerouting&&Date.now()-route.lastRr>8000){""","""  route.offN=(r.off>55&&!along_ok&&(p.speed||0)>2)?route.offN+1:0;
  // Wersja 272: jazda trasą pod prąd (zawrócenie, druga jezdnia) – ok. 60 m wstecz trasy z kierunkiem przeciwnym do niej
  let wrong=false;
  if((p.speed||0)>4&&r.off<100){
    const a=routeAt(route,Math.max(0,r.along-15)),b=routeAt(route,Math.min(route.len,r.along+15)),hh=p.heading!=null?p.heading:lastH;
    if(angDiff(bear(a[0],a[1],b[0],b[1]),hh)>135&&!(route.steps||[]).some(q=>/uturn/.test(q.mod||'')&&Math.abs(q.off-r.along)<400)){
      if(route.wwA==null||r.along>route.wwA)route.wwA=r.along;   // najdalszy punkt trasy, od którego jedziemy wstecz
      wrong=route.wwA-r.along>60;
    }else route.wwA=null;
  }
  if((route.offN>=4||(route.offN>=2&&r.off>150)||wrong)&&endPt&&!rerouting&&Date.now()-route.lastRr>8000){""")
rep('<span id="ver">wersja 271<','<span id="ver">wersja 272<')
open(dst,'w').write(s);print('zapisano',dst)
