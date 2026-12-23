# Wersja 467: „Co nowego” – wpisy 465, 466
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [463,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [466,'Głosem w planerze: „kiedy najlepiej wyjechać?” – czy według rozkładu na przejazdach może być pociąg i czy późniejszy wyjazd go omija'],
 [465,'Lista „Przed nami” pokazuje, które przejazdy bywają zamknięte o tej porze (według Twoich wcześniejszych przejazdów)'],
 [463,""")
rep('<span id="ver">wersja 466<','<span id="ver">wersja 467<')
open(dst,'w').write(s);print('zapisano',dst)
