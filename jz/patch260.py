# Wersja 260: przełączniki nowych funkcji w ustawieniach (jak w Waze – „Ostrzeżenia na trasie”): ostre zakręty, MOP-y i bramki, parking przy celu
# (Jazda i bateria) oraz nazwa drogi nad paskiem dolnym (Wygląd i mapa). Domyślnie włączone; wybór zapamiętany.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  <label style="font-size:.9rem"><input type="checkbox" id="eco"> Tryb oszczędny baterii</label>""",
"""  <label style="font-size:.9rem"><input type="checkbox" id="eco"> Tryb oszczędny baterii</label>
  <label style="font-size:.9rem"><input type="checkbox" id="cvOn" checked> Ostrzegaj o ostrych zakrętach</label>
  <label style="font-size:.9rem"><input type="checkbox" id="mopOn" checked> MOP-y i bramki na trasie</label>
  <label style="font-size:.9rem"><input type="checkbox" id="pkOn" checked> Proponuj parking przy celu</label>
  <label style="font-size:.9rem"><input type="checkbox" id="crOn" checked> Nazwa drogi nad paskiem dolnym</label>""")
rep("""  mv('drive',['hudBtn','eco']);""","""  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn']);   // Wersja 260: ostrzeżenia i podpowiedzi z wersji 255–259""")
rep("""  mv('look',['night','mapmode','ortoCb','ortoHrSt','zoomSel','theme','uiSize','autonight','dimOn','dmCb','laneCb','leCb',""",
"""  mv('look',['night','mapmode','ortoCb','ortoHrSt','zoomSel','theme','uiSize','autonight','dimOn','dmCb','laneCb','crOn','leCb',""")
rep("""$('camShow').checked=LSget('camShow',true);""","""// Wersja 260: przełączniki funkcji z wersji 250–259 (domyślnie włączone)
[['cvOn',()=>{if(!$('cvOn').checked){cvLast=null;const s=$('sig');if(s&&/zakręt/.test($('sigt').textContent))s.classList.remove('on')}}],
 ['mopOn',()=>{}],['pkOn',()=>{}],['crOn',()=>{try{crVis()}catch(e){}}]].forEach(([id,f])=>{const e=$(id);if(!e)return;e.checked=LSget(id,true);e.onchange=()=>{LSput(id,e.checked);f()}});
function featOn(id){const e=$(id);return !e||e.checked}
$('camShow').checked=LSget('camShow',true);""")
rep("""function curveCheck(p){   // {d, txt, ic} – okienko o zakręcie, gdy trzeba zwolnić
  const v=p.speed||0;if(window.preview||v*3.6<45)return null;""","""function curveCheck(p){   // {d, txt, ic} – okienko o zakręcie, gdy trzeba zwolnić
  const v=p.speed||0;if(window.preview||v*3.6<45||!featOn('cvOn'))return null;""")
rep("""function parkCheck(p){
  if(!route||""","""function parkCheck(p){
  if(!featOn('pkOn'))return;
  if(!route||""")
rep("""function poiAhead(kind,max){
  if(!route||""","""function poiAhead(kind,max){
  if((kind==='mop'||kind==='toll')&&!featOn('mopOn'))return null;   // Wersja 260
  if(!route||""")
rep("""    if((o.kind==='mop'||o.kind==='toll')&&d>3000)continue;   // Wersja 257""","""    if((o.kind==='mop'||o.kind==='toll')&&(d>3000||!featOn('mopOn')))continue;   // Wersja 257 (260: przełącznik)""")
rep("""  const on=!!crK&&!!last&&Date.now()-crSeen<20000&&!oppOn()&&""","""  const on=featOn('crOn')&&!!crK&&!!last&&Date.now()-crSeen<20000&&!oppOn()&&""")
rep('<span id="ver">wersja 259<','<span id="ver">wersja 260<')
open(dst,'w').write(s);print('zapisano',dst)
