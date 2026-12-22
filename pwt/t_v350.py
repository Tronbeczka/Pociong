# Wersja 350: w poziomie – przegląd trasy w wolnym polu (cel nie pod paskiem dolnym), w czasie jazdy mikrofon zostaje, gdy brakuje miejsca
# w lewej kolumnie; panel zgłoszeń z przyciskiem zamknięcia w rogu; „Powtórz wskazówkę” bez podwójnego odstępu
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v350.html');VER=os.environ.get('VER','wersja 350')
OV="""()=>{const W=innerWidth,H=innerHeight,rc=id=>{const e=$(id);if(!e||getComputedStyle(e).display==='none')return null;const q=e.getBoundingClientRect();return q.height>0?q:null};
  const cov=[rc('bar'),rc('top'),rc('nextStrip'),rc('lfab'),rc('rfab'),rc('speed')].filter(Boolean);
  const free=p=>p&&p.x>=0&&p.y>=0&&p.x<=W&&p.y<=H&&!cov.some(q=>p.x>=q.left&&p.x<=q.right&&p.y>=q.top&&p.y<=q.bottom);
  const d=proj(endPt.lat,endPt.lon);const R=route,i0=Math.max(0,R.idx|0);let n=0,ok=0;
  for(let i=i0;i<R.pts.length;i+=Math.max(1,(R.pts.length-i0)/200|0)){n++;if(free(proj(R.pts[i][0],R.pts[i][1])))ok++}
  return {d:d&&{x:Math.round(d.x),y:Math.round(d.y)},dFree:free(d),frac:n?ok/n:0,n,bar:cov[0]&&Math.round(cov[0].top)}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((844,390),(640,360),(390,844)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==844:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            for i in range(3):
                await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{routeOverview()}");await pg.wait_for_timeout(2800)
            r=await pg.evaluate(OV)
            t(f'{W}×{H}: przegląd trasy – cel widoczny, nie pod paskiem dolnym, banerem ani przyciskami',r['dFree'],r)
            t(f'{W}×{H}: przegląd trasy – (prawie) cała pozostała trasa w wolnym polu',r['frac']>=.93,r)
            await pg.evaluate("()=>{recenter()}");await pg.wait_for_timeout(800)
            if W!=390:
                # mało miejsca w lewej kolumnie (pasek „dalej na trasie”): w czasie jazdy chowa się najpierw wyszukiwarka
                q=await pg.evaluate("""()=>{const ns=$('nextStrip');ns.innerHTML='<span>MOP 24,5 km</span><span>bramki 30 km</span>';ns.style.display='flex';evPlace();
                  fitUI();const v=id=>{const e=$(id);return getComputedStyle(e).display!=='none'&&!e.classList.contains('fh')};return {mic:v('mic'),srch:v('srchfab')}}""")
                t(f'{W}×{H}: w czasie jazdy mikrofon widoczny (gdy brakuje miejsca, najpierw chowa się wyszukiwarka)',q['mic'],q)
            await pg.evaluate("()=>{$('repfab').click()}");await pg.wait_for_timeout(500)
            x=await pg.evaluate("""()=>{const x=$('repX').getBoundingClientRect(),h=$('repSheet').querySelector('h3'),R=document.createRange();R.selectNodeContents(h);
              const tr=[...R.getClientRects()],ov=tr.some(q=>!(q.right<=x.left||q.left>=x.right||q.bottom<=x.top||q.top>=x.bottom));
              return {h3:Math.round(h.getBoundingClientRect().height),vis:getComputedStyle($('repX')).display!=='none'&&x.width>=36,inV:x.left>=0&&x.right<=innerWidth&&x.top>=0&&x.bottom<=innerHeight,ov,lab:$('repX').getAttribute('aria-label')}}""")
            t(f'{W}×{H}: panel zgłoszeń – przycisk „Zamknij” w rogu, widoczny bez przewijania, nie zasłania tytułu (tytuł w jednym wierszu)',x['vis'] and x['inV'] and not x['ov'] and x['lab']=='Zamknij' and x['h3']<40,x)
            await pg.click('#repX');await pg.wait_for_timeout(400)
            t(f'{W}×{H}: … zamyka panel',await pg.evaluate("()=>getComputedStyle($('repSheet')).display==='none'"))
            if W==844:
                await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(400)
                g=await pg.evaluate("""()=>{const b=$('stepList').querySelector('.slH button'),sp=b.querySelector('span:not(.slRpX)');const tn=[...sp.childNodes].find(n=>n.nodeType===3),w=sp.querySelector('.slRpX');
                  const R1=document.createRange();R1.selectNodeContents(tn);const R2=document.createRange();R2.setStart(w.firstChild,1);R2.setEnd(w.firstChild,w.firstChild.length);
                  const a=R1.getBoundingClientRect(),c=R2.getBoundingClientRect();return {gap:Math.round(c.left-a.right),items:[...b.children].length,txt:b.textContent}}""")
                t('„Powtórz wskazówkę” – zwykła spacja między słowami (bez podwójnego odstępu)',g['gap']<=6 and g['items']==2 and g['txt']=='Powtórz wskazówkę',g)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
