# Wersja 499: trasa wyznaczona od nowa w otwartym planerze (głosem „chcę być na 8:00”, „wyjazd o 7:30”, zamiana startu i celu, wybór godziny
# w „Porównaj godziny wyjazdu”) – to podgląd
# (jak po wyborze celu): zamknięcie planera ją porzuca; dotąd zostawała jak trasa w czasie jazdy (bez „Jedź”), a odpowiedź „wyjazd o …”
# mówiła „Nie udało się wyznaczyć trasy.”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
A="    if(!had){try{await planKeep()}catch(x){}}else{await new Promise(ok=>setTimeout(ok,0));try{await planRoute.cur}catch(x){}}"
assert s.count(A)==2
# arrV (pierwsze wystąpienie – w depV, drugie – w arrV): wynik wyznaczania (ok) – depV odpowiada według niego, nie według planPend
i=s.index(A)
s=s[:i]+"    let ok=false;if(!had){if(route){try{ok=await planKeep()}catch(x){}}else{const pr=planRoute();window.planPend=true;try{ok=await pr}catch(x){}}}else{await new Promise(r=>setTimeout(r,0));try{ok=await planRoute.cur}catch(x){}}   // 499: bez trasy – nowa trasa jako podgląd do „Jedź”; podgląd z wybranego startu zostaje podglądem"+s[i+len(A):]
rep(A,"    if(!had){if(route){try{await planKeep()}catch(x){}}else{const pr=planRoute();window.planPend=true;try{await pr}catch(x){}}}else{await new Promise(ok=>setTimeout(ok,0));try{await planRoute.cur}catch(x){}}   // 499: bez trasy – nowa trasa jako podgląd do „Jedź”; podgląd z wybranego startu zostaje podglądem")
rep("    if(!route||!window.planPend||!(route.len>0))return 'Nie udało się wyznaczyć trasy.';","    if(!ok||!route||!(route.len>0))return 'Nie udało się wyznaczyć trasy.';   // 499: według wyniku wyznaczania (w podglądzie z wybranego startu planPend zostaje false)")
rep("  if(F.from.pt&&F.to.pt)planKeep();\n};","  if(F.from.pt&&F.to.pt){if(route)planKeep();else{planRoute();window.planPend=true}}   // Wersja 499: bez trasy – nowa trasa jako podgląd (jak po wyborze celu)\n};")
rep("        try{moreSum()}catch(e){}planRoute()};   // Wersja 431",
    "        try{moreSum()}catch(e){}if(route)planKeep();else{planRoute();window.planPend=true}};   // Wersja 431; 499: podgląd zostaje podglądem (dotąd planRoute() kończył podgląd)")
rep('<span id="ver">wersja 498<','<span id="ver">wersja 499<')
open(dst,'w').write(s);print('zapisano',dst)
