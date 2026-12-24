# Wersja 483: „Co nowego” – wpisy 480–482
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [478,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [482,'W czasie jazdy „chcę być na 8:00” – odpowiedź, czy zdążymy i z jakim zapasem'],
 [481,'Wyjazd o zaplanowanej godzinie: podpowiedź, o której wyjechać (wcześniej albo później), żeby ominąć pociąg na przejeździe – przycisk ustawia tę godzinę'],
 [480,'Dokładniejsza prognoza pociągów na ruchliwych liniach i przy przejazdach daleko na trasie'],
 [478,""")
rep('<span id="ver">wersja 482<','<span id="ver">wersja 483<')
open(dst,'w').write(s);print('zapisano',dst)
