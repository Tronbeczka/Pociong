# Wersja 372: „Wstecz” przy przesuniętej mapie, w widoku całej trasy albo w podglądzie manewru – powrót do widoku jazdy (jak przycisk powrotu),
# zamiast podpowiedzi o zamykaniu aplikacji
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    [()=>!!window.preview&&!window.browse,()=>$('closeNav').click()],""","""    [()=>!!window.preview&&!window.browse,()=>$('closeNav').click()],
    [()=>freeCam&&!window.preview&&!window.browse&&!demo&&!!vec&&!!last,()=>recenter()],   // Wersja 372: przesunięta mapa, cała trasa, podgląd manewru – z powrotem do jazdy""")
rep('<span id="ver">wersja 371<','<span id="ver">wersja 372<')
open(dst,'w').write(s);print('zapisano',dst)
