# Wersja 490: głos – „O której wyjechać, żeby być na …?”, „kiedy wyjechać żeby zdążyć na …” – jak „chcę być na …” (dotąd prognoza pociągów
# bez tej godziny); „kiedy najlepiej wyjechać” bez godziny – nadal prognoza; przykład w pomocy głosowej
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v490.html');VER=os.environ.get('VER','wersja 490')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    await until(pg,"()=>window.__sp.length>0",20000);return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        av=await pg.evaluate("()=>$('arrBy').value")
        t('„kiedy najlepiej wyjechać” (bez godziny) – nadal prognoza, bez „Przyjazd na godzinę”',ok and bool(sp) and not sp[0].startswith('Wyjedź') and av=='',(sp,av))
        x=datetime.datetime.now()+datetime.timedelta(minutes=70)
        sp=await say(pg,f'O której wyjechać, żeby być na {x.hour}:{x.minute:02d}?')
        av=await pg.evaluate("()=>$('arrBy').value")
        t('„O której wyjechać, żeby być na H:MM?” – „Wyjedź o …, żeby być na …” i „Przyjazd na godzinę”',bool(sp) and bool(re.match(rf'^Wyjedź (o \d\d:\d\d|teraz), żeby być na {x.hour:02d}:{x.minute:02d}',sp[0])) and av.endswith(f'T{x.hour:02d}:{x.minute:02d}'),(sp,av))
        y=datetime.datetime.now()+datetime.timedelta(minutes=95)
        sp=await say(pg,f'kiedy wyjechać żeby zdążyć na {y.hour} {y.minute:02d}')
        av=await pg.evaluate("()=>$('arrBy').value")
        t('„kiedy wyjechać żeby zdążyć na H MM” – też',bool(sp) and sp[0].startswith('Wyjedź ') and av.endswith(f'T{y.hour:02d}:{y.minute:02d}'),(sp,av))
        t('pomoc głosowa – „O której wyjechać, żeby być na 8:00?”',await pg.evaluate("()=>VHELP.flat().includes('O której wyjechać, żeby być na 8:00?')"))   # od 514 w grupie „Godzina wyjazdu i przyjazdu"
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
