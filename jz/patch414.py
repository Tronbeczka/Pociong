# Wersja 414: po usunięciu trasy (zamknięcie planera bez „Jedź”, „Zakończ”, koniec trasy) planer nie pokazuje już starych kart tras, opisu
# trasy, przejazdów, zgłoszeń, pogody i przycisku „Pobierz mapę trasy” – dotąd po ponownym otwarciu planera widać było nieaktualną trasę,
# której karty nic nie robiły. Zamiana startu i celu przy podglądzie trasy z GPS (cel znika) porzuca podgląd
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""rLine.setLatLngs([]);document.body.classList.remove('navr');if(ovw&&!window.preview)recenter();else ovwOff()}""",
"""rLine.setLatLngs([]);document.body.classList.remove('navr');if(ovw&&!window.preview)recenter();else ovwOff();
  try{['altlist','rxinfo','evinfo','wxinfo','dlst','relev'].forEach(id=>{const e=$(id);if(e)e.innerHTML=''});$('rinfo').textContent='';$('dlmap').style.display='none';fuelPlan()}catch(e){}}   // Wersja 414: bez trasy – bez jej opisu w planerze""")
rep("""  a.el.value=b.el.value;a.pt=b.pt;b.el.value=av;b.pt=ap;$('sug').innerHTML='';renderChips();
  $('rinfo').textContent=F.to.pt?'':'Wybierz cel';""","""  a.el.value=b.el.value;a.pt=b.pt;b.el.value=av;b.pt=ap;$('sug').innerHTML='';renderChips();
  if(!(F.from.pt&&F.to.pt)&&window.planPend&&route)clearRoute();   // Wersja 414: podgląd bez celu – porzucony
  $('rinfo').textContent=F.to.pt?'':'Wybierz cel';""")
rep('<span id="ver">wersja 413<','<span id="ver">wersja 414<')
open(dst,'w').write(s);print('zapisano',dst)
