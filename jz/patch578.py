# Wersja 578: „Co nowego” – wpisy 574–577
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [577,'Krótszy napis u góry, gdy brakuje danych o ruchu (bez powtórzenia o korkach), i wyjaśnienie napisu o nieaktualnych korkach'],\n"
    " [576,'Gdy przeglądarka nie pozwala zapisywać danych (np. blokuje pliki cookie), okno „Zanim ruszysz” wyjaśnia, dlaczego ustawienia się nie zapamiętują i co zmienić'],\n"
    " [575,'Utrata sygnału GPS w czasie jazdy (np. w tunelu) widoczna u góry ekranu: „brak sygnału GPS – pozycja szacowana”, a potem jak długo trwa przerwa'],\n"
    " [574,'Gdy serwer zwróci błędne dane, wyszukiwarka, planer i rozkład jazdy pokazują zrozumiały komunikat zamiast technicznego błędu po angielsku, a uszkodzony plik rozkładu pobiera się ponownie sam'],\n")
rep('<span id="ver">wersja 577<','<span id="ver">wersja 578<')
open(dst,'w').write(s);print('zapisano',dst)
