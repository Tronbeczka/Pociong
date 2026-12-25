# Wersja 548: „Co nowego” – wpisy 543–546
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [546,'Głosem: „co to za miejscowość?”, „radar opadów”, „ruch na drodze”, „pokaż parkingi”'],\n"
    " [545,'Powiedz samo „policja”, „wypadek”, „mgła” – aplikacja zapyta, czy to zgłosić; „112” – gdzie jesteśmy i numer alarmowy'],\n"
    " [544,'Głosem: „ile do przystanku?”, „kiedy dojedziemy do przystanku?”'],\n"
    " [543,'„Co nowego”: dotknij „…i więcej”, aby zobaczyć wszystkie nowości'],\n")
rep('<span id="ver">wersja 547<','<span id="ver">wersja 548<')
open(dst,'w').write(s);print('zapisano',dst)
