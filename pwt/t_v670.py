# Wersja 670: po dojechaniu do celu – pasek „Na miejscu”: cel zamknięty – „… · teraz zamknięte – otwarcie jutro o 08:00”; zamyka się w ciągu godziny –
# „… · otwarte do 20:00”; otwarty dłużej albo bez godzin – bez dopisku
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v670.html');VER=os.environ.get('VER','wersja 670')
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def run(p,t,oh,iso,first=False):
    b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
    if first:t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=700)
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3&&endPt)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    await pg.evaluate("(a)=>{F.to.el.value='Apteka Testowa, Wrocław';if(a)endPt.oh=a}",oh)
    await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
    L=await pg.evaluate("()=>route.len")
    pts=await pg.evaluate(PTS,{'from':L-400,'to':L-400,'step':20});la,lo,hh=pts[0]
    await goto(pg,la,lo,hd=hh,speed=10,zoom=1,tilt=50,wait=600)
    pts=await pg.evaluate(PTS,{'from':L-380,'to':L-5,'step':15})
    for k in range(0,len(pts),5):
        await pg.evaluate(FEED,{'pts':pts[k:k+5],'dt':1500,'v':10});await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(900)
    r=await pg.evaluate("()=>({big:$('big').textContent,sub:$('sub').textContent.replace(/\\u00a0/g,' '),arr:arrivedSub.replace(/\\u00a0/g,' '),route:!!route})")
    err=[l for l in logs if 'pageerror' in l]
    await b.close()
    return r,err
async def main():
    t=T()
    async with async_playwright() as p:
        r,err=await run(p,t,'Mo-Fr 08:00-20:00','2027-01-11T20:30',True)
        t('dojazd 20:30 (czynne do 20:00): „Na miejscu” – „Apteka Testowa … · teraz zamknięte – otwarcie jutro o 08:00”',r['big']=='Na miejscu' and not r['route'] and r['sub'].startswith('Apteka Testowa') and r['sub'].endswith(' · teraz zamknięte – otwarcie jutro o 08:00'),r)
        if not r['sub'].endswith('08:00'):
            t.end();return
        r2,e2=await run(p,t,'Mo-Fr 08:00-20:00','2027-01-11T19:30')
        t('dojazd 19:30: „… · otwarte do 20:00”',r2['sub'].endswith(' · otwarte do 20:00'),r2)
        r3,e3=await run(p,t,'Mo-Fr 08:00-20:00','2027-01-11T12:00')
        t('dojazd w południe (czynne jeszcze długo) – bez dopisku',r3['sub'].startswith('Apteka Testowa') and 'otwarte' not in r3['sub'] and 'zamknięte' not in r3['sub'],r3)
        r4,e4=await run(p,t,None,'2027-01-11T20:30')
        t('cel bez godzin – bez dopisku',r4['sub'].startswith('Apteka Testowa') and 'zamknięte' not in r4['sub'],r4)
        t('bez błędów strony',not (err or e2 or e3 or e4),(err+e2+e3+e4)[:3])
    t.end()
asyncio.run(main())
