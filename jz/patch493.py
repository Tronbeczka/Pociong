# Wersja 493: planer – godzina wyjazdu z planu minęła (planer otwarty, trasa niewystartowana): trasa i prognoza same liczą się od teraz
# („Wyjedź o 7:34…” zmienia się na „Wyjedź teraz…” albo „Nie zdążysz…”, „Prognoza na 7:30” – na zwykłą trasę); co 30 s i po otwarciu planera
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function rxRefresh(){   // Wersja 453: godziny przejazdów na liście (wyjazd „teraz”) – co 30 s i po otwarciu planera
""","""function rxRefresh(){   // Wersja 453: godziny przejazdów na liście (wyjazd „teraz”) – co 30 s i po otwarciu planera
  if(route&&window.planPend&&planRoute.dt instanceof Date&&planRoute.dt.getTime()<Date.now()-60000){   /* Wersja 493: godzina wyjazdu z planu minęła – trasa i prognoza od teraz (raz) */
    if(!rxRefresh.rp){rxRefresh.rp=1;Promise.resolve().then(()=>planKeep()).catch(()=>{}).then(()=>{rxRefresh.rp=0})}return}
""")
rep("setInterval(()=>{try{if($('pick').style.display==='none'||planRoute.dt instanceof Date)return;\n",
    "setInterval(()=>{try{if($('pick').style.display==='none')return;if(planRoute.dt instanceof Date){rxRefresh();return}   /* 493: zaplanowany wyjazd – tylko czy jego godzina nie minęła */\n")
rep('<span id="ver">wersja 492<','<span id="ver">wersja 493<')
open(dst,'w').write(s);print('zapisano',dst)
