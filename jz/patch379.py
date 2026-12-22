# Wersja 379: przystanki w planerze – przy każdym przystanku przycisk ✕ („Usuń przystanek”): usuwa go, dalsze przesuwają się w górę, puste
# dodatkowe pole znika, a „Dodaj przystanek” wraca (dotąd raz dodanego pola nie dało się schować, a przystanek trzeba było kasować z klawiatury).
# „Dodaj przystanek” przy pustym polu przystanku przenosi do niego kursor (dotąd dokładał kolejne puste pole), przy nowym polu – też kursor w nim.
# Gdy w planerze widać już wyznaczoną trasę, wybór przystanku z podpowiedzi albo jego usunięcie od razu liczy trasę od nowa (dotąd czas i
# trasa na mapie zostawały stare do „Jedź”, a opis trasy znikał).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
VX='<button class="sec vx" type="button" aria-label="Usuń przystanek" data-ic="x"></button>'
rep("""<input id="via" placeholder="Przystanek po drodze (opcjonalnie)" autocomplete="off"></div>""",
"""<input id="via" placeholder="Przystanek po drodze (opcjonalnie)" autocomplete="off">"""+VX+"""</div>""")
rep("""<input id="via2" placeholder="Drugi przystanek" autocomplete="off"></div>""",
"""<input id="via2" placeholder="Drugi przystanek" autocomplete="off">"""+VX+"""</div>""")
rep("""<input id="via3" placeholder="Trzeci przystanek" autocomplete="off"></div>""",
"""<input id="via3" placeholder="Trzeci przystanek" autocomplete="off">"""+VX+"""</div>""")
rep("""/* ===== END Wersja 377 ===== */""","""/* ===== END Wersja 377 ===== */
/* ===== Wersja 379 ===== */
#pick .pkRoute #via:placeholder-shown+.vx{display:none}
#pick .pkRoute .fld .vx svg,#pick .pkRoute .fld .vx .ic{width:18px;height:18px}
/* ===== END Wersja 379 ===== */""")
rep("""    d.onclick=()=>{F[k].el.value=it.label;F[k].pt={lat:it.lat,lon:it.lon,label:it.label};box.innerHTML='';$('rinfo').textContent='';if(k==='to')renderChips();if((k==='from'||k==='to')&&F.from.pt&&F.to.pt)planRoute()};""",
"""    d.onclick=()=>{F[k].el.value=it.label;F[k].pt={lat:it.lat,lon:it.lon,label:it.label};box.innerHTML='';$('rinfo').textContent='';if(k==='to')renderChips();if((k==='from'||k==='to')&&F.from.pt&&F.to.pt)planRoute();else if(/^via/.test(k)&&window.viaReplan)window.viaReplan()};   // Wersja 379: przystanek – trasa od nowa""")
rep("""// --- dodawanie przystanków ---
{let shown=0;$('addvia').onclick=()=>{
  if(shown===0){$('via2w').style.display='flex';shown=1}
  else if(shown===1){$('via3w').style.display='flex';shown=2;$('addvia').style.display='none'}
}}""",
"""// --- dodawanie i usuwanie przystanków ---
// Wersja 379: ✕ przy przystanku usuwa go (dalsze przesuwają się w górę, ostatnie dodatkowe pole znika, „Dodaj przystanek” wraca); „Dodaj przystanek”
// przy pustym polu przystanku przenosi do niego kursor, zamiast dokładać kolejne puste pole; trasa pokazana w planerze liczy się od nowa po zmianie przystanku
{const VK=['via','via2','via3'],VW=[null,'via2w','via3w'];
 const vis=()=>1+($('via2w').style.display==='flex'?1:0)+($('via3w').style.display==='flex'?1:0);
 const sync=()=>{$('addvia').style.display=vis()>=3?'none':''};
 window.viaReplan=()=>{try{if(F.to.pt&&route&&$('pick').style.display!=='none')planRoute()}catch(e){}};
 $('addvia').onclick=()=>{
   const n=vis();let k=VK.slice(0,n).find(q=>!F[q].el.value.trim());
   if(!k&&n<3){$(VW[n]).style.display='flex';k=VK[n]}
   sync();if(k)try{F[k].el.focus()}catch(e){}
 };
 document.querySelectorAll('#pick .vx').forEach(b=>b.onclick=()=>{
   const i=VK.indexOf(b.parentNode.querySelector('input').id),n=vis();if(i<0||i>=n)return;
   const had=!!F[VK[i]].pt;
   for(let j=i;j<n-1;j++){F[VK[j]].el.value=F[VK[j+1]].el.value;F[VK[j]].pt=F[VK[j+1]].pt}
   const L=F[VK[n-1]];L.el.value='';L.pt=null;if(n>1)$(VW[n-1]).style.display='none';
   sync();clearTimeout(sugTimer);sugTok++;$('sug').innerHTML='';
   try{$('addvia').focus({preventScroll:true})}catch(e){}   // przycisk znika razem z polem – fokus nie ginie (czytnik ekranu, klawiatura)
   if(had)window.viaReplan();
 });
}""")
rep('<span id="ver">wersja 378<','<span id="ver">wersja 379<')
open(dst,'w').write(s);print('zapisano',dst)
