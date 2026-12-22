# Wersja 397: głos – „jedź do Krakowa przez Katowice”, „jak dojechać do domu przez Rynek”: cel i przystanek w jednym poleceniu (dom, praca,
# nazwy z ulubionych, adresy; biernik „przez Oławę” szukany też jako „Oława”). Dotąd całe „Krakowa przez Katowice” szło do wyszukiwarki adresów
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      const q=raw.length===t.length?raw.slice(raw.length-m[1].length):m[1];   // Wersja 323: nazwa z wielkimi literami („Sky Tower”)
      if(/^(ostatni|poprzedni)""","""      const q=raw.length===t.length?raw.slice(raw.length-m[1].length):m[1];   // Wersja 323: nazwa z wielkimi literami („Sky Tower”)
      {const pz=q.match(/^(.+?)\\s+przez\\s+(.+)$/i);if(pz){   // Wersja 397: „jedź do X przez Y” – cel X, przystanek Y
        const find=async x=>{const lx=x.toLowerCase();
          if(/^(dom|domu)$/.test(lx)&&places.home)return {title:'Dom',label:places.home.label,lat:places.home.lat,lon:places.home.lon};
          if(/^(praca|pracy)$/.test(lx)&&places.work)return {title:'Praca',label:places.work.label,lat:places.work.lat,lon:places.work.lon};
          const fv=favMatch(x);if(fv)return {title:fv.title,label:fv.label||fv.title,lat:fv.lat,lon:fv.lon};
          let l=await geocode(x);
          if(!l.length&&/[a-ząćęłńóśźż]{3,}ę$/i.test(x)){try{l=await geocode(x.slice(0,-1)+'a')}catch(e){}}   // biernik: „Oławę” → „Oława”
          return l[0]||null};
        reply('Szukam: '+pz[1]+' przez '+pz[2]);
        let A=null,B=null;try{[A,B]=await Promise.all([find(pz[1]),find(pz[2])])}catch(e){reply('Nie udało się wyszukać miejsca. Sprawdź połączenie z internetem.');return}
        if(!A||!B){reply('Nie znaleziono: '+(!A?pz[1]:pz[2]));return}
        tripFresh();F.to.el.value=A.label;F.to.pt={lat:A.lat,lon:A.lon,label:A.label};F.via.el.value=B.label;F.via.pt={lat:B.lat,lon:B.lon,label:B.label};
        let ok=false;try{ok=await planRoute()}catch(e){}
        reply(ok?'Trasa do: '+(A.title||A.label)+', przez: '+(B.title||B.label):'Nie udało się wyznaczyć trasy.');if(ok)voiceGo();return}}
      if(/^(ostatni|poprzedni)""")
rep('<span id="ver">wersja 396<','<span id="ver">wersja 397<')
open(dst,'w').write(s);print('zapisano',dst)
