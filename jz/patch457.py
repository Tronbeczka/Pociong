# Wersja 457: tablica przejazdu „wie”, kiedy tam będziemy, także w czasie jazdy: z listy „Przed nami” i po dotknięciu przejazdu na mapie
# (na trasie przed autem) – „Będziesz tu ok. 10:15 (według trasy)”, a gdy według rozkładu możliwe czekanie – ten sam pociąg co na liście
# „Przed nami”, wyróżniony; dotknięcie na mapie w planerze (trasa na mapie, podgląd) – jak z „Listy przejazdów”. Poprawka: tablica pociągu
# otwarta po tablicy przejazdu nie wraca już po 10 s do tablicy przejazdu; po oddaleniu mapy (widok całej trasy, trasa na mapie z planera)
# przejazdy na trasie (kropki) da się dotknąć, a niewidocznych wtedy pociągów – nie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const B=$('xBoard'),nowS=nowT(),nm=String(t.id).split(' → ');""","""  const B=$('xBoard'),nowS=nowT(),nm=String(t.id).split(' → ');B.dataset.c='';B._me=null;   // Wersja 457: odświeżanie (co 10 s) nie podmienia tablicy pociągu na wcześniej otwartą tablicę przejazdu""")
rep("""  let w='',ft=null;const L=slDeps(c);""","""  let w='',ft=null,tr=null;const L=slDeps(c);""")
rep("""    if(f){w='możliwe czekanie – pociąg ok. '+hh(f.t);ft=f.t}}""","""    if(f){w='możliwe czekanie – pociąg ok. '+hh(f.t);ft=f.t;tr=f}}""")
rep("""  return {eta:'ok. '+hh(eta),w,et:eta,ft,tt:L!==null};""","""  return {eta:'ok. '+hh(eta),w,et:eta,ft,tt:L!==null,tr};   // 457: tr – ten pociąg (dla tablicy przejazdu)""")
rep("""  let me=null,fd=null;{const m=B._me&&B._me.id===String(c.id)&&B._me.R===route?B._me:null;
   if(m){me=xEtaS(m.R,m.al);if(me!=null&&m.R.fcHit)for(const [k,v] of m.R.fcHit)if(String(k.id)===String(c.id)){fd=v;break}}}""",
"""  let me=null,fd=null,sl=false;{const m=B._me&&B._me.id===String(c.id)&&B._me.R===route?B._me:null;
   if(m&&m.sl){if(m.al>(m.R.along||0)-15){const f=slXInfo(c,m.al);me=f.et||null;fd=f.tr||null;sl=true}}   // Wersja 457: w czasie jazdy – jak na liście „Przed nami”
   else if(m){me=xEtaS(m.R,m.al);if(me!=null&&m.R.fcHit)for(const [k,v] of m.R.fcHit)if(String(k.id)===String(c.id)){fd=v;break}}}""")
rep("""+'ok. '+hh(me)+' (według trasy)'+(fd?' – możliwy pociąg ok. '+hh(fd.t):'')+'</span></div>'}""","""+'ok. '+hh(me)+' (według trasy)'+(fd?(sl?' – możliwe czekanie, pociąg ok. ':' – możliwy pociąg ok. ')+hh(fd.t):'')+'</span></div>'}""")
rep("""function showBoard(c,o){""","""function xCtx(c){   /* Wersja 457: przejazd na trasie przed nami (dotknięty na mapie) – kiedy tam będziemy: w planerze jak „Lista przejazdów”, w jeździe jak „Przed nami” */
  try{if(!route||!route.memo||!route.pts||route.pts.length<2||!(route.len>0))return undefined;
    const pl=!!(window.planPend||window.planMap||window.preview),rc=routeCross(c);
    if(!rc||rc.off>=(pl?80:20)||rc.along<=(route.along||0)+10)return undefined;
    return {R:route,al:rc.along,sl:!pl}}catch(e){return undefined}}
function showBoard(c,o){""")
rep("""      r.className='x';r.onclick=()=>{stepListClose();try{showBoard(c)}catch(e){}};""","""      r.className='x';r.onclick=()=>{stepListClose();try{showBoard(c,{R:route,al:it.al,sl:1})}catch(e){}};   // Wersja 457: tablica wie, kiedy tu będziemy""")
rep("""  else if(xHit)showBoard(bc);""","""  else if(xHit)showBoard(bc,xCtx(bc));   // Wersja 457""")
rep("""  if(hit.xHit){showBoard(hit.bc);return}""","""  if(hit.xHit){showBoard(hit.bc,xCtx(hit.bc));return}""")
rep("""  const cam=vf.cam;let bc=null,bcd=1e9,bt=null,btd=40;""","""  const cam=vf.cam,rxI=xRouteIds();let bc=null,bcd=1e9,bt=null,btd=40;   /* Wersja 457: po oddaleniu mapy (widok całej trasy, trasa na mapie z planera) dotknąć można
     przejazdów na trasie – są tam narysowane jako kropki (dotąd dotknięcie nic nie dawało) */""")
rep("""    if(!xZoomOk()){const cv=vf.car||cam;if(dist(cv.lat,cv.lon,c.lat,c.lon)>300)continue}""","""    if(!xZoomOk()&&!(rxI&&rxI.has(c.id))){const cv=vf.car||cam;if(dist(cv.lat,cv.lon,c.lat,c.lon)>300)continue}""")
rep("""  for(const t of trains){const q=proj(t.lat,t.lon);if(!q)continue;const d=Math.hypot(q.x-x,q.y-y);if(d<btd){btd=d;bt=t}}""",
"""  if(xZoomOk())for(const t of trains){const q=proj(t.lat,t.lon);if(!q)continue;const d=Math.hypot(q.x-x,q.y-y);if(d<btd){btd=d;bt=t}}   // 457: pociągi po oddaleniu nie są rysowane – nie da się ich też dotknąć""")
rep('<span id="ver">wersja 456<','<span id="ver">wersja 457<')
open(dst,'w').write(s);print('zapisano',dst)
