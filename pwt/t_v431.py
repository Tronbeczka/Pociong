# Wersja 431: „Więcej opcji” w planerze – włączone opcje widać bez rozwijania (godzina wyjazdu, unikanie dróg), wyróżnione; bez opcji – opis;
# minione godziny wyjazdu – bez nich; zmiany głosem też widać; po ponownym uruchomieniu – zapisane opcje
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v431.html');VER=os.environ.get('VER','wersja 431')
SUM="()=>[document.querySelector('#more summary small').textContent,$('more').classList.contains('on'),getComputedStyle(document.querySelector('#more summary small')).color]"
DEF='godzina wyjazdu, unikanie dróg, paliwo'
async def setdep(pg,v):
    await pg.evaluate("(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",v);await pg.wait_for_timeout(250)
async def chk(pg,id):
    await pg.evaluate("(id)=>{const e=$(id);e.checked=!e.checked;e.onchange()}",id);await pg.wait_for_timeout(250)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        s0=await pg.evaluate(SUM)
        t('bez opcji – opis jak dotąd, bez wyróżnienia',s0[0]==DEF and not s0[1],s0)
        await chk(pg,'avMw');s1=await pg.evaluate(SUM)
        await chk(pg,'avX');s2=await pg.evaluate(SUM)
        t('„Bez autostrad”, potem „Mniej przejazdów” – widać w opisie, wyróżnione kolorem',s1[0]=='bez autostrad' and s1[1] and s2[0]=='bez autostrad · mniej przejazdów' and s2[2]!=s0[2],(s1,s2,s0[2]))
        now=datetime.datetime.now()
        tm=(now+datetime.timedelta(days=1)).replace(hour=8,minute=0,second=0,microsecond=0)
        await setdep(pg,tm.strftime('%Y-%m-%dT%H:%M'));s3=await pg.evaluate(SUM)
        t('wyjazd jutro 08:00',s3[0]=='wyjazd jutro 08:00 · bez autostrad · mniej przejazdów',s3)
        td=now+datetime.timedelta(hours=2)
        if td.date()==now.date():
            await setdep(pg,td.strftime('%Y-%m-%dT%H:%M'));s4=await pg.evaluate(SUM)
            t('wyjazd dziś – sama godzina',s4[0]==f"wyjazd {td.strftime('%H:%M')} · bez autostrad · mniej przejazdów",s4)
        else:
            t('wyjazd dziś – sama godzina (pominięte – blisko północy)',True)
        far=(now+datetime.timedelta(days=5)).replace(hour=17,minute=30,second=0,microsecond=0)
        await setdep(pg,far.strftime('%Y-%m-%dT%H:%M'));s5=await pg.evaluate(SUM)
        t('wyjazd za kilka dni – z datą',s5[0]==f"wyjazd {far.day}.{far.month:02d} 17:30 · bez autostrad · mniej przejazdów" or s5[0]==f"wyjazd {far.day}.{far.month} 17:30 · bez autostrad · mniej przejazdów",s5)
        past=(now-datetime.timedelta(hours=3))
        await setdep(pg,past.strftime('%Y-%m-%dT%H:%M'));s6=await pg.evaluate(SUM)
        t('miniona godzina wyjazdu – nie pokazywana',s6[0]=='bez autostrad · mniej przejazdów',s6)
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(200)
        await pg.evaluate("(x)=>window.voiceCmd(x)",'unikaj dróg płatnych');await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300);s7=await pg.evaluate(SUM)
        t('głos „unikaj dróg płatnych” – widać w opisie',s7[0]=='bez autostrad · bez dróg płatnych · mniej przejazdów',s7)
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(200)
        soon=now+datetime.timedelta(minutes=8)
        await pg.evaluate("(v)=>{$('dep').value=v}",soon.strftime('%Y-%m-%dT%H:%M'))
        await pg.evaluate("()=>{Date.now=(n=>()=>n()+20*60000)(Date.now.bind(Date))}")
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300);s8=await pg.evaluate(SUM)
        t('ponowne otwarcie planera po godzinie wyjazdu – już bez niej',s8[0]=='bez autostrad · bez dróg płatnych · mniej przejazdów',s8)
        await pg.reload();await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300);s9=await pg.evaluate(SUM)
        t('po ponownym uruchomieniu – zapisane opcje w opisie',s9[0]=='bez autostrad · bez dróg płatnych · mniej przejazdów' and s9[1],s9)
        for id in ('avMw','avToll','avX'):await chk(pg,id)
        await setdep(pg,'');s10=await pg.evaluate(SUM)
        t('wszystko wyłączone – znów opis, bez wyróżnienia',s10[0]==DEF and not s10[1],s10)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
