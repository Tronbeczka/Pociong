# Wersja 517: „Przyjazd na godzinę” w jeździe tylko, gdy pasuje do tej jazdy (≤ 3 h po przewidywanym przyjeździe): godzina na jutro –
# bez koloru na pasku, „czy zdążymy” – podpowiedź, bez ostrzegania; godzina za 75 min – jak dotąd; godzina podana głosem – zawsze
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v517.html');VER=os.environ.get('VER','wersja 517')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
NONE='Nie ma ustawionej godziny przyjazdu. Powiedz na przykład: chcę być na 8:00.'
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(500)
    return await pg.evaluate("()=>window.__sp.slice()")
ARR="""(m)=>{window.arrGoal=null;const d=new Date(Date.now()+m*60000),p=x=>String(x).padStart(2,'0');$('arrBy').value=d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())+'T'+p(d.getHours())+':'+p(d.getMinutes());barTrip();arrChk();
  return {gt:goalT(),eg:!!$('bsub').querySelector('.eg'),ag:!!window.arrGoal}}"""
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
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        r=await pg.evaluate(ARR,16*60)
        t('„Przyjazd na godzinę” za 16 h (inna jazda) – bez godziny celu, bez koloru, bez ostrzegania',ok and r['gt'] is None and not r['eg'] and not r['ag'],(ok,r))
        sp=await say(pg,'czy zdążymy')
        t('… „czy zdążymy” – podpowiedź',sp==[NONE],sp)
        r=await pg.evaluate(ARR,75)
        t('za 75 min – godzina celu, kolor, ostrzeganie (jak dotąd)',r['gt'] is not None and r['eg'] and r['ag'],r)
        sp=await say(pg,'czy zdążymy')
        t('… „czy zdążymy” – „Zdążymy na …”',len(sp)==1 and sp[0].startswith('Zdążymy na '),sp)
        await pg.evaluate("()=>{$('arrBy').value='';window.arrGoal=null}")
        h,m=await pg.evaluate("()=>{const d=new Date(Date.now()+5*3600e3);return [d.getHours(),d.getMinutes()]}")
        await say(pg,f'chcę być na {h}:{m:02d}')
        r=await pg.evaluate("()=>{barTrip();return {gt:goalT(),eg:!!$('bsub').querySelector('.eg')}}")
        t('godzina podana głosem (za 5 h) – zawsze godziną celu',r['gt'] is not None and r['eg'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
