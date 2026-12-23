# Wersja 440: czytnik ekranu – okienka z komunikatami (np. „Zapisano jako Dom”, „Zmieniono nazwę miejsca”, pytania) są odczytywane same
# (niewidoczny obszar „status”), a opis trasy w planerze („Szukam…”, „Trasa: 21 min · …”, błędy) – po każdej zmianie; dotąd czytnik ich nie
# ogłaszał, trzeba było je odszukać na ekranie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 436 ===== */""","""/* ===== END Wersja 436 ===== */
/* ===== Wersja 440 ===== */
.srOnly{position:absolute!important;width:1px!important;height:1px!important;margin:-1px!important;padding:0!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;border:0!important}
/* ===== END Wersja 440 ===== */""")
rep("""<div id="rinfo">""","""<div id="rinfo" role="status" aria-live="polite">""")
rep("""<div id="evToast">""","""<div id="srLive" class="srOnly" role="status" aria-live="polite"></div><div id="evToast">""")
rep("""function evToast(t1,t2,btns,ms){""","""function srSay(t){   /* Wersja 440: komunikat dla czytnika ekranu (obszar „status”; ten sam tekst drugi raz też jest ogłaszany) */
  const e=$('srLive');if(!e)return;e.textContent='';clearTimeout(srSay.t);srSay.t=setTimeout(()=>{e.textContent=String(t||'')},60)}
function evToast(t1,t2,btns,ms){""")
rep("""  el.style.display='block';try{evPlace()}catch(e){}clearTimeout(evToast.t);evToast.t=setTimeout(()=>{$('evToast').style.display='none'},ms||6000);""","""  el.style.display='block';try{evPlace()}catch(e){}clearTimeout(evToast.t);evToast.t=setTimeout(()=>{$('evToast').style.display='none'},ms||6000);
  try{srSay([k.txt,t2].filter(Boolean).join('. '))}catch(e){}   // Wersja 440""")
rep('<span id="ver">wersja 439<','<span id="ver">wersja 440<')
open(dst,'w').write(s);print('zapisano',dst)
