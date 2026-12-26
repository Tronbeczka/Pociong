# Wersja 599: telefon odmówił blokady wygaszania ekranu (Screen Wake Lock odrzucony przy widocznej aplikacji – np. przy włączonym oszczędzaniu
# baterii / trybie niskiego zużycia energii): przy starcie jazdy komunikat (raz na uruchomienie), że ekran może zgasnąć i co zrobić; w „Sprawdź
# telefon przed jazdą” – „Ekran” jako ostrzeżenie, dopóki kolejna prośba się nie powiedzie. Dotąd odmowa trafiała tylko do dziennika jazdy (568).
# W testach (przeglądarka bez ekranu zawsze odmawia) – tylko z flagą window.__wlDenyTest.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("let wlS=null,wlWarned=false;\n",
    "let wlS=null,wlWarned=false,wlDenied=0,wlDenySaid=false;   /* 599: chwila ostatniej odmowy blokady (0 – ostatnia prośba udana), komunikat już był */\n")
rep("  try{const S=await navigator.wakeLock.request('screen');wlS=S;\n",
    "  try{const S=await navigator.wakeLock.request('screen');wlS=S;wlDenied=0;\n")
rep("  catch(e){if(user)try{bbEv('ekran','blokada wygaszania odrzucona: '+((e&&e.name)||e))}catch(er){}return false}   // odmowa (rzadka) – jak dotąd bez okna\n",
    "  catch(e){if(user)try{bbEv('ekran','blokada wygaszania odrzucona: '+((e&&e.name)||e))}catch(er){}\n"
    "    if(!(navigator.webdriver&&!window.__wlDenyTest)&&document.visibilityState==='visible'){wlDenied=Date.now();if(user)wakeDenyNote()}   /* Wersja 599: odmowa przy widocznej aplikacji */\n"
    "    return false}\n")
rep("function wakeWarn(){\n",
    "function wakeDenyTxt(){   /* Wersja 599 */\n"
    "  return 'Telefon nie pozwolił aplikacji utrzymać włączonego ekranu – zwykle '+(isIOS()?'w trybie niskiego zużycia energii':'przy włączonym oszczędzaniu baterii')+'. Gdy ekran zgaśnie, GPS się zatrzyma i ostrzeżenia nie dotrą. Na czas jazdy wyłącz ten tryb albo ustaw dłuższe wygaszanie ekranu.';\n"
    "}\n"
    "function wakeDenyNote(){if(wlDenySaid||demo)return;wlDenySaid=true;try{note('Ekran może się wygasić w czasie jazdy',wakeDenyTxt())}catch(e){}}   /* Wersja 599: raz na uruchomienie */\n"
    "function wakeWarn(){\n")
rep("    else if('wakeLock' in navigator)A('scr','phone','ok','Ekran','Nie zgaśnie w czasie jazdy – aplikacja utrzymuje go włączonym.');\n",
    "    else if('wakeLock' in navigator&&wlDenied)A('scr','phone','warn','Ekran',wakeDenyTxt());   /* Wersja 599 */\n"
    "    else if('wakeLock' in navigator)A('scr','phone','ok','Ekran','Nie zgaśnie w czasie jazdy – aplikacja utrzymuje go włączonym.');\n")
rep('<span id="ver">wersja 598<','<span id="ver">wersja 599<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
