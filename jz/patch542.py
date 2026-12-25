# Wersja 542: „Co nowego” – wpis 541
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [541,'„Północ u góry”: mapa się nie obraca, auto pokazuje kierunek jazdy – dotknij kompasu, włącz w ustawieniach albo powiedz „północ u góry”'],\n")
rep('<span id="ver">wersja 541<','<span id="ver">wersja 542<')
open(dst,'w').write(s);print('zapisano',dst)
