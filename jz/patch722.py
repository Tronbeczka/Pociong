# Wersja 722: „Co nowego” – wpisy 720–721
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [721,'Granica przekraczana promem – „Wjazd do Szwecji” na liście „Przed nami” i przypomnienie z limitami przed portem'],\n"
    " [720,'Grecja i Macedonia Północna – trasa do Grecji cała w obsługiwanych krajach; w Macedonii Północnej potrzebna Zielona Karta (przypomnienie przed granicą i wiersz w „Przepisach za granicą”)'],\n")
rep('<span id="ver">wersja 721<','<span id="ver">wersja 722<')
open(dst,'w').write(s);print('zapisano',dst)
