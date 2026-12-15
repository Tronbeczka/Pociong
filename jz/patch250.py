# Wersja 250: numery dróg (tablice jak na polskich drogowskazach) i kierunki z drogowskazów we wskazówkach, kierunek w zapowiedzi zjazdu,
# nazwa i numer bieżącej drogi nad paskiem dolnym; okienko znaku przy drodze zawsze pod górnym paskiem (dotąd chowało się pod nim i pod podglądem skrzyżowania).
# Styl: /tmp/design/v250.css.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css=open('/tmp/design/v250.css').read()
rep("""/* ===== END Wersja 248 ===== */
</style>""","""/* ===== END Wersja 248 ===== */
"""+css+"""</style>""")
rep('<div id="attr"></div>','<div id="attr"></div>\n<div id="curRoad"></div>')

# --- numery dróg i kierunki: pomocnicze ---
rep("""function navStep(st,far){   // far: do tego manewru jest jeszcze kawałek drogi (dla dojazdu: „Cel podróży” zamiast „Dojechałeś”)""",
"""// ---- Wersja 250: numery dróg i kierunki z drogowskazów ----
// Numer drogi pokazujemy jak na polskiej tablicy: A i S (autostrady, ekspresowe) oraz drogi krajowe (1–2 cyfry) – czerwona, wojewódzkie (3 cyfry) – żółta,
// międzynarodowe (E) – zielona. Numery dróg powiatowych i gminnych (np. 1972D) nie są oznakowane tablicami – pomijamy je.
function refN(r){return String(r||'').replace(/\\s+/g,'').toUpperCase().replace(/^D[KW](?=\\d)/,'')}   // „A 4” → A4, „DK94” → 94, „DW455” → 455
function refCls(r){return /^[AS]\\d{1,2}[A-Z]?$/.test(r)||/^\\d{1,2}$/.test(r)?'rK':/^\\d{3}$/.test(r)?'rW':/^E\\d{2,3}$/.test(r)?'rE':''}
function refsOf(s){const o=[];String(s||'').split(/[;,]/).forEach(x=>{x=refN(x);if(x&&refCls(x)&&!o.includes(x))o.push(x)});return o}
function refLike(s){const t=String(s||'').split(/[;,]/).map(refN).filter(Boolean);return t.length>0&&t.every(x=>/^[A-Z]{0,2}\\d{1,4}[A-Z]?$/.test(x))}   // sam numer drogi w miejscu nazwy ulicy
function refTxt(r){return /^\\d{1,2}$/.test(r)?'DK'+r:/^\\d{3}$/.test(r)?'DW'+r:r}   // numer w zwykłym tekście (linia „Potem”, ekran HUD)
function destOf(s){   // kierunki z drogowskazów. OSRM: „A4, 5: Katowice, Wrocław” (numery dróg: miejscowości); TomTom: sam napis z drogowskazu
  s=String(s||'');const i=s.indexOf(':');let rs=[],to=[];
  if(i>=0){rs=refsOf(s.slice(0,i));to=s.slice(i+1).split(/[,;]/)}
  else s.split(/[,;]/).forEach(x=>{const n=refN(x);if(!n)return;if(refCls(n)){if(!rs.includes(n))rs.push(n)}else if(!refLike(n))to.push(x)});
  to=to.map(x=>x.trim()).filter((x,k,a)=>x&&a.indexOf(x)===k);
  return {rs,to};
}
function roadSign(name,ref){   // nazwa drogi i jej numery (bez numeru powtórzonego w miejscu nazwy)
  let nm=String(name||'').trim(),rs=refsOf(ref);
  if(nm&&refLike(nm)){if(!rs.length)rs=refsOf(nm);nm=''}
  return {nm,rs};
}
function stepSign(st){   // tablice i napis po czasowniku wskazówki: numer i nazwa drogi, a na zjazdach i rozwidleniach – kierunek z drogowskazu
  const D=destOf(st.dest),g=roadSign(st.name,st.ref);
  const ramp=/^(on ramp|off ramp|fork|merge)$/.test(st.type)||(!g.nm&&D.to.length>0);
  const sh=(ramp?D.rs.concat(g.rs):g.rs).filter((x,k,a)=>a.indexOf(x)===k).slice(0,2);
  return {sh,lb:ramp&&D.to.length?D.to.slice(0,2).join(', '):g.nm,ramp,to:D.to};
}
function navDir(st){   // kierunek do zapowiedzi głosowej zjazdu i rozwidlenia („…, kierunek Katowice”)
  if(!st||st.type==='arrive'||st.type==='depart')return '';
  const g=stepSign(st);if(!g.ramp)return '';
  if(g.to.length)return ', kierunek '+g.to[0];
  const r=g.sh.find(x=>/^[AS]\\d/.test(x));return r?', kierunek '+r:'';
}
function navStep(st,far){   // far: do tego manewru jest jeszcze kawałek drogi (dla dojazdu: „Cel podróży” zamiast „Dojechałeś”)""")
rep("""  if(st.name&&st.type!=='arrive')txt+=' · '+st.name;
  return {txt,ic};""","""  // Wersja 250: po czasowniku numer drogi (tablica) i nazwa ulicy albo kierunek z drogowskazu; txt – to samo zwykłym tekstem
  txt=txt.trim();const vb=txt;let sh=[],lb='';   // bez spacji na końcu („Wjedź na zjazd ” bez strony)
  if(st.type!=='arrive'){const g=stepSign(st);sh=g.sh;lb=g.lb}
  if(sh.length||lb)txt+=' · '+sh.map(refTxt).concat(lb?[lb]:[]).join(' ');
  return {txt,ic,vb,sh,lb};""")

