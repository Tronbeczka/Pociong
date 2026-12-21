# Wersja 320: „Co nowego” – wersje 315, 317 i 319; przykłady poleceń: „Jak dojechać do Sky Tower?”, „Anuluj”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [319,'Mów naturalnie: „jak dojechać do …”, „chcę wrócić do domu”, „wyznacz trasę do …”'],
 [317,'„Zakończ trasę” głosem kończy prowadzenie, a ostrzeżenia o przejazdach działają dalej; „anuluj” – rezygnacja z polecenia'],
 [315,'Mikrofon: zrozumiałe komunikaty, gdy coś nie działa, i podgląd tego, co usłyszała aplikacja'],
""")
rep("""const VHELP=[['Jedź do domu','Jedź do pracy','Nawiguj do Sky Tower'],""","""const VHELP=[['Jedź do domu','Jedź do pracy','Jak dojechać do Sky Tower?'],""")
rep("""['Tryb nocny','Przybliż','Zakończ trasę']];""","""['Tryb nocny','Przybliż','Zakończ trasę','Anuluj']];""")
rep('<span id="ver">wersja 319<','<span id="ver">wersja 320<')
open(dst,'w').write(s);print('zapisano',dst)
