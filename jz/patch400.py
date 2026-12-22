# Wersja 400: karty tras w planerze z godziną przyjazdu – „25,9 km · przyjazd 18:35” (przy wyjeździe o wybranej godzinie – od tej godziny),
# jak w popularnych nawigacjach; dotąd sam czas jazdy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const km=(r.distance/1000).toFixed(1).replace('.',',')+' km'+(r.delay>=180?' · korki +'+Math.round(r.delay/60)+' min':'');""",
"""    const km=(r.distance/1000).toFixed(1).replace('.',',')+' km'+(r.delay>=180?' · korki +'+Math.round(r.delay/60)+' min':'')+
      (isFinite(r.duration)?' · przyjazd '+new Date((planRoute.dt instanceof Date?planRoute.dt.getTime():Date.now())+r.duration*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}):'');   // Wersja 400""")
rep('<span id="ver">wersja 399<','<span id="ver">wersja 400<')
open(dst,'w').write(s);print('zapisano',dst)
