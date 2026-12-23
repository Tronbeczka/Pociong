# Wersja 449: głos – „jakie przejazdy na trasie”, „lista przejazdów”, „przejazdy przed nami”: ile zostało i trzy najbliższe (odległość, rodzaj);
# „ile przejazdów” – jak dotąd sama liczba; przykład w pomocy
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v449.html');VER=os.environ.get('VER','wersja 449')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""(fr)=>{window.__xf=fr;const T=[{'crossing:barrier':'full'},{'crossing:light':'yes'},{'crossing:barrier':'no','crossing:light':'no'},{}];
  xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:window.__xf.map((f,i)=>{const a=at(f);return {type:'node',id:9600+i,lat:a[0],lon:a[1],tags:Object.assign({railway:'level_crossing'},T[i%4])}}),full:true}}}"""
EXP="""()=>{const al=route.along||0;return route.xs.map(c=>({c,m:routeCross(c)})).filter(x=>x.m&&x.m.off<20).sort((a,b)=>a.m.along-b.m.along).map(x=>'za '+kmSay(Math.max(0,x.m.along-al),50))}"""
async def say(pg,txt,wait=500):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg,n):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,f"()=>!!route&&!rerouting&&Array.isArray(route.xs)&&route.xs.length==={n}&&$('rinfo').textContent.indexOf('Trasa:')>=0")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'jakie przejazdy na trasie')
        t('bez trasy – „Nie ma wyznaczonej trasy”',sp==['Nie ma wyznaczonej trasy'],sp)
        await pg.evaluate(STUB,[.2,.45,.7,.85]);ok=await preview(pg,4)
        e=await pg.evaluate(EXP)
        sp=await say(pg,'Jakie przejazdy na trasie?')
        exp=f'Na trasie zostały 4 przejazdy kolejowe. Najbliższe: {e[0]}, z zaporami; {e[1]}, ze światłami; {e[2]}, bez zapór i świateł.'
        t('„Jakie przejazdy na trasie?” – liczba i trzy najbliższe z rodzajem',ok and sp==[exp],(ok,sp,exp))
        for ph in ('lista przejazdów','przejazdy przed nami','które przejazdy'):
            sp=await say(pg,ph)
            t(f'„{ph}” – to samo',sp==[exp],sp)
        sp=await say(pg,'ile przejazdów')
        t('„ile przejazdów” – jak dotąd sama liczba',sp==['Na trasie zostały 4 przejazdy kolejowe'],sp)
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate(STUB,[.6]);await pg.evaluate("()=>{}");ok=await preview(pg,1)
        await pg.evaluate("()=>{route.xs.forEach(c=>{c.nb=true})}")
        e=await pg.evaluate(EXP);sp=await say(pg,'jakie przejazdy')
        t('jeden przejazd – „Na trasie został 1 przejazd kolejowy – za …, bez zapór i świateł.”',ok and sp==[f'Na trasie został 1 przejazd kolejowy – {e[0]}, bez zapór i świateł.'],(ok,sp))
        vh=await pg.evaluate("()=>VHELP.flat().includes('Jakie przejazdy na trasie?')")
        t('pomoc głosowa – „Jakie przejazdy na trasie?”',vh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
