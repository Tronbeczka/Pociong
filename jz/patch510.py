# Wersja 510: godzina przyjazdu wszędzie tak samo (zaokrąglona do minuty, jak dolny pasek od 497): „Przed nami” („przyjazd ok. …” celu
# i przystanku), udostępnianie przyjazdu i pozycji („Przyjazd ok. …”), śledzenie dojazdu u odbiorcy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  a.S.textContent='przyjazd ok. '+new Date(Date.now()+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});",
    "  a.S.textContent='przyjazd ok. '+hmR(Date.now()+Math.max(0,routeT(route,xal)-routeT(route,al))*1000);   // Wersja 510: jak dolny pasek (zaokrąglona do minuty)")
rep("  const eta=new Date(Date.now()+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});",
    "  const eta=hmR(Date.now()+routeRem(route)*1000);   // Wersja 510: jak dolny pasek")
rep("    txt+='\\nJadę do: '+(F.to.el.value||'celu')+', przyjazd ok. '+new Date(Date.now()+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' (za '+fmtMin(mins)+').'}",
    "    txt+='\\nJadę do: '+(F.to.el.value||'celu')+', przyjazd ok. '+hmR(Date.now()+routeRem(route)*1000)+' (za '+fmtMin(mins)+').'}   // 510")
rep("eta=o.eta?new Date(o.eta).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}):null;",
    "eta=o.eta?hmR(o.eta):null;/* 510: jak pasek kierowcy */")
rep('<span id="ver">wersja 509<','<span id="ver">wersja 510<')
open(dst,'w').write(s);print('zapisano',dst)
