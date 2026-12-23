# Wersja 416: planer – „Zapisz w ulubionych” przy wybranym celu (znika, gdy cel już jest w ulubionych); zapis domu / pracy / ulubionego
# potwierdza okienko, opis trasy zostaje
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v416.html');VER=os.environ.get('VER','wersja 416')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
SB="()=>({sb:[...$('savebar').querySelectorAll('button span')].map(x=>x.textContent),inf:$('rinfo').textContent.slice(0,6),toast:getComputedStyle($('evToast')).display!=='none'?[$('evT1').textContent,$('evT2').textContent]:null,favs:JSON.parse(localStorage.getItem('favs')||'[]').map(f=>f.title),home:(JSON.parse(localStorage.getItem('places')||'{}').home||{}).label||null})"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':'[]'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(SB)
        t('bez celu – bez przycisków zapisu',r['sb']==[],r)
        await pg.evaluate(SUG,['Sky Tower',51.0945,17.019])
        await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        r=await pg.evaluate(SB)
        t('cel wybrany – „Zapisz jako Dom”, „Zapisz jako Praca”, „Zapisz w ulubionych”',r['sb']==['Zapisz jako Dom','Zapisz jako Praca','Zapisz w ulubionych'],r)
        await pg.evaluate("()=>{[...$('savebar').querySelectorAll('button')].find(b=>b.textContent==='Zapisz w ulubionych').click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(SB)
        t('„Zapisz w ulubionych” – zapisane, okienko, przycisk znika, opis trasy zostaje',r['favs']==['Sky Tower'] and r['toast']==['Zapisano w ulubionych','Sky Tower'] and r['sb']==['Zapisz jako Dom','Zapisz jako Praca'] and r['inf']=='Trasa:',r)
        await pg.evaluate("()=>{$('evToast').style.display='none';[...$('savebar').querySelectorAll('button')].find(b=>b.textContent==='Zapisz jako Dom').click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(SB)
        t('„Zapisz jako Dom” – zapisane, okienko „Zapisano jako Dom”, opis trasy zostaje',r['home']=='Sky Tower, Wrocław' and r['toast']==['Zapisano jako Dom','Sky Tower, Wrocław'] and r['sb']==['Zapisz jako Praca'] and r['inf']=='Trasa:',r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
