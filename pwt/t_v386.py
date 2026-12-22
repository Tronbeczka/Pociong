# Wersja 386: ulubione w poleceniach głosowych – „jedź do działki” → ulubione „Działka”, sama nazwa → „Jechać do: Dom babci?”, bez szukania
# w internecie; „jedź do domu kultury” nadal szuka adresu
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v386.html');VER=os.environ.get('VER','wersja 386')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'},{'title':'Dom babci','lat':51.08,'lon':17.1,'label':'Dom babci'},
     {'title':'Galeria Dominikańska','lat':51.108,'lon':17.04,'label':'Galeria Dominikańska'}]
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent)}:null"
PH=[]
async def photon(route):
    PH.append(route.request.url)
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[]}))
async def say(pg,txt,wait=700):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate(TOAST)
async def settle(pg,cond,ms=20000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV)},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp,q=await say(pg,'Jedź do działki',300)
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.05,16.95)<300")
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„jedź do działki” – trasa do ulubionego „Działka”, bez szukania w internecie',ok and sp[:2]==['Prowadzę do: Działka','Trasa do: Działka gotowa'] and not PH,(ok,sp,PH))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}$('closeNav').click()}");await pg.wait_for_timeout(400)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp,q=await say(pg,'Dom babci')
        t('sama nazwa „Dom babci” – pytanie „Jechać do: Dom babci?” (Ulubione), bez szukania w internecie',sp==['Jechać do: Dom babci?'] and q and q['t1']=='Jechać do: Dom babci?' and q['t2'].startswith('Ulubione') and q['b']==['Jedź','Nie'] and not PH,(sp,q,PH))
        await pg.evaluate("()=>{$('evB').querySelector('button').click()}")
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.08,17.1)<300")
        t('… „Jedź” – trasa do „Dom babci”',ok)
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}$('closeNav').click()}");await pg.wait_for_timeout(400)
        sp,q=await say(pg,'prowadź do Galerii Dominikańskiej',300)
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.108,17.04)<300")
        t('„prowadź do Galerii Dominikańskiej” – ulubione (odmiana dwóch słów)',ok and not PH,(ok,PH))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}$('closeNav').click()}");await pg.wait_for_timeout(400)
        sp,q=await say(pg,'jedź do domu kultury',1200)
        t('„jedź do domu kultury” – szukanie adresu (nie ulubione „Dom babci”)',sp[:1]==['Szukam: domu kultury'] and len(PH)==1,(sp,PH))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
