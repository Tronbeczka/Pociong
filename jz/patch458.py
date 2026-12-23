# Wersja 458: dopracowanie wyglądu (przegląd ekranów):
# 1) „Pokaż trasę na mapie” w planerze – górny pasek mówi o przejazdach na tej trasie („3 przejazdy na trasie”, „bez zapór: 1 · możliwy pociąg
#    przy 1 przejeździe”), a nie „0 przejazdów kolejowych – w pobliżu” (stan okolicy auta, mylący obok etykiet tras „🚆 3”) ani pierwsza
#    wskazówka zakrętu; przejazd tuż przed autem (ostrzeżenie) – jak dotąd; po powrocie do planera – jak było
# 2) przycisk „Pokaż trasę na mapie” – odstęp między ikoną a napisem (ikona dotykała tekstu)
# 3) Ustawienia → Samochód: kłódka przy zablokowanym modelu z odstępem od napisu; lakiery zablokowane – kłódka jako ikona (jak w całej aplikacji),
#    nie emoji; nazwy lakierów dla czytnika ekranu po polsku (dotąd „blue”, „pink”…), wybrany lakier oznaczony (aria-pressed)
# 4) Osiągnięcia – „zdobyte” i „zablokowane” jako ikony (znaczek i kłódka), nie emoji ✅ / 🔒
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 456 ===== */""","""/* ===== END Wersja 456 ===== */
/* ===== Wersja 458 ===== */
#pick #pkMap .ic{width:19px;height:19px;margin-right:8px;vertical-align:-.28em}
#settings #cars .lk .ic{margin-right:3px}
#carCols button.clk{display:grid;place-items:center;color:#1a2330}
#carCols button.clk .ic{width:14px;height:14px;margin:0}
.achItem .tx b .ast{display:inline-grid;place-items:center;width:18px;height:18px;margin-right:6px;vertical-align:-3px;border-radius:50%;background:var(--line);color:var(--mut)}
.achItem .tx b .ast .ic{width:12px;height:12px;margin:0;vertical-align:0}
.achItem .tx b .ast.ok{background:#1e8e3e;color:#fff}
/* ===== END Wersja 458 ===== */""")
# 1) pasek u góry w „trasie na mapie”
rep("""function setBanner(level,big,sub,navSub){bannerLv=level;""","""function setBanner(level,big,sub,navSub){if(!window._pmSet)window._banLast=[level,big,sub,navSub];   /* Wersja 458: ostatni zwykły stan paska (do przywrócenia po „trasie na mapie”) */bannerLv=level;""")
rep("""$('bar').dataset.ban=big;if(!(level==='ok'&&nav))bigSet(big);barTrip();""","""$('bar').dataset.ban=big;if(!(level==='ok'&&nav&&!window._pmSet))bigSet(big);barTrip();""")   # 458: na „trasie na mapie” opis przejazdów zamiast pierwszej wskazówki
rep("""$('sub').classList.remove('soon');
  if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;""","""$('sub').classList.remove('soon');
  if(level==='ok'&&nav&&!window._pmSet){$('bicon').innerHTML=nav.icon;""")
rep("""    if(arrivedAt&&!route&&Date.now()-arrivedAt<12000)setBanner('ok','Dojechaliśmy',arrivedSub);""","""    if(window.planMap&&pmBanSet(true))return;   // Wersja 458: trasa na mapie z planera – przejazdy na tej trasie zamiast stanu okolicy auta
    if(arrivedAt&&!route&&Date.now()-arrivedAt<12000)setBanner('ok','Dojechaliśmy',arrivedSub);""")
rep("""function pkMapClose(back){if(!window.planMap)return;window.planMap=false;""","""function pmBan(){   /* Wersja 458: trasa na mapie z planera – opis przejazdów tej trasy na górny pasek: [tytuł, dopisek] */
  const R=route;if(!R||!Array.isArray(R.xs))return null;
  const n=R.xs.length,nb=R.xs.filter(c=>c.nb).length,k=R.fcHit?R.fcHit.size:0;
  return [n?n+' '+(n===1?'przejazd':plF(n,'przejazd','przejazdy','przejazdów'))+' na trasie':'Brak przejazdów na trasie',
    [nb?'bez zapór: '+nb:'',k?'możliwy pociąg przy '+k+' '+(k===1?'przejeździe':'przejazdach'):''].filter(Boolean).join(' · ')||'wg danych, które mamy']}
function pmBanSet(force){   // force – z evaluate (przed autem nie ma przejazdu); bez – tylko gdy pasek w zwykłym stanie
  try{if(!window.planMap||(!force&&(bannerLv!=='ok'||(aheadList&&aheadList.length))))return false;const s=pmBan();if(!s)return false;
    window._pmSet=true;try{setBanner('ok',s[0],s[1])}finally{window._pmSet=false}window._pmBan=true;return true}catch(e){return false}}
function pkMapClose(back){if(!window.planMap)return;window.planMap=false;
  if(window._pmBan){window._pmBan=false;const L=window._banLast;if(L&&L[0]==='ok'&&bannerLv==='ok')try{setBanner(...L)}catch(e){}}   /* Wersja 458: pasek – jak przed „trasą na mapie” */""")
rep("""$('pkMap').onclick=()=>{if(!route||!window.planPend)return;window.planMap=true;$('pick').style.display='none';$('pkMapBar').style.display='flex';document.body.classList.add('planmap');barTrip();""",
"""$('pkMap').onclick=()=>{if(!route||!window.planPend)return;window.planMap=true;$('pick').style.display='none';$('pkMapBar').style.display='flex';document.body.classList.add('planmap');barTrip();pmBanSet();""")
rep("""function pkMapUpd(){if(window.planMap)barTrip();""","""function pkMapUpd(){if(window.planMap){barTrip();pmBanSet()}""")
rep("""box.textContent=q?t+' · '+q:t;if(!q)R.fcHit=null;rxTrainShow(R,R.fcHit)}).catch(()=>{});""","""box.textContent=q?t+' · '+q:t;if(!q)R.fcHit=null;rxTrainShow(R,R.fcHit);pmBanSet()}).catch(()=>{});""")
# 3) lakiery
rep("""for(const k in CCOLS){const d=document.createElement('button');d.type='button';d.setAttribute('aria-label',k);""",
"""const CNL={default:'Kolor fabryczny modelu',blue:'Niebieski',red:'Czerwony',green:'Zielony',yellow:'Żółty',orange:'Pomarańczowy',black:'Czarny',white:'Biały',purple:'Fioletowy'};   // Wersja 458: nazwy dla czytnika ekranu
  for(const k in CCOLS){const d=document.createElement('button');d.type='button';d.setAttribute('aria-label',(CNL[k]||COLN[k]||k)+(LOCKS.col[k]&&!lkOk(LOCKS.col[k])?' – zablokowany':''));d.setAttribute('aria-pressed',String(k===colOf(carKind)));""")
rep("""    const L=LOCKS.col[k],lk=L&&!lkOk(L);if(lk){d.style.opacity='.4';d.textContent='🔒';d.style.fontSize='11px';d.title=L.d}""",
"""    const L=LOCKS.col[k],lk=L&&!lkOk(L);if(lk){d.style.opacity='.45';d.classList.add('clk');d.innerHTML=icoSvg('lock');d.title=L.d}   // Wersja 458: kłódka – ikona, nie emoji""")
# 4) osiągnięcia
rep("""<b>'+(done?'✅ ':'🔒 ')+name+'</b>""","""<b><i class="ast'+(done?' ok':'')+'" aria-hidden="true">'+icoSvg(done?'check':'lock')+'</i>'+name+'</b>""")
rep('<span id="ver">wersja 457<','<span id="ver">wersja 458<')
open(dst,'w').write(s);print('zapisano',dst)
