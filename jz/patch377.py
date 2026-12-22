# Wersja 377: ekran „Zanim ruszysz” – obok „Rozumiem” przycisk „Przykład ostrzeżenia”: od razu przy pierwszym uruchomieniu można zobaczyć i usłyszeć,
# jak wygląda ostrzeżenie o pociągu (to samo co w ustawieniach, wersja 375)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 375 ===== */""","""/* ===== END Wersja 375 ===== */
/* ===== Wersja 377: „Zanim ruszysz” – przycisk „Przykład ostrzeżenia” ===== */
#intro .card>.ibtns{flex:none;display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:12px}   /* obok siebie, gdy jest miejsce; na wąskim ekranie – jeden pod drugim */
#intro .ibtns button{margin-top:0;width:auto;min-width:0}
#intro .ibtns #introOk{flex:999 1 150px}
#intro .ibtns #introDemo{flex:1 1 auto;padding:10px 16px;background:var(--u-surf2,#eef1f5);color:var(--u-ink,#1d2530);font-size:1rem;font-family:Barlow,system-ui,sans-serif;font-weight:700;letter-spacing:0;white-space:nowrap}
/* ===== END Wersja 377 ===== */""")
rep('<button id="introOk">Rozumiem</button>','<div class="ibtns"><button id="introDemo" type="button">Przykład ostrzeżenia</button><button id="introOk">Rozumiem</button></div>')
rep("""  $('about').addEventListener('click',()=>window.introMore());""","""  $('about').addEventListener('click',()=>window.introMore());
  $('introDemo').onclick=()=>{try{alarmDemo()}catch(e){}};   // Wersja 377""")
rep('<span id="ver">wersja 376<','<span id="ver">wersja 377<')
open(dst,'w').write(s);print('zapisano',dst)
