# Wersja 607: „Zanim ruszysz” na iPhonie – punkt „Wyłącz tryb cichy.” (tryb cichy wycisza też ostrzeżenia aplikacji); na innych telefonach bez zmian
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<li data-ic="phone"><div><b>Trzymaj ekran włączony.</b> Gdy telefon się wygasi, przeglądarka wstrzyma GPS i ostrzeżenia nie dojdą.</div></li>\n',
    '<li data-ic="phone"><div><b>Trzymaj ekran włączony.</b> Gdy telefon się wygasi, przeglądarka wstrzyma GPS i ostrzeżenia nie dojdą.</div></li>\n'
    '<li data-ic="volume" id="introSnd" hidden><div><b>Wyłącz tryb cichy.</b> Na iPhonie tryb cichy (przełącznik z boku albo przycisk czynności) wycisza też ostrzeżenia tej aplikacji.</div></li>\n')
rep("   window.lsBlocked=!ok;if(!ok)$('introLs').hidden=false}\n",
    "   window.lsBlocked=!ok;if(!ok)$('introLs').hidden=false}\n"
    "  try{if(isIOS())$('introSnd').hidden=false}catch(e){}   /* Wersja 607: iPhone – tryb cichy wycisza ostrzeżenia */\n")
rep("/* ===== END Wersja 576 ===== */",
    "/* ===== END Wersja 576 ===== */\n/* ===== Wersja 607: punkt „Wyłącz tryb cichy” tylko na iPhonie ===== */\n#intro li[hidden]{display:none!important}\n/* ===== END Wersja 607 ===== */")
rep('<span id="ver">wersja 606<','<span id="ver">wersja 607<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
