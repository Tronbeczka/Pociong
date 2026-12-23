# Wersja 452: „Co nowego” – głos „jakie przejazdy na trasie” (449), przełącznik zapowiedzi (450), kopia danych z przejazdami (451)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [451,'Kopia danych obejmuje też zapisane przejazdy i przejechane ulice'],
 [450,'Zapowiedź przejazdów na początku jazdy wyłączysz w ustawieniach („Głos i dźwięk”)'],
 [449,'Głosem: „jakie przejazdy na trasie” – trzy najbliższe, z odległością i rodzajem zabezpieczenia'],
""")
rep('<span id="ver">wersja 451<','<span id="ver">wersja 452<')
open(dst,'w').write(s);print('zapisano',dst)
