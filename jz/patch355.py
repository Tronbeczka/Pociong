# Wersja 355: pierwsze uruchomienie – prośba przeglądarki o lokalizację pojawiała się od razu, na ekranie ładowania i nad „Zanim ruszysz”, zanim
# było wiadomo, po co aplikacji lokalizacja (łatwo odmówić, a potem aplikacja nie ostrzega). Teraz, gdy przeglądarka jeszcze nie pytała, GPS
# włącza się po „Rozumiem” (prośba w odpowiedzi na dotknięcie), a nad przyciskiem jest wyjaśnienie: „Po dotknięciu „Rozumiem” przeglądarka
# zapyta o lokalizację…”. Gdy dostęp już jest (albo to kolejne uruchomienie) – jak dotąd, od razu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 352 ===== */""","""/* ===== END Wersja 352 ===== */
/* ===== Wersja 355: „Zanim ruszysz” – wyjaśnienie prośby o lokalizację ===== */
#intro .iloc{flex:none;margin:10px 0 0;padding:9px 12px;border-radius:12px;background:var(--u-accSoft,#e6effd);color:var(--u-ink,#1d2530);font-size:.9rem;line-height:1.35}
#intro .iloc[hidden]{display:none}
@media (orientation:landscape) and (max-height:500px){   /* w poziomie ciaśniejszy nagłówek i wyjaśnienie – więcej miejsca na punkty */
  #intro .card{padding:14px 18px 12px}
  #intro .ih{margin-bottom:4px}
  #intro .ih svg{width:32px;height:32px}
  #intro .ih h2{font-size:1.3rem}
  #intro .iloc{margin-top:6px;padding:6px 10px;font-size:.84rem;line-height:1.3}
}
/* ===== END Wersja 355 ===== */""")
rep('</ul><div class="imore" aria-hidden="true">Przewiń, aby przeczytać wszystkie punkty ↓</div><button id="introOk"',
    '</ul><div class="imore" aria-hidden="true">Przewiń, aby przeczytać wszystkie punkty ↓</div><p id="introLoc" class="iloc" hidden>Po dotknięciu „Rozumiem” przeglądarka zapyta o dostęp do lokalizacji. Zezwól – bez niego aplikacja nie ostrzeże o pociągach.</p><button id="introOk"')
rep("setTimeout(()=>{if(navigator.geolocation&&watchId==null&&!demo)startGps(true)},400);",
    """setTimeout(async()=>{   // Wersja 355: przy pierwszym uruchomieniu, gdy przeglądarka jeszcze nie pytała o lokalizację – GPS dopiero po „Rozumiem”
  if(!navigator.geolocation||watchId!=null||demo)return;
  let first=false;try{first=localStorage.getItem('intro1')!=='1'}catch(e){}
  if(first&&getComputedStyle($('intro')).display!=='none'){
    let st='prompt';try{if(navigator.permissions&&navigator.permissions.query)st=(await navigator.permissions.query({name:'geolocation'})).state}catch(e){}
    if(st==='prompt'){window.gpsAfterIntro=true;try{$('introLoc').hidden=false;if(window.introMore)window.introMore()}catch(e){}return}
  }
  if(watchId==null&&!demo)startGps(true);
},400);""")
rep("  $('introOk').onclick=()=>{el.style.display='none';try{localStorage.setItem('intro1','1')}catch(e){}};",
    "  $('introOk').onclick=()=>{el.style.display='none';try{localStorage.setItem('intro1','1')}catch(e){}\n    if(window.gpsAfterIntro){window.gpsAfterIntro=false;try{$('introLoc').hidden=true}catch(e){}if(watchId==null&&!demo)startGps(true)}};   // Wersja 355")
rep("if(dt>7000||(dt>(window.__spMin||1200)&&(window.gpsErr||","if(dt>7000||(dt>(window.__spMin||1200)&&(window.gpsErr||window.gpsAfterIntro||")
rep('<span id="ver">wersja 354<','<span id="ver">wersja 355<')
open(dst,'w').write(s);print('zapisano',dst)
