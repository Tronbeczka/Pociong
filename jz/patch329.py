# Wersja 329: polecenie „czy jest szybsza trasa?” (także „przelicz trasę”, „omiń korek”, „szybsza droga”) – sprawdza trasy od bieżącej pozycji;
# szybsza o co najmniej 2 minuty – zmiana trasy i „Znaleziono szybszą trasę. Zaoszczędzimy około N minut.”, inaczej „Obecna trasa jest najszybsza.”
# (dotąd tylko samoczynne sprawdzanie co 2,5 min z korkami; „przelicz trasę” – „Nie rozumiem”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""async function fasterCheck(){""",
"""async function fasterAsk(){   // Wersja 329: sprawdzenie na prośbę kierowcy (głos) – tekst odpowiedzi; szybsza o ≥ 2 min – od razu nowa trasa
  if(!route||!endPt||window.preview||window.browse)return 'Nie ma wyznaczonej trasy.';
  if(rerouting)return 'Chwileczkę, wyznaczam trasę.';
  const p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
  const old=route;let x;
  try{x=await fetchRoute({lat:p.lat,lon:p.lon},endPt,(p.speed||0)>2?lastH:null,true)}catch(e){return 'Nie udało się sprawdzić tras. '+(netOff()?'Brak połączenia z internetem.':'Spróbuj za chwilę.')}
  if(route!==old||rerouting)return 'Trasa właśnie się zmieniła.';
  const alts=(x.alts&&x.alts.length?x.alts:[x]).filter(a=>a&&a.geometry&&a.geometry.coordinates&&a.geometry.coordinates.length>1);if(!alts.length)return 'Obecna trasa jest najszybsza.';
  const cur=alts.find(a=>sameAsRoute(old,a)),curT=cur?cur.duration:routeRem(old);
  const best=alts.reduce((a,b)=>b.duration<a.duration?b:a),gain=curT-best.duration;
  if(gain>=120&&!sameAsRoute(old,best)){
    bbEv('trasa','zmiana na szybszą na prośbę: zysk '+Math.round(gain)+' s');setRoute(best.geometry.coordinates,best.duration,best.steps,best.jam,best.delay,best.inc);route.lastRr=Date.now();
    return 'Znaleziono szybszą trasę. Zaoszczędzimy około '+Math.round(gain/60)+' minut.';
  }
  if(cur&&cur!==x&&cur.duration&&Math.abs(cur.duration-routeRem(old))>60){setRoute(cur.geometry.coordinates,cur.duration,cur.steps,cur.jam,cur.delay,cur.inc);route.lastRr=Date.now()}   // ta sama trasa – świeże korki i czas
  return 'Obecna trasa jest najszybsza.';
}
async function fasterCheck(){""")
rep("""    }else if(/(ile do celu|jak daleko|kiedy dojad|ile jeszcze|ile czasu|czas dojazdu|""",
    """    }else if(/(szybsz\\S* (trasa|trasę|trase|drog\\S*)|przelicz\\S* (trasę|trase|drogę|droge)|om(iń|in|inąć|inac) kor(ek|ki)|lepsz\\S* (trasa|trasę|trase|drog\\S*))/.test(t)){   // Wersja 329
      reply('Sprawdzam trasy…');reply(await fasterAsk())
    }else if(/(ile do celu|jak daleko|kiedy dojad|ile jeszcze|ile czasu|czas dojazdu|""")
rep("""['Co przed nami?','Powtórz','Ile do celu?','Pokaż całą trasę']""","""['Co przed nami?','Powtórz','Ile do celu?','Pokaż całą trasę','Czy jest szybsza trasa?']""")
rep('<span id="ver">wersja 328<','<span id="ver">wersja 329<')
open(dst,'w').write(s);print('zapisano',dst)
