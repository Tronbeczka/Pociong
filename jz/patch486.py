# Wersja 486: głos – pytania „czy zdążymy na 8:00”, „czy zdążę na 7 30”, „czy będziemy na miejscu przed 9”, „czy dojedziemy do 9:15”
# (dotąd „Nie rozumiem”) – ta sama odpowiedź co „chcę być na 8:00”: w jeździe czy zdążymy, w planerze o której wyjechać; przykład w pomocy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(r"||t.match(/^przyjazd\s+(?:na|o)",
    r"||t.match(/^czy\s+(?:zdążę|zdąże|zdaze|zdążymy|zdazymy|zdąrzymy|dojadę|dojade|dojedziemy|dotrę|dotre|dotrzemy|będę|bede|będziemy|bedziemy)(?:\s+na\s+miejscu|\s+na\s+miejsce|\s+tam|\s+do\s+celu|\s+u\s+celu)?\s+(?:na|o|przed|do)\s+(?:godzinę\s+|godzine\s+|godz\s+)?(\d{1,2})(?:[:.\s](\d{2}))?(?:\s|$)/)||t.match(/^przyjazd\s+(?:na|o)")
rep("'Ile do celu?','Czy są korki?'","'Ile do celu?','Czy zdążymy na 8:00?','Czy są korki?'")
rep('<span id="ver">wersja 485<','<span id="ver">wersja 486<')
open(dst,'w').write(s);print('zapisano',dst)
