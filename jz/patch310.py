# Wersja 310: polecenia głosowe – poprawki i nowe zwroty
# - „prowadź do auta” szukało dotąd miejsca o nazwie „auta” (ogólne „jedź do …” było sprawdzane wcześniej) – teraz pokazuje zaparkowane auto;
#   także „gdzie jest moje auto / mój samochód”, „gdzie zaparkowałem / zaparkowałam”; w czasie jazdy tylko odległość do auta
#   (dotąd „znajdź auto” w czasie jazdy otwierało podgląd miejsca, który kończy trasę)
# - „gdzie zaparkować” pokazywało zaparkowane auto – teraz szuka parkingu: z trasą najbliższy parking przy celu (podpowiedź z „Prowadź”), bez trasy – w pobliżu;
#   także „znajdź parking”, „parking przy celu”, „najbliższy parking”
# - „jedź do najbliższej stacji paliw / ładowarki / parkingu / MOP-u” – od razu: z trasą przystanek po drodze (parking – prowadzenie na parking przy celu),
#   bez trasy – trasa do najbliższego miejsca (dotąd szukało w wyszukiwarce adresu „najbliższej stacji paliw”)
# - „pokaż całą trasę”, „przegląd trasy” – widok całej trasy; „wróć do jazdy” – widok za autem
# - „o której dojadę”, „kiedy będę na miejscu”, „ile czasu” – czas dojazdu (dotąd tylko „ile do celu”, „kiedy dojadę”, „jak daleko”, „ile jeszcze”)
# - „zawieź mnie do …”, „jedź na lotnisko” – jak „jedź do …”
# - tryb nocny / dzienny tylko na wyraźne polecenie: dotąd „noc” w dowolnym miejscu („znajdź nocleg”, „dobranoc”) włączało tryb nocny,
#   a „dzień dobry” – tryb dzienny
# - odpowiedź bez nazwy miejsca: „Najbliższa stacja paliw jest 900 metrów stąd.” (dotąd „Najbliższa stacja paliw: Stacja paliw, …”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)

# --- zaparkowane auto i „jedź do najbliższej stacji” przed ogólnym „jedź do …”
rep("""    }else if((m=t.match(/^(?:jedź|jedz|prowadź|nawiguj)\\s+do\\s+(.+)/))){""",
"""    }else if(/^(?:jedź|jedz|prowadź|prowadz|nawiguj|zaprowadź|zaprowadz)\\s+(?:mnie\\s+)?do\\s+(?:mojego\\s+|zaparkowanego\\s+)?(?:auta|samochodu)$|gdzie\\s+(?:jest\\s+|stoi\\s+)?(?:moje\\s+|mój\\s+|moj\\s+)?(?:auto|samochód|samochod)\\b|gdzie\\s+zaparkował|gdzie\\s+zaparkowal|znajdź\\s+(?:moje\\s+|mój\\s+)?(?:auto|samochód)|znajdz\\s+(?:moje\\s+|moj\\s+)?(?:auto|samochod)/.test(t)){   // Wersja 310: zaparkowane auto („prowadź do auta” szukało dotąd miejsca o nazwie „auta”)
      const P=LSget('park',null),p=last;if(!P){reply('Brak zapisanego miejsca parkowania. Po zaparkowaniu powiedz „zapamiętaj parking”.')}
      else if(route&&!window.preview){reply(p?'Zaparkowane auto jest '+sayDist(dist(p.lat,p.lon,P.lat,P.lon))+' stąd.':'Zaparkowane auto pokażę po zakończeniu trasy.')}   // w czasie jazdy tylko odległość: podgląd miejsca kończy trasę
      else{reply('Pokazuję zaparkowane auto');enterBrowse({title:'Zaparkowane auto',sub:'',label:'Zaparkowane auto',lat:P.lat,lon:P.lon})}
    }else if((m=t.match(/^(?:jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zaprowadź|zaprowadz)\\s+(?:mnie\\s+)?(?:do|na)\\s+(?:(?:najbliższ|najblizsz|jakiejś|jakiejs|jakiegoś|jakiegos|jakiś|jakis)\\S*\\s+)?(stacj\\S*(?:\\s+(?:paliw|benzynow\\S*|ładowania|ladowania))?|cpn|ładowark\\S*|ladowark\\S*|parking\\S*|mop\\S*)$/))){   // Wersja 310: „jedź do najbliższej stacji paliw” – od razu (dotąd adres „najbliższej stacji paliw” w wyszukiwarce)
      reply(await pdGoVoice(/(ładow|ladow)/.test(m[1])?'charge':/^parking/.test(m[1])?'parking':/^mop/.test(m[1])?'mop':'fuel'))
    }else if((m=t.match(/^(?:jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zaprowadź|zaprowadz)\\s+(?:mnie\\s+)?(?:do|na)\\s+(.+)/))){   // Wersja 310: także „zawieź mnie do …”, „jedź na lotnisko\"""")
