# Wersja 237: poprawki z dalszego przeglądu (ustawienia, osiągnięcia, historia – dzień i noc):
# 1) komunikat (np. „Skopiowano”, podpowiedź) przy otwartych ustawieniach leżał na nagłówku panelu i zasłaniał tytuł oraz przycisk „Wróć” –
#    teraz pojawia się pod nagłówkiem; podpowiedź bez przycisków, która była na ekranie przed otwarciem ustawień, znika (jak przy otwieraniu innych paneli);
# 2) pole „Przekaźnik danych” (diagnostyka) było białe w nocy i ściśnięte obok opisu – teraz w stylu pozostałych pól, na całą szerokość;
# 3) nocą biały napis na jasnoniebieskim przycisku („Załaduj rozkład”, „Zapisz”, wybrana karta w osiągnięciach) był słabo czytelny – ciemny napis;
# 4) liczby z przecinkiem po polsku (historia przejazdów, osiągnięcia, statystyki, ranking grupy: „6,2 km” zamiast „6.2 km”);
#    w historii bez „(plan undefined min)” przy wpisach bez czasu planowanego;
# 5) dzień w osiągnięciach i wyzwaniach według czasu lokalnego (dotąd UTC: jazda między północą a 1:00/2:00 liczyła się do poprzedniego dnia,
#    a wyzwania dnia zmieniały się o 1:00/2:00); dni i tygodnie w statystykach bez przesunięcia przy zmianie czasu; „ten miesiąc” według czasu lokalnego;
# 6) nazwy plików (GPX przejazdu, log jazdy, zgłoszenie problemu) z godziną lokalną zamiast UTC;
# 7) „Historia przejazdów”, „Statystyki przejazdów kolejowych” i „Zgłoszone problemy w aplikacji” otwierane z ustawień leżały pod nimi (nic nie było widać).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) miejsce komunikatu
rep("""setInterval(()=>{const el=$('nextStrip'),chips=el.style.display==='flex'?[1]:[];{const tb=$('top').getBoundingClientRect().bottom;el.style.top=(tb+8)+'px';const et=$('evToast');if(et)et.style.top=(chips.length?el.getBoundingClientRect().bottom+8:tb+8)+'px'}},400);""",
"""// Wersja 237: komunikat na mapie pod górnym paskiem (i paskiem „dalej na trasie”); przy otwartych ustawieniach lub osiągnięciach pod nagłówkiem panelu – nie zasłania tytułu i przycisku „Wróć”
function evPlace(){
  const el=$('nextStrip'),chips=el.style.display==='flex'?[1]:[];const tb=$('top').getBoundingClientRect().bottom;el.style.top=(tb+8)+'px';
  const et=$('evToast');if(!et)return;
  const ph=document.querySelector('#achv.open .sHead')||document.querySelector('#settings.open .sHead');
  et.style.top=(ph?ph.getBoundingClientRect().bottom+8:chips.length?el.getBoundingClientRect().bottom+8:tb+8)+'px';
}
setInterval(evPlace,400);""")
rep("""  el.style.display='block';clearTimeout(evToast.t);evToast.t=setTimeout(()=>{$('evToast').style.display='none'},ms||6000);""",
"""  el.style.display='block';try{evPlace()}catch(e){}clearTimeout(evToast.t);evToast.t=setTimeout(()=>{$('evToast').style.display='none'},ms||6000);""")
rep("""function openSettings(){
  $('start').classList.add('sec');""","""function openSettings(){
  {const t=$('evToast');if(t&&!$('evB').children.length)t.style.display='none'}   // Wersja 237: podpowiedź z mapy nie zostaje na ustawieniach (każda droga otwarcia, także z ekranu startu)
  $('start').classList.add('sec');""")
