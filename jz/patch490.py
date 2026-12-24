# Wersja 490: głos – „o której wyjechać, żeby być na 8:00”, „kiedy wyjechać, żeby zdążyć na 8”, „o której muszę wyjechać, żeby być na miejscu
# o 9:30” (dotąd prognoza pociągów bez tej godziny albo „Nie rozumiem”) – jak „chcę być na 8:00”; przykład w pomocy głosowej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(r"||t.match(/^czy(?:\s+jutro)?\s+(?:zdążę|",
    r"||t.match(/(?:^|\s)(?:żeby|zeby|aby|by)\s+(?:być|byc|dojechać|dojechac|dotrzeć|dotrzec|zdążyć|zdazyc)(?:\s+jutro)?(?:\s+na\s+miejscu|\s+tam|\s+u\s+celu)?(?:\s+jutro)?\s+(?:na|o|przed)\s+(?:godzinę\s+|godzine\s+|godz\s+)?(\d{1,2})(?:[:.\s](\d{2}))?(?:\s|$)/)||t.match(/^czy(?:\s+jutro)?\s+(?:zdążę|")
rep("'Otwórz planer','Chcę być na 8:00'],","'Otwórz planer','Chcę być na 8:00','O której wyjechać, żeby być na 8:00?'],")
rep('<span id="ver">wersja 489<','<span id="ver">wersja 490<')
open(dst,'w').write(s);print('zapisano',dst)