# --- baner: wskazówka z tablicami ---
rep("""function setBanner(level,big,sub,navSub){""","""function bigNav(n){   // Wersja 250: wskazówka – czasownik, a w dużym napisie tablice z numerami dróg przed nazwą ulicy albo kierunkiem
  const e=$('big');if(!e)return;const sh=n.sh||[],lb=n.lb||'',k='m|'+n.vb+'|'+sh.join(',')+'|'+lb;if(e.dataset.k===k&&e.firstChild)return;e.dataset.k=k;
  const mk=(c,x)=>{const q=document.createElement('span');q.className=c;if(x!=null)q.textContent=x;return q};
  e.textContent='';
  if(!sh.length&&!lb){e.append(mk('st',n.vb));return}
  const st=mk('st');sh.forEach((r,j)=>{if(j)st.append(' ');st.append(mk('rsh '+refCls(r),r))});if(lb)st.append((sh.length?' ':'')+lb);
  e.append(mk('vb',n.vb),mk('sep',' · '),st);
}
function setBanner(level,big,sub,navSub){""")
rep("""if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;bigSet(nav.txt,true);""","""if(level==='ok'&&nav){$('bicon').innerHTML=nav.icon;if(nav.vb!=null)bigNav(nav);else bigSet(nav.txt,true);""")

# --- wskazówka i zapowiedź ---
rep("""  if(st[i].type==='arrive'&&i<st.length-1){cur.txt='Przystanek po drodze'}
  nav={txt:cur.txt,icon:navIcon(cur.ic),dist:fmtD(d),d,i,then:""","""  if(st[i].type==='arrive'&&i<st.length-1){cur.txt='Przystanek po drodze';cur.vb=cur.txt;cur.sh=[];cur.lb=''}
  nav={txt:cur.txt,vb:cur.vb,sh:cur.sh,lb:cur.lb,icon:navIcon(cur.ic),dist:fmtD(d),d,i,then:""")
rep("""      a.push({clip:sl});if(st[i].name&&st[i].type!=='depart')a.push({tts:st[i].name});""",
"""      a.push({clip:sl});if(st[i].name&&st[i].type!=='depart')a.push({tts:st[i].name});
      {const dv=navDir(st[i]);if(dv)a.push({tts:dv.slice(2)})}   // Wersja 250: kierunek z drogowskazu""")
rep("""    say('n'+i+'.'+route.sid,'Za '+dm+' metrów '+t.charAt(0).toLowerCase()+t.slice(1)+(lw?'. '+lw.full:''),[120],t+(lw?'. '+lw.short:''));""",
"""    const dv=navDir(st[i]);   // Wersja 250: na zjeździe i rozwidleniu – kierunek z drogowskazu („…, kierunek Katowice”)
    say('n'+i+'.'+route.sid,'Za '+dm+' metrów '+t.charAt(0).toLowerCase()+t.slice(1)+dv+(lw?'. '+lw.full:''),[120],t+dv+(lw?'. '+lw.short:''));""")

# --- dane: numery dróg i kierunki z serwera tras ---
rep("""    return {type:m[0],mod:m[1],exit:x.roundaboutExitNumber,name:x.street||x.roadNumbers&&x.roadNumbers[0]||'',dist:""",
"""    return {type:m[0],mod:m[1],exit:x.roundaboutExitNumber,name:x.street||x.roadNumbers&&x.roadNumbers[0]||'',ref:(x.roadNumbers||[]).join(';'),dest:x.signpostText||'',dist:""")
rep("""map(x=>({type:x.maneuver.type,mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',dist:x.distance,dur:x.duration})))));""",
"""map(x=>({type:x.maneuver.type,mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',ref:x.ref||'',dest:x.destinations||'',dist:x.distance,dur:x.duration})))));   // Wersja 250: ref – numer drogi, destinations – kierunki z drogowskazu""")

