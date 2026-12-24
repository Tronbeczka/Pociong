# Wersja 527: głos – „objazd”, „zmień trasę”, „pokaż alternatywy” (inne trasy), „powiększ”/„bliżej”/„pomniejsz” (mapa), „pokaż przejazdy”
# (lista na trasie), „stop nawigacja” (koniec trasy w jeździe)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v527.html');VER=os.environ.get('VER','wersja 527')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt,ms=700):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        for ph in ['objazd','zmień trasę','pokaż alternatywy']:
            r=await say(pg,ph)
            t(f'„{ph}” bez trasy – sprawdzanie tras („Nie ma wyznaczonej trasy.”)',r==['Sprawdzam trasy…','Nie ma wyznaczonej trasy.'],r)
        r=await say(pg,'pokaż przejazdy')
        t('„pokaż przejazdy” bez trasy – lista przejazdów („Nie ma wyznaczonej trasy”)',r==['Nie ma wyznaczonej trasy'],r)
        z0=await pg.evaluate("()=>zoomMul")
        await say(pg,'pomniejsz',500);z1=await pg.evaluate("()=>zoomMul")
        await say(pg,'pomniejsz mapę',500);z2=await pg.evaluate("()=>zoomMul")
        await say(pg,'powiększ',500);z3=await pg.evaluate("()=>zoomMul")
        await say(pg,'bliżej',500);z4=await pg.evaluate("()=>zoomMul")
        t('„pomniejsz” – oddalenie; „powiększ”, „bliżej” – przybliżenie',z1<z0 and z2<z1 and z3>z2 and z4>z3,(z0,z1,z2,z3,z4))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend",20000)
        await pg.evaluate("()=>{$('go').click()}")
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",15000)
        t('jazda z trasą',ok)
        ld=await until(pg,"()=>!!route&&(Array.isArray(route.xs)||!!route.xsErr)",20000)
        r=[x for x in await say(pg,'pokaż przejazdy') if not x.startswith('Za ')]
        t('„pokaż przejazdy” w jeździe – o przejazdach na trasie (nie „Nie ma wyznaczonej trasy”)',ld and len(r)==1 and ('przejazd' in r[0]) and r[0]!='Nie ma wyznaczonej trasy',(ld,r))
        r=await say(pg,'stop nawigacja',900)
        rt=await pg.evaluate("()=>!!route")
        t('„stop nawigacja” w jeździe – koniec trasy',r==['Zakończono trasę. Ostrzeżenia o przejazdach działają dalej.'] and not rt,(r,rt))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
