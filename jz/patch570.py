# Wersja 570: start GPS nie czeka na blokadę wygaszania ekranu – gdy przeglądarka długo (albo wcale) nie odpowiada na prośbę o blokadę,
# śledzenie pozycji i tak rusza od razu (dotąd start GPS czekał na odpowiedź – zawieszona prośba oznaczała brak pozycji i ostrzeżeń);
# tryb HUD korzysta z tej samej blokady co jazda (jedna prośba, ponawiana po zwolnieniu przez system)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  if(!quiet)beep();await wakeOn(!quiet);   /* Wersja 568 */",
    "  if(!quiet)beep();wakeOn(!quiet);   /* Wersja 568; 570: bez czekania – GPS rusza od razu, nawet gdy prośba o blokadę wisi */")
rep("tm=setInterval(upd,250);try{if(navigator.wakeLock)navigator.wakeLock.request('screen').catch(()=>{})}catch(e){}};",
    "tm=setInterval(upd,250);wakeOn(false)};   /* Wersja 570: ta sama blokada wygaszania co w jeździe */")
rep('<span id="ver">wersja 569<','<span id="ver">wersja 570<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
