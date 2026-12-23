# Wersja 435: podgląd trasy w planerze + nieudane wyznaczenie nowej trasy (głos, „Jedź”) – poprzednia trasa zostaje podglądem (zamknięcie
# planera ją porzuca); udane wyznaczenie – jak dotąd; w czasie jazdy (bez podglądu) nieudana nowa trasa nie zmienia prowadzenia
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v435.html');VER=os.environ.get('VER','wersja 435')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
ST="()=>({r:!!route,pend:!!window.planPend,pick:$('pick').style.display!=='none',e:endPt?[+endPt.lat.toFixed(3),+endPt.lon.toFixed(3)]:null,btn:getComputedStyle($('pkMap')).display,ri:$('rinfo').textContent.slice(0,50)})"
FAR="()=>{geocode=async q=>[{title:'Daleko',sub:'',label:'Daleko, poza mapą',lat:49.5,lon:22.5}]}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!!document.querySelector('#altlist .alt')")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        ok=await preview(pg);s0=await pg.evaluate(ST)
        await pg.evaluate(FAR)
        await pg.evaluate("()=>window.voiceCmd('jedź do Daleko')")
        ok2=await until(pg,"()=>$('rinfo').textContent.startsWith('Błąd')",20000);await pg.wait_for_timeout(300)
        s1=await pg.evaluate(ST)
        t('podgląd + „jedź do …” bez drogi dojazdu: błąd, poprzednia trasa zostaje podglądem (z „Pokaż trasę na mapie”)',ok and s0['pend'] and ok2 and s1['r'] and s1['pend'] and s1['e']==[51.03,16.77] and s1['btn']!='none',(ok,s0,ok2,s1))
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(500)
        s2=await pg.evaluate(ST)
        t('zamknięcie planera – podgląd porzucony (bez prowadzenia do poprzedniego celu)',not s2['r'],s2)
        ok=await preview(pg)
        await pg.evaluate("()=>{F.to.el.value='Daleko';F.to.pt={lat:49.5,lon:22.5,label:'Daleko'}}")
        await pg.evaluate("()=>{const g=$('go');g.click()}")
        ok2=await until(pg,"()=>$('rinfo').textContent.startsWith('Błąd')",20000);await pg.wait_for_timeout(300)
        s3=await pg.evaluate(ST)
        t('podgląd + „Jedź” z celem bez drogi dojazdu: poprzednia trasa nadal podglądem',ok and ok2 and s3['r'] and s3['pend'],(ok,ok2,s3))
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(400)
        t('… zamknięcie planera – porzucona',not await pg.evaluate("()=>!!route"))
        ok=await preview(pg)
        await pg.evaluate("()=>{geocode=async q=>[{title:'Rynek',sub:'Wrocław',label:'Rynek, Wrocław',lat:51.1101,lon:17.0322}]}")
        await pg.evaluate("()=>window.voiceCmd('jedź do Rynku')")
        ok2=await until(pg,"()=>!!endPt&&Math.abs(endPt.lat-51.1101)<.001&&$('rinfo').textContent.indexOf('Trasa:')>=0",20000);s4=await pg.evaluate(ST)
        t('udana nowa trasa głosem – jak dotąd (nie podgląd, odliczanie do ruszenia)',ok and ok2 and s4['r'] and not s4['pend'],(ok,ok2,s4))
        await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        await pg.evaluate(FAR)
        await pg.evaluate("()=>window.voiceCmd('jedź do Daleko')");await pg.wait_for_timeout(2500)
        s5=await pg.evaluate(ST)
        t('w czasie jazdy nieudana nowa trasa – prowadzenie do dotychczasowego celu bez zmian (nie podgląd)',s5['r'] and not s5['pend'] and s5['e']==[51.11,17.032],s5)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
