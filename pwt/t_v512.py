# Wersja 512: „Przed nami” – cel podróży z godziną celu: „przyjazd ok. HH:MM · 10 min zapasu”, „· 6 min po czasie”, „· na styk”,
# „· 1 h 15 min zapasu”; bez godziny celu – jak dotąd
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v512.html');VER=os.environ.get('VER','wersja 512')
GOAL="(m)=>{const e=Math.round((Date.now()+routeRem(route)*1000)/60000)*60000;window.arrGoal=m==null?null:{t:e+m*60000,lat:endPt.lat,lon:endPt.lon,w:0}}"
ROW="""async()=>{try{stepListClose()}catch(e){}await new Promise(r=>setTimeout(r,200));$('banner').click();await new Promise(r=>setTimeout(r,400));
  const rows=[...document.querySelectorAll('#stepList .slL>div')].filter(x=>x.style.display!=='none'),last=rows[rows.length-1];
  return {b:last?last.querySelector('b').textContent:'',s:last?[...last.querySelectorAll('small')].map(x=>x.textContent):[]}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(600)
        await pg.evaluate(GOAL,None);r=await pg.evaluate(ROW)
        t('bez godziny celu – „przyjazd ok. HH:MM” (jak dotąd)',r['b'].startswith('Cel podróży') and len(r['s'])==1 and bool(re.fullmatch(r'przyjazd ok\. \d\d:\d\d',r['s'][0])),r)
        for m,pat,name in [(10,r'przyjazd ok\. \d\d:\d\d · (9|10|11) min zapasu','10 min zapasu'),(-6,r'przyjazd ok\. \d\d:\d\d · [567] min po czasie','6 min po czasie'),
                           (0,r'przyjazd ok\. \d\d:\d\d · na styk','na styk'),(75,r'przyjazd ok\. \d\d:\d\d · 1 h 1[456] min zapasu','1 h 15 min zapasu')]:
            await pg.evaluate(GOAL,m);r=await pg.evaluate(ROW)
            t(f'godzina celu – „… · {name}”',len(r['s'])==1 and bool(re.fullmatch(pat,r['s'][0])),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
