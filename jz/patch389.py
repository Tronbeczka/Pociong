# Wersja 389: „Co nowego” – ostatnie cele w wyszukiwarce (385), ulubione w poleceniach głosowych (386), własne miejsca w podpowiedziach (387),
# ulubione i ostatnie cele głosem (388); w pomocy głosowej przykłady „Jedź do ostatniego celu”, „Pokaż ulubione”, „Dodaj do ulubionych”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [388,'Powiedz „pokaż ulubione”, „dodaj do ulubionych” albo „jedź do ostatniego celu”'],
 [387,'Wpisując adres, od razu widzisz pasujące własne miejsca: Dom, Pracę, ulubione i ostatnie cele – także bez internetu'],
 [386,'Powiedz „jedź do” i nazwę ulubionego miejsca, np. „jedź do działki” – aplikacja zna nazwy z Twoich ulubionych'],
 [385,'Wyszukiwarka pokazuje ostatnie cele pod ulubionymi – dotknij, żeby tam pojechać, ✕ usuwa cel z listy'],
""")
rep("const VHELP=[['Jedź do domu','Jedź do pracy','Jak dojechać do Sky Tower?','Kraków']","const VHELP=[['Jedź do domu','Jedź do pracy','Jak dojechać do Sky Tower?','Kraków','Jedź do ostatniego celu','Pokaż ulubione','Dodaj do ulubionych']")
rep('<span id="ver">wersja 388<','<span id="ver">wersja 389<')
open(dst,'w').write(s);print('zapisano',dst)
