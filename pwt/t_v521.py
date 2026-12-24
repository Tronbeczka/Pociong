# Wersja 521: głos – sama nazwa miejsca bez internetu: „Nie mogę teraz wyszukać „Kraków” – brak połączenia z internetem.”; z internetem –
# po staremu („Jechać do: Kraków?”, a bez pasującego wyniku „Nie rozumiem…”)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v521.html');VER=os.environ.get('VER','wersja 521')
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(600)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{geocode=async q=>{throw new Error('Failed to fetch')}}")
        sp=await say(pg,'Kraków')
        t('bez internetu – „Nie mogę teraz wyszukać „Kraków” – brak połączenia z internetem.”',sp==['Nie mogę teraz wyszukać „Kraków” – brak połączenia z internetem.'],sp)
        await pg.evaluate("()=>{geocode=async q=>[{title:'Kraków',sub:'małopolskie',label:'Kraków',lat:50.06,lon:19.94}]}")
        sp=await say(pg,'Kraków')
        t('z internetem – „Jechać do: Kraków?”',sp==['Jechać do: Kraków?'],sp)
        await pg.evaluate("()=>{try{$('evToast').style.display='none'}catch(e){}geocode=async q=>[]}")
        sp=await say(pg,'Krakówek Dolny')
        t('bez pasującego wyniku – „Nie rozumiem…”',len(sp)==1 and sp[0].startswith('Nie rozumiem'),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
