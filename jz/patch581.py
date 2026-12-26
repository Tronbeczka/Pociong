# Wersja 581: „Co nowego” – wpisy 579–580
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [580,'Przy utracie sygnału GPS auto na mapie robi się szare – od razu widać, że jego pozycja jest szacowana'],\n"
    " [579,'Gdy po powrocie do aplikacji GPS milczy przez 10 s, śledzenie pozycji uruchamia się od nowa – auto nie zostaje w miejscu'],\n")
rep('<span id="ver">wersja 580<','<span id="ver">wersja 581<')
open(dst,'w').write(s);print('zapisano',dst)
