# Wersja 594: iPhone z systemem starszym niż iOS 18.4 – aplikacja nie zachęca do dodania na ekran główny (tam ekran może gasnąć w czasie jazdy,
# błąd systemu z 590): bez propozycji przy trzecim uruchomieniu; instrukcja „Dodaj do ekranu głównego” mówi o tym i podpowiada Safari albo
# Blokadę automatyczną → Nigdy; w „Sprawdź telefon przed jazdą” wiersz „Ekran główny” radzi zostać w Safari (bez „Jak dodać?”).
# Wspólne rozpoznanie wersji (iosOld) dla 590 i 594. Od iOS 18.4, na Androidzie i w komputerze – bez zmian.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("function wlBroken(){   /* Wersja 590: iPhone, iOS < 18.4, aplikacja z ekranu głównego – blokada wygaszania nie działa (WebKit 254545) */\n"
    "  try{if(!isIOS())return false;\n"
    "    const sa=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;if(!sa)return false;\n"
    "    const m=/OS (\\d+)_(\\d+)/.exec(navigator.userAgent||'');if(!m)return false;\n"
    "    return +m[1]<18||(+m[1]===18&&+m[2]<4)}catch(e){return false}\n"
    "}\n",
    "function iosOld(){   /* Wersja 594: iPhone/iPad z systemem starszym niż iOS 18.4 (wersja z „OS x_y” w opisie przeglądarki; bez niej – nie wiadomo) */\n"
    "  try{if(!isIOS())return false;const m=/OS (\\d+)_(\\d+)/.exec(navigator.userAgent||'');if(!m)return false;\n"
    "    return +m[1]<18||(+m[1]===18&&+m[2]<4)}catch(e){return false}\n"
    "}\n"
    "function wlBroken(){   /* Wersja 590: iPhone, iOS < 18.4, aplikacja z ekranu głównego – blokada wygaszania nie działa (WebKit 254545) */\n"
    "  try{if(!iosOld())return false;\n"
    "    return (window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true}catch(e){return false}\n"
    "}\n")
rep("      if(pwaStandalone()||LSget('pwaAsk',0)||n<3)return true;\n",
    "      if(pwaStandalone()||LSget('pwaAsk',0)||n<3)return true;\n"
    "      try{if(iosOld())return true}catch(e){}   // Wersja 594: iOS < 18.4 – z ekranu głównego ekran może gasnąć w czasie jazdy (590), więc bez zachęty\n")
rep("    'W Safari dotknij „Udostępnij” (kwadrat ze strzałką w górę), przewiń w dół i wybierz „Do ekranu początkowego”, potem „Dodaj”.':\n",
    "    'W Safari dotknij „Udostępnij” (kwadrat ze strzałką w górę), przewiń w dół i wybierz „Do ekranu początkowego”, potem „Dodaj”.'+((()=>{try{return iosOld()}catch(e){return false}})()?'\\n\\nUwaga: na iPhonie z systemem starszym niż iOS 18.4 w aplikacji uruchomionej z ekranu głównego ekran może gasnąć w czasie jazdy (błąd systemu, naprawiony w iOS 18.4). Na tym telefonie lepiej korzystać z aplikacji w Safari albo na czas jazdy ustawić: Ustawienia → Ekran i jasność → Blokada automatyczna → Nigdy.':''):   /* Wersja 594 */\n")
rep("    else A('pwa','home','info','Ekran główny','Dodaj aplikację do ekranu głównego – pełny ekran i szybszy start.',$('pwaInst')?['Jak dodać?',()=>$('pwaInst').click()]:null);\n",
    "    else if(iosOld())A('pwa','home','info','Ekran główny','Na tym iPhonie (system starszy niż iOS 18.4) lepiej zostać w Safari – w aplikacji z ekranu głównego ekran może gasnąć w czasie jazdy.');   /* Wersja 594 */\n"
    "    else A('pwa','home','info','Ekran główny','Dodaj aplikację do ekranu głównego – pełny ekran i szybszy start.',$('pwaInst')?['Jak dodać?',()=>$('pwaInst').click()]:null);\n")
rep('<span id="ver">wersja 593<','<span id="ver">wersja 594<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
