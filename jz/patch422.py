# Wersja 422: „Pokaż trasę na mapie” – w planerze przy wyznaczonej trasie (cel wybrany, jeszcze bez „Jedź”) przycisk pokazuje całą trasę
# i trasy do wyboru na mapie (dotknięcie innej trasy wybiera ją), na dole „Wróć do planera” i „Jedź”; „Wstecz” wraca do planera, a „jedziemy”
# rusza. Dotąd planer zasłaniał mapę i trasy nie było widać przed ruszeniem
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<div id="altlist"></div>""","""<div id="altlist"></div><button id="pkMap" class="sec" type="button" data-ic="map" style="display:none">Pokaż trasę na mapie</button>""")
rep("""<button id="brwBack" type="button" data-ic="gps">Wróć do mojej pozycji (GPS)</button>""","""<button id="brwBack" type="button" data-ic="gps">Wróć do mojej pozycji (GPS)</button>
<div id="pkMapBar"><button id="pkMapBack" type="button">Wróć do planera</button><button id="pkMapGo" type="button" data-ic="nav">Jedź</button></div>""")
rep("""/* ===== END Wersja 387 ===== */""","""/* ===== END Wersja 387 ===== */
/* ===== Wersja 422 ===== */
#pick #pkMap{margin-top:8px}
#pkMapBar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom,0px) + 96px);z-index:950;display:none;gap:10px;animation:cardIn .3s ease}
#pkMapBar button{padding:13px 22px;border-radius:26px;font-weight:600;font-size:1rem;line-height:1.2;white-space:nowrap}
#pkMapBar .ic{width:1.2em;height:1.2em;margin-right:8px;vertical-align:-.26em}
#pkMapBack{background:var(--u-surf);color:var(--u-ink);box-shadow:0 0 0 1px var(--u-hair),var(--u-sh2)}
#pkMapGo{background:var(--u-acc);color:#fff;box-shadow:0 8px 22px rgba(26,104,214,.4)}
body.night #pkMapGo{background:#3b82f6;color:#fff}
/* ===== END Wersja 422 ===== */""")
rep("""  if(!(window.preview||$('pick').style.display!=='none'))return;""","""  if(!(window.preview||window.planMap||$('pick').style.display!=='none'))return;""")
rep("""  const L=planRoute.alts;if(!L||L.length<2||!vf||!(window.preview||$('pick').style.display!=='none'))return;""","""  const L=planRoute.alts;if(!L||L.length<2||!vf||!(window.preview||window.planMap||$('pick').style.display!=='none'))return;""")
rep("""  if(!ov&&L&&L.length>1&&(window.preview||$('pick').style.display!=='none'))for(const r of L){""","""  if(!ov&&L&&L.length>1&&(window.preview||window.planMap||$('pick').style.display!=='none'))for(const r of L){""")
rep("""  const L=planRoute.alts;if(!L||L.length<2||!window.preview)return false;""","""  const L=planRoute.alts;if(!L||L.length<2||!(window.preview||window.planMap))return false;""")
rep("""function showPlanner(){$('evToast').style.display='none';plannerShown=true;""","""function showPlanner(){if(window.planMap){window.planMap=false;$('pkMapBar').style.display='none'}$('evToast').style.display='none';plannerShown=true;""")
rep("""function renderAlts(){""","""function renderAlts(){try{pkMapUpd()}catch(e){}""")
rep("""  try{['altlist','rxinfo','evinfo','wxinfo','dlst','relev'].forEach(id=>{const e=$(id);if(e)e.innerHTML=''});$('rinfo').textContent='';$('dlmap').style.display='none';fuelPlan()}catch(e){}}""",
"""  try{['altlist','rxinfo','evinfo','wxinfo','dlst','relev'].forEach(id=>{const e=$(id);if(e)e.innerHTML=''});$('rinfo').textContent='';$('dlmap').style.display='none';pkMapClose(false);pkMapUpd();fuelPlan()}catch(e){}}""")
rep("""    [()=>op('dlg'),()=>{const n=$('dlgNo');(n.style.display==='none'?$('dlgOk'):n).click()}],""","""    [()=>op('dlg'),()=>{const n=$('dlgNo');(n.style.display==='none'?$('dlgOk'):n).click()}],
    [()=>!!window.planMap,()=>pkMapClose(true)],   // Wersja 422: trasa na mapie – z powrotem do planera""")
rep("""      if(route&&window.preview&&!window.browse){reply('To podgląd trasy z wybranego startu.""","""      if(route&&window.planMap){$('pkMapGo').click();reply('Ruszamy.');return}   // Wersja 422
      if(route&&window.preview&&!window.browse){reply('To podgląd trasy z wybranego startu.""")
rep("""// ---- Wersja 348: przycisk „Wstecz” (Android, gest cofania) zamyka otwarte okno, zamiast zamykać aplikację ----""","""// ---- Wersja 422: trasa na mapie z planera (podgląd przed „Jedź”): cała trasa i trasy do wyboru, „Wróć do planera”, „Jedź” ----
window.planMap=false;
function pkMapUpd(){const b=$('pkMap');if(b)b.style.display=route&&window.planPend&&!window.preview&&!window.planMap?'':'none'}
function pkMapClose(back){if(!window.planMap)return;window.planMap=false;$('pkMapBar').style.display='none';if(back){showPlanner();try{pkMapUpd()}catch(e){}}}
$('pkMap').onclick=()=>{if(!route||!window.planPend)return;window.planMap=true;$('pick').style.display='none';$('pkMapBar').style.display='flex';try{fitFly(false)}catch(e){}};
$('pkMapBack').onclick=()=>pkMapClose(true);
$('pkMapGo').onclick=()=>{pkMapClose(false);$('start').click();try{recenter()}catch(e){}};
// ---- Wersja 348: przycisk „Wstecz” (Android, gest cofania) zamyka otwarte okno, zamiast zamykać aplikację ----""")
rep('<span id="ver">wersja 421<','<span id="ver">wersja 422<')
open(dst,'w').write(s);print('zapisano',dst)