rep("""  try{setCat('')}catch(e){}$('settings').classList.add('open');$('settings').querySelector('.sBody').scrollTop=0;
}
function closeSettings(){$('settings').classList.remove('open')}""","""  try{setCat('')}catch(e){}$('settings').classList.add('open');$('settings').querySelector('.sBody').scrollTop=0;try{evPlace()}catch(e){}
}
function closeSettings(){$('settings').classList.remove('open');try{evPlace()}catch(e){}}""")
# 2) i 3) wygląd
rep("/* ===== END Wersja 232 ===== */","""#settings label:has(>#liveRelayIn){flex-wrap:wrap;row-gap:6px}   /* Wersja 237: pole przekaźnika pod opisem, na całą szerokość, w stylu pozostałych pól (nocą ciemne) */
#settings #liveRelayIn{flex:1 1 100%;min-width:0;margin:0!important;padding:9px 10px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--tx);font:inherit;font-size:.9rem}
body.night #settings #cfg button,body.night .achTab.on{color:#0b1b33}   /* Wersja 237: nocą tło przycisku jest jasnoniebieskie – biały napis był słabo czytelny */
/* ===== END Wersja 232 ===== */""")
# 4) przecinek dziesiętny
rep("const dKey=d=>","""function pl1(v){return (+v||0).toFixed(1).replace('.',',')}   // Wersja 237: jedna cyfra po przecinku, po polsku („6,2”)
function locIso(t){const d=new Date(t),p=n=>String(n).padStart(2,'0');return d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())+'T'+p(d.getHours())+':'+p(d.getMinutes())}   // Wersja 237: data i godzina lokalna (do nazw plików)
const dKey=d=>""")
rep("""'<div title="'+v.toFixed(1)+' km">""","""'<div title="'+pl1(v)+' km">""")
rep("""weekKm(0).toFixed(1)+' km</b>ten tydzień""","""pl1(weekKm(0))+' km</b>ten tydzień""")
rep("""mon.toFixed(1)+' km</b>ten miesiąc""","""pl1(mon)+' km</b>ten miesiąc""")
rep("""(t.km||0).toFixed(1)+' km · '""","""pl1(t.km)+' km · '""")
rep("""const lkTxt=(v,m,u)=>(Number.isInteger(m)&&Number.isInteger(v)?v:(+v).toFixed(1))+' / '+m+(u||'');""","""const lkTxt=(v,m,u)=>(Number.isInteger(m)&&Number.isInteger(v)?v:pl1(v))+' / '+m+(u||'');""")
rep("""l.k==='early'?v.toFixed(1):Math.floor(v))+' / '+l.v+(l.u||'')""","""l.k==='early'?pl1(v):Math.floor(v))+' / '+l.v+(l.u||'')""")
rep("""(Number.isInteger(q.v)&&q.v<10?Math.floor(v):v.toFixed(1))+' / '+q.v""","""(Number.isInteger(q.v)&&q.v<10?Math.floor(v):pl1(v))+' / '+q.v""")
rep("""a.k==='night'?achVal(a).toFixed(1):Math.floor(achVal(a)))+' / '+a.v+a.u""","""a.k==='night'?pl1(achVal(a)):Math.floor(achVal(a)))+' / '+a.v+a.u""")
rep("""it.querySelector('small').textContent=x.km+' km · '+(x.rk||'')""","""it.querySelector('small').textContent=pl1(x.km)+' km · '+(x.rk||'')""")
rep("""+' · '+x.km+' km · '+x.min+' min (plan '+x.est+' min)';""","""+' · '+pl1(x.km)+' km · '+x.min+' min'+(x.est!=null?' (plan '+x.est+' min)':'');""")
# 5) dzień lokalny
rep("""const dayKey=(o)=>new Date(Date.now()+(o||0)*86400000).toISOString().slice(0,10);""",
"""const dayKey=(o)=>dKey(new Date(new Date().setHours(12,0,0,0)+(o||0)*86400000));   // Wersja 237: dzień według czasu lokalnego (dotąd UTC); liczony od południa – zmiana czasu nie przesuwa dnia""")
rep("""function monday(o){const d=new Date(Date.now()+(o||0)*7*86400000);""","""function monday(o){const d=new Date(new Date().setHours(12,0,0,0)+(o||0)*7*86400000);""")
rep("""const dt=new Date(Date.now()-i*86400000),k=dKey(dt);""","""const dt=new Date(new Date().setHours(12,0,0,0)-i*86400000),k=dKey(dt);""")
rep("""const mk=new Date().toISOString().slice(0,7);""","""const mk=dKey(new Date()).slice(0,7);""")
# 6) nazwy plików z godziną lokalną
rep("""a.download='log-jazdy-'+new Date().toISOString().slice(0,16).replace(':','')+'.json';""","""a.download='log-jazdy-'+locIso(Date.now()).replace(':','')+'.json';""")
rep("""'przejazd-zgloszenie-'+new Date(rep.t).toISOString().slice(0,16).replace(/[:T]/g,'')+'.json'""","""'przejazd-zgloszenie-'+locIso(rep.t).replace(/[:T]/g,'')+'.json'""")
rep("""'przejazd-'+new Date(t.t0).toISOString().slice(0,16).replace(/[:T]/g,'-')+'.gpx'""","""'przejazd-'+locIso(t.t0).replace(/[:T]/g,'-')+'.gpx'""")
# 7) „Historia przejazdów”, „Statystyki przejazdów kolejowych” i „Zgłoszone problemy w aplikacji” otwierały się POD ustawieniami (nic nie było widać) –
#    zamykają ustawienia jak „Obserwowane i ukryte przejazdy”
rep("""$('hist').onclick=()=>{
  const h=LSget('hist',[]),b=$('histbox');""","""$('hist').onclick=()=>{
  closeSettings();   // Wersja 237: panel leżał pod ustawieniami – nic nie było widać
  const h=LSget('hist',[]),b=$('histbox');""")
rep("""$('xstat').onclick=()=>{
  $('menu').classList.remove('open');""","""$('xstat').onclick=()=>{
  closeSettings();$('menu').classList.remove('open');   // Wersja 237: jw.""")
rep("""$('bbList').onclick=()=>{$('menu').classList.remove('open');bbOpenList()};""","""$('bbList').onclick=()=>{closeSettings();$('menu').classList.remove('open');bbOpenList()};   // Wersja 237: jw.""")
rep('<span id="ver">wersja 236<','<span id="ver">wersja 237<')
open(dst,'w').write(s);print('zapisano',dst)
