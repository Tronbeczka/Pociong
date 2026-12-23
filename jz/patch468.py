# Wersja 468: Statystyki przejazdów kolejowych – wiersz to rodzaj przejazdu („Najgorszy: przejazd z zaporami”), a nie same współrzędne; na końcu
# odległość od auta; dotknięcie wiersza pokazuje przejazd w aplikacji (mapa i tablica przejazdu, w czasie jazdy – sama tablica) zamiast otwierać
# OpenStreetMap w przeglądarce. „Obserwowane i ukryte przejazdy”: „pokaż” i „usuń” dostępne z klawiatury i dla czytnika (przyciski)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""      const d=document.createElement('div');d.className='it';d.innerHTML='<b></b><br><small></small> <a target="_blank" rel="noopener">na mapie</a>';
      d.firstChild.textContent=(i===0?'Najgorszy: ':'')+'przejazd '+o.lat.toFixed(4)+', '+o.lon.toFixed(4);""",
"""      const d=document.createElement('div');d.className='it go';d.setAttribute('role','button');d.tabIndex=0;d.innerHTML='<b></b><br><small></small>';   /* Wersja 468 */
      const c=xAll.get(+o.id)||xAll.get(o.id)||null,kd=c?(c.nb?'przejazd bez zapór i świateł':c.br&&c.br!=='no'?'przejazd z zaporami':c.li==='yes'?'przejazd ze światłami':'przejazd kolejowy'):'przejazd kolejowy';
      d.firstChild.textContent=i===0?'Najgorszy: '+kd:kd.charAt(0).toUpperCase()+kd.slice(1);""")
rep("""      d.querySelector('small').textContent=plN(o.n,'postój','postoje','postojów')+' · śr. '+Math.round(o.s/o.n)+' s · razem '+pl1(o.s/60)+' min'+when;
      d.querySelector('a').href='https://www.openstreetmap.org/?mlat='+o.lat+'&mlon='+o.lon+'#map=18/'+o.lat+'/'+o.lon;""",
"""      d.querySelector('small').textContent=plN(o.n,'postój','postoje','postojów')+' · śr. '+Math.round(o.s/o.n)+' s · razem '+pl1(o.s/60)+' min'+when+(last&&isFinite(o.lat)&&isFinite(o.lon)?' · '+fmtKm(dist(last.lat,last.lon,o.lat,o.lon))+' od Ciebie':'');
      d.onclick=()=>{b.style.display='none';const x=c||Object.assign(xPseudo(o),{id:o.id});   // jak „pokaż” na liście obserwowanych
        if(route&&!window.preview){showBoard(x);return}   // w czasie jazdy – sama tablica
        enterBrowse({title:'Przejazd kolejowy',sub:'',label:'Przejazd kolejowy',lat:+o.lat,lon:+o.lon});setTimeout(()=>{try{showBoard(xAll.get(+o.id)||xAll.get(o.id)||x)}catch(e){}},900)};
      d.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();d.onclick()}};""")
rep("""    del.onclick=()=>{xWatchL.splice(i,1);LSput('xwatch',xWatchL);showWatchList()};""","""    del.onclick=()=>{xWatchL.splice(i,1);LSput('xwatch',xWatchL);showWatchList()};
    for(const a of [go,del]){a.setAttribute('role','button');a.tabIndex=0;a.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();a.onclick()}}}   // Wersja 468: z klawiatury i dla czytnika""")
rep('<span id="ver">wersja 467<','<span id="ver">wersja 468<')
open(dst,'w').write(s);print('zapisano',dst)
