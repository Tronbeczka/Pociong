# Wersja 382: zasięg głosem – „ile paliwa zostało”, „jaki mam zasięg”, „czy starczy paliwa do celu”, „czy dojadę bez tankowania”, „stan baku”,
# „ile mam baterii” (auto elektryczne): zasięg i stan baku/baterii z ustawień paliwa w planerze, z trasą – czy wystarczy do celu, a gdy nie –
# gdzie zatankować/naładować po drodze. Bez wpisanego baku i spalania – podpowiedź, gdzie je wpisać. Dotąd „czy starczy paliwa” szukało
# najbliższej stacji, a „ile paliwa zostało” kończyło się „Nie rozumiem”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
RX=r"/((ile|jaki|jaka|jakie|sprawdź|sprawdz|podaj)\s+(\S+\s+){0,2}(paliw|benzyn|ropy|gazu|energii|baterii|prądu|pradu|zasięg|zasieg|bak)|^(zasięg|zasieg)$|(starczy|wystarczy|dojadę bez|dojade bez|dojedziemy bez|dojedziesz bez)\S*\s+(\S+\s+){0,2}(paliw|benzyn|energii|baterii|prądu|pradu|tankowa|ładowa|ladowa)|na ile (km|kilometrów|kilometrow)|stan (baku|paliwa|baterii|akumulatora))/"
rep(r"""    }else if(/(zmęczon|zmeczon|śpiąc""",r"""    }else if("""+RX+r""".test(t)&&!/(koszt|\bcen|telefon|komórk|komork)/.test(t)){reply(fuelVoice())   // Wersja 382: zasięg
    }else if(/(zmęczon|zmeczon|śpiąc""")
rep(r"""// ---- porównanie godzin wyjazdu ----""",r"""// Wersja 382: zasięg głosem – z ustawień paliwa w planerze (bak/bateria, spalanie/zużycie, stan); z trasą – czy wystarczy do celu i gdzie zatankować
function fuelVoice(){
  const ev=!!fuel.ev,a=fuelAdvice();
  if(!a)return 'Nie znam zasięgu. W planerze trasy, w „Więcej opcji”, wpisz '+(ev?'pojemność baterii i zużycie energii.':'pojemność baku i spalanie.');
  const r=Math.round(a.range),lv=Math.round(Math.max(0,Math.min(100,fuel.lvl)));
  let t='Zasięg około '+r+' '+(r===1?'kilometra':'kilometrów')+'. Stan '+(ev?'baterii':'baku')+': '+lv+' procent.';
  if(a.rem!=null){const rm=Math.max(1,Math.round(a.rem));
    if(a.short){t+=' '+(ev?'Energii':'Paliwa')+' może nie wystarczyć do celu – zostało '+rm+' '+kmhW(rm)+'.';
      if(a.best){const k=a.best.km;t+=' '+(ev?'Naładuj':'Zatankuj')+' po drodze: '+(a.best.name||(ev?'ładowarka':'stacja'))+', za '+(k<1?kmTxt(k).replace(' m',' metrów'):Math.round(k)+' '+kmhW(Math.round(k)))+'.'}}
    else t+=' Do celu '+rm+' '+kmhW(rm)+' – '+(ev?'energii':'paliwa')+' wystarczy.'}
  else if(r<40)t+=ev?' Proszę naładować samochód.':' Proszę zatankować.';
  return t;
}
// ---- porównanie godzin wyjazdu ----""")
rep('<span id="ver">wersja 381<','<span id="ver">wersja 382<')
open(dst,'w').write(s);print('zapisano',dst)
