# Wersja 364: „Co nowego” i przykłady w pomocy głosowej – sama nazwa miejsca („Kraków”) i „znajdź …”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [363,'Powiedz „znajdź nocleg”, „znajdź restaurację” albo „szukaj bankomatu” – najbliższe takie miejsce'],
 [362,'Wystarczy powiedzieć nazwę miejsca, np. „Kraków” – aplikacja zapyta „Jechać do: Kraków?”, odpowiedz „tak”'],
""")
rep("const VHELP=[['Jedź do domu','Jedź do pracy','Jak dojechać do Sky Tower?']","const VHELP=[['Jedź do domu','Jedź do pracy','Jak dojechać do Sky Tower?','Kraków']")
rep("['Stacja paliw po drodze','Jedź do najbliższej stacji','Ładowarka','Najbliższy MOP']","['Stacja paliw po drodze','Jedź do najbliższej stacji','Ładowarka','Najbliższy MOP','Znajdź nocleg']")
rep('<span id="ver">wersja 363<','<span id="ver">wersja 364<')
open(dst,'w').write(s);print('zapisano',dst)
