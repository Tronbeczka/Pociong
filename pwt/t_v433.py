# Wersja 433: trasa na mapie z planera – bez przycisku wyszukiwarki (mikrofon zostaje); po powrocie do jazdy bez trasy – wyszukiwarka jak dotąd
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v433.html');VER=os.environ.get('VER','wersja 433')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
VIS="(id)=>{const e=$(id);if(!e||getComputedStyle(e).display==='none')return false;const r=e.getBoundingClientRect();return r.width>0&&r.top>=0&&r.bottom<=innerHeight}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        s0=await pg.evaluate(VIS,'srchfab')
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        await pg.click('#pkMap');await pg.wait_for_timeout(1200)
        s1=await pg.evaluate(VIS,'srchfab');m1=await pg.evaluate(VIS,'mic')
        t('trasa na mapie z planera: bez przycisku wyszukiwarki, mikrofon jest',ok and s0 and not s1 and m1,(ok,s0,s1,m1))
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{geocode=async q=>[{title:'Rynek',sub:'Wrocław',label:'Rynek, Wrocław',lat:51.1101,lon:17.0322}]}")
        await pg.evaluate("()=>window.voiceCmd('jedź do Rynku')");await pg.wait_for_timeout(300)
        ok=await until(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!!voiceGo.stop",15000)
        st=await pg.evaluate("()=>({pm:!!window.planMap,bar:getComputedStyle($('pkMapBar')).display,cls:document.body.classList.contains('planmap'),pick:$('pick').style.display!=='none',to:F.to.el.value,go:$('go').textContent})")
        t('nowy cel głosem na mapie z planera – planer z nową trasą i odliczaniem (pasek mapy schowany)',ok and not st['pm'] and st['bar']=='none' and not st['cls'] and st['pick'] and '·' in st['go'],(ok,st))
        await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}}")
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{if(route)$('closeNav').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        await pg.click('#pkMap');await pg.wait_for_timeout(800)
        await pg.click('#pkMapBack');await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(1200)
        s2=await pg.evaluate(VIS,'srchfab')
        t('po zamknięciu planera (bez trasy) – wyszukiwarka z powrotem',s2 and not await pg.evaluate("()=>!!route"),s2)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
