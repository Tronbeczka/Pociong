# Wersja 270: „Udostępnij → Przejazd” – aplikacja na ekranie głównym Androida przyjmuje miejsca udostępnione z innych aplikacji
# (Mapy Google, Waze, Mapy Apple, OpenStreetMap, Messenger, SMS). Ze współrzędnymi – podgląd miejsca na mapie z „Prowadź tutaj”;
# z samym adresem – wyszukiwarka z tym adresem; z samym krótkim linkiem bez adresu – komunikat, co zrobić.
# Wymaga wpisu share_target w manifest.webmanifest (patch270m.py).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const celLink=/^#cel=/.test(location.hash);   // aplikacja otwarta z linku „wyślij cel”""",
    """const celLink=/^#cel=/.test(location.hash)||/[?&](text|url|title)=/.test(location.search);   // aplikacja otwarta z linku „wyślij cel” albo z „Udostępnij” (wersja 270)""")
rep("""// --- wznowienie trasy po odświeżeniu strony ---""","""// --- Wersja 270: miejsce udostępnione z innej aplikacji („Udostępnij → Przejazd”, share_target w manifest.webmanifest) ---
function shareCoords(s){   // współrzędne z tekstu lub linku: Mapy Google, Waze, Mapy Apple, OpenStreetMap, geo:, same liczby
  const t=String(s||''),ok=(a,b)=>Math.abs(a)<=90&&Math.abs(b)<=180&&!(a===0&&b===0),N='(-?\\\\d{1,2}(?:\\\\.\\\\d+)?)',E='(-?\\\\d{1,3}(?:\\\\.\\\\d+)?)';
  const P=[
    /!3d(-?\\d{1,2}\\.\\d+)!4d(-?\\d{1,3}\\.\\d+)/,                                  // Google – dokładne miejsce
    new RegExp('geo:[^\\\\s]*?[?&]q='+N+',\\\\s*'+E,'i'),                              // geo:0,0?q=…
    new RegExp('geo:'+N+','+E,'i'),
    new RegExp('[?&](?:q|query|destination|daddr|ll|sll|center)='+N+'(?:,|%2C)\\\\s*'+E,'i'),   // Google, Apple, Waze (ll=)
    new RegExp('ll\\\\.'+N+'(?:,|%2C)'+E,'i'),                                         // Waze „to=ll.…”
    new RegExp('[?&]mlat='+N+'&mlon='+E,'i'),                                          // OpenStreetMap ze znacznikiem
    /@(-?\\d{1,2}\\.\\d+),(-?\\d{1,3}\\.\\d+)/,                                          // Google – środek widoku
    /#map=\\d+\\/(-?\\d{1,2}\\.\\d+)\\/(-?\\d{1,3}\\.\\d+)/,                                // OpenStreetMap – widok
    /(?:^|[^\\d.\\/-])(-?\\d{1,2}\\.\\d{3,})\\s*[,;\\s]\\s*(-?\\d{1,3}\\.\\d{3,})(?![\\d.])/   // same liczby (min. 3 miejsca po kropce – nie numery domów)
  ];
  for(const r of P){const m=t.match(r);if(m&&ok(+m[1],+m[2]))return {lat:+m[1],lon:+m[2]}}
  return null;
}
function shareParse(ti,tx,ur){   // {pt, label, q}: punkt (jeśli są współrzędne), nazwa do pokazania, zapytanie do wyszukiwarki (jeśli punktu brak)
  const all=[ti,tx,ur].filter(Boolean).join('\\n'),pt=shareCoords(all);
  const gl=all.match(/geo:[^\\s]*?\\(([^)]{1,80})\\)/);   // geo:…?q=…(Nazwa)
  const lines=[ti].concat(String(tx||'').split(/\\n+/)).map(x=>String(x||'').replace(/(https?:\\/\\/|geo:)\\S+/gi,'').replace(/-?\\d{1,2}\\.\\d{3,}\\s*[,;\\s]\\s*-?\\d{1,3}\\.\\d{3,}/g,'').replace(/[\\s:;,–-]+$/,'').trim()).filter(Boolean);
  const uniq=[];for(const l of lines)if(!uniq.includes(l))uniq.push(l);
  const label=((gl&&gl[1])||uniq[0]||'').slice(0,80);
  return {pt,label:label||'Udostępnione miejsce',q:pt?'':uniq.join(', ').slice(0,160)};
}
(function(){
  const P=new URLSearchParams(location.search);if(!P.has('text')&&!P.has('url')&&!P.has('title'))return;
  const ti=(P.get('title')||'').trim(),tx=(P.get('text')||'').trim(),ur=(P.get('url')||'').trim();
  try{history.replaceState(null,'',location.pathname+location.hash)}catch(e){}   // odświeżenie strony nie powtarza udostępnienia
  const r=shareParse(ti,tx,ur);
  setTimeout(()=>{
    if(r.pt){enterBrowse({title:r.label,sub:'Udostępnione miejsce',label:r.label,lat:r.pt.lat,lon:r.pt.lon});return}
    if(r.q){$('srchfab').onclick();const i=$('srchIn');i.value=r.q;i.dispatchEvent(new Event('input'));return}
    evToast('📍 Nie rozpoznano miejsca','W udostępnionym linku nie ma adresu ani współrzędnych. Udostępnij miejsce razem z adresem albo wpisz je w wyszukiwarce.',null,12000);
  },1500);
})();

// --- wznowienie trasy po odświeżeniu strony ---""")
rep('<span id="ver">wersja 269<','<span id="ver">wersja 270<')
open(dst,'w').write(s);print('zapisano',dst)
