# Wersja 219: zdjęcia lotnicze (ortofotomapa GUGiK z Geoportalu) jako tło mapy – opcja w Ustawieniach → Wygląd i mapa
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)

# --- ustawienie ---
rep("""  <label><input type="checkbox" id="laneCb"> Linie pasów na jezdni (dane z OpenStreetMap)</label>""",
"""  <label><input type="checkbox" id="laneCb"> Linie pasów na jezdni (dane z OpenStreetMap)</label>
  <label><input type="checkbox" id="ortoCb"> Zdjęcia lotnicze zamiast rysowanej mapy (Geoportal, tylko Polska; zużywa więcej danych)</label>""")
rep("mv('look',['night','mapmode','theme',","mv('look',['night','mapmode','ortoCb','theme',")

# --- podpis mapy ---
rep("""function vecAttr(){return '© OpenFreeMap © OpenMapTiles · dane © OpenStreetMap'+(terrK!=='off'&&demSt.mos&&!window.ecoOn&&!lite?' · teren: Mapzen / AWS':'')}""",
"""function vecAttr(){return '© OpenFreeMap © OpenMapTiles · dane © OpenStreetMap'+(terrK!=='off'&&demSt.mos&&!window.ecoOn&&!lite?' · teren: Mapzen / AWS':'')+(ortoOn?' · '+ORTO_ATTR:'')}""")

# --- podpis nie może poszerzać strony (długi napis w jednej linii rozpychał widok na telefonie) ---
rep("border-radius:4px;white-space:nowrap}","border-radius:4px;white-space:normal;width:max-content;max-width:calc(100vw - 20px);box-sizing:border-box;text-align:center}")

# --- paintVec ---
rep("""  c.fillStyle=pal.bg;c.fillRect(0,0,S,S);
  const dm=dmA>.02;""","""  c.fillStyle=pal.bg;c.fillRect(0,0,S,S);
  const OT=ortoOn?ortoPlan(cam,s,S,kx,sh):null,OF=!!(OT&&OT.full);ortoFull=OF;   // Wersja 219: zdjęcia lotnicze; OF – zdjęcia pokrywają całe płótno, więc rysowanej mapy pod nimi nie malujemy
  const dm=dmA>.02;""")
rep("  if(Wd){   // oddalenie","  if(Wd&&!OF){   // oddalenie")
rep("""    const order=['sv','rs','tr','sc','pr','mwl','mw'].filter""","""    if(!OF){   // Wersja 219: przy zdjęciach lotniczych pokrywających płótno – bez rysowanych dróg, budynków i terenu
    const order=['sv','rs','tr','sc','pr','mwl','mw'].filter""")
a="""    if(D.flow){for(const f of D.flow){c.save();c.translate(f.x0,f.y0);c.scale(1,-1);c.globalAlpha=.92;c.drawImage(f.img,0,0,f.w,f.w);c.restore()}}
    c.restore();
"""
rep(a,"""    if(D.flow){for(const f of D.flow){c.save();c.translate(f.x0,f.y0);c.scale(1,-1);c.globalAlpha=.92;c.drawImage(f.img,0,0,f.w,f.w);c.restore()}}
    }
    c.restore();
    if(OT){ortoPaint(c,OT,night);   // zdjęcia; na nich tory (przejazdy kolejowe) i nazwy ulic
      if(P.rail||P.rsv){c.save();c.translate(S/2,S/2);c.scale(s,-s);c.translate(-ox,-oy);c.lineCap='round';c.lineJoin='round';try{drawRailSet(c,P.rail,P.rsv,s,night,rlw)}catch(e){errNote('tory',e)}c.restore()}}
""")
rep("  vd={cam,s,kx,night,dm,dmk:dmK,rot:curRot,data:vecData,wide:wideD,lv:laneVer};",
    "  if(OT&&!vecData)ortoPaint(c,OT,night);\n  vd={cam,s,kx,night,dm,dmk:dmK,rot:curRot,data:vecData,wide:wideD,lv:laneVer,ov:ortoVer};")
