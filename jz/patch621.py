# Wersja 621: „Co nowego” – wpisy 619–620
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [620,'Dotknięcie napisu strefy czystego transportu na mapie pokazuje informację o strefie i link do zasad miasta'],\n"
    " [619,'Przypomnienie przed wjazdem do strefy czystego transportu – raz dziennie; można je wyłączyć w ustawieniach (Jazda i bateria)'],\n")
rep('<span id="ver">wersja 620<','<span id="ver">wersja 621<')
open(dst,'w').write(s);print('zapisano',dst)