# --- dane o drogach wokół auta: nazwa i numer (do tabliczki bieżącej drogi) ---
rep("""  return {p:pts,v:mv,vf:f?parseMax(f):null,vb:b?parseMax(b):null,ow:""","""  return {nm:t.name||'',ref:t.ref||'',p:pts,v:mv,vf:f?parseMax(f):null,vb:b?parseMax(b):null,ow:""")
rep("""function spPick(D,x,y,hd,maxd){
  let best=1e9,w=null,sbB=0;""","""function spMatch(D,x,y,hd,maxd){   // Wersja 250: najbliższa droga zgodna z kierunkiem jazdy (best – odległość z karą za niezgodny kierunek)
  let best=1e9,w=null,sbB=0;""")
rep("""      if(d+pen<best){best=d+pen;w=sg;sbB=sb}
    }}
  if(!w)return undefined;""","""      if(d+pen<best){best=d+pen;w=sg;sbB=sb}
    }}
  return w?{w,sbB,best}:null;
}
function spPick(D,x,y,hd,maxd){
  const m=spMatch(D,x,y,hd,maxd);if(!m)return undefined;const w=m.w,sbB=m.sbB;""")

# --- tabliczka bieżącej drogi ---
rep("""  signCheck(p);
  routeUpdate(p);
""","""  signCheck(p);
  routeUpdate(p);
  try{crUpd(p)}catch(e){}   // Wersja 250: nazwa i numer bieżącej drogi (po ustaleniu położenia na trasie)
""")
rep("""// ---- Ograniczenie prędkości z danych OSM (maxspeed) ----""","""// ---- Wersja 250: nazwa i numer drogi, po której jedziemy – tabliczka nad paskiem dolnym (jak w Mapach Google, Waze i Yanosiku) ----
// Na trasie: droga bieżącego odcinka trasy (nazwa i numer z serwera tras). Bez trasy albo poza nią: najbliższa droga zgodna z kierunkiem jazdy
// z danych o ograniczeniach prędkości (z nich jest też znak limitu). Bez trasy inna droga pokazuje się dopiero przy drugim zgodnym odczycie (bez migania na skrzyżowaniach).
var crK='',crPend=null,crSeen=0;
function crInfo(p){
  const R=route,key=g=>g.nm||g.rs.length?g.rs.join(',')+'|'+g.nm:'';
  if(R&&R.steps&&R.steps.length>1&&!rerouting&&R.off<35){
    const st=R.steps,i=Math.max(1,Math.min(st.length-1,R.navI||1)),s=st[i-1];
    if(!s||s.type==='arrive')return {k:'',now:true};
    const g=roadSign(s.name,s.ref);return {k:key(g),g,now:true};
  }
  const D=vecData;if(!vec||!D||!D.SP||!D.SP.length)return {k:''};
  const kx=111195*Math.cos(rad(D.lat)),m=spMatch(D,(p.lon-D.lon)*kx,(p.lat-D.lat)*111195,(p.speed||0)>1?lastH:null,15);
  if(!m||m.best>=15)return {k:''};
  const g=roadSign(m.w.nm,m.w.ref);return {k:key(g),g};
}
function crUpd(p){
  const e=$('curRoad');if(!e)return;
  const r=crInfo(p);
  if(r.k!==crK){if(r.now||!crK||r.k===crPend){crK=r.k;crPend=null;crDraw(r.g)}else crPend=r.k}else crPend=null;
  crSeen=Date.now();crVis();
}
function crDraw(g){
  const e=$('curRoad');e.textContent='';e.classList.toggle('sh',!!(crK&&g&&g.rs.length));
  if(!crK||!g)return;
  g.rs.slice(0,2).forEach(x=>{const q=document.createElement('span');q.className='rsh '+refCls(x);q.textContent=x;e.append(q)});
  if(g.nm){const q=document.createElement('span');q.className='crn';q.textContent=g.nm;e.append(q)}
}
function crVis(){   // widoczna przy jeździe (bez podglądu trasy i oglądania miejsc); karta pociągu i planowanie trasy mają pierwszeństwo
  const e=$('curRoad');if(!e)return;
  const tc=$('tcard'),pk=$('pick');
  const on=!!crK&&!!last&&Date.now()-crSeen<20000&&!window.preview&&!window.browse&&!(tc&&tc.style.display==='flex')&&!(pk&&pk.style.display!=='none'&&pk.offsetHeight>0);
  if(!on){if(e.style.display!=='none')e.style.display='none';return}
  if(e.style.display!=='flex')e.style.display='flex';
  crPlace();
}
function crPlace(){   // nad paskiem dolnym (i nad podpisem mapy, gdy leży nad paskiem), na środku – między prędkością i znakiem limitu a przyciskami z prawej
  const e=$('curRoad'),bar=$('bar');if(!e||!bar)return;
  const br=bar.getBoundingClientRect();if(!(br.height>0)){e.style.display='none';return}
  let bot=br.top-8;
  const at=$('attr'),ar=at?at.getBoundingClientRect():null;
  if(ar&&ar.height>0&&ar.top<br.top+2&&ar.bottom>bot-40&&ar.right>br.left&&ar.left<br.right)bot=Math.min(bot,ar.top-6);
  const h=e.offsetHeight||30,t0=bot-h,cx0=(br.left+br.right)/2;let L=0,R=vpW();
  for(const id of ['speed','lim','limn','lfab','rfab','srchfab','planfab','mic','zoomb','recenter','tilt']){
    const o=$(id);if(!o)continue;const r=o.getBoundingClientRect();
    if(!(r.width>0&&r.height>0)||r.bottom<t0-4||r.top>bot+4)continue;
    if((r.left+r.right)/2<cx0)L=Math.max(L,r.right);else R=Math.min(R,r.left);
  }
  let cx=cx0,mw=2*Math.min(cx-L,R-cx)-16;
  if(mw<150){cx=(L+R)/2;mw=R-L-16}
  if(mw<90){e.style.display='none';return}
  e.style.left=cx.toFixed(1)+'px';e.style.top=t0.toFixed(1)+'px';e.style.maxWidth=Math.min(340,mw).toFixed(0)+'px';
}
// okienko znaku przy drodze: po pokazaniu i schowaniu od razu układ (miejsce pod górnym paskiem, podgląd skrzyżowania niżej)
try{new MutationObserver(()=>{try{window.fitUI&&window.fitUI()}catch(e){}}).observe($('sig'),{attributes:true,attributeFilter:['class']})}catch(e){}
// ---- Ograniczenie prędkości z danych OSM (maxspeed) ----""")

