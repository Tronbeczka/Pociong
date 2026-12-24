# Wersja 525: ustawienia otwierają się na początku listy – po przewinięciu, zamknięciu i ponownym otwarciu (zębatka, głos „ustawienia”)
# lista jest na górze; dział otwarty z listy też zaczyna od góry
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v525.html');VER=os.environ.get('VER','wersja 525')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=420,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        SB="$('settings').querySelector('.sBody')"
        await pg.evaluate("()=>{$('setfab').click()}");await pg.wait_for_timeout(300)
        g=await pg.evaluate("()=>{const s="+SB+";return {sh:s.scrollHeight,ch:s.clientHeight}}")
        t('lista ustawień da się przewinąć',g['sh']>g['ch']+200,g)
        await pg.evaluate("()=>{"+SB+".scrollTop=250}");await pg.wait_for_timeout(200)
        st0=await pg.evaluate("()=>"+SB+".scrollTop")
        await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('setfab').click()}");await pg.wait_for_timeout(300)
        st1=await pg.evaluate("()=>"+SB+".scrollTop")
        t('po ponownym otwarciu (przycisk) – lista od góry',st0>=200 and st1==0,(st0,st1))
        await pg.evaluate("()=>{"+SB+".scrollTop=220}");await pg.wait_for_timeout(150)
        await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{window.voiceCmd('ustawienia')}");await pg.wait_for_timeout(500)
        o=await pg.evaluate("()=>({open:$('settings').classList.contains('open'),st:"+SB+".scrollTop})")
        t('głos „ustawienia” – otwarte od góry',o['open'] and o['st']==0,o)
        await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(200)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
