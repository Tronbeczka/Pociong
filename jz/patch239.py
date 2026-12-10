# Wersja 239: iPhone w poziomie – przyciski i napisy nie wchodzą pod wcięcie ekranu (Dynamic Island / „notch”), zaokrąglone rogi i pasek „home”.
# Strona ma viewport-fit=cover, więc w poziomie zajmuje cały ekran, a iPhone podaje bezpieczne marginesy (env(safe-area-inset-*)): po bokach ok. 47–62 px,
# na dole ok. 21 px. Dotąd w poziomie uwzględniał je tylko komunikat – lupa, mikrofon, plan trasy, prędkość, ograniczenie, ustawienia, zgłoszenia, dźwięk,
# przybliżanie, 3D, dolny pasek, strzałka manewru, panel przejazdu i zgłoszeń, wyszukiwarka, nagłówek ustawień i tryb HUD leżały przy samej krawędzi
# (część pod wcięciem albo w zaokrąglonym rogu), a dolny pasek na pasku „home”.
# Teraz w poziomie: pływające przyciski i karty odsuwają się od krawędzi o margines iPhone’a; paski przy krawędzi (strzałka manewru, panele, wyszukiwarka,
# nagłówek ustawień) zostają przy krawędzi, a ich treść jest odsunięta; dolny pasek i prawa kolumna przycisków są nad paskiem „home”.
# Na telefonach bez wcięcia (i w pionie po bokach) marginesy są zerowe – układ bez zmian.
# Przy okazji: panel „Zgłoś zdarzenie” w poziomie był wyższy niż ekran – „Anuluj” leżał poza ekranem i nie dało się go przewinąć; teraz jest ciaśniejszy i przewijany.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 232 ===== */","""/* Wersja 239: iPhone w poziomie – bezpieczne marginesy (wcięcie ekranu, zaokrąglone rogi, pasek „home”); bez wcięcia wartości są zerowe */
@media (orientation:landscape){
  #lfab,#speed,#lim,#limn,#jp,#nextStrip,#bar{margin-left:env(safe-area-inset-left,0px)}
  #rfab,#setfab,#repfab,#sndfab,#compass,#attr{margin-right:env(safe-area-inset-right,0px)}
  #tcard,#histbox{margin-left:env(safe-area-inset-left,0px);margin-right:env(safe-area-inset-right,0px)}
  #xBoard,#repSheet{padding-right:calc(16px + env(safe-area-inset-right,0px))}
  #srchBox{padding-left:calc(14px + env(safe-area-inset-left,0px));padding-right:calc(14px + env(safe-area-inset-right,0px))}
  #settings .sHead,#achv .sHead{padding-left:calc(12px + env(safe-area-inset-left,0px));padding-right:calc(12px + env(safe-area-inset-right,0px))}
  #settings .sBody,#achv .sBody{padding-left:calc(14px + env(safe-area-inset-left,0px));padding-right:calc(14px + env(safe-area-inset-right,0px))}
  #hudCtl{left:calc(12px + env(safe-area-inset-left,0px));right:calc(12px + env(safe-area-inset-right,0px))}
}
@media (orientation:landscape) and (max-height:540px){
  #bl{width:calc(84px + env(safe-area-inset-left,0px));padding-left:calc(4px + env(safe-area-inset-left,0px))}
  #strip,body.night #strip{padding-left:calc(10px + env(safe-area-inset-left,0px))}
  #bar,#rfab,#attr{margin-bottom:env(safe-area-inset-bottom,0px)}
  #evToast{margin-left:env(safe-area-inset-left,0px)}
  /* panel zgłoszeń w poziomie był wyższy niż ekran: „Anuluj” i część „Problem w aplikacji” poza ekranem, bez przewijania – teraz ciaśniej i z przewijaniem */
  #repSheet{overflow-y:auto;overscroll-behavior:contain}
  #repGrid button{padding-top:7px;padding-bottom:7px}
  #repBug{padding-top:10px;padding-bottom:10px}
  #repCancel{padding-top:10px;padding-bottom:10px}
}
/* ===== END Wersja 232 ===== */""")
rep('<span id="ver">wersja 238<','<span id="ver">wersja 239<')
open(dst,'w').write(s);print('zapisano',dst)
