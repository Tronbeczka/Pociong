# Wersja 514: pomoc głosowa – nowa grupa „Godzina wyjazdu i przyjazdu” (chcę być na…, o której wyjechać…, wyjazd o…, wyjazd teraz, kiedy
# najlepiej wyjechać, czy zdążymy, ile mamy zapasu) – dotąd te przykłady były rozrzucone po „Dokąd jechać”, „W czasie jazdy” i „Gdzie
# jestem i przejazdy” (pierwsza grupa urosła do 11 przykładów)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("'Otwórz planer','Chcę być na 8:00','O której wyjechać, żeby być na 8:00?','Wyjazd o 7:30'],['Jedziemy',",
    "'Otwórz planer'],['Chcę być na 8:00','O której wyjechać, żeby być na 8:00?','Wyjazd o 7:30','Wyjazd teraz','Kiedy najlepiej wyjechać?','Czy zdążymy?','Ile mamy zapasu?'],['Jedziemy',")
rep("'Ile do celu?','Czy zdążymy na 8:00?','Czy są korki?'","'Ile do celu?','Czy są korki?'")
rep("'Czy będę czekać na przejeździe?','Kiedy najlepiej wyjechać?'],","'Czy będę czekać na przejeździe?'],")
rep("const VHT=['Dokąd jechać','W czasie jazdy',","const VHT=['Dokąd jechać','Godzina wyjazdu i przyjazdu','W czasie jazdy',")
rep('<span id="ver">wersja 513<','<span id="ver">wersja 514<')
open(dst,'w').write(s);print('zapisano',dst)
