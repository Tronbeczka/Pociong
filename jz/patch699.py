# Wersja 699: przejazdy kolejowe za granicą i przy granicy (obrysy krajów z 691) – rozkład jazdy w aplikacji jest tylko polski, więc gdy nie widać pociągów,
# zamiast „brak pociągów” pada „za granicą – bez rozkładu jazdy” (przejazd w innym kraju) albo „przy granicy – rozkład może być niepełny” (do ok. 2 km
# od granicy lądowej, po obu stronach – obrysy mylą się do ok. 1 km, a przy granicy jeżdżą też pociągi sąsiadów): pasek przy dojeździe do przejazdu,
# tablica przejazdu (bez „W ciągu 3 godzin nie ma kursów…” i „żaden pociąg … w ciągu 20 minut”; z pociągami z polskiego rozkładu – dopisek), obserwowane
# przejazdy, planer („Przejazdy kolejowe na trasie: 4 · za granicą: 2 – bez rozkładu jazdy”, prognoza tylko dla pozostałych), odpowiedzi głosem
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function ctryLoad(){""","""function xAbrK(c){   // Wersja 699: '' – przejazd w Polsce (albo nie wiadomo), 'ab' – za granicą, 'bd' – przy granicy lądowej (do ok. 2 km, po obu stronach)
  if(!c||!isFinite(c.lat)||!isFinite(c.lon))return '';
  const key=c.lat+','+c.lon;if(c._abK===key)return c._ab;
  let k=null;const nb=new Set();
  try{k=ctryAt(c.lat,c.lon);const kx=2000/(111195*Math.cos(c.lat*Math.PI/180)),ky=2000/111195;
    for(let i=0;i<12;i++){const a=i*Math.PI/6,q=ctryAt(c.lat+Math.cos(a)*ky,c.lon+Math.sin(a)*kx);if(q)nb.add(q)}}catch(e){}   // 12 punktów na okręgu 2 km; morze i kraje spoza obsługiwanych – pomijane
  const v=k&&k!=='PL'?(nb.has('PL')?'bd':'ab'):[...nb].some(q=>q!=='PL')?'bd':'';
  c._ab=v;c._abK=key;return v;
}
function xAbr(c){return !!xAbrK(c)}   // Wersja 699: za granicą albo przy niej – „brak pociągów” byłoby niepewne
function xAbrTx(c,live){const k=xAbrK(c);return k==='ab'?(live?'za granicą – bez danych o pociągach':'za granicą – bez rozkładu jazdy'):k==='bd'?(live?'przy granicy – dane o pociągach mogą być niepełne':'przy granicy – rozkład może być niepełny'):''}
function ctryLoad(){""")
# pasek przy przejeździe
rep("""nx.m==null?' · brak pociągów pasażerskich w najbliższych 3 godzinach'+dataNote(nx,1)""","""nx.m==null?(xAbr(near.c)?' · '+xAbrTx(near.c):' · brak pociągów pasażerskich w najbliższych 3 godzinach'+dataNote(nx,1))""")
rep(""":' · brak pociągów w pobliżu';""",""":(xAbr(near.c)?' · '+xAbrTx(near.c,1):' · brak pociągów w pobliżu');   // 699""")
# obserwowane przejazdy
rep("""  if(!f)return 'brak pociągów w ciągu 3 godzin';""","""  if(!f)return xAbr(c)?xAbrTx(c):'brak pociągów w ciągu 3 godzin';   // 699""")
# tablica przejazdu
rep("""   else if(gtfs)h+='<div class="xs">Według rozkładu i opóźnień żaden pociąg pasażerski nie dojedzie do tego przejazdu w ciągu 20 minut.</div>'}""",
    """   else if(gtfs&&!xAbr(c))h+='<div class="xs">Według rozkładu i opóźnień żaden pociąg pasażerski nie dojedzie do tego przejazdu w ciągu 20 minut.</div>'}   // 699: za granicą i przy niej – nie wiadomo""")
rep("""  else if(!L.length)h+='<div class="xs">W ciągu 3 godzin nie ma kursów pasażerskich przez ten przejazd.</div>';""",
    """  else if(!L.length)h+=xAbrK(c)==='ab'?'<div class="xs xab">Przejazd za granicą – aplikacja zna tylko polski rozkład jazdy. Patrz na sygnalizację i rogatki.</div>'
    :xAbrK(c)==='bd'?'<div class="xs xab">Przejazd przy granicy – w rozkładzie może brakować pociągów z sąsiedniego kraju. Patrz na sygnalizację i rogatki.</div>'
    :'<div class="xs">W ciągu 3 godzin nie ma kursów pasażerskich przez ten przejazd.</div>';""")
rep("""  if(L===null)h+='<div class="xs">'+(ttBusy?""","""  if(L&&L.length&&xAbr(c))h+='<div class="xs xab">'+(xAbrK(c)==='ab'?'Przejazd za granicą – widać tylko pociągi z polskiego rozkładu jazdy.':'Przejazd przy granicy – pociągów z sąsiedniego kraju może tu nie być widać.')+'</div>';   // Wersja 699: nad listą
  if(L===null)h+='<div class="xs">'+(ttBusy?""")
# głos: „kiedy najbliższy pociąg”
rep(""":'Przy najbliższym przejeździe, '+dd+' stąd, przez trzy godziny nie ma pociągów')""",""":xAbr(c)?'Najbliższy przejazd, '+dd+' stąd, jest '+(xAbrK(c)==='ab'?'za granicą – nie znam tamtejszego rozkładu jazdy':'przy granicy – rozkład może być niepełny')+'. Patrz na sygnalizację i rogatki.':'Przy najbliższym przejeździe, '+dd+' stąd, przez trzy godziny nie ma pociągów')""")
# planer: zdanie nad listą przejazdów i prognoza
rep("""    let t='Przejazdy kolejowe na trasie: '+xs.length+(nb?' (bez zapór: '+nb+')':'');""","""    let t='Przejazdy kolejowe na trasie: '+xs.length+(nb?' (bez zapór: '+nb+')':'');
    {const ab=xs.filter(x=>xAbrK(x)==='ab').length,bd=xs.filter(x=>xAbrK(x)==='bd').length;   // Wersja 699
     if(ab)t+=' · '+(ab===xs.length?'wszystkie za granicą':'za granicą: '+ab)+' – bez rozkładu jazdy';
     if(bd)t+=' · '+(bd===xs.length?'wszystkie przy granicy':'przy granicy: '+bd)+' – rozkład może być niepełny'}""")
rep("""for(const x of xs){const rc=projRoute(R,x.lat,x.lon,0,R.pts.length-2);if(rc.off<35""","""for(const x of xs){if(xAbr(x))continue;const rc=projRoute(R,x.lat,x.lon,0,R.pts.length-2);if(rc.off<35""")   # 699: prognoza tylko w Polsce
# głos: „kiedy najlepiej wyjechać”
rep("""    if(!gtfs)return pre+'Rozkład jazdy jest niedostępny – nie wiem, kiedy pociągi przejadą przez przejazdy na trasie.';""","""    if(R.xs.every(xAbr))return pre+(R.xs.every(x=>xAbrK(x)==='ab')?'Przejazdy kolejowe na trasie są za granicą – nie znam tamtejszego rozkładu jazdy.':'Przejazdy kolejowe na trasie są za granicą albo przy granicy – rozkład może być niepełny.');   // Wersja 699
    if(!gtfs)return pre+'Rozkład jazdy jest niedostępny – nie wiem, kiedy pociągi przejadą przez przejazdy na trasie.';""")
# głos: „czy będę czekać na przejeździe”
rep("""    else if(full)s+=f.tt?' Według rozkładu w tym czasie nie ma tam pociągu pasażerskiego""","""    else if(full&&xAbr(c))s+=' Przejazd jest '+(xAbrK(c)==='ab'?'za granicą – nie znam tamtejszego rozkładu jazdy':'przy granicy – rozkład może być niepełny')+', patrz na sygnalizację i rogatki.';   // Wersja 699
    else if(full)s+=f.tt?' Według rozkładu w tym czasie nie ma tam pociągu pasażerskiego""")
rep('<span id="ver">wersja 698<','<span id="ver">wersja 699<')
open(dst,'w').write(s);print('zapisano',dst)
