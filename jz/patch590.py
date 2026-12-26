# Wersja 590: iPhone z systemem starszym niż iOS 18.4 i aplikacja otwarta z ekranu głównego – blokada wygaszania ekranu (Screen Wake Lock)
# jest „przyznawana”, ale nie działa (błąd WebKit 254545, naprawiony w iOS 18.4), więc ekran gasł w czasie jazdy bez żadnej wskazówki.
# Teraz przy starcie jazdy – ta sama wskazówka co w przeglądarkach bez blokady (raz okno, potem krótki komunikat), z wyjaśnieniem
# i radą (aktualizacja systemu albo Blokada automatyczna → Nigdy); w „Sprawdź telefon przed jazdą” – ostrzeżenie w wierszu „Ekran”.
# W Safari (karta przeglądarki) i od iOS 18.4 – bez zmian.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  if(!navigator.wakeLock){if(user)wakeWarn();return false}\n",
    "  if(!navigator.wakeLock){if(user)wakeWarn();return false}\n"
    "  if(user&&wlBroken())wakeWarn();   /* Wersja 590: blokada „przyznana”, ale na tym iPhonie nie działa – wskazówka (prośba i tak idzie) */\n")
rep("function wakeWarn(){\n",
    "function wlBroken(){   /* Wersja 590: iPhone, iOS < 18.4, aplikacja z ekranu głównego – blokada wygaszania nie działa (WebKit 254545) */\n"
    "  try{if(!isIOS())return false;\n"
    "    const sa=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;if(!sa)return false;\n"
    "    const m=/OS (\\d+)_(\\d+)/.exec(navigator.userAgent||'');if(!m)return false;\n"
    "    return +m[1]<18||(+m[1]===18&&+m[2]<4)}catch(e){return false}\n"
    "}\n"
    "function wakeWarn(){\n")
rep("    t2='Ta przeglądarka nie potrafi sama utrzymać włączonego ekranu. Gdy ekran zgaśnie, GPS się zatrzyma i ostrzeżenia o pociągach nie dotrą. '\n      +(isIOS()?",
    "    t2=wlBroken()?'Na iPhonie z systemem starszym niż iOS 18.4 aplikacja otwarta z ekranu głównego nie potrafi utrzymać włączonego ekranu (błąd systemu, naprawiony w iOS 18.4). Gdy ekran zgaśnie, GPS się zatrzyma i ostrzeżenia o pociągach nie dotrą. Zaktualizuj system albo na czas jazdy ustaw: Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy.'   /* Wersja 590 */\n"
    "    :'Ta przeglądarka nie potrafi sama utrzymać włączonego ekranu. Gdy ekran zgaśnie, GPS się zatrzyma i ostrzeżenia o pociągach nie dotrą. '\n      +(isIOS()?")
rep("    if('wakeLock' in navigator)A('scr','phone','ok','Ekran','Nie zgaśnie w czasie jazdy – aplikacja utrzymuje go włączonym.');\n",
    "    if('wakeLock' in navigator&&wlBroken())A('scr','phone','warn','Ekran','Na iPhonie z systemem starszym niż iOS 18.4 aplikacja z ekranu głównego nie utrzyma włączonego ekranu (błąd systemu). Zaktualizuj system albo na czas jazdy ustaw: Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy.');   /* Wersja 590 */\n"
    "    else if('wakeLock' in navigator)A('scr','phone','ok','Ekran','Nie zgaśnie w czasie jazdy – aplikacja utrzymuje go włączonym.');\n")
rep('<span id="ver">wersja 589<','<span id="ver">wersja 590<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
