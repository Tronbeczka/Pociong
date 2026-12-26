# Wersja 602: „Sprawdź telefon przed jazdą” – „Internet”: telefon zgłasza połączenie, ale nic się nie pobiera (mapa i dane o pociągach albo
# przejazdach) – ostrzeżenie z radą: zasięg i zgoda przeglądarki na dane komórkowe (iPhone: Ustawienia → Sieć komórkowa → Safari). Dotąd
# wiersz patrzył tylko na navigator.onLine i mówił „Jest połączenie.”, choć np. Safari miało wyłączone dane komórkowe.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  try{if(netOff())A('net','signal','bad','Internet','Brak połączenia – działa tylko to, co jest zapisane w telefonie (bez opóźnień pociągów i korków).');else A('net','signal','ok','Internet','Jest połączenie.')}catch(e){}\n",
    "  try{if(netOff())A('net','signal','bad','Internet','Brak połączenia – działa tylko to, co jest zapisane w telefonie (bez opóźnień pociągów i korków).');\n"
    "    else if(vecErr&&(LV.fails>=2||ttFails>=2||(xErr&&now-xErr<180000)))A('net','signal','warn','Internet','Telefon zgłasza połączenie, ale dane się nie pobierają (mapa, pociągi, przejazdy). Sprawdź zasięg'+(isIOS()?' i czy Safari może korzystać z danych komórkowych (Ustawienia → Sieć komórkowa → Safari).':' i czy przeglądarka może korzystać z danych mobilnych (ustawienia telefonu → aplikacje → przeglądarka).'));   /* Wersja 602 */\n"
    "    else A('net','signal','ok','Internet','Jest połączenie.')}catch(e){}\n")
rep('<span id="ver">wersja 601<','<span id="ver">wersja 602<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
