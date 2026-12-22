# Wersja 407: wybór celu w planerze (z podpowiedzi, Enterem albo przyciskiem Dom / Praca / ostatni cel), gdy nie trwa jazda z trasą, od razu
# wyznacza trasę od Twojej pozycji i pokazuje ją w planerze: czas, odległość, godzinę przyjazdu, trasy do wyboru i liczbę przejazdów
# kolejowych („Mniej przejazdów”) – „Jedź” rusza tą trasą, a zamknięcie planera bez „Jedź” ją porzuca. Dotąd przy starcie z GPS trasa liczyła
# się dopiero po „Jedź”, które od razu ruszało – nie było widać ani czasu, ani tras do wyboru. W czasie jazdy z trasą wybór nowego celu
# w planerze, jak dotąd, zmienia trasę dopiero po „Jedź”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""if(k==='to')renderChips();if((k==='from'||k==='to')&&F.from.pt&&F.to.pt)planRoute();else if(/^via/.test(k)&&window.viaReplan)window.viaReplan()};""",
"""if(k==='to')renderChips();
      {const auto=!route||window.planPend;   // Wersja 407: bez jazdy z trasą wybór celu od razu wyznacza trasę (podgląd do „Jedź”)
       if(F.to.pt&&(k==='to'||k==='from')&&(auto||(F.from.pt&&F.to.pt))){planRoute();if(auto)window.planPend=true}
       else if(/^via/.test(k)&&window.viaReplan)window.viaReplan()}};""")
rep("""    b.onclick=()=>pt?pickDest(pt):($('rinfo').textContent='Wybierz cel, a potem dotknij „Zapisz jako…”');c.appendChild(b)};""",
"""    b.onclick=()=>{if(!pt){$('rinfo').textContent='Wybierz cel, a potem dotknij „Zapisz jako…”';return}pickDest(pt);
      if($('pick').style.display!=='none'&&(!route||window.planPend)){planRoute();window.planPend=true}};c.appendChild(b)};   // Wersja 407: od razu trasa""")
rep("""async function planRoute(){""","""window.planPend=false;   // Wersja 407: trasa wyznaczona w planerze po wyborze celu, jeszcze bez „Jedź” (zamknięcie planera ją porzuca)
const planKeep=()=>{const pp=window.planPend,r=planRoute();window.planPend=pp;return r};
async function planRoute(){
  window.planPend=false;""")
rep("""function clearRoute(){""","""function clearRoute(){window.planPend=false;""")
rep("""async function startGps(quiet){""","""async function startGps(quiet){window.planPend=false;   // Wersja 407: ruszenie – to już nie podgląd""")
rep(""" window.viaReplan=()=>{try{if(F.to.pt&&route&&$('pick').style.display!=='none')planRoute()}catch(e){}};""",""" window.viaReplan=()=>{try{if(F.to.pt&&route&&$('pick').style.display!=='none')planKeep()}catch(e){}};""")
rep("""  if(F.from.pt&&F.to.pt)planRoute();""","""  if(F.from.pt&&F.to.pt)planKeep();""")
rep("""$('pickx').onclick=()=>{$('pick').style.display='none';$('sug').innerHTML=''};""",
"""$('pickx').onclick=()=>{$('pick').style.display='none';$('sug').innerHTML='';
  if(window.planPend&&route&&!window.preview){try{if(voiceGo.stop)voiceGo.stop()}catch(e){}clearRoute();try{$('then').style.display='none';setDist('')}catch(e){}}};   // Wersja 407: podgląd bez „Jedź” – porzucony""")
rep('<span id="ver">wersja 406<','<span id="ver">wersja 407<')
open(dst,'w').write(s);print('zapisano',dst)
