# Wersja 551: „Co nowego” – wpisy 549 i 550
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [550,'Godziny słowami: „chcę być na ósmą”, „wyjazd o wpół do ósmej”, „na ósmą wieczorem”'],\n"
    " [549,'Głosem: „gdzie jest policja?”, „jedź na policję” – najbliższy komisariat'],\n")
rep('<span id="ver">wersja 550<','<span id="ver">wersja 551<')
open(dst,'w').write(s);print('zapisano',dst)
