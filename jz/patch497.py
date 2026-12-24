# Wersja 497: jedna godzina przyjazdu w całej aplikacji – dolny pasek, „ile do celu”, „czy zdążymy” i ostrzeżenie o spóźnieniu liczą ją tak samo
# (zaokrąglona do minuty); dotąd pasek i „ile do celu” obcinały sekundy i mogły podać minutę wcześniej niż odpowiedź „czy zdążymy”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    const eta=new Date(b0+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});",
    "    const ea=new Date(Math.round((b0+routeRem(route,al)*1000)/60000)*60000),eta=ea.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});   // Wersja 497: zaokrąglona do minuty (jak „czy zdążymy”), dotąd obcięta")
rep("ev=new Date(b0+mv*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});",
    "ev=new Date(Math.round((b0+Math.max(0,routeT(route,va)-routeT(route,al))*1000)/60000)*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});   // 497")
rep("m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+dayPfx(new Date(b0+mins*60000))+eta+",
    "m.textContent=fmtMin(mins);sb.textContent=fmtD(rem)+' · przyjazd '+dayPfx(ea)+eta+")
rep("  return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd '+dayPfx(new Date(b0+mins*60000),1)+'o '+new Date(b0+mins*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.';",
    "  const ea=new Date(Math.round((b0+routeRem(route)*1000)/60000)*60000);   // Wersja 497: jak dolny pasek i „czy zdążymy”\n  return 'Do celu '+zw+' '+km+', około '+tt+'. Przyjazd '+dayPfx(ea,1)+'o '+ea.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.';")
rep('<span id="ver">wersja 496<','<span id="ver">wersja 497<')
open(dst,'w').write(s);print('zapisano',dst)
