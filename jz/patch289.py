# Wersja 289: „Gdzie jestem” – wypadek albo awaria auta na drodze. W panelu zgłoszeń (trójkąt) przycisk „Wypadek lub awaria – gdzie jestem, 112”:
# karta z adresem (Photon / TomTom), drogą (numer i nazwa) z kierunkiem jazdy, współrzędnymi GPS i dokładnością; „Zadzwoń 112”, „Udostępnij lokalizację”
# (tekst z adresem, drogą, współrzędnymi i linkiem do mapy), krótkie wskazówki bezpieczeństwa. Polecenie głosowe „gdzie jestem” – karta i odpowiedź głosem.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<div id="repGrid"></div><button id="repBug" type="button">""","""<div id="repGrid"></div><button id="repSos" type="button"></button><button id="repBug" type="button">""")
rep("""/* ===== END Wersja 283 ===== */""","""/* ===== END Wersja 283 ===== */
/* ===== Wersja 289: „Gdzie jestem” – wypadek, awaria, 112 ===== */
#repSos{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;margin-top:10px;padding:13px;border-radius:14px;background:transparent;color:#b3261e;box-shadow:inset 0 0 0 1.5px rgba(211,47,47,.5);font-weight:700;font-size:.95rem}
#repSos .ic{width:20px;height:20px}
body.night #repSos{color:#ff8a80;box-shadow:inset 0 0 0 1.5px rgba(255,138,128,.45)}
#xBoard .whr{margin:6px 0 4px;border-radius:16px;background:var(--u-surf2);padding:2px 14px}
#xBoard .whr>div{padding:10px 0;border-bottom:1px solid var(--u-hair)}
#xBoard .whr>div:last-child{border-bottom:0}
#xBoard .whr small{display:block;font-size:.76rem;color:var(--u-ink2);margin-bottom:2px}
#xBoard .whr b{display:block;font-size:1.02rem;font-weight:600;line-height:1.3;overflow-wrap:anywhere}
#xBoard .whr b.ll{font-family:var(--u-num);font-size:1.12rem;letter-spacing:.01em}
#xBoard .whr b .acc{font-weight:400;color:var(--u-ink2);font-size:.85rem;margin-left:6px}
#xBoard .whr b.wait{color:var(--u-ink2);font-weight:500}
#xBoard .xs.xfn{opacity:1}   /* drobny dopisek: kolor --u-ink2 bez przezroczystości (kontrast 6:1 zamiast 3,9:1) */
/* ===== END Wersja 289 ===== */""")
rep("""function showTrainBoard(t){""","""// ---- Wersja 289: „Gdzie jestem” – wypadek lub awaria na drodze ----
const HD_PL=['północ','północny wschód','wschód','południowy wschód','południe','południowy zachód','zachód','północny zachód'];
function hdWord(h){return h==null||isNaN(h)?'':HD_PL[Math.round((((h%360)+360)%360)/45)%8]}
function whereRoad(p){   // „A4 · Autostrada Wolności” (numer i nazwa bieżącej drogi) albo ''
  try{const r=crInfo(p);if(r&&r.g&&(r.g.rs.length||r.g.nm))return r.g.rs.slice(0,2).map(refTxt).concat(r.g.nm?[r.g.nm]:[]).join(' · ')}catch(e){}
  return '';
}
function whereNow(){   // pozycja do karty: ostatni przyjęty odczyt GPS
  const p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p)return null;
  const mv=(p.speed||0)>2,h=mv?(p.h!=null?p.h:lastH):null;
  return {lat:p.lat,lon:p.lon,acc:p.acc||null,road:whereRoad(p),dir:hdWord(h),ll:p.lat.toFixed(5)+', '+p.lon.toFixed(5)};
}
function showWhere(){
  const w=whereNow();
  if(!w){note('Brak pozycji GPS','Włącz lokalizację – karta pokaże adres i współrzędne do przekazania pod 112.');return null}
  const B=$('xBoard');B.dataset.c='';try{stepListClose()}catch(e){}try{$('repSheet').style.display='none'}catch(e){}
  const esc=x=>String(x).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
  B.innerHTML='<h3><i class="xh bad">'+icoSvg('pin')+'</i><span>Gdzie jestem</span></h3>'
   +'<div class="xs">Wypadek lub awaria? Zadzwoń pod <b>112</b> i przekaż dyspozytorowi to miejsce:</div>'
   +'<div class="whr"><div><small>Adres</small><b id="whAddr" class="wait">Ustalam adres…</b></div>'
   +(w.road?'<div><small>Droga</small><b id="whRoad">'+esc(w.road)+(w.dir?' · kierunek jazdy: '+esc(w.dir):'')+'</b></div>':w.dir?'<div><small>Kierunek jazdy</small><b id="whRoad">'+esc(w.dir)+'</b></div>':'')
   +'<div><small>Współrzędne GPS</small><b class="ll" id="whLL">'+esc(w.ll)+(w.acc?'<span class="acc">±'+Math.max(1,Math.round(w.acc))+' m</span>':'')+'</b></div></div>'
   +'<a id="xTel" href="tel:112" style="display:block;text-align:center;margin-top:10px;padding:14px;border-radius:14px;background:#d32f2f;color:#fff;font-weight:800;text-decoration:none;font-size:1.05rem">'+icoSvg('phone')+' Zadzwoń 112</a>'
   +'<button type="button" id="whShr">'+icoSvg('share')+'<span>Udostępnij lokalizację</span></button>'
   +'<div class="xs xfn">Włącz światła awaryjne i załóż kamizelkę. Trójkąt ostrzegawczy: na autostradzie i drodze ekspresowej ok. 100 m za autem, poza miastem 30–50 m. Na autostradzie wszyscy za barierę.</div>'
   +'<button type="button" id="xBoardX">Zamknij</button>';
  B.style.display='block';
  $('xBoardX').onclick=()=>{B.style.display='none'};
  let addr='';
  const txt=()=>'Potrzebuję pomocy. '+(addr?'Adres: '+addr+'. ':'')+(w.road?'Droga: '+w.road+(w.dir?', kierunek jazdy: '+w.dir:'')+'. ':w.dir?'Kierunek jazdy: '+w.dir+'. ':'')+'Współrzędne: '+w.ll+'. Mapa: https://www.google.com/maps?q='+w.lat.toFixed(5)+','+w.lon.toFixed(5);
  $('whShr').onclick=async()=>{
    try{if(navigator.share){await navigator.share({text:txt()});return}}catch(e){if(e.name==='AbortError')return}
    try{await navigator.clipboard.writeText(txt());$('whShr').querySelector('span').textContent='Skopiowano do schowka ✓'}catch(e){dlg({ic:'copy',title:'Skopiuj',input:txt(),ro:true,ok:'Gotowe',no:false})}
  };
  const pr=revGeo(w.lat,w.lon).then(a=>{addr=a||'';const e=$('whAddr');if(e&&B.style.display==='block'){e.textContent=addr||'Brak adresu w pobliżu – podaj współrzędne';e.classList.remove('wait')}return addr})
    .catch(()=>{const e=$('whAddr');if(e){e.textContent=netOff()?'Brak internetu – podaj współrzędne':'Nie udało się ustalić adresu – podaj współrzędne';e.classList.remove('wait')}return ''});
  return {w,pr};
}
function showTrainBoard(t){""")
rep("""$('repCancel').onclick=()=>{$('repSheet').style.display='none'};""","""$('repCancel').onclick=()=>{$('repSheet').style.display='none'};
{const b=$('repSos');if(b){b.innerHTML=icoSvg('phone')+'<span>Wypadek lub awaria – gdzie jestem, 112</span>';b.onclick=()=>showWhere()}}   // Wersja 289""")
rep("""    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""",
    """    }else if(/(gdzie jestem|gdzie jesteśmy|gdzie jestesmy|moja lokalizacja|moja pozycja|gdzie się znajduję|gdzie sie znajduje)/.test(t)){   // Wersja 289
      const q=showWhere();if(!q){reply('Nie mam jeszcze pozycji GPS');return}
      const a=await Promise.race([q.pr,new Promise(r=>setTimeout(()=>r(''),5000))]);
      reply((a?'Jesteś przy: '+a+'. ':'')+(q.w.road?'Droga '+q.w.road.replace(/ · /g,', ')+(q.w.dir?', kierunek '+q.w.dir:'')+'. ':'')+'Współrzędne są na ekranie.')
    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){reply(navRepeatTxt()||'Nie ma wyznaczonej trasy')   // Wersja 269""")
rep("  gpsOk={lat:c.latitude,lon:c.longitude,t,h:heading,speed};","  gpsOk={lat:c.latitude,lon:c.longitude,t,h:heading,speed,acc};   // acc – dokładność odczytu (wersja 289: karta „Gdzie jestem”)")
rep('<span id="ver">wersja 288<','<span id="ver">wersja 289<')
open(dst,'w').write(s);print('zapisano',dst)
