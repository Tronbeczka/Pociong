# Wersja 398: „Co nowego” – „Jedź” wyszukuje wpisany adres (395), „jedź do … przez …” (397); w pomocy głosowej „Jedź do Opola przez Brzeg”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [397,'Powiedz „jedź do Opola przez Brzeg” – cel i przystanek w jednym poleceniu'],
 [395,'Wpisany adres nie musi być wybrany z podpowiedzi – „Jedź” sam go wyszuka'],
""")
rep("['Dodaj przystanek Sobótka','Przystanek na stacji','Pomiń przystanek']","['Dodaj przystanek Sobótka','Jedź do Opola przez Brzeg','Przystanek na stacji','Pomiń przystanek']")
rep('<span id="ver">wersja 397<','<span id="ver">wersja 398<')
open(dst,'w').write(s);print('zapisano',dst)
