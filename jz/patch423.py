# Wersja 423: trasa na mapie z planera – dopracowanie: prędkościomierz i znak ograniczenia schowane (dotąd przycisk „Wróć do planera”
# na nie nachodził); przyciski po lewej, nad dolnym paskiem (dotąd na środku – w pionie dotykały przycisku „3D”, w poziomie leżały na trasie
# i szpilce celu); widok trasy obok nich (w poziomie) albo nad nimi (w pionie); dolny pasek od razu z czasem, drogą i przyjazdem wybranej trasy
# (bez odczytu GPS zostawał napis „Dotknij, aby wyznaczyć trasę”), a po usunięciu trasy – bez jej opisu; przyciski na wysokości prędkościomierza
# (w poziomie dotykały mikrofonu), na wąskim ekranie „Wróć” (sięgały przycisku 3D); tabliczki drogi schowane, karta pociągu nad przyciskami
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 422 ===== */""","""/* ===== END Wersja 422 ===== */
/* ===== Wersja 423 ===== */
body.planmap #speed,body.planmap #lim,body.planmap #limn{display:none!important}
#pkMapBar{left:calc(14px + env(safe-area-inset-left,0px));transform:none}   /* po lewej, w miejscu prędkościomierza (wysokość jak on – restack) – z dala od przycisków po prawej */
#pkMapBar.short button{padding-left:18px;padding-right:18px}#pkMapBar.short .pkL{display:none}   /* wąski ekran: „Wróć” zamiast „Wróć do planera” (obok przycisku 3D) */
body.planmap #curRoad,body.planmap #oppBox{display:none!important}   /* tabliczki bieżącej drogi i odcinkowego pomiaru prędkości – przy jeździe; w podglądzie stałyby na przyciskach */
/* ===== END Wersja 423 ===== */""")
rep("""  if(pk&&pk.top>H*.2)bot=Math.min(bot,pk.top-14);   // panel planera zasłania dół ekranu""","""  if(pk&&pk.top>H*.2)bot=Math.min(bot,pk.top-14);   // panel planera zasłania dół ekranu
  {const mb=shown('pkMapBar');if(mb&&mb.top>H*.4)bot=Math.min(bot,mb.top-24)}   /* Wersja 423: trasa na mapie z planera – nad przyciskami */""")
rep("""    let xr=0;for(const id of ['top','nextStrip','bar','stepList']){const q=shown(id);if(q&&q.right<W*.8)xr=Math.max(xr,q.right)}""",
"""    let xr=0;for(const id of ['top','nextStrip','bar','stepList','pkMapBar']){const q=shown(id);if(q&&q.right<W*.8)xr=Math.max(xr,q.right)}""")
rep("""$('pkMap').onclick=()=>{if(!route||!window.planPend)return;window.planMap=true;$('pick').style.display='none';$('pkMapBar').style.display='flex';try{fitFly(false)}catch(e){}};""",
"""$('pkMap').onclick=()=>{if(!route||!window.planPend)return;window.planMap=true;$('pick').style.display='none';$('pkMapBar').style.display='flex';document.body.classList.add('planmap');try{fitFly(false)}catch(e){}};""")
rep("""function pkMapClose(back){if(!window.planMap)return;window.planMap=false;$('pkMapBar').style.display='none';""","""function pkMapClose(back){if(!window.planMap)return;window.planMap=false;$('pkMapBar').style.display='none';document.body.classList.remove('planmap');""")
rep("""function showPlanner(){if(window.planMap){window.planMap=false;$('pkMapBar').style.display='none'}""","""function showPlanner(){if(window.planMap){window.planMap=false;$('pkMapBar').style.display='none';document.body.classList.remove('planmap')}""")
rep("""function pkMapUpd(){""","""function pkMapUpd(){if(window.planMap)barTrip();   /* Wersja 423: inna trasa wybrana na mapie – jej czas na dolnym pasku */""")
rep("""document.body.classList.add('planmap');try{fitFly(false)}catch(e){}};""","""document.body.classList.add('planmap');barTrip();try{window.fitUI()}catch(e){}try{fitFly(false)}catch(e){}};   /* Wersja 423: dolny pasek – czas, droga i przyjazd tej trasy (bez odczytu GPS zostawał „Dotknij, aby wyznaczyć trasę”) */""")
rep("""pkMapClose(false);pkMapUpd();fuelPlan()}catch(e){}}   // Wersja 414""","""pkMapClose(false);pkMapUpd();fuelPlan()}catch(e){}barTrip()}   /* Wersja 423: dolny pasek bez opisu usuniętej trasy */   // Wersja 414""")
rep("""<div id="pkMapBar"><button id="pkMapBack" type="button">Wróć do planera</button>""","""<div id="pkMapBar"><button id="pkMapBack" type="button" aria-label="Wróć do planera">Wróć<span class="pkL"> do planera</span></button>""")
rep("""    put(tc,'left',land?limL+lw+10:12+sw+10,z);put(tc,'right',(land?10:12)+rw+8,z);put(tc,'bottom',base,z);""","""    put(tc,'left',land?limL+lw+10:12+sw+10,z);put(tc,'right',(land?10:12)+rw+8,z);put(tc,'bottom',base,z);
    {const pm=g('pkMapBar');if(pm&&pm.style.display==='flex'){   /* Wersja 423: trasa na mapie z planera – przyciski na wysokości prędkościomierza (w poziomie dotykały przycisku mikrofonu);
        na wąskim ekranie krótszy napis, gdy sięgałyby przycisku 3D; karta pociągu nad nimi */
      put(pm,'bottom',base);pm.classList.remove('short');const pr=pm.getBoundingClientRect(),rr=rf.getBoundingClientRect();
      if(!land&&rr.width>0&&pr.right>rr.left-10)pm.classList.add('short');
      if(shown(tc))put(tc,'bottom',base+pr.height+10,z)}}""")
rep('<span id="ver">wersja 422<','<span id="ver">wersja 423<')
open(dst,'w').write(s);print('zapisano',dst)
