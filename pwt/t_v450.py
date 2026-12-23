# Wersja 450: „Głos i dźwięk” – przełącznik „Na początku jazdy: ile przejazdów na trasie” (domyślnie włączony, zapamiętany); wyłączony – bez zapowiedzi
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v450.html');VER=os.environ.get('VER','wersja 450')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""(fr)=>{window.__xf=fr;xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:window.__xf.map((f,i)=>{const a=at(f);return {type:'node',id:9700+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
SUM="()=>window.__sp.filter(x=>/przejazd/.test(x)&&/(Na trasie|na trasie)/.test(x))"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def drive(pg):
    await pg.evaluate(STUB,[.3,.6])
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    ok=await until(pg,"()=>!!route&&!rerouting&&Array.isArray(route.xs)&&route.xs.length===2&&$('rinfo').textContent.indexOf('Trasa:')>=0")
    await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{window.__sp=[];$('go').click()}")
    for _ in range(5):await pg.wait_for_timeout(700);await fix(pg,51.1079,17.0385,30,0)
    s=await pg.evaluate(SUM)
    await pg.evaluate("()=>{if(route)$('closeNav').click()}");await pg.wait_for_timeout(500)
    return ok,s
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate("()=>{const e=$('xSumOn'),sc=document.querySelector('#settings .sc[data-g=\"snd\"]');if(!e)return null;const ids=[...sc.querySelectorAll('input,select,button')].map(x=>x.id);return [e.checked,!!e.closest('.sc[data-g=\"snd\"]'),ids.indexOf('xSumOn')===ids.indexOf('vcRoad')+1,e.closest('label').textContent.trim()]}")
        t('„Głos i dźwięk”: przełącznik (włączony), po „Głos: znaki, korki, limity”',r==[True,True,True,'Na początku jazdy: ile przejazdów na trasie'],r)
        ok,s=await drive(pg)
        t('włączony – zapowiedź na początku jazdy',ok and len(s)==1,(ok,s))
        await pg.evaluate("()=>{const e=$('xSumOn');e.checked=false;e.onchange()}")
        ok,s=await drive(pg)
        t('wyłączony – bez zapowiedzi',ok and s==[],(ok,s))
        await pg.reload();await pg.wait_for_timeout(1500)
        r=await pg.evaluate("()=>[$('xSumOn').checked,localStorage.getItem('xSumOn')]")
        t('po ponownym uruchomieniu – nadal wyłączony',r==[False,'false'],r)
        await pg.evaluate("()=>{openSettings();setCat('')}");await pg.wait_for_timeout(300)
        await pg.fill('#sFind','zapowiedź przejazdów');await pg.wait_for_timeout(400)
        res=await pg.evaluate("()=>$('sFindRes').textContent")
        t('szukanie w ustawieniach „zapowiedź przejazdów” – przełącznik','Na początku jazdy' in res,res[:120])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
