# Wersja 725: „Co nowego” – wpisy 723–724
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [724,'Karta trasy w planerze: znaczek „Zielona Karta”, gdy trasa prowadzi przez Macedonię Północną albo Albanię'],\n"
    " [723,'Czarnogóra i Albania – wycieczka z Chorwacji do Kotoru i trasa do Albanii w obsługiwanych krajach; w Albanii potrzebna Zielona Karta, w Czarnogórze wystarczy polskie OC'],\n")
rep('<span id="ver">wersja 724<','<span id="ver">wersja 725<')
open(dst,'w').write(s);print('zapisano',dst)
