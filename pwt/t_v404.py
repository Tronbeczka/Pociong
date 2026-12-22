# Wersja 404: głos – „start”/„jedź” (rusza od razu z wyznaczoną trasą; bez trasy – „Dokąd jedziemy?”), „zatrzymaj nawigację”, „następny
# skręt”, „inna trasa”, „centruj”, „gdzie jest stacja”, „otwórz ustawienia”, „dziękuję”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v404.html');VER=os.environ.get('VER','wersja 404')
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':None,'recent':[]}
async def say(pg,txt,wait=500):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
NR=lambda sp:bool(sp) and not any(x.startswith('Nie rozumiem') for x in sp)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','places':json.dumps(PL)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'start')
        t('„start” bez trasy – „Dokąd jedziemy?…”',sp==['Dokąd jedziemy? Powiedz na przykład „jedź do domu” albo nazwę miejsca.'],sp)
        await pg.evaluate("()=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:[{id:6,kind:'fuel',lat:last.lat-900/111195,lon:last.lon,name:'Orlen'}]}}")
        sp=await say(pg,'gdzie jest stacja')
        t('„gdzie jest stacja” – najbliższa stacja paliw',sp==['Najbliższa stacja paliw: Orlen, 900 metrów stąd.'],sp)
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)   # odliczanie widać na przycisku „Jedź” w otwartym planerze
        await say(pg,'jedź do domu',300)
        ok=await settle(pg,"()=>!!route&&!!voiceGo.stop&&getComputedStyle($('pick')).display!=='none'")
        t('„jedź do domu” – trasa i odliczanie do ruszenia',ok)
        sp=await say(pg,'jedziemy',600)
        r=await pg.evaluate("()=>({pick:getComputedStyle($('pick')).display,cd:!!voiceGo.stop,w:watchId!=null,go:$('go').textContent})")
        t('„jedziemy” – rusza od razu (planer schowany, bez odliczania)',sp[:1]==['Ruszamy.'] and r['pick']=='none' and not r['cd'] and r['w'] and '·' not in r['go'],(sp,r))
        await fix(pg,51.1079,17.0385,30,8);await pg.wait_for_timeout(400);await fix(pg,51.1080,17.0386,30,8);await pg.wait_for_timeout(400)
        sp=await say(pg,'jedź')
        t('„jedź” w czasie jazdy – „Prowadzę.”',sp==['Prowadzę.'],sp)
        sp=await say(pg,'następny skręt')
        t('„następny skręt” – jak „powtórz”',NR(sp) and sp!=['Nie ma wyznaczonej trasy'],sp)
        sp=await say(pg,'inna trasa',1500)
        t('„inna trasa” – sprawdzenie innej trasy (nie „Nie rozumiem”)',NR(sp),sp)
        await pg.evaluate("()=>{try{enterFree()}catch(e){freeCam=true}}");await pg.wait_for_timeout(200)
        sp=await say(pg,'centruj',800)
        fc=await pg.evaluate("()=>freeCam")
        t('„centruj” – powrót do widoku jazdy',not fc and not any(x.startswith('Nie rozumiem') for x in sp),(sp,fc))
        sp=await say(pg,'zatrzymaj nawigację')
        t('„zatrzymaj nawigację” – trasa zakończona',NR(sp) and sp[0].startswith('Zakończono trasę') and not await pg.evaluate("()=>!!route"),sp)
        sp=await say(pg,'otwórz ustawienia')
        t('„otwórz ustawienia”',sp==['Ustawienia'] and await pg.evaluate("()=>$('settings').classList.contains('open')"),sp)
        await pg.evaluate("()=>closeSettings()")
        sp=await say(pg,'dziękuję')
        t('„dziękuję” – „Proszę bardzo.”',sp==['Proszę bardzo.'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
