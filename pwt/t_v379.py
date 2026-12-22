# Wersja 379: przystanki w planerze – ✕ usuwa przystanek (dalsze przesuwają się w górę, pole znika, „Dodaj przystanek” wraca),
# „Dodaj przystanek” przy pustym polu przenosi do niego kursor, wybór/usunięcie przystanku przy pokazanej trasie liczy trasę od nowa
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v379.html');VER=os.environ.get('VER','wersja 379')
S="""()=>{const r=id=>{const e=$(id);const q=e.getBoundingClientRect();return q.width>0&&q.height>0};
 return {vis:['via','via2','via3'].filter(k=>r(k)),val:['via','via2','via3'].map(k=>F[k].el.value),pt:['via','via2','via3'].map(k=>F[k].pt?F[k].pt.label:null),
  x:[...document.querySelectorAll('#pick .vx')].map(b=>{const q=b.getBoundingClientRect();return q.width>0}),
  add:r('addvia'),foc:document.activeElement&&document.activeElement.id}}"""
SET="(a)=>{const k=a[0];F[k].el.value=a[1];F[k].pt=a[1]?{lat:a[2],lon:a[3],label:a[1]}:null}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(S)
        t('na starcie jedno pole przystanku, bez ✕ (puste)',r['vis']==['via'] and r['x']==[False,False,False] and r['add'],r)
        al=await pg.evaluate("()=>[...document.querySelectorAll('#pick .vx')].map(b=>b.getAttribute('aria-label')+'|'+!!b.querySelector('svg'))")
        t('przyciski ✕ z opisem „Usuń przystanek” i ikoną',al==['Usuń przystanek|true']*3,al)
        await pg.click('#addvia');await pg.wait_for_timeout(200)
        r=await pg.evaluate(S)
        t('„Dodaj przystanek” przy pustym polu – kursor w nim, bez nowego pola',r['vis']==['via'] and r['foc']=='via',r)
        await pg.evaluate(SET,['via','Rynek',51.11,17.032])
        await pg.click('#addvia');await pg.wait_for_timeout(200)
        r=await pg.evaluate(S)
        t('przy wypełnionym – drugie pole z kursorem, ✕ przy obu',r['vis']==['via','via2'] and r['foc']=='via2' and r['x'][:2]==[True,True],r)
        await pg.evaluate(SET,['via2','Sky Tower',51.094,17.019])
        await pg.click('#addvia');await pg.wait_for_timeout(200)
        r=await pg.evaluate(S)
        t('trzecie pole – „Dodaj przystanek” znika',r['vis']==['via','via2','via3'] and r['foc']=='via3' and not r['add'],r)
        await pg.evaluate(SET,['via3','Dworzec',51.098,17.036])
        await pg.click('#via ~ .vx');await pg.wait_for_timeout(200)
        r=await pg.evaluate(S)
        t('✕ przy pierwszym – dalsze przesuwają się w górę, trzecie pole znika, „Dodaj przystanek” wraca',r['vis']==['via','via2'] and r['val']==['Sky Tower','Dworzec',''] and r['pt']==['Sky Tower','Dworzec',None] and r['add'] and r['foc']=='addvia',r)
        await pg.click('#via2 ~ .vx');await pg.wait_for_timeout(200)
        r=await pg.evaluate(S)
        t('✕ przy drugim – pole znika, pierwszy zostaje',r['vis']==['via'] and r['val']==['Sky Tower','',''] and r['pt']==['Sky Tower',None,None],r)
        await pg.click('#via ~ .vx');await pg.wait_for_timeout(200)
        r=await pg.evaluate(S)
        t('✕ przy jedynym – pole puste, zostaje, ✕ znika',r['vis']==['via'] and r['val']==['','',''] and r['pt']==[None,None,None] and r['x'][0]==False,r)
        # trasa pokazana w planerze: wybór przystanku z podpowiedzi i jego usunięcie liczą trasę od nowa
        await pg.evaluate("()=>{window.__pr=0;const o=planRoute;planRoute=function(){window.__pr++;return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{F.to.pt={lat:51.094,lon:17.0,label:'Cel'};F.to.el.value='Cel'}")
        ok=await pg.evaluate("()=>planRoute()")
        n0=await pg.evaluate("()=>({n:window.__pr,v:viaList.length,len:Math.round(route.len)})")
        t('trasa w planerze bez przystanku',ok and n0['v']==0,n0)
        await pg.evaluate("()=>showSug([{title:'Plac Grunwaldzki',sub:'Wrocław',label:'Plac Grunwaldzki, Wrocław',lat:51.1115,lon:17.0597}],'via')")
        await pg.click('#sug div');await pg.wait_for_timeout(300)
        for _ in range(40):
            n1=await pg.evaluate("()=>({n:window.__pr,v:viaList.length,len:Math.round(route.len),inf:$('rinfo').textContent})")
            if n1['v']==1 and n1['inf'].startswith('Trasa'):break
            await pg.wait_for_timeout(250)
        t('wybór przystanku z podpowiedzi – trasa liczy się od nowa, przez przystanek (dłuższa), opis trasy wraca',n1['n']==n0['n']+1 and n1['v']==1 and n1['len']>n0['len']+500 and n1['inf'].startswith('Trasa'),(n0,n1))
        await pg.click('#via ~ .vx')
        for _ in range(40):
            n2=await pg.evaluate("()=>({n:window.__pr,v:viaList.length,len:Math.round(route.len),inf:$('rinfo').textContent})")
            if n2['v']==0 and n2['inf'].startswith('Trasa'):break
            await pg.wait_for_timeout(250)
        t('usunięcie przystanku – trasa znów bez niego',n2['n']==n1['n']+1 and n2['v']==0 and abs(n2['len']-n0['len'])<50,(n1,n2))
        await pg.evaluate("()=>{$('addvia').click()}");await pg.wait_for_timeout(100);n3=await pg.evaluate("()=>window.__pr")
        await pg.evaluate("()=>{$('via').value='abc';$('via').dispatchEvent(new Event('input'))}");await pg.wait_for_timeout(100)
        await pg.click('#via ~ .vx');await pg.wait_for_timeout(300);n4=await pg.evaluate("()=>window.__pr")
        t('usunięcie niewybranego (tylko wpisanego) przystanku – bez liczenia trasy',n4==n3==n2['n'],(n2['n'],n3,n4))
        # bez trasy w planerze wybór przystanku nie liczy trasy (zostaje to dla „Jedź”)
        await pg.evaluate("()=>{clearRoute()}");n5=await pg.evaluate("()=>window.__pr")
        await pg.evaluate("()=>showSug([{title:'Rynek',sub:'Wrocław',label:'Rynek, Wrocław',lat:51.11,lon:17.032}],'via')")
        await pg.click('#sug div');await pg.wait_for_timeout(300)
        n6=await pg.evaluate("()=>window.__pr")
        t('bez wyznaczonej trasy – wybór przystanku nie liczy trasy',n6==n5,(n5,n6))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
