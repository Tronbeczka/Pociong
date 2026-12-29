# Wersja 674: „Co nowego” – wpisy 672–673
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [673,'Podgląd miejsca poziomo przy największym interfejsie: godziny otwarcia jako ikonka zegara obok „Prowadź tutaj” (dotąd nie było ich widać)'],\n"
    " [672,'„W pobliżu”: gdy w okolicy nie ma apteki albo stacji paliw – „Brak aptek w promieniu 3 km” i od razu „Szukaj dalej”'],\n")
rep('<span id="ver">wersja 673<','<span id="ver">wersja 674<')
open(dst,'w').write(s);print('zapisano',dst)
