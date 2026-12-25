# Wersja 541: „Północ u góry” – mapa się nie obraca, auto (widziane z góry) pokazuje kierunek jazdy, auto na środku ekranu (przed autem tyle
# samo miejsca w każdą stronę), widok płaski (2D). Włączanie: dotknięcie kompasu (gdy mapa nie jest obrócona ręcznie – dotąd nic nie
# robiło), ustawienia „Wygląd i mapa”, głosem („północ u góry”, „kierunek jazdy u góry”). Przycisk 3D wraca do zwykłego widoku jazdy.
# Domyślnie wyłączone – bez zmian dla dotychczasowego widoku (te same obliczenia obrotu, tylko cel „-kierunek jazdy” w jednym miejscu: hdR)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("var freeCam=false,panE=0,panN=0,savedTilt=50,zoomMul=1,rotOff=0,scaleBase=1,zoomBase=17;",
    "var freeCam=false,panE=0,panN=0,savedTilt=50,zoomMul=1,rotOff=0,scaleBase=1,zoomBase=17;\n"
    "var northUp=false;try{northUp=localStorage.getItem('northUp')==='1'}catch(e){}   /* Wersja 541: mapa północą do góry */\n"
    "const hdR=()=>northUp?0:-lastH;   /* 541: docelowy obrót mapy w widoku jazdy (dotąd zawsze -kierunek jazdy) */")
rep("function applyRot(){document.body.classList.toggle('flat',!tiltDeg)}",
    "function applyRot(){if(northUp&&tiltDeg){tiltDeg=0;try{tiltLbl()}catch(e){}}document.body.classList.toggle('flat',!tiltDeg)}   /* 541: północ u góry – zawsze płasko */")
rep("  rotOff=0;tgtRot=-lastH;\n","  rotOff=0;tgtRot=hdR();\n")
rep("$('compass').onclick=()=>{rotOff=0;tgtRot=freeCam?0:-lastH;updRecenter()};",
    "$('compass').onclick=()=>{if(!freeCam&&Math.abs(rotOff)<=3&&!window.preview&&!window.browse){setNorthUp(!northUp);return}rotOff=0;tgtRot=freeCam?0:hdR();updRecenter()};   /* 541: w widoku jazdy kompas przełącza „północ u góry” */\n"
    "function setNorthUp(on,quiet){   /* Wersja 541 */\n"
    "  northUp=!!on;try{localStorage.setItem('northUp',northUp?'1':'0')}catch(e){}\n"
    "  const cb=$('northUp');if(cb)cb.checked=northUp;\n"
    "  if(northUp){tiltDeg=0;tiltDyn=0;tiltOv=tiltGo=null;ovTilt=null;tiltLbl()}else if(!tiltDeg){tiltDeg=50;tiltDyn=0;tiltOv=tiltGo=null;ovTilt=null;tiltLbl()}\n"
    "  applyRot();rotOff=0;if(!freeCam)tgtRot=hdR();updRecenter();\n"
    "  if(!quiet)try{evToast(northUp?'🧭 Północ u góry':'🧭 Kierunek jazdy u góry',northUp?'Mapa się nie obraca. Dotknij kompasu, by wrócić.':'Mapa obraca się z autem.',[],3000)}catch(e){}\n"
    "}")
rep("$('tilt').onclick=()=>{tiltDeg=tiltDeg===0?50:tiltDeg<60?64:0;",
    "$('tilt').onclick=()=>{if(northUp&&tiltDeg===0){setNorthUp(false,1);return}tiltDeg=tiltDeg===0?50:tiltDeg<60?64:0;")
rep("  if(!freeCam)tgtRot=-lastH+rotOff;if(rotInit&&h!=null){curRot=tgtRot;rotInit=false}",
    "  if(!freeCam)tgtRot=hdR()+rotOff;if(rotInit&&h!=null){curRot=tgtRot;rotInit=false}")
rep("      ovwOff();zoomMul=1;rotOff=0;tgtRot=-lastH;ovTilt=","      ovwOff();zoomMul=1;rotOff=0;tgtRot=hdR();ovTilt=")
rep("freeCam=false;panE=panN=0;zoomMul=1;rotOff=0;tgtRot=-lastH;","freeCam=false;panE=panN=0;zoomMul=1;rotOff=0;tgtRot=hdR();")
rep("    if(lp.h!=null&&!isNaN(lp.h)){lastH=lp.h;tgtRot=-lastH}","    if(lp.h!=null&&!isNaN(lp.h)){lastH=lp.h;tgtRot=hdR()}")
rep("  rotOff=angD(-lastH,curRot);tgtRot=curRot;","  rotOff=angD(hdR(),curRot);tgtRot=curRot;")
rep("  g.hd+=(((-lastH-g.hd)%360+540)%360-180)*Math.min(1,fa*1.25);","  g.hd+=(((hdR()-g.hd)%360+540)%360-180)*Math.min(1,fa*1.25);")
rep("  curRot=g.r0+d*k;tgtRot=-lastH;","  curRot=g.r0+d*k;tgtRot=hdR();")
rep("dr=angD(curRot,-lastH),","dr=angD(curRot,hdR()),")
rep("  panGlide={k:0,f:0,hd:-lastH,","  panGlide={k:0,f:0,hd:hdR(),")
rep("const cyFor=()=>dmWant()&&tiltDeg>8?.715:.68;","const cyFor=()=>northUp?.5:dmWant()&&tiltDeg>8?.715:.68;   /* 541: północ u góry – auto na środku */")
rep("if(!on&&!panGlide){cyCur=.68;document.documentElement.style.removeProperty('--cy')}}",
    "if(!on&&!panGlide&&!northUp){cyCur=.68;document.documentElement.style.removeProperty('--cy')}}")
