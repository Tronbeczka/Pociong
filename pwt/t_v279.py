# Wersja 279: zjechanie z trasy bez internetu – raz „Brak internetu…”, bez powtarzania „Szukam nowej trasy”, baner z wyjaśnieniem; po powrocie sieci nowa trasa od razu
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v279.html');VER=os.environ.get('VER','wersja 279')
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,51.03,16.77)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        a=20
        while a<2000:
            pts=await pg.evaluate(PTS,{'from':a,'to':a+180,'step':20})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20});a+=200;await pg.wait_for_timeout(80)
        s0=await pg.evaluate("()=>route.sid")
        here=await pg.evaluate("()=>[last.lat,last.lon]")
        co,_=osrm_route(tuple(here),(51.13,17.00));cum,at=poly(co)
        await pg.context.set_offline(True)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(t){if(t!==undefined)window.__sp.push(t);return o.apply(this,arguments)}}")
        d=20.0
        # bez sieci: 1,4 km inną drogą, z przerwami (łącznie ponad 40 s czasu rzeczywistego – kilka okien po 8 s)
        while d<min(1400,cum[-1]-200):
            pts=[]
            for j in range(4):
                la,lo,hh=at(d);pts.append([la,lo,hh]);d+=20
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':12});await pg.wait_for_timeout(700)
        await pg.wait_for_timeout(9000)
        pts=[];la,lo,hh=at(d);pts.append([la,lo,hh]);await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':12});await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({sp:window.__sp,sid:route&&route.sid,ban:$('big').textContent,sub:$('sub').textContent,on:navigator.onLine})")
        t('bez sieci: raz „Brak internetu. Nową trasę wyznaczę, gdy wróci połączenie.”, bez „Szukam nowej trasy”',
          q['sp'].count('Brak internetu. Nową trasę wyznaczę, gdy wróci połączenie.')==1 and 'Szukam nowej trasy' not in q['sp'] and q['sid']==s0 and q['on'] is False,q)
        t('baner: „Poza trasą – Brak internetu – nowa trasa po odzyskaniu połączenia”',q['ban'].startswith('Poza trasą') and q['sub']=='Brak internetu – nowa trasa po odzyskaniu połączenia',(q['ban'],q['sub']))
        # sieć wraca – nowa trasa przy następnym odczycie
        await pg.context.set_offline(False);await pg.wait_for_timeout(300)
        for k in range(4):
            pts=[];la,lo,hh=at(d);pts.append([la,lo,hh]);d+=20
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':12});await pg.wait_for_timeout(1200)
            if await pg.evaluate("()=>route&&route.sid!==%d"%s0):break
        q=await pg.evaluate("()=>({sp:window.__sp,sid:route&&route.sid})")
        t('sieć wróciła: od razu nowa trasa („Szukam nowej trasy”, „Nowa trasa jest gotowa”)',q['sid']!=s0 and 'Szukam nowej trasy' in q['sp'] and 'Nowa trasa jest gotowa' in q['sp'],q)
        await b.close()
        # serwer tras nie odpowiada (sieć jest): „Szukam nowej trasy” raz, potem komunikat po trzech próbach
        DEAD={'on':False}
        async def dead(route,req):
            if DEAD['on']:await route.abort('connectionrefused')
            else:await route.fallback()
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await pg.route('**/route/v1/**',dead);await pg.route('**/calculateRoute/**',dead)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,51.03,16.77)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        a=20
        while a<2000:
            pts=await pg.evaluate(PTS,{'from':a,'to':a+180,'step':20})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20});a+=200;await pg.wait_for_timeout(80)
        DEAD['on']=True
        await pg.evaluate("()=>{window.__sp=[];window.__nt=[];const o=speak;speak=function(t){if(t!==undefined)window.__sp.push(t);return o.apply(this,arguments)};const n=note;note=function(a,b){window.__nt.push(a);return n.apply(this,arguments)}}")
        d=20.0
        for k in range(16):
            pts=[]
            for j in range(3):
                la,lo,hh=at(min(d,cum[-1]-30));pts.append([la,lo,hh]);d+=15
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':12});await pg.wait_for_timeout(3000)
        q=await pg.evaluate("()=>({sp:window.__sp,nt:window.__nt,fail:route&&route.rrFail})")
        t('serwer tras nie odpowiada: „Szukam nowej trasy” raz, po 3 próbach „Nie mogę przeliczyć trasy”',q['sp'].count('Szukam nowej trasy')==1 and 'Nie mogę przeliczyć trasy' in q['nt'] and (q['fail'] or 0)>=3,q)
        await b.close()
    t.end()
asyncio.run(main())
