# Wersja 388: głos – „pokaż ulubione”, „ostatnie cele”, „dodaj do ulubionych” / „zapisz to miejsce”, „jedź do ostatniego celu” / „poprzedni cel”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v388.html');VER=os.environ.get('VER','wersja 388')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'},{'title':'Dom babci','lat':51.08,'lon':17.1,'label':'Dom babci'}]
PL={'home':None,'work':None,'recent':[{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032},{'label':'Działka','lat':51.05,'lon':16.95},{'label':'Sky Tower, Powstańców Śląskich 95, Wrocław','lat':51.0945,'lon':17.019}]}
PH=[]
async def photon(route):
    PH.append(route.request.url)
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[]}))
async def say(pg,txt,wait=700):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def settle(pg,cond,ms=20000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL)},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await say(pg,'pokaż ulubione')
        box=await pg.evaluate("()=>getComputedStyle($('srchBox')).display")
        t('„pokaż ulubione” – wyszukiwarka z ulubionymi, nazwy czytane',sp==['Ulubione: Działka, Dom babci.'] and box!='none',(sp,box))
        await say(pg,'zamknij')
        sp=await say(pg,'ostatnie cele')
        t('„ostatnie cele” – bez tych z ulubionych',sp==['Ostatnie cele: Rynek 1, Sky Tower.'],sp)
        await say(pg,'zamknij')
        sp=await say(pg,'dodaj do ulubionych')
        t('„dodaj do ulubionych” bez trasy i podglądu – co zrobić',sp==['Nie wiem, które miejsce zapisać. Wyznacz trasę albo wybierz miejsce w wyszukiwarce.'],sp)
        sp=await say(pg,'jedź do ostatniego celu',300)
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.11,17.032)<200")
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„jedź do ostatniego celu” – trasa do „Rynek 1”, bez szukania adresu',ok and sp[:2]==['Prowadzę do: Rynek 1','Trasa do: Rynek 1 gotowa'] and not PH,(ok,sp,PH))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}}")
        sp=await say(pg,'jedź do poprzedniego celu',300)
        ok=await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.05,16.95)<200")
        t('… przy trasie do Rynku „poprzedni cel” – następny z listy (Działka – też z ulubionych, ale była celem)',ok,await pg.evaluate("()=>[endPt.lat,endPt.lon,window.__sp]"))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}}")
        sp=await say(pg,'dodaj do ulubionych')
        t('„dodaj do ulubionych” – cel (Działka) już w ulubionych',sp==['Cel jest już w ulubionych.'],sp)
        await plan(pg,51.0945,17.019)
        await settle(pg,"()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.0945,17.019)<200&&!rerouting")
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        sp=await say(pg,'dodaj do ulubionych')
        fv=await pg.evaluate("()=>favs.map(f=>[f.title,Math.round(f.lat*100)])")
        t('„dodaj do ulubionych” z trasą – cel zapisany na początku listy',sp==['Zapisano cel w ulubionych: Cel'] and len(fv)==3 and fv[0][1]==5109,(sp,fv))
        sp=await say(pg,'zapisz cel')
        t('… drugi raz – „Cel jest już w ulubionych.”',sp==['Cel jest już w ulubionych.'],sp)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{enterBrowse({title:'Hala Stulecia',sub:'Wrocław',label:'Hala Stulecia, Wrocław',lat:51.107,lon:17.077})}");await pg.wait_for_timeout(600)
        sp=await say(pg,'zapisz to miejsce')
        fv=await pg.evaluate("()=>favs.map(f=>f.title)")
        t('„zapisz to miejsce” w podglądzie – oglądane miejsce w ulubionych',sp==['Zapisano w ulubionych: Hala Stulecia'] and fv[0]=='Hala Stulecia',(sp,fv))
        await pg.evaluate("()=>{$('brwBack').click();favs=[]}");await pg.wait_for_timeout(500)
        sp=await say(pg,'ulubione')
        t('bez ulubionych – podpowiedź, jak je dodać',len(sp)==1 and sp[0].startswith('Nie masz jeszcze ulubionych miejsc.'),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
