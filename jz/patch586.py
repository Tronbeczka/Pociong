# Wersja 586: „Co nowego” – wpisy 582–585
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [585,'Przy napisie o sygnale GPS przycisk „Spróbuj ponownie” w wyjaśnieniu uruchamia śledzenie pozycji od nowa'],\n"
    " [584,'Napis u góry odróżnia słaby sygnał GPS (pozycja bardzo niedokładna, np. między wysokimi budynkami) od całkowitego braku sygnału'],\n"
    " [583,'Bez sygnału GPS prędkościomierz jest przygaszony, a w trybie HUD widać napis „brak sygnału GPS”'],\n"
    " [582,'Zrozumiały powód braku danych o ruchu także wtedy, gdy serwer korków zwróci błędne dane'],\n")
rep('<span id="ver">wersja 585<','<span id="ver">wersja 586<')
open(dst,'w').write(s);print('zapisano',dst)
