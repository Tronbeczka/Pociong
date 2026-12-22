# Wersja 375: „Pokaż przykładowe ostrzeżenie o pociągu” (ustawienia → Głos i dźwięk, także głosem: „test ostrzeżenia”) – pełnoekranowy alarm
# z napisem „Przykład – tak wygląda ostrzeżenie”, sygnał, wibracja i komunikat głosowy o pociągu (z głośnością ostrzeżeń o pociągach); dotąd
# pierwszy raz alarm widziało się dopiero przy prawdziwym pociągu – teraz można sprawdzić wygląd i głośność przed jazdą
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 373 ===== */""","""/* ===== END Wersja 373 ===== */
/* ===== Wersja 375: przykładowe ostrzeżenie ===== */
#alarm.demo::before{content:'Przykład – tak wygląda ostrzeżenie';position:absolute;left:50%;top:calc(env(safe-area-inset-top,0px) + 28px);transform:translateX(-50%);
  white-space:nowrap;padding:7px 14px;border-radius:999px;background:#fff;color:#a3180f;font:800 .9rem/1.2 Barlow,system-ui,sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25)}
@media (max-height:500px){#alarm.demo::before{content:'Przykład';left:calc(env(safe-area-inset-left,0px) + 14px);transform:none;top:calc(env(safe-area-inset-top,0px) + 24px)}}   /* niski ekran: krótko, w rogu – nie zasłania lampek */
/* ===== END Wersja 375 ===== */""")
rep('<button id="vtest" class="sec" type="button">Sprawdź głos</button>','<button id="vtest" class="sec" type="button">Sprawdź głos</button>\n  <button id="atest" class="sec" type="button">Pokaż przykładowe ostrzeżenie o pociągu</button>')
rep("mv('snd',['sndmode','vsel','vtest','vhelp'","mv('snd',['sndmode','vsel','vtest','atest','vhelp'")
rep("""  const el=$('alarm');if(el.style.display!=='flex'){el.style.display='flex';""","""  const el=$('alarm');el.classList.toggle('demo',id==='demo');   /* Wersja 375: napis „Przykład” tylko przy przykładowym alarmie */
  if(el.style.display!=='flex'){el.style.display='flex';""")
rep("""var setCat;   // przełącza kategorię ustawień ('' = lista)""","""// Wersja 375: przykładowe ostrzeżenie – jak przy prawdziwym pociągu (alarm, sygnał, wibracja, komunikat), z napisem „Przykład”
function alarmDemo(){
  try{closeSettings()}catch(e){}
  if(!$('alarmOn').checked)note('Alarm pełnoekranowy jest wyłączony','Włącz „Alarm pełnoekranowy przy pociągu” w ustawieniach (Głos i dźwięk). Komunikat głosowy brzmi tak:');
  else{alarm.dis=null;let n=0;const tm=setInterval(()=>{if(alarm.dis==='demo'||alarm.id!=='demo'||++n>6){clearInterval(tm);return}showAlarm(40-5*n,400-50*n,'demo')},1000);showAlarm(40,400,'demo')}
  say('t'+Date.now(),'To tylko przykład. Proszę uważać, nadjeżdża pociąg. Przejazd kolejowy za 400 metrów. Proszę zwolnić.',[300,120,300],'Przykład ostrzeżenia o pociągu');
}
var setCat;   // przełącza kategorię ustawień ('' = lista)""")
rep("""$('alOk').onclick=()=>{alarm.dis=alarm.id;$('alarm').style.display='none'};""","""$('alOk').onclick=()=>{alarm.dis=alarm.id;$('alarm').style.display='none'};$('atest').onclick=alarmDemo;   // Wersja 375""")
rep("""    }else if(/(gdzie jestem|gdzie ja jestem|""","""    }else if(/((test|przykład\\S*|przyklad\\S*|sprawdź|sprawdz|pokaż|pokaz)\\s+(\\S+\\s+)?(ostrzeżeni\\S*|ostrzezeni\\S*|alarm\\S*))/.test(t)){alarmDemo()   // Wersja 375
    }else if(/(gdzie jestem|gdzie ja jestem|""")
rep('<span id="ver">wersja 374<','<span id="ver">wersja 375<')
open(dst,'w').write(s);print('zapisano',dst)
