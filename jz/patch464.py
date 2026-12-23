# Wersja 464: „Co nowego” – wpisy 461, 462, 463
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [458,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [463,'Lista przejazdów w planerze pokazuje, które przejazdy bywają zamknięte o tej porze (według Twoich wcześniejszych przejazdów)'],
 [462,'Na początku jazdy aplikacja powie też, przy którym przejeździe według rozkładu możliwe jest czekanie na pociąg'],
 [461,'Gdy wyjazd kilka minut później omija pociągi przy przejazdach, w planerze ustawisz tę godzinę wyjazdu jednym dotknięciem'],
 [458,""")
rep('<span id="ver">wersja 463<','<span id="ver">wersja 464<')
open(dst,'w').write(s);print('zapisano',dst)
