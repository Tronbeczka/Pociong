# Wersja 524: głos – „stop”, „przestań”, „wystarczy”, „dość”, „cicho” przerywają bieżący komunikat (bez wyciszania i bez odpowiedzi; dotąd
# „Nie rozumiem” albo szukanie miejsca o takiej nazwie); „włącz dźwięk” – jak „włącz głos” (dotąd „Nie rozumiem”); „pokaż mapę”, „wróć do
# mapy”, „mapa” poza planerem – zamyka otwarte okna (ustawienia, listy, tablice), aż widać mapę
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("    else if(/(wycisz|bez głosu|cisza|milcz|nie mów|nie mow|(wyłącz|wylacz) (głos|glos|dźwięk|dzwiek|komunikat|mow|mów))/.test(t)){",
    """    else if(/^(?:stop|przestań|przestan|wystarczy|starczy|dość|dosc|cicho)$/.test(t)){try{vCancel()}catch(e){}try{clipAudio.pause()}catch(e){}   // Wersja 524: przerwij bieżący komunikat i nagranie (bez wyciszania)
    }else if(/^(?:pokaż|pokaz|wróć do|wroc do|powrót do|powrot do)\\s+(?:mapy|mapę|mape)$|^mapa$/.test(t)){   // 524: zamknij okna nad mapą (jak „Wstecz”), bez wychodzenia z podglądu i przesuniętej mapy
      const sh=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'},op=id=>{const e=$(id);return !!e&&e.classList.contains('open')},
        ov=()=>sh('hud')||op('dlg')||op('achv')||op('settings')||sh('stepList')||sh('repSheet')||sh('srchBox')||sh('histbox')||sh('xBoard')||op('qs')||sh('pick')||op('menu');
      let n=0;for(let i=0;i<8&&ov();i++){let r=false;try{r=window.backClose&&window.backClose()}catch(e){}if(!r)break;n++}
      reply(n?'Pokazuję mapę.':'Mapa jest na ekranie.')}
    else if(/(wycisz|bez głosu|cisza|milcz|nie mów|nie mow|(wyłącz|wylacz) (głos|glos|dźwięk|dzwiek|komunikat|mow|mów))/.test(t)){""")
rep("    else if(/(włącz głos|odcisz|mów|włącz komunikaty|wlacz komunikaty|włącz nawigacj|wlacz nawigacj)/.test(t)){",
    "    else if(/(włącz głos|odcisz|mów|włącz komunikaty|wlacz komunikaty|włącz nawigacj|wlacz nawigacj|(?:włącz|wlacz) (?:dźwięk|dzwiek))/.test(t)){   // 524: także „włącz dźwięk”\n     ")
rep('<span id="ver">wersja 523<','<span id="ver">wersja 524<')
open(dst,'w').write(s);print('zapisano',dst)
