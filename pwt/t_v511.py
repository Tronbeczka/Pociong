# Wersja 511: kolor godziny przyjazdu do celu także z przystankiem po drodze („przystanek … · cel HH:MM”); bez przystanku – jak w 505
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v511.html');VER=os.environ.get('VER','wersja 511')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
VIA="""(m)=>{const s=route.steps,al=route.along||0,j=s.findIndex(x=>x.off>al+2000),nov=m==='nov',v={type:'arrive',mod:'',name:'',dist:0,dur:0,off:al+1800};
  if(!nov)s.splice(j,0,v);const e=Math.round((Date.now()+routeRem(route)*1000)/60000)*60000;
  window.arrGoal=m==null?null:{t:e+(nov?10:m)*60000,lat:endPt.lat,lon:endPt.lon,w:0};barTrip();
  const sp=$('bsub').querySelector('.eg'),r={t:$('bsub').textContent,k:sp?sp.className:null,et:sp?sp.textContent:null};if(!nov)s.splice(j,1);barTrip();return r}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        r=await pg.evaluate(VIA,10)
        m=re.fullmatch(r'przystanek \d\d:\d\d · cel (\d\d:\d\d).*',r['t'] or '')
        t('z przystankiem i godziną celu (10 min zapasu) – „cel HH:MM” zielona',ok and bool(m) and r['k']=='eg ok' and r['et']==m.group(1),(ok,r))
        r=await pg.evaluate(VIA,-6)
        t('… spóźnienie 6 min – czerwona',r['k']=='eg late' and bool(re.fullmatch(r'przystanek \d\d:\d\d · cel \d\d:\d\d.*',r['t'] or '')),r)
        r=await pg.evaluate(VIA,None)
        t('… bez godziny celu – bez koloru',r['k'] is None and bool(re.fullmatch(r'przystanek \d\d:\d\d · cel \d\d:\d\d.*',r['t'] or '')),r)
        r=await pg.evaluate(VIA,'nov')
        t('bez przystanku – jak w 505 („· przyjazd HH:MM” zielona)',r['k']=='eg ok' and '· przyjazd ' in r['t'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
