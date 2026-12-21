# Wersja 325: trasa wyznaczona głosem rusza sama – na przycisku „Jedź” odliczanie 8 s („Jedź · 8”), potem jazda jak po dotknięciu „Jedź”
# (jak w Waze); dotknięcie planera (np. wybór innej trasy) zatrzymuje odliczanie. Dotąd po „jedź do domu” przy otwartym planerze trzeba było
# dotknąć „Jedź”, co przy kierownicy jest niewygodne. Dotyczy „jedź do domu / pracy”, „jedź do …” i „jedź do najbliższej stacji” bez trasy.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function nbGo(o,nm){   // jak „Prowadź tutaj” w podglądzie miejsca: plan trasy od auta""",
"""// ---- Wersja 325: trasa z polecenia głosowego rusza sama po 8 s (odliczanie na „Jedź”); dotknięcie planera zatrzymuje odliczanie ----
function voiceGo(wait){   // wait: czekaj na trasę (planowanie w tle), najwyżej 20 s
  const g=$('go'),P=$('pick');if(!g||!P)return;
  if(voiceGo.stop)voiceGo.stop();
  const vis=()=>getComputedStyle(P).display!=='none';
  if(wait){const t0=Date.now();const w=setInterval(()=>{if(route&&!rerouting&&vis()&&$('rinfo').textContent.indexOf('Trasa:')>=0){clearInterval(w);voiceGo(false)}else if(Date.now()-t0>20000)clearInterval(w)},250);return}
  if(!route||window.preview||window.browse||demo||!vis())return;
  const lab=g.textContent;let n=8,tm=null;
  const stop=()=>{clearInterval(tm);voiceGo.stop=null;g.textContent=lab;P.removeEventListener('pointerdown',stop,true);P.removeEventListener('keydown',stop,true)};
  voiceGo.stop=stop;P.addEventListener('pointerdown',stop,true);P.addEventListener('keydown',stop,true);
  g.textContent=lab+' · '+n;
  tm=setInterval(()=>{
    if(!route||window.preview||window.browse||!vis()){stop();return}
    if(--n>0){g.textContent=lab+' · '+n;return}
    stop();P.style.display='none';exitPreview(true);startGps(false);   // jak „Jedź” (trasa już wyznaczona – bez ponownego planowania)
  },1000);
}
function nbGo(o,nm){   // jak „Prowadź tutaj” w podglądzie miejsca: plan trasy od auta""")
rep("""      try{reply(await planRoute()?'Trasa do '+nm+' gotowa':'Nie udało się wyznaczyć trasy.')}catch(e){reply('Nie udało się wyznaczyć trasy.')}""",
    """      let ok=false;try{ok=await planRoute()}catch(e){}reply(ok?'Trasa do '+nm+' gotowa':'Nie udało się wyznaczyć trasy.');if(ok)voiceGo();   // Wersja 325: rusza sama po 8 s""")
rep("""      reply(ok?'Trasa do: '+(l[0].title||l[0].label):'Nie udało się wyznaczyć trasy.');""",
    """      reply(ok?'Trasa do: '+(l[0].title||l[0].label):'Nie udało się wyznaczyć trasy.');if(ok)voiceGo();   // Wersja 325: rusza sama po 8 s""")
rep("""  const it=L[0],nm=it.o.name||one;nbGo(it.o,nm);""","""  const it=L[0],nm=it.o.name||one;nbGo(it.o,nm);voiceGo(true);   // Wersja 325: po wyznaczeniu trasy – odliczanie na „Jedź”""")
rep('<span id="ver">wersja 324<','<span id="ver">wersja 325<')
open(dst,'w').write(s);print('zapisano',dst)