rep("||vd.dmk!==dmK||vd.lv!==laneVer;","||vd.dmk!==dmK||vd.lv!==laneVer||vd.ov!==ortoVer;")

# --- na zdjęciach bez pasów dla pieszych i brył budynków (są na zdjęciu) ---
rep("  try{drawZebras()}catch(e){errNote('pasy dla pieszych',e)}","  if(!(vec&&ortoOn&&ortoFull))try{drawZebras()}catch(e){errNote('pasy dla pieszych',e)}")
rep("  drawBuildings3D();\n  drawHeat();","  if(!(vec&&ortoOn&&ortoFull))drawBuildings3D();\n  drawHeat();")

# --- tryb kafelków (Leaflet) ---
rep("""  if(on){if(map.hasLayer(osm))map.removeLayer(osm);if(gmLayer){map.removeLayer(gmLayer);gmLayer=null}}
  else if(gmKey)useGoogle();else if(!map.hasLayer(osm))osm.addTo(map);""",
"""  if(on){if(map.hasLayer(osm))map.removeLayer(osm);if(gmLayer){map.removeLayer(gmLayer);gmLayer=null}if(ortoL&&map.hasLayer(ortoL))map.removeLayer(ortoL);if(vecData)$('attr').textContent=vecAttr()}
  else if(ortoOn)ortoLeaf();else if(gmKey)useGoogle();else if(!map.hasLayer(osm))osm.addTo(map);""")
rep("    if(!rasterOn)return;   // w trakcie wczytywania","    if(!rasterOn||ortoOn)return;   // w trakcie wczytywania")

