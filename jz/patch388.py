# Wersja 388: głos – ulubione i ostatnie cele. „Pokaż ulubione” / „ostatnie cele” – otwiera wyszukiwarkę z listą i czyta pierwsze nazwy;
# „dodaj do ulubionych” / „zapisz to miejsce” – zapisuje oglądane miejsce albo cel trasy; „jedź do ostatniego celu” / „poprzedni cel” – trasa
# do ostatniego celu (innego niż obecny). Dotąd wszystkie te polecenia kończyły się „Nie rozumiem” albo szukaniem adresu „ostatniego celu”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      {const fv=favMatch(m[1]);if(fv){""","""      if(/^(ostatni|poprzedni)\\S*\\s+(cel|celu|miejsc\\S*|adres\\S*)$/.test(m[1])){   // Wersja 388: „jedź do ostatniego celu”
        const same=(a,b)=>!!a&&!!b&&Math.abs(a.lat-b.lat)<.0007&&Math.abs(a.lon-b.lon)<.0011,R=(places.recent||[]).filter(r=>r&&r.label&&isFinite(r.lat)&&!(route&&same(r,endPt)));
        if(!R.length){reply('Nie ma jeszcze ostatnich celów.');return}
        const it=R[0],nm=it.label.split(',')[0];reply('Prowadzę do: '+nm);F.to.el.value=it.label;F.to.pt={lat:it.lat,lon:it.lon,label:it.label};
        let ok=false;try{ok=await planRoute()}catch(e){}reply(ok?'Trasa do: '+nm+' gotowa':'Nie udało się wyznaczyć trasy.');if(ok)voiceGo();return}
      {const fv=favMatch(m[1]);if(fv){""")
rep("""    }else if(/((ile|jaki|jaka|jakie|sprawdź|sprawdz|podaj)\\s+(\\S+\\s+){0,2}(paliw""","""    }else if(/^((pokaż|pokaz|otwórz|otworz|moje)\\s+)?(moje\\s+)?ulubione(\\s+miejsca)?$|^((pokaż|pokaz|otwórz|otworz|moje)\\s+)?(ostatnie|poprzednie)\\s+(cele|miejsca|adresy)$/.test(t)){   // Wersja 388
      const fv=/ulubion/.test(t),same=(a,b)=>Math.abs(a.lat-b.lat)<.0007&&Math.abs(a.lon-b.lon)<.0011;
      const L=fv?favs.map(f=>f.title):(places.recent||[]).filter(r=>r&&r.label&&!favs.some(f=>same(f,r))).map(r=>r.label.split(',')[0]);
      if(!L.length){reply(fv?'Nie masz jeszcze ulubionych miejsc. W podglądzie miejsca dotknij „Zapisz to miejsce” albo powiedz „dodaj do ulubionych”.':'Nie ma jeszcze ostatnich celów.');return}
      $('srchfab').click();reply((fv?'Ulubione: ':'Ostatnie cele: ')+L.slice(0,3).join(', ')+(L.length>3?' i inne.':'.'))
    }else if(/^(dodaj|zapisz|zapamiętaj|zapamietaj)\\s+(to\\s+miejsce\\s+)?(do|w|jako)\\s+ulubion\\S*$|^(zapisz|zapamiętaj|zapamietaj)\\s+(to\\s+miejsce|ten\\s+cel|cel)$/.test(t)){   // Wersja 388
      if(window.browse&&window.browseIt){$('brwFav').click();reply('Zapisano w ulubionych: '+window.browseIt.title);return}
      if(route&&endPt&&!window.preview){const lab=(F.to.el.value||'Cel').trim(),nm=lab.split(',')[0];
        if(favs.some(f=>Math.abs(f.lat-endPt.lat)<1e-4&&Math.abs(f.lon-endPt.lon)<1e-4)){reply('Cel jest już w ulubionych.');return}
        favs.unshift({title:nm,sub:'',label:lab,lat:endPt.lat,lon:endPt.lon});favs=favs.slice(0,20);LSput('favs',favs);reply('Zapisano cel w ulubionych: '+nm);return}
      reply('Nie wiem, które miejsce zapisać. Wyznacz trasę albo wybierz miejsce w wyszukiwarce.')
    }else if(/((ile|jaki|jaka|jakie|sprawdź|sprawdz|podaj)\\s+(\\S+\\s+){0,2}(paliw""")
rep('<span id="ver">wersja 387<','<span id="ver">wersja 388<')
open(dst,'w').write(s);print('zapisano',dst)
