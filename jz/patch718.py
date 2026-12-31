# Wersja 718: promy na trasie (OSRM: kroki z mode „ferry”; TomTom: TAKE_FERRY) – przy wjeździe na prom „Wjedź na prom” / „Proszę wjechać na prom” (dotąd
# z serwera OSRM „Jedź prosto”), po zejściu „Zjedź z promu”; na karcie trasy w planerze „ · prom 10 h 30 min” (czas rejsu z serwera tras); koszt paliwa
# na karcie i „na trasę ok. … l” bez odcinków promowych (auto płynie); lista krajów na trasie („kraje: Polska → Szwecja”) – morze pod promem to nie
# „nieznany kraj”; w czasie rejsu (pozycja przy odcinku promowym, do 20 km od jego linii) – bez przeliczania trasy i bez „jazdy pod prąd” (trasa promu
# na mapie bywa daleko od kursu statku)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const mapSt=rt=>{rt.steps=fixSteps([].concat(...(rt.legs||[]).map(l=>(l.steps||[]).map(x=>({type:x.maneuver.type,mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',ref:x.ref||'',dest:x.destinations||'',dist:x.distance,dur:x.duration,tl:tlOf(x)})))));rt.tollKm=tollKmOf(rt.steps)};""",
    """  const mapSt=rt=>{let pf=false;   // Wersja 718: prom (mode „ferry”) – wjazd: „ferry”, pierwszy krok po nim: „ferry_out”; kroki rejsu – fe: 1
    const ty=x=>{const t=x.maneuver.type,fe=x.mode==='ferry',o=t==='depart'||t==='arrive'?t:fe&&!pf?'ferry':!fe&&pf?'ferry_out':t;pf=fe;return o};
    rt.steps=fixSteps([].concat(...(rt.legs||[]).map(l=>(l.steps||[]).map(x=>{const o={type:ty(x),mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',ref:x.ref||'',dest:x.destinations||'',dist:x.distance,dur:x.duration,tl:tlOf(x)};if(x.mode==='ferry')o.fe=1;return o}))));rt.tollKm=tollKmOf(rt.steps)};""")
rep("""function ctryVia(r){""","""function ferOf(r){   // Wersja 718: odcinki promowe trasy z planera – {L: [[od, do]] w metrach od startu (według długości kroków), dur: czas rejsów (s), m: ich długość}; null – bez promu
  if(!r||!Array.isArray(r.steps))return null;if(r._fe!==undefined)return r._fe;
  const L=[];let a=0,dur=0,m=0;
  for(const q of r.steps){const d=+q.dist||0;if(q.fe||q.type==='ferry'){const l=L[L.length-1];if(l&&Math.abs(l[1]-a)<1)l[1]=a+d;else L.push([a,a+d]);dur+=+q.dur||0;m+=d}a+=d}
  return r._fe=L.length?{L,dur,m}:null;
}
function ferAt(R,al){   // Wersja 718: miejsce trasy w czasie jazdy (al – metry od startu) leży na odcinku promowym (±500 m)
  return !!(R&&R.steps)&&R.steps.some(q=>(q.fe||q.type==='ferry')&&q.off!=null&&al>=q.off-500&&al<=q.off+(+q.dist||0)+500);
}
function ferRem(R,al){   // Wersja 718: metry rejsów promem na trasie przed nami
  let s=0;if(R&&R.steps)for(const q of R.steps){if(!(q.fe||q.type==='ferry')||q.off==null)continue;const a=Math.max(q.off,al),b=Math.min(q.off+(+q.dist||0),R.len||Infinity);if(b>a)s+=b-a}
  return s;
}
function ferTx(r){const f=ferOf(r);return f?' · prom'+(f.dur>=60?' '+fmtMin(f.dur/60):''):''}   // Wersja 718: na karcie trasy
function ctryVia(r){""")
rep("""  const R=[];for(const k of S){const l=R[R.length-1];if(l&&l.k===k)l.n++;else R.push({k,n:1})}""",
    """  const R=[];S.forEach((k,j)=>{const l=R[R.length-1];if(l&&l.k===k)l.n++;else R.push({k,n:1,j})});const F=ferOf(r);   // 718: j – pierwsza próbka (co 1 km)""")
rep("""    if(!x.k){unk=true;continue}""","""    if(!x.k){const m=(x.j+x.n/2)*1000;if(F&&F.L.some(([a,b])=>m>=a-3000&&m<=b+3000))continue;unk=true;continue}   // 718: morze pod promem – nie „nieznany kraj”""")
rep("""+' km'+(r.delay>=180?' · korki +'+Math.round(r.delay/60)+' min':'')+""","""+' km'+ferTx(r)+(r.delay>=180?' · korki +'+Math.round(r.delay/60)+' min':'')+""")
rep("""  if(!(fuel.cons>0&&fuel.price>0)||!r||!(r.distance>0))return '';const z=r.distance/1000*fuel.cons/100*fuel.price;""",
    """  if(!(fuel.cons>0&&fuel.price>0)||!r||!(r.distance>0))return '';const fe=ferOf(r),z=Math.max(0,r.distance-(fe?fe.m:0))/1000*fuel.cons/100*fuel.price;   // 718: bez rejsów promem""")
rep("""  const q=Math.max(0,route.len-(route.along||0))/1000*fuel.cons/100;if(!(q>0))return null;""",
    """  const q=Math.max(0,route.len-(route.along||0)-ferRem(route,route.along||0))/1000*fuel.cons/100;if(!(q>0))return null;   // 718: bez rejsów promem""")
rep("""   case 'ferry':return 'Proszę wjechać na prom';""","""   case 'ferry':return 'Proszę wjechać na prom';
   case 'ferry_out':return 'Proszę zjechać z promu';   // Wersja 718""")
rep("""   case 'ferry':txt='Wjedź na prom';ic='straight';break;   // Wersja 263 (TomTom: TAKE_FERRY)""","""   case 'ferry':txt='Wjedź na prom';ic='straight';break;   // Wersja 263 (TomTom: TAKE_FERRY)
   case 'ferry_out':txt='Zjedź z promu';ic='straight';break;   // Wersja 718 (OSRM: pierwszy krok po rejsie)""")
rep("""  route.offN=(r.off>55&&!along_ok&&(p.speed||0)>2)?route.offN+1:0;""","""  const onFer=r.off<20000&&ferAt(route,r.along);   // Wersja 718: rejs promem – linia promu na mapie bywa daleko od kursu statku: bez przeliczania trasy
  route.offN=(r.off>55&&!along_ok&&(p.speed||0)>2&&!onFer)?route.offN+1:0;""")
rep("""  if((p.speed||0)>4&&r.off<100){""","""  if((p.speed||0)>4&&r.off<100&&!onFer){""")
rep('<span id="ver">wersja 717<','<span id="ver">wersja 718<')
open(dst,'w').write(s);print('zapisano',dst)