# --- okienko znaku przy drodze: pod górnym paskiem; podgląd skrzyżowania nie nachodzi na nie ---
rep("""    if(jp){const jt=Math.max(tb,nb)+8;jp.style.left=(land?10+lf.offsetWidth+10:10)+'px';jp.style.top=jt+'px';""",
"""    // Wersja 250: okienko znaku przy drodze (STOP, przejście dla pieszych, fotoradar…) pod górnym paskiem – baner bywa dwuwierszowy, a pod nim są pasy ruchu
    // i pasek informacji; dotąd okienko stało w stałym miejscu (168 px od góry) i chowało się pod nimi oraz pod podglądem skrzyżowania. Pionowo podgląd
    // skrzyżowania przesuwa się na ten czas pod okienko, poziomo okienko stoi obok podglądu.
    const sg=g('sig'),sgT=Math.max(tb,nb)+8,jpOn=!!jp&&jp.style.display==='block';
    if(sg){sg.style.top=sgT+'px';sg.style.left=land&&jpOn?(10+lf.offsetWidth+10+jp.offsetWidth+10)+'px':''}
    let jt0=sgT;
    if(jp&&sg&&!land&&sg.classList.contains('on')){const sr=sg.getBoundingClientRect();if(sr.height>0&&sr.left<10+jp.offsetWidth+6)jt0=Math.max(jt0,sr.bottom+8)}
    if(jp){const jt=jt0;jp.style.left=(land?10+lf.offsetWidth+10:10)+'px';jp.style.top=jt+'px';""")
rep("""      fit(R,tg+8,['tilt','recenter']);
    }catch(e){}""","""      fit(R,tg+8,['tilt','recenter']);
    }catch(e){}
    try{crVis()}catch(e){}   // Wersja 250: tabliczka bieżącej drogi (położenie zależy od paska dolnego i przycisków)""")
# napisy pogody na mapie omijają też tabliczkę bieżącej drogi
rep("""  for(const id of ['lfab','rfab','speed','lim','compass','setfab','repfab','sndfab','tcard','jp']){""",
"""  for(const id of ['lfab','rfab','speed','lim','compass','setfab','repfab','sndfab','tcard','jp','curRoad']){""")
rep('<span id="ver">wersja 249<','<span id="ver">wersja 250<')
open(dst,'w').write(s);print('zapisano',dst)
