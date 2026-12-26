# Wersja 601: jednorazowa propozycja „Sprawdź telefon przed jazdą” – przy drugim uruchomieniu aplikacji, gdy auto stoi, nie ma trasy i ekran jest
# wolny (jak propozycja dodania do ekranu głównego): komunikat z przyciskami „Sprawdź” (otwiera listę) i „Nie teraz”. Lista z 587 była dotąd
# tylko w ustawieniach i w wyjaśnieniu żółtego napisu – łatwo ją przeoczyć.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  const loop=()=>{if(window.pwaAskTry()||++k>24)return;setTimeout(loop,5000)};   // najwyżej ok. 2 min prób, potem przy następnym uruchomieniu\n  setTimeout(loop,20000);\n}\n",
    "  const loop=()=>{if(window.pwaAskTry()||++k>24)return;setTimeout(loop,5000)};   // najwyżej ok. 2 min prób, potem przy następnym uruchomieniu\n  setTimeout(loop,20000);\n}\n"
    "// ---- Wersja 601: propozycja „Sprawdź telefon przed jazdą” – raz, przy drugim uruchomieniu, gdy auto stoi i ekran jest wolny ----\n"
    "{\n"
    "  let k=0;\n"
    "  window.chkAskTry=()=>{   // true – pokazano albo nie ma czego proponować (koniec prób)\n"
    "    try{\n"
    "      if(LSget('chkAsk',0))return true;\n"
    "      let n=0;try{n=+localStorage.getItem('runs')||0}catch(e){}\n"
    "      if(n<2)return true;\n"
    "      if(navigator.webdriver&&!window.__chkAskTest)return true;   // testy – tylko z flagą\n"
    "      if(route||window.preview||window.browse||demo||uiBusy()||$('evToast').style.display==='block')return false;\n"
    "      const g=typeof gpsOk!=='undefined'&&gpsOk;if(g&&Date.now()-g.t<15000&&(g.speed||0)>3)return false;   // w czasie jazdy – później\n"
    "      LSput('chkAsk',Date.now());\n"
    "      evToast('✅ Sprawdź telefon przed jazdą','W jednym miejscu: czy działają lokalizacja, ekran, rozkład jazdy, internet i alarm – i co poprawić.',[['Sprawdź',()=>{chkPhone()}],['Nie teraz',()=>{}]],15000);\n"
    "      return true;\n"
    "    }catch(e){return true}\n"
    "  };\n"
    "  const loop=()=>{if(window.chkAskTry()||++k>24)return;setTimeout(loop,5000)};\n"
    "  setTimeout(loop,45000);   // po propozycji ekranu głównego (od 20 s) i podpowiedzi (30 s)\n"
    "}\n")
rep("const NOX=/^(ownTok|ownFail|errlog|lastpos|resume|tilePrune|seenVer|verAsk|pwaAsk)$/;","const NOX=/^(ownTok|ownFail|errlog|lastpos|resume|tilePrune|seenVer|verAsk|pwaAsk|chkAsk)$/;")   # 601: stan propozycji – poza kopią danych (jak pwaAsk)
rep('<span id="ver">wersja 600<','<span id="ver">wersja 601<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
