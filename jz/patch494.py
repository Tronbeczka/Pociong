# Wersja 494: „czy zdążymy” w jeździe i ostrzeżenie o spóźnieniu – godzina przyjazdu zaokrąglona do minuty tak samo jak różnica
# (dotąd „około 08:01, 2 minuty po czasie” przy celu 8:00 – godzina obcięta, różnica zaokrąglona)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("      const eta=new Date(n+routeRem(route)*1000),d=Math.round((at.getTime()-eta.getTime())/60000),",
    "      const eta=new Date(Math.round((n+routeRem(route)*1000)/60000)*60000),d=Math.round((at.getTime()-eta.getTime())/60000),   // 494: przyjazd zaokrąglony do minuty – zgodny z różnicą\n       ")
rep("  const eta=Date.now()+routeRem(route)*1000,late=Math.round((eta-g.t)/60000);",
    "  const eta=Math.round((Date.now()+routeRem(route)*1000)/60000)*60000,late=Math.round((eta-g.t)/60000);   // 494: godzina i spóźnienie z tej samej minuty")
rep('<span id="ver">wersja 493<','<span id="ver">wersja 494<')
open(dst,'w').write(s);print('zapisano',dst)