# dotychczasowa gałąź zaparkowanego auta → szukanie parkingu (po „zapamiętaj parking”)
rep("""    }else if(/(gdzie zaparkowa|prowadź do auta|prowadz do auta|znajdź auto|znajdz auto)/.test(t)){
      const P=LSget('park',null);if(!P){reply('Brak zapisanego miejsca parkowania')}else{reply('Pokazuję zaparkowane auto');enterBrowse({title:'Zaparkowane auto',sub:'',label:'Zaparkowane auto',lat:P.lat,lon:P.lon})}
    }else if(/(zapamiętaj parking|zapamietaj parking|zaparkowałem|zaparkowalem|zaparkowałam|zaparkowalam)/.test(t)){saveParking();reply('Zapisano miejsce parkowania')
""","""    }else if(/(zapamiętaj parking|zapamietaj parking|zaparkowałem|zaparkowalem|zaparkowałam|zaparkowalam)/.test(t)){saveParking();reply('Zapisano miejsce parkowania')
    }else if(/(zaparkowa[cć]|znajdź parking|znajdz parking|szukaj parking|parking\\S* (przy|koło|kolo|obok|blisko) cel|jakiś parking|jakis parking|najbliższy parking|najblizszy parking|parking\\S* w pobliżu|parking\\S* w poblizu|^parking$|^parkingi$)/.test(t)){   // Wersja 310: parking przy celu, bez trasy – w pobliżu (dotąd „gdzie zaparkować” pokazywało zaparkowane auto)
      reply(await pdVoice('parking'))
""")
# czas dojazdu – więcej zwrotów
rep("""    }else if(/(ile do celu|jak daleko|kiedy dojad|ile jeszcze)/.test(t)){reply(etaText()||'Nie ma wyznaczonej trasy')""",
"""    }else if(/(ile do celu|jak daleko|kiedy dojad|ile jeszcze|ile czasu|czas dojazdu|kiedy (będę|bede|będziemy|bedziemy|dotrę|dotre|dotrzemy)|o (której|ktorej) (dojad|będę|bede|będziemy|bedziemy|dotrę|dotre|dotrzemy))/.test(t)&&!/(pociąg|pociag)/.test(t)){reply(etaText()||'Nie ma wyznaczonej trasy')   // Wersja 310: także „o której dojadę”, „kiedy będę na miejscu\"""")
# tryb nocny / dzienny tylko na wyraźne polecenie
rep("""    else if(/(tryb nocny|włącz noc|noc)/.test(t)){if(!night)$('night').click();reply('Tryb nocny')}
    else if(/(tryb dzienny|dzień|dzien)/.test(t)){if(night)$('night').click();reply('Tryb dzienny')}""",
"""    else if(/(tryb\\S* nocn|nocny tryb|włącz noc|wlacz noc|^noc$|^nocny$|ciemn\\S* (tryb|motyw|map))/.test(t)){if(!night)$('night').click();reply('Tryb nocny')}   // Wersja 310: dotąd „noc” w dowolnym miejscu („znajdź nocleg”)
    else if(/(tryb\\S* dzienn|dzienny tryb|włącz dzie[nń]|wlacz dzien|^dzie[nń]$|^dzienny$|jasn\\S* (tryb|motyw|map))/.test(t)){if(night)$('night').click();reply('Tryb dzienny')}   // dotąd także „dzień dobry\"""")
# widok całej trasy; „wróć do jazdy”
rep("""    else if(/(wyśrodkuj|wysrodkuj|samochód|samochod)/.test(t)){if($('recenter'))$('recenter').click()}""",
"""    else if(/(pokaż (całą |cala |calą )?trasę|pokaz (cala |całą |calą )?trase|cała trasa|cala trasa|całą trasę|przegląd trasy|przeglad trasy|widok trasy|podgląd trasy|podglad trasy)/.test(t)){   // Wersja 310
      if(!route||!nav||window.preview){reply('Nie ma wyznaczonej trasy');return}
      if(!(ovw&&freeCam))routeOverview();reply(ovw||(panGlide&&panGlide.fly)?'Pokazuję całą trasę':'Nie mogę teraz pokazać całej trasy.')}
    else if(/(wyśrodkuj|wysrodkuj|samochód|samochod|wróć do jazdy|wroc do jazdy|widok jazdy)/.test(t)){if($('recenter'))$('recenter').click()}""")
# przykłady poleceń
rep("""const VHELP=[['Jedź do domu','Jedź do pracy','Nawiguj do Sky Tower'],['Co przed nami?','Powtórz','Ile do celu?'],""",
    """const VHELP=[['Jedź do domu','Jedź do pracy','Nawiguj do Sky Tower'],['Co przed nami?','Powtórz','Ile do celu?','Pokaż całą trasę'],""")
