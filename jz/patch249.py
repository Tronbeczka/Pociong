# Wersja 249: pasek dolny bez trasy – dotknięcie otwiera planowanie trasy (dotąd nic się nie działo), podpowiedź w pasku.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  m.textContent=new Date().toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
  sb.textContent='Bez trasy';""","""  m.textContent=new Date().toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
  sb.textContent='Dotknij, aby wyznaczyć trasę';   // Wersja 249: dotknięcie paska otwiera planowanie trasy (dotąd „Bez trasy”, dotknięcie nic nie robiło)""")
rep("""$('ovBtn').onclick=routeOverview;$('bmid').onclick=routeOverview;""","""$('ovBtn').onclick=routeOverview;$('bmid').onclick=()=>{if(!route&&!window.preview&&!window.browse&&!demo){showPlanner();return}routeOverview()};   // Wersja 249: bez trasy – planowanie trasy (dotąd dotknięcie nic nie robiło)""")
rep('<span id="ver">wersja 248<','<span id="ver">wersja 249<')
open(dst,'w').write(s);print('zapisano',dst)
