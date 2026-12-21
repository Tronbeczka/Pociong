# Wersja 312: polecenia „jedź do …” – odpowiedź zgodna z wynikiem
# - „jedź do domu / pracy”: gdy trasy nie udało się wyznaczyć, głos milkł po „Prowadzę do domu” – teraz „Nie udało się wyznaczyć trasy.”
# - „jedź do Sky Tower”: „Trasa do: …” padało także wtedy, gdy trasy nie udało się wyznaczyć – teraz tylko po wyznaczeniu trasy,
#   inaczej „Nie udało się wyznaczyć trasy.”; błąd wyszukiwania (np. brak internetu) – „Nie udało się wyszukać miejsca. Sprawdź połączenie z internetem.”
#   (dotąd „Nie udało się wyznaczyć trasy”); nazwa celu z adresu, gdy wynik nie ma tytułu (dotąd „Trasa do: ” bez nazwy)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)

rep("""      try{if(await planRoute())reply('Trasa do '+nm+' gotowa')}catch(e){reply('Nie udało się wyznaczyć trasy')}""",
    """      try{reply(await planRoute()?'Trasa do '+nm+' gotowa':'Nie udało się wyznaczyć trasy.')}catch(e){reply('Nie udało się wyznaczyć trasy.')}   // Wersja 312: także gdy planer zwróci błąd (dotąd cisza)""")
rep("""      reply('Szukam: '+m[1]);
      try{const l=await geocode(m[1]);if(!l.length){reply('Nie znaleziono takiego miejsca');return}
        F.to.el.value=l[0].label;F.to.pt={lat:l[0].lat,lon:l[0].lon,label:l[0].label};
        await planRoute();reply('Trasa do: '+l[0].title);
      }catch(e){reply('Nie udało się wyznaczyć trasy')}""",
    """      reply('Szukam: '+m[1]);
      let l;try{l=await geocode(m[1])}catch(e){reply('Nie udało się wyszukać miejsca. Sprawdź połączenie z internetem.');return}   // Wersja 312
      if(!l.length){reply('Nie znaleziono takiego miejsca');return}
      F.to.el.value=l[0].label;F.to.pt={lat:l[0].lat,lon:l[0].lon,label:l[0].label};
      let ok=false;try{ok=await planRoute()}catch(e){}
      reply(ok?'Trasa do: '+(l[0].title||l[0].label):'Nie udało się wyznaczyć trasy.');   // Wersja 312: „Trasa do: …” tylko po wyznaczeniu trasy""")
rep('<span id="ver">wersja 311<','<span id="ver">wersja 312<')
open(dst,'w').write(s);print('zapisano',dst)
