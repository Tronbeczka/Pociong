# Wersja 274: wybór miejsca z wyszukiwarki w czasie jazdy nie kończy trasy. Dotąd dotknięcie wyniku (adres, ulubione, „Po drodze”) otwierało podgląd
# miejsca, który czyścił trasę – nawigacja znikała. Teraz przy trasie: „📍 Nazwa – Teraz prowadzę do: …” [Dodaj przystanek] [Nowy cel] [Anuluj]
# (jak w Mapach Google). Bez trasy – podgląd miejsca jak dotąd. Pytanie z przyciskami na ekranie: podpowiedzi i komunikaty czekają (uiBusy).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function enterBrowse(it){""","""// ---- Wersja 274: miejsce wybrane w wyszukiwarce przy trasie – przystanek, nowy cel albo nic (podgląd czyściłby trasę) ----
function placePick(it){
  if(!route||!endPt||window.preview||window.browse||demo){enterBrowse(it);return}
  const nm=String(it.title||it.label||'Miejsce').slice(0,60),lab=it.label||nm;
  if(dist(it.lat,it.lon,endPt.lat,endPt.lon)<100){evToast('📍 '+nm,'To jest cel obecnej trasy.',null,5000);return}
  evToast('📍 '+nm,'Teraz prowadzę do: '+String((F.to&&F.to.el&&F.to.el.value)||'celu').slice(0,50),[
    ['Dodaj przystanek',()=>pdAddStop({lat:it.lat,lon:it.lon},lab)],
    ['Nowy cel',()=>{pickDest({label:lab,lat:it.lat,lon:it.lon});F.from.el.value='';F.from.pt=null;showPlanner();planRoute()}],
    ['Anuluj',()=>{}]],20000);
}
function enterBrowse(it){""")
rep("""d.onclick=()=>{close();enterBrowse(it)};""","""d.onclick=()=>{close();placePick(it)};""")
rep("""    sp.onclick=()=>{$('srchBox').style.display='none';enterBrowse(f)};""","""    sp.onclick=()=>{$('srchBox').style.display='none';placePick(f)};""")
rep("""      tx.onclick=()=>{pdClose();enterBrowse({title:nm,sub,label:nm,lat:o.lat,lon:o.lon})};""","""      tx.onclick=()=>{pdClose();placePick({title:nm,sub,label:nm,lat:o.lat,lon:o.lon})};""",2)
rep("""  if($('settings').classList.contains('open'))return true;
  return /\\b(bad|warn)\\b/.test($('banner').className);""","""  if($('settings').classList.contains('open'))return true;
  if($('evToast').style.display==='block'&&$('evB').children.length)return true;   // Wersja 274: na ekranie pytanie z przyciskami – podpowiedzi i komunikaty czekają
  return /\\b(bad|warn)\\b/.test($('banner').className);""")
rep('<span id="ver">wersja 273<','<span id="ver">wersja 274<')
open(dst,'w').write(s);print('zapisano',dst)
