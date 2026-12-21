# Wersja 299: „Gdzie jestem” przy przejeździe kolejowym – wiersz z odległością i rodzajem przejazdu, przycisk karty awarii przejazdu, w udostępnianym tekście
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v299.html');VER=os.environ.get('VER','wersja 299')
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'properties':{'street':'Świętej Katarzyny','housenumber':'5','city':'Wrocław'}}]}))
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/reverse**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        # bez przejazdu w pobliżu: bez wiersza i przycisku
        await pg.evaluate("()=>{xAll.clear()}")
        r=await pg.evaluate("()=>{showWhere();return {x:!!$('whX'),f:!!$('whFail')}}")
        t('bez przejazdu w pobliżu – bez wiersza i przycisku awarii',not r['x'] and not r['f'],r)
        await pg.evaluate("()=>$('xBoardX').click()")
        # przejazd 40 m na północ
        await pg.evaluate("()=>{xAdd([{id:'x299',lat:51.1079+40/111195,lon:17.0385,br:'full'}])}")
        await pg.evaluate("()=>{showWhere()}");await pg.wait_for_timeout(1200)
        r=await pg.evaluate("()=>({x:($('whX')||{}).textContent,lab:$('whX')?$('whX').previousElementSibling.textContent:null,f:($('whFail')||{}).textContent})")
        t('wiersz „Przejazd kolejowy: 40 m stąd · z zaporami”',r['lab']=='Przejazd kolejowy' and r['x']=='40 m stąd · z zaporami',r)
        t('przycisk „Awaria przejazdu lub auto na torach”',r['f']=='Awaria przejazdu lub auto na torach',r)
        await pg.evaluate("()=>{window.__sh=null;Object.defineProperty(navigator,'share',{value:async o=>{window.__sh=o.text},configurable:true})}")
        await pg.evaluate("()=>$('whShr').click()");await pg.wait_for_timeout(300)
        sh=await pg.evaluate("()=>window.__sh")
        t('udostępniany tekst: „Przy przejeździe kolejowym (40 m).”',sh and 'Przy przejeździe kolejowym (40 m). Współrzędne: ' in sh,sh)
        await pg.evaluate("()=>$('whFail').click()");await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>({h:$('xBoard').querySelector('h3').textContent,tel:($('xTel')||{}).getAttribute&&$('xTel').getAttribute('href'),txt:$('xBoard').textContent})")
        t('karta awarii przejazdu: 112, numer z tabliczki, współrzędne przejazdu',r['h']=='Awaria przejazdu' and r['tel']=='tel:112' and '51.10826, 17.03850' in r['txt'],r['h'])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
