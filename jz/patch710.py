# Wersja 710: korytarz życia – gdy na autostradzie albo drodze ekspresowej (trunk z motorroad=yes) z co najmniej dwoma pasami w naszym kierunku tworzy się korek (najpierw szybka jazda,
# potem co najmniej 12 s poniżej 15 km/h), okienko „🚑 Korek – korytarz życia: pojazdy na lewym pasie – do lewej krawędzi, na pozostałych – do prawej”
# i krótko głosem; tylko w krajach, w których obowiązuje taka zasada (Polska, Niemcy, Austria, Słowenia, Słowacja, Węgry, Luksemburg), nie częściej niż
# co 20 min i nie przy bramkach (do 1,5 km, gdy znane z trasy); można wyłączyć (Ustawienia → Jazda i bateria); liczba pasów z OpenStreetMap (lanes,
# lanes:forward; autostrada bez tagu – 2)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  <label style="font-size:.9rem"><input type="checkbox" id="vigWarn" checked> Przypominaj o e-winiecie przed płatną drogą za granicą</label>""",
    """  <label style="font-size:.9rem"><input type="checkbox" id="vigWarn" checked> Przypominaj o e-winiecie przed płatną drogą za granicą</label>
  <label style="font-size:.9rem"><input type="checkbox" id="rgWarn" checked> Przypominaj o korytarzu życia w korku na autostradzie</label>""")
rep("""  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn','sctOn','sctWarn','vigWarn']);   /* 690: e-winieta */""",
    """  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn','sctOn','sctWarn','vigWarn','rgWarn']);   /* 690: e-winieta */   /* 710: korytarz życia */""")
rep("""['sctWarn',()=>{}],['vigWarn',()=>{}]].forEach(""","""['sctWarn',()=>{}],['vigWarn',()=>{}],['rgWarn',()=>{}]].forEach(""")
rep("""['🎫','toll','warn'],['🏁','flag','info']];""","""['🎫','toll','warn'],['🏁','flag','info'],['🚑','hosp','warn']];   /* 710: korytarz życia */""")
rep("""  return {nm:t.name||'',ref:t.ref||'',jn:(t.junction==='roundabout'||t.junction==='circular')?1:0,p:pts,v:mv,""",
    """  return {nm:t.name||'',ref:t.ref||'',jn:(t.junction==='roundabout'||t.junction==='circular')?1:0,p:pts,v:mv,mw:t.highway==='motorway'||(t.highway==='trunk'&&t.motorroad==='yes')?1:0,ln:lanesDir(t),""")
rep("""function spEntry(t,pts,cc){""","""function lanesDir(t){   // Wersja 710: pasy w kierunku jazdy (jezdnia jednokierunkowa – wszystkie; dwukierunkowa – mniejsza z liczb w obu kierunkach); null – nie wiadomo
  const n=x=>{const v=parseInt(x,10);return v>0&&v<10?v:null};
  if(t.oneway==='yes'||t.oneway==='1'||t.oneway==='-1'||t.highway==='motorway'||t.junction==='roundabout'){const l=n(t.lanes);return l!=null?l:t.highway==='motorway'?2:null}   // autostrada bez tagu – 2 (domyślnie w OSM)
  const f=n(t['lanes:forward']),b=n(t['lanes:backward']);if(f!=null&&b!=null)return Math.min(f,b);
  const l=n(t.lanes);return l!=null&&l>=4?Math.floor(l/2):null;
}
function spEntry(t,pts,cc){""")
rep("""  updLimit(p);
  scaleBase=""","""  updLimit(p);
  try{rgCheck(p)}catch(e){}   // Wersja 710: korytarz życia w korku
  scaleBase=""")
rep("""function bdAhead(al){""","""const RG_C={PL:1,DE:1,AT:1,SI:1,SK:1,HU:1,LU:1};   // Wersja 710: kraje z obowiązkiem korytarza życia: lewy pas – do lewej, pozostałe – do prawej (w Czechach, Szwajcarii, Chorwacji i Belgii źródła się różnią – bez okienka)
function rgCheck(p){   // Wersja 710: korek na autostradzie albo drodze ekspresowej z ≥ 2 pasami w naszym kierunku – przypomnienie o korytarzu życia (nie częściej niż co 20 min)
  if(window.preview||window.browse||demo||!p)return;
  const now=Date.now(),v=(p.speed||0)*3.6,S=rgCheck.s||(rgCheck.s={fast:0,slow:0,said:0});
  if(v>=50){S.fast=now;S.slow=0;return}
  if(v>15){S.slow=0;return}
  if(!S.fast||now-S.fast>180000){S.slow=0;return}   // korek po szybkiej jeździe (ostatnie 3 min) – nie światła w mieście
  if(!S.slow){S.slow=now;return}
  if(now-S.slow<12000||now-S.said<12e5||!featOn('rgWarn'))return;
  const D=vecData;if(!D||!D.SP||!D.SP.length)return;
  const kx=111195*Math.cos(rad(D.lat)),m=spMatch(D,(p.lon-D.lon)*kx,(p.lat-D.lat)*111195,lastH,22);
  if(!m||!m.w||!m.w.mw||!(m.w.ln>=2))return;
  let cc=null;try{cc=ctryAt(p.lat,p.lon)}catch(e){}if(!RG_C[cc])return;
  if(poi.some(x=>x&&x.kind==='toll'&&dist(p.lat,p.lon,x.lat,x.lon)<1500))return;   // kolejka do bramek (punkty na trasie) – to nie korek
  const on=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'};
  if(on('alarm')||on('wait')||$('dlg').classList.contains('open')||/\\bbad\\b/.test($('banner').className)||($('evToast').style.display==='block'&&$('evB').children.length))return;   // ważniejsze na ekranie – przy następnym odczycie
  S.said=now;S.fast=0;S.slow=0;
  evToast('🚑 Korek – korytarz życia','Pojazdy na lewym pasie – do lewej krawędzi, na pozostałych – do prawej.',null,12000);
  try{say('rg','Korek. Zostaw korytarz życia.',[50])}catch(e){}
  try{bbEv('rg',cc+' '+Math.round(v)+' km/h')}catch(e){}
}
function bdAhead(al){""")
rep('<span id="ver">wersja 709<','<span id="ver">wersja 710<')
open(dst,'w').write(s);print('zapisano',dst)
