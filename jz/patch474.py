# Wersja 474: dolny pasek dla trasy z planera, zanim ruszysz („Pokaż trasę na mapie”): przy ustawionej godzinie wyjazdu albo przyjeździe na godzinę
# „przyjazd” liczy się od godziny wyjazdu – jak na kartach tras i w zdaniu „Wyjedź o …” (dotąd zawsze od teraz); tak samo głosem „ile do celu”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const eta=new Date(Date.now()+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});""",
"""    const b0=window.planPend&&planRoute.dt instanceof Date&&planRoute.dt.getTime()>Date.now()?planRoute.dt.getTime():Date.now();   // Wersja 474: trasa z planera z godziną wyjazdu – od tej godziny
    const eta=new Date(b0+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});""")
rep("""    if(va!=null){const mv=Math.max(1,Math.round(Math.max(0,routeT(route,va)-routeT(route,al))/60)),ev=new Date(Date.now()+mv*60000)""",
"""    if(va!=null){const mv=Math.max(1,Math.round(Math.max(0,routeT(route,va)-routeT(route,al))/60)),ev=new Date(b0+mv*60000)""")
rep("""  return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd o '+new Date(Date.now()+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.';""",
"""  const b0=window.planPend&&planRoute.dt instanceof Date&&planRoute.dt.getTime()>Date.now()?planRoute.dt.getTime():Date.now();   // Wersja 474: jak dolny pasek
  return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd o '+new Date(b0+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.';""")
rep('<span id="ver">wersja 473<','<span id="ver">wersja 474<')
open(dst,'w').write(s);print('zapisano',dst)