rep("  const cyT=dmOn&&tiltDeg>8&&!(tiltGo&&tiltGo.flat)?.715:.68;","  const cyT=northUp?.5:dmOn&&tiltDeg>8&&!(tiltGo&&tiltGo.flat)?.715:.68;")
rep("      tiltDeg=50;tiltDyn=0;tiltOv=tiltGo=null;ovTilt=null;tiltLbl();applyRot();reply('Widok 3D')}",
    "      if(northUp)setNorthUp(false,1);tiltDeg=50;tiltDyn=0;tiltOv=tiltGo=null;ovTilt=null;tiltLbl();applyRot();reply('Widok 3D')}")
rep("    else if(/(przybliż|przybliz|^(?:powiększ|powieksz)(?: mapę| mape)?$|^(?:bliżej|blizej)$)/.test(t)){$('zin').click()}",
    "    else if(/^(?:(?:mapa|mapę|mape|ustaw mapę|ustaw mape|obróć mapę|obroc mape)\\s+)?(?:północą|polnoca|północ|polnoc|na północ|na polnoc)(?:\\s+(?:do góry|do gory|u góry|u gory|na górze|na gorze))?$|^(?:nie obracaj|zatrzymaj obracanie)(?: mapy)?$/.test(t)){if(!northUp)setNorthUp(true,1);reply('Północ u góry – mapa się nie obraca.')}   /* Wersja 541 */\n"
    "    else if(/^(?:(?:mapa|mapę|mape)\\s+)?(?:kierunek jazdy|przodem|w kierunku jazdy)(?:\\s+(?:do góry|do gory|u góry|u gory))?$|^(?:obracaj|obracanie)(?: mapę| mape| mapy)?$/.test(t)){if(northUp)setNorthUp(false,1);reply('Kierunek jazdy u góry – mapa obraca się z autem.')}   /* 541 */\n"
    "    else if(/(przybliż|przybliz|^(?:powiększ|powieksz)(?: mapę| mape)?$|^(?:bliżej|blizej)$)/.test(t)){$('zin').click()}")
rep("  <label style=\"font-size:.9rem\"><input type=\"checkbox\" id=\"autonight\" checked> Dzień/noc wg słońca</label>\n",
    "  <label style=\"font-size:.9rem\"><input type=\"checkbox\" id=\"autonight\" checked> Dzień/noc wg słońca</label>\n"
    "  <label style=\"font-size:.9rem\"><input type=\"checkbox\" id=\"northUp\"> Północ u góry (mapa się nie obraca)</label>\n")
rep("  mv('look',['night','mapmode','ortoCb','ortoHrSt','zoomSel','theme','uiSize','autonight','dimOn','dmCb','laneCb','crOn','leCb','sigDens','terrSel','det3Sel']);",
    "  mv('look',['night','mapmode','ortoCb','ortoHrSt','zoomSel','theme','uiSize','autonight','northUp','dimOn','dmCb','laneCb','crOn','leCb','sigDens','terrSel','det3Sel']);   /* 541: „Północ u góry” */\n"
    "  {const cb=$('northUp');if(cb){cb.checked=northUp;cb.onchange=()=>setNorthUp(cb.checked)}const c=$('compass');if(c){c.classList.toggle('nu',northUp);c.setAttribute('aria-pressed',northUp?'true':'false');c.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();c.onclick()}})}}")
rep(' <div id="compass"><svg viewBox="0 0 44 44" aria-hidden="true">',
    ' <div id="compass" role="button" tabindex="0" aria-label="Kompas: północ u góry" aria-pressed="false"><svg viewBox="0 0 44 44" aria-hidden="true">')
rep("/* ===== END Wersja 540 ===== */",
    "/* ===== END Wersja 540 ===== */\n"
    "/* ===== Wersja 541 ===== */\n"
    "#compass{cursor:pointer}\n"
    "#compass#compass.nu{box-shadow:0 0 0 2.5px #1a73e8,0 3px 12px rgba(0,0,0,.25)}\n"
    "body.night #compass#compass.nu{box-shadow:0 0 0 2.5px #8ab4f8,0 3px 12px rgba(0,0,0,.4)}\n"
    "/* ===== END Wersja 541 ===== */")
rep("  const cb=$('northUp');if(cb)cb.checked=northUp;\n",
    "  const cb=$('northUp');if(cb)cb.checked=northUp;\n  {const c=$('compass');if(c){c.classList.toggle('nu',northUp);c.setAttribute('aria-pressed',northUp?'true':'false')}}\n")
rep("'Przybliż','Pomniejsz','Pokaż trasę na mapie','Objazd','Wznów trasę','Zamknij','Zakończ trasę','Anuluj']",
    "'Przybliż','Pomniejsz','Północ u góry','Pokaż trasę na mapie','Objazd','Wznów trasę','Zamknij','Zakończ trasę','Anuluj']")
rep('<span id="ver">wersja 540<','<span id="ver">wersja 541<')
open(dst,'w').write(s);print('zapisano',dst)
