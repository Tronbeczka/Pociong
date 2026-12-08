# Wersja 225: auto dopasowane do drogi (na zdjęciach prawdziwy rozmiar), bliższe przybliżenie (do 40 px/m na zdjęciach), auto widziane z góry zamiast strzałki
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# --- CSS ---
rep("#carIcon.bad .tl{fill:#ff3030;filter:drop-shadow(0 0 6px #f00)}\n",
"""#carIcon.bad .tl{fill:#ff3030;filter:drop-shadow(0 0 6px #f00)}
#carTopW{position:absolute;left:0;top:0;width:0;height:0;overflow:visible;pointer-events:none;display:none;filter:drop-shadow(0 1px 1.5px #000b)}   /* Wersja 225: auto widziane z góry (leży na drodze) */
#carTop{position:absolute;left:0;top:0;transform-origin:0 0}
#carTop svg{display:block;width:100%;height:100%}
#carTop.brk .tl,#carTop.bad .tl{fill:#ff3030}
#carTopAcc{position:absolute;line-height:1;transform:translate(-50%,-50%);filter:drop-shadow(0 1px 1px #0007)}
#carIcon.sm #carPlate{display:none!important}
body.preview #carTopW{display:none!important}
""")
rep("body.nofix #carIcon{opacity:.4;filter:grayscale(1) drop-shadow(0 5px 5px #0009)!important}\n",
"body.nofix #carIcon{opacity:.4;filter:grayscale(1) drop-shadow(0 5px 5px #0009)!important}\nbody.nofix #carTopW{opacity:.4;filter:grayscale(1)}\n")
# --- HTML ---
rep('<div id="carWrap"><div id="carIcon"></div></div>','<div id="carWrap"><div id="carIcon"></div><div id="carTopW"><div id="carTop"></div><div id="carTopAcc"></div></div></div>')
# --- bliższe przybliżenie ---
rep("const clampS=v=>Math.max(MINS,Math.min(5,v));",
"const sMax=()=>(typeof ortoOn!=='undefined'&&ortoOn)?40:5;   // Wersja 225: na zdjęciach lotniczych przybliżenie do 40 px/m (ok. 10 m szerokości ekranu), na rysowanej mapie jak dotąd 5\nconst clampS=v=>Math.max(MINS,Math.min(sMax(),v));")
rep("  zoomMul=Math.max(.0001,Math.min(4,z));",
"  zoomMul=Math.max(.0001,Math.min(16,sMax()/Math.max(.05,scaleBase),z));   // Wersja 225: nie dalej niż największe przybliżenie (dotąd do 4× – przy 2,8 px/m pierwsze „−” po dojściu do granicy nic nie zmieniały)")
# --- ikona auta: strzałka → auto z góry; kierunek auta na ziemi; dopasowanie po ustawieniu ikony ---
rep("function updCarSnap(){\n  const el=$('carIcon');carSnap=null;","function updCarSnap0(){\n  const el=$('carIcon');carSnap=null;")
rep("  const topMode=a=>{const t=el.classList.contains('top'),on=t?Math.abs(a)>48:Math.abs(a)>62;if(on!==t)el.classList.toggle('top',on);return on};",
"  const topMode=a=>{carAng=a;return carTopOn};   // Wersja 225: przy dużym kącie auto widziane z góry (carFit) zamiast strzałki")
rep("    const a=angN(lastH+curRot+yaw);topMode(a);\n","    const a=angN(lastH+curRot+yaw);topMode(a);carHdG=lastH+yaw;\n")
rep("""  carGeo={lat:vf.cam.lat+(lat-vf.cam.lat)*w,lon:vf.cam.lon+(lon-vf.cam.lon)*w};
  el.style.transform='translate(calc(-50% + '+((q.x-q0.x)*w).toFixed(1)+'px),calc(-80% + '+((q.y-q0.y)*w).toFixed(1)+'px)) rotate('+laneYaw.toFixed(1)+'deg)';
}
""","""  carGeo={lat:vf.cam.lat+(lat-vf.cam.lat)*w,lon:vf.cam.lon+(lon-vf.cam.lon)*w};carHdG=brg+laneYaw;
  el.style.transform='translate(calc(-50% + '+((q.x-q0.x)*w).toFixed(1)+'px),calc(-80% + '+((q.y-q0.y)*w).toFixed(1)+'px)) rotate('+laneYaw.toFixed(1)+'deg)';
}
function updCarSnap(){carAng=null;carHdG=lastH;updCarSnap0();try{carFit()}catch(e){errNote('auto na mapie',e)}}   // Wersja 225: po ustawieniu ikony – rozmiar na zdjęciach i auto z góry
""")
# --- auto z góry (wymiary, kształt), dopasowanie ---
rep("function carSvg(k){const c=CARS[k],",open('/tmp/v225/cartop.js').read()+"function carSvg(k){const c=CARS[k],")
rep("  $('carIcon').innerHTML=carSvg(carKind);plateEl();try{buildColRow()}catch(e){}\n","  $('carIcon').innerHTML=carSvg(carKind);plateEl();try{buildColRow()}catch(e){}try{carTopBuild()}catch(e){}\n")
# --- zdjęcia wysokiej rozdzielczości: przy dużym przybliżeniu warstwa bazowa z poziomu 15 ---
rep("let zb=0,RB=null;for(const L of [14,13,12,11,10,9,8]){","let zb=0,RB=null;for(const L of [15,14,13,12,11,10,9,8]){")
rep("  ortoOn=e.checked;LSput('ortoOn',ortoOn);ortoWarned=false;ortoErrN=0;ortoOkN=0;ortoFull=false;ortoShow=false;ortoVer++;vd=null;if(vec)sizeV();ortoHrSt();",
    "  ortoOn=e.checked;LSput('ortoOn',ortoOn);ortoWarned=false;ortoErrN=0;ortoOkN=0;ortoFull=false;ortoShow=false;ortoVer++;vd=null;if(vec)sizeV();ortoHrSt();if(vec)try{setZoom(zoomMul)}catch(_){}   // Wersja 225: inna granica przybliżenia ze zdjęciami i bez")
rep('<span id="ver">wersja 224<','<span id="ver">wersja 225<')
open(dst,'w').write(s);print('zapisano',dst)