rep("""['Stacja paliw po drodze','Ładowarka','Najbliższy MOP']""","""['Stacja paliw po drodze','Jedź do najbliższej stacji','Ładowarka','Najbliższy MOP']""")
rep("""['Zapamiętaj parking','Znajdź auto']""","""['Gdzie zaparkować?','Zapamiętaj parking','Gdzie jest moje auto?']""")
# parking w odpowiedziach; odpowiedź bez nazwy miejsca
rep("""mop:['🛣 MOP','Najbliższy MOP','MOP-ów']};""","""mop:['🛣 MOP','Najbliższy MOP','MOP-ów'],parking:['🅿 Parking','Najbliższy parking','parkingów']};   // Wersja 310: parking""")
rep("""  if(route&&!window.preview&&!window.browse){
    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const it=L[0],nm=it.o.name||one;
    evToast(V[0]+' po drodze',nm+' · za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':''),[['Dodaj przystanek',()=>pdAddStop(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
    return V[1]+' na trasie: '+nm+', za '+sayDist(it.d)+'.';
  }""","""  if(route&&!window.preview&&!window.browse){
    if(k==='parking'){   // Wersja 310: parking przy celu
      if(pkGoal)return 'Prowadzę już do parkingu przy celu.';
      const L=pdList(k);if(!L.length)return 'Przy celu nie ma parkingów na mapie.';
      const it=L[0],o=it.o,nm=o.name||one,fee=o.fee==='yes'?'płatny':o.fee==='no'?'bezpłatny':'';
      evToast(V[0]+' przy celu',nm+' · '+Math.max(10,Math.round(it.goal/10)*10)+' m od celu'+(fee?' · '+fee:''),[['Prowadź',()=>parkGo(o)],['Więcej',()=>pdMore(k)]],15000);
      return (o.name?V[1]+' przy celu: '+o.name+', '+sayDist(it.goal)+' od celu':V[1]+' jest '+sayDist(it.goal)+' od celu')+(fee?', '+fee:'')+'.';
    }
    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const it=L[0],nm=it.o.name||one;
    evToast(V[0]+' po drodze',nm+' · za '+fmtD(it.d)+(it.off>=60?' · '+Math.round(it.off/10)*10+' m od trasy':''),[['Dodaj przystanek',()=>pdAddStop(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
    return it.o.name?V[1]+' na trasie: '+nm+', za '+sayDist(it.d)+'.':V[1]+' na trasie jest za '+sayDist(it.d)+'.';
  }""")
rep("""  evToast(V[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd',[['Prowadź',()=>nbGo(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
  return V[1]+': '+nm+', '+sayDist(it.d)+' stąd.';
}""","""  evToast(V[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd',[['Prowadź',()=>nbGo(it.o,nm)],['Więcej',()=>pdMore(k)]],15000);
  return it.o.name?V[1]+': '+nm+', '+sayDist(it.d)+' stąd.':V[1]+' jest '+sayDist(it.d)+' stąd.';
}
async function pdGoVoice(k){   // Wersja 310: „jedź do najbliższej stacji paliw / ładowarki / parkingu / MOP-u” – od razu, bez dotykania ekranu
  const V=PD_VO[k],one=PD_CAT.find(c=>c[0]===k)[3];
  if(route&&!window.preview&&!window.browse){   // z trasą: przystanek po drodze (cel bez zmian); parking – prowadzenie na parking przy celu
    if(rerouting)return 'Chwileczkę, wyznaczam trasę.';
    if(k==='parking'){
      if(pkGoal)return 'Prowadzę już do parkingu przy celu.';
      const L=pdList(k);if(!L.length)return 'Przy celu nie ma parkingów na mapie.';
      const it=L[0];parkGo(it.o);
      return 'Prowadzę na parking'+(it.o.name?': '+it.o.name:'')+', '+sayDist(it.goal)+' od celu.';
    }
    const L=pdList(k);if(!L.length)return 'Na trasie przed nami nie ma '+V[2]+'.';
    const it=L[0],nm=it.o.name||one;pdAddStop(it.o,nm);
    return 'Dodaję przystanek: '+nm+', za '+sayDist(it.d)+'.';
  }
  const p=last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
  if(k==='mop')return 'Najbliższy MOP podpowiem po wyznaczeniu trasy.';
  if(!(nbC&&Date.now()-nbC.at<600000&&dist(nbC.lat,nbC.lon,p.lat,p.lon)<700)){try{await nbLoad(p)}catch(e){return 'Nie udało się pobrać miejsc w pobliżu. Sprawdź połączenie z internetem.'}}
  const L=(nbC?nbC.L:[]).filter(o=>o.kind===k).map(o=>({o,d:dist(p.lat,p.lon,o.lat,o.lon)})).sort((a,b)=>a.d-b.d);
  if(!L.length)return 'W pobliżu nie ma '+V[2]+' na mapie.';
  const it=L[0],nm=it.o.name||one;nbGo(it.o,nm);
  return 'Wyznaczam trasę: '+nm+', '+sayDist(it.d)+' stąd.';
}""")
rep('<span id="ver">wersja 309<','<span id="ver">wersja 310<')
open(dst,'w').write(s);print('zapisano',dst)
