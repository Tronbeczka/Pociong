# Wersja 422: „Pokaż trasę na mapie” z planera – cała trasa i trasy do wyboru na mapie, dotknięcie innej trasy ją wybiera, „Wstecz” / „Wróć
# do planera” – z powrotem, „Jedź” i „jedziemy” – rusza; „Zakończ” chowa pasek
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v422.html');VER=os.environ.get('VER','wersja 422')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
ST="()=>({pm:!!window.planMap,pend:!!window.planPend,pick:getComputedStyle($('pick')).display,bar:getComputedStyle($('pkMapBar')).display,btn:getComputedStyle($('pkMap')).display,r:!!route,fc:!!freeCam})"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Cel A',51.03,16.77])
    return await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!!document.querySelector('#altlist .alt')")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r0=await pg.evaluate(ST)
        ok=await preview(pg)
        r=await pg.evaluate(ST)
        t('bez trasy przycisku nie ma; po wyborze celu – „Pokaż trasę na mapie”',r0['btn']=='none' and ok and r['btn']!='none',(r0,r))
        await pg.click('#pkMap');await pg.wait_for_timeout(1500)
        r=await pg.evaluate(ST)
        n=await pg.evaluate("()=>(planRoute.alts||[]).length")
        lb=await pg.evaluate("()=>(window.__altLb||[]).length")
        t('trasa na mapie: planer schowany, pasek „Wróć do planera” / „Jedź”, widok całej trasy, etykiety tras do wyboru',r['pm'] and r['pend'] and r['pick']=='none' and r['bar']=='flex' and r['fc'] and (n<2 or lb==n),(r,n,lb))
        if n>=2:
            sel0=await pg.evaluate("()=>planRoute.alts.indexOf(planRoute.r)")
            hit=await pg.evaluate("""()=>{const L=planRoute.alts,i=L.findIndex(r=>r!==planRoute.r),co=L[i].geometry.coordinates;
              for(let k=Math.floor(co.length*.3);k<co.length;k++){const q=proj(co[k][1],co[k][0]);if(q&&q.x>70&&q.x<innerWidth-70&&q.y>180&&q.y<innerHeight-200){window.mapTap(q.x,q.y);return i}}return -1}""")
            await pg.wait_for_timeout(600)
            sel=await pg.evaluate("()=>planRoute.alts.indexOf(planRoute.r)");r=await pg.evaluate(ST)
            t('dotknięcie innej trasy na mapie – wybrana, dalej trasa na mapie',hit>=0 and sel==hit and sel!=sel0 and r['pm'],(sel0,hit,sel,r))
        await pg.evaluate("()=>history.back()");await pg.wait_for_timeout(500)
        r=await pg.evaluate(ST)
        t('„Wstecz” – z powrotem w planerze (podgląd zostaje)',not r['pm'] and r['pend'] and r['pick']!='none' and r['bar']=='none' and r['btn']!='none',r)
        await pg.click('#pkMap');await pg.wait_for_timeout(600)
        await pg.click('#pkMapBack');await pg.wait_for_timeout(400);r=await pg.evaluate(ST)
        t('„Wróć do planera” – planer',not r['pm'] and r['pick']!='none' and r['bar']=='none',r)
        await pg.click('#pkMap');await pg.wait_for_timeout(600)
        await pg.click('#pkMapGo');await pg.wait_for_timeout(600);r=await pg.evaluate(ST)
        t('„Jedź” na mapie – rusza (bez podglądu, pasek schowany)',not r['pm'] and not r['pend'] and r['pick']=='none' and r['bar']=='none' and r['r'],r)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400)
        await preview(pg);await pg.click('#pkMap');await pg.wait_for_timeout(500)
        await pg.evaluate("()=>window.voiceCmd('jedziemy')");await pg.wait_for_timeout(600);r=await pg.evaluate(ST)
        t('„jedziemy” na mapie – rusza',not r['pm'] and not r['pend'] and r['bar']=='none' and r['r'],r)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400)
        await preview(pg);await pg.click('#pkMap');await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400);r=await pg.evaluate(ST)
        t('„Zakończ” na mapie – trasa usunięta, pasek schowany, planer',not r['pm'] and not r['r'] and r['bar']=='none' and r['pick']!='none' and r['btn']=='none',r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
