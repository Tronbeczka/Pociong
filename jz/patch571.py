# Wersja 571: „Co nowego” – wpis 570
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [570,'GPS rusza od razu, nawet gdy przeglądarka zwleka z odpowiedzią o blokadę wygaszania ekranu; tryb HUD korzysta z tej samej blokady co jazda'],\n")
rep('<span id="ver">wersja 570<','<span id="ver">wersja 571<')
open(dst,'w').write(s);print('zapisano',dst)
