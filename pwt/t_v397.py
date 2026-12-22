# Wersja 397: głos – „jedź do X przez Y” (cel i przystanek), dom/ulubione, biernik „przez Oławę” → „Oława”, nieznane miejsce
import asyncio,sys,os,json,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v397.html');VER=os.environ.get('VER','wersja 397')
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':None,'recent':[]}
GQ=[]
async def photon(route):
    q=urllib.parse.parse_qs(urllib.parse.urlparse(route.request.url).query).get('q',[''])[0];GQ.append(q)
    P={'krak':([16.77,51.03],'Kraków'),'katow':([16.90,51.07],'Katowice'),'oława':([17.05,51.06],'Oława')}
    f=[]
    for k,(c,nm) in P.items():
        if q.lower().startswith(k) and not q.lower().endswith('ę'):f=[{'geometry':{'type':'Point','coordinates':c},'properties':{'name':nm,'city':nm}}]
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':f}))
async def say(pg,txt,cond,ms=30000):
    await pg.evaluate("()=>{window.__sp=[];try{voiceGo.stop&&voiceGo.stop()}catch(e){}}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt)
    for _ in range(ms//250):
        if await pg.evaluate(cond):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()")
ST="()=>({to:F.to.el.value,via:F.via.el.value,vl:viaList.length,end:endPt?[Math.round(endPt.lat*100),Math.round(endPt.lon*100)]:null})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','places':json.dumps(PL)},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await say(pg,'Jedź do Krakowa przez Katowice',"()=>window.__sp.some(x=>/^(Trasa do|Nie )/.test(x))")
        r=await pg.evaluate(ST)
        t('„jedź do Krakowa przez Katowice” – cel Kraków, przystanek Katowice',sp[:1]==['Szukam: Krakowa przez Katowice'] and 'Trasa do: Kraków, przez: Katowice' in sp and r['vl']==1 and r['end']==[5103,1677] and r['via'].startswith('Katowice'),(sp,r))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}$('closeNav').click()}");await pg.wait_for_timeout(300)
        GQ.clear()
        sp=await say(pg,'jedź do domu przez Oławę',"()=>window.__sp.some(x=>/^(Trasa do|Nie )/.test(x))")
        r=await pg.evaluate(ST)
        t('„jedź do domu przez Oławę” – dom z ustawień, „Oławę” szukane też jako „Oława”',any(x=='Trasa do: Dom, przez: Oława' for x in sp) and r['end']==[5112,1700] and r['vl']==1 and GQ==['Oławę','Oława'],(sp,r,GQ))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}$('closeNav').click()}");await pg.wait_for_timeout(300)
        sp=await say(pg,'jedź do Krakowa przez Xyzzy',"()=>window.__sp.some(x=>/^(Trasa do|Nie )/.test(x))")
        t('nieznany przystanek – „Nie znaleziono: Xyzzy”',sp[-1:]==['Nie znaleziono: Xyzzy'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
