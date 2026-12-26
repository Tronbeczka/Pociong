# Wersja 598: iPhone – przy każdej radzie „Blokada automatyczna → Nigdy” dopisek, że w trybie niskiego zużycia energii to ustawienie jest
# zablokowane na 30 s (Apple: w tym trybie Auto-Lock „defaults to 30 seconds”), więc na czas jazdy trzeba ten tryb wyłączyć – inaczej rada nie
# do wykonania, a ekran i tak zgaśnie po 30 s. Dotyczy: wskazówki przy starcie jazdy (568, 590), „Sprawdź telefon przed jazdą” (587, 590)
# i instrukcji dodania do ekranu głównego (594).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("Blokada automatyczna → Nigdy.","Blokada automatyczna → Nigdy. W trybie niskiego zużycia energii to ustawienie jest zablokowane na 30 s – na czas jazdy wyłącz ten tryb.",5)
rep('<span id="ver">wersja 597<','<span id="ver">wersja 598<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