NEW=r"""
// ================= Wersja 219: zdjęcia lotnicze (ortofotomapa GUGiK z Geoportalu) jako tło mapy =================
// Usługa WMTS Geoportalu w układzie EPSG:3857 ma tę samą siatkę kafelków co mapy internetowe (poziomy 0–19, 256 px). Zdjęcia są danymi otwartymi GUGiK.
// Kafelki wczytujemy jako zwykłe obrazki (bez odczytu pikseli), więc nie wymagają zgody CORS; trzyma je pamięć przeglądarki, nie pamięć map offline.
// Rysowana mapa zostaje pod spodem tam, gdzie zdjęć brak (poza Polską, bez sieci, w trakcie wczytywania). Trasa, przejazdy, tory i nazwy ulic – na zdjęciach.
var ORTO_URL='https://mapy.geoportal.gov.pl/wss/service/PZGIK/ORTO/WMTS/StandardResolution?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=ORTOFOTOMAPA&STYLE=default&FORMAT=image/jpeg&TILEMATRIXSET=EPSG:3857&TILEMATRIX=EPSG:3857:{z}&TILEROW={y}&TILECOL={x}';
var ORTO_BB=[13.8,48.8,24.4,55.0],ORTO_ATTR='zdjęcia © GUGiK';
var ortoOn=LSget('ortoOn',false)===true,ortoVer=0,ortoFull=false,ortoTm=null,ortoErrN=0,ortoOkN=0,ortoWarned=false,ortoL=null;
var ORTO=new Map();   // 'z/x/y' -> {img, st: 0 wczytuje / 1 gotowy / 2 błąd, t, u}
function ortoBump(){if(!ortoTm)ortoTm=setTimeout(()=>{ortoTm=null;ortoVer++},180)}   // nowe zdjęcia: jedno przemalowanie na paczkę kafelków
function ortoWarn(){if(!ortoWarned&&ortoErrN>=8&&ortoOkN===0){ortoWarned=true;note('Zdjęcia lotnicze niedostępne','Geoportal nie odpowiada – pokazuję zwykłą mapę.')}}
function ortoTile(z,x,y,load){
  const k=z+'/'+x+'/'+y,now=performance.now();let o=ORTO.get(k);
  if(o){if(o.st===2&&load&&Date.now()-o.t>45000){ORTO.delete(k);o=null}else{o.u=now;return o}}
  if(!load)return null;
  const img=new Image();o={img,st:0,t:Date.now(),u:now,dead:false};ORTO.set(k,o);
  img.onload=()=>{if(o.dead)return;if(img.naturalWidth>0){o.st=1;ortoOkN++}else{o.st=2;o.t=Date.now()}ortoBump()};
  img.onerror=()=>{if(o.dead)return;o.st=2;o.t=Date.now();ortoErrN++;ortoBump();ortoWarn()};
  img.src=ORTO_URL.replace('{z}',z).replace('{x}',x).replace('{y}',y);
  return o;
}
function ortoTrim(){   // najdawniej używane kafelki wyrzucamy (wczytywane – przerywamy)
  const a=[...ORTO.entries()].sort((p,q)=>p[1].u-q[1].u);
  for(let i=0;i<a.length-220;i++){const o=a[i][1];o.dead=true;if(o.st===0)try{o.img.src=''}catch(e){}ORTO.delete(a[i][0])}
}
function ortoPlan(cam,s,S,kx,sh){   // kafelki zdjęć dla płótna S×S px wokół cam przy skali s (px/m); brakujące zastępuje wycinek wczytanego kafelka niższego poziomu
  // Dwie warstwy: całe płótno (najwyżej 64 kafelki, w 3D zwykle poziom niżej) i ostrzejsza – wokół auta i przed nim (najwyżej 64 kafelki w pełnej rozdzielczości ekranu).
  const cl=kx/111195,tf=(lat,lon,n)=>[(lon+180)/360*n,(1-Math.log(Math.tan(rad(lat))+1/Math.cos(rad(lat)))/Math.PI)/2*n];
  const zt=Math.max(6,Math.min(19,Math.round(Math.log2(156543.03*cl*s*vq))));   // piksel zdjęcia ≈ piksel ekranu
  const box=(px0,py0,px1,py1)=>[cam.lon+(px0-S/2)/s/kx,cam.lon+(px1-S/2)/s/kx,Math.max(-85,cam.lat-(py1-S/2)/s/111195),Math.min(85,cam.lat-(py0-S/2)/s/111195)];
  const rng=(z,b)=>{const n=2**z,a=tf(b[3],b[0],n),c=tf(b[2],b[1],n);return [Math.floor(a[0]),Math.floor(c[0]),Math.floor(a[1]),Math.floor(c[1])]};
  const B=box(0,0,S,S);let z=zt,R;
  for(;;){R=rng(z,B);if((R[1]-R[0]+1)*(R[3]-R[2]+1)<=64||z<=6)break;z--}
  const L=[],want=[];let full=true;
  const tiles=(z,R,fine)=>{
    const n=2**z,lonOf=x=>x/n*360-180,latOf=y=>Math.atan(Math.sinh(Math.PI*(1-2*y/n)))*180/Math.PI;
    for(let y=R[2];y<=R[3];y++)for(let x=R[0];x<=R[1];x++){
      const w0=lonOf(x),w1=lonOf(x+1),n0=latOf(y),n1=latOf(y+1);
      const dx=S/2+s*(w0-cam.lon)*kx,dy=S/2-s*(n0-cam.lat)*111195,dw=s*(w1-w0)*kx,dh=s*(n0-n1)*111195;
      if(w1<ORTO_BB[0]||w0>ORTO_BB[2]||n0<ORTO_BB[1]||n1>ORTO_BB[3]){if(!fine)full=false;continue}   // poza zasięgiem zdjęć
      want.push({z,x,y,d:Math.hypot(dx+dw/2-S/2,dy+dh/2-S/2)+(fine?1e6:0)});
      const o=ortoTile(z,x,y,false);
      if(o&&o.st===1){L.push({img:o.img,sx:0,sy:0,sw:256,sh:256,dx,dy,dw,dh});continue}
      if(fine)continue;   // ostrzejszy kafelek jeszcze się wczytuje – pod spodem zostaje zwykły
      let got=false;
      for(let d=1;d<=5&&z-d>=0;d++){const ax=x>>d,ay=y>>d,p=ortoTile(z-d,ax,ay,false);
        if(p&&p.st===1){const f=256/(1<<d);L.push({img:p.img,sx:(x-(ax<<d))*f,sy:(y-(ay<<d))*f,sw:f,sh:f,dx,dy,dw,dh});got=true;break}}
      if(!got)full=false;
    }
  };
  tiles(z,R,false);
  if(zt>z){   // okno ostrzejszych zdjęć: środek między autem a środkiem płótna (w 3D płótno sięga dalej przed auto)
    const tp=s*kx*360/2**zt,h=3.5*tp,she=sh?sh[0]:0,shn=sh?sh[1]:0,cx=S/2-she/2,cy=S/2+shn/2;
    const RF=rng(zt,box(cx-h,cy-h,cx+h,cy+h));
    if((RF[1]-RF[0]+1)*(RF[3]-RF[2]+1)<=64)tiles(zt,RF,true);
  }
  want.sort((a,b)=>a.d-b.d);for(const q of want)ortoTile(q.z,q.x,q.y,true);   // najpierw pokrycie całego płótna (od środka), potem ostrzejsze
  if(ORTO.size>300)ortoTrim();
  return {L,full,z,zt};
}
function ortoPaint(c,OT,night){
  if(!OT.L.length)return;
  c.save();c.imageSmoothingEnabled=true;
  for(const t of OT.L){try{c.drawImage(t.img,t.sx,t.sy,t.sw,t.sh,t.dx-.3,t.dy-.3,t.dw+.6,t.dh+.6)}catch(e){}}   // 0,3 px zakładki – bez szczelin między kafelkami
  if(night){c.fillStyle='rgba(6,10,26,.45)';c.beginPath();for(const t of OT.L)c.rect(t.dx-.3,t.dy-.3,t.dw+.6,t.dh+.6);c.fill()}   // nocą przyciemnione
  c.restore();
}
function ortoLeaf(){   // tryb kafelków (Leaflet): zdjęcia nad mapą OSM (poza Polską widać OSM)
  if(vec||!rasterOn){if(ortoL&&map.hasLayer(ortoL))map.removeLayer(ortoL);return}
  if(ortoOn){
    if(!ortoL)ortoL=L.tileLayer(ORTO_URL,{maxZoom:20,maxNativeZoom:19,bounds:[[ORTO_BB[1],ORTO_BB[0]],[ORTO_BB[3],ORTO_BB[2]]],attribution:ORTO_ATTR,zIndex:5});
    if(gmLayer){map.removeLayer(gmLayer);gmLayer=null}
    if(!map.hasLayer(osm))osm.addTo(map);
    if(!map.hasLayer(ortoL))ortoL.addTo(map);
    $('attr').textContent=osmAttr+' · '+ORTO_ATTR;
  }else{
    if(ortoL&&map.hasLayer(ortoL))map.removeLayer(ortoL);
    if(gmKey)useGoogle();else{if(!map.hasLayer(osm))osm.addTo(map);$('attr').textContent=osmAttr}
  }
}
{const e=$('ortoCb');if(e){e.checked=ortoOn;e.onchange=()=>{
  ortoOn=e.checked;LSput('ortoOn',ortoOn);ortoWarned=false;ortoErrN=0;ortoOkN=0;ortoFull=false;ortoVer++;vd=null;
  ortoLeaf();
  if(vec&&vecData)$('attr').textContent=vecAttr();
}}}
"""
i=s.rindex('</script>');s=s[:i]+NEW+s[i:]
rep('<span id="ver">wersja 218<','<span id="ver">wersja 219<')
open(dst,'w').write(s);print('zapisano',dst)
