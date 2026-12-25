# Wersja 546: głos – „co to za miejscowość?” (okno „Gdzie jestem”), „radar opadów” / „wyłącz radar opadów”, „ruch na drodze” (korki),
# „pokaż parkingi” (parkingi) – bez „Nie rozumiem” i bez szukania miejsca
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v546.html');VER=os.environ.get('VER','wersja 546')
async def say(pg,txt,ms=900):
    await pg.evaluate("()=>{window.__sp=[];window.__gq=null}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return await pg.evaluate("()=>window.__sp.slice()")
BAD=lambda r:any(('Nie rozumiem' in x or 'wyszukać' in x) for x in r)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)};const g=geocode;geocode=async q=>{window.__gq=q;return g(q)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await fix(pg,51.1079,17.0385,30,0)
        r=await say(pg,'co to za miejscowość')
        w=await pg.evaluate("()=>({vis:$('xBoard').style.display==='block',txt:$('xBoard').textContent.slice(0,40),gq:window.__gq})")
        t('„co to za miejscowość” – okno „Gdzie jestem”',w['vis'] and 'Gdzie jestem' in w['txt'] and w['gq'] is None and r and not BAD(r),(r,w))
        await pg.evaluate("()=>{$('xBoard').style.display='none'}")
        r=await say(pg,'radar opadów')
        o=await pg.evaluate("()=>({on:radOn,cb:$('radOn').checked,ls:localStorage.getItem('radOn')})")
        t('„radar opadów” – włączony',r==['Radar opadów włączony.'] and o['on'] is True and o['cb'] is True and o['ls']=='true',(r,o))
        r=await say(pg,'wyłącz radar opadów')
        o=await pg.evaluate("()=>({on:radOn,cb:$('radOn').checked})")
        t('„wyłącz radar opadów” – wyłączony',r==['Radar opadów wyłączony.'] and o['on'] is False and o['cb'] is False,(r,o))
        r=await say(pg,'ruch na drodze')
        j=await pg.evaluate("()=>jamVoice()")
        t('„ruch na drodze” – jak „czy są korki”',r==[j],(r,j))
        r=await say(pg,'pokaż parkingi',2500)
        gq=await pg.evaluate("()=>window.__gq")
        t('„pokaż parkingi” – parkingi (bez szukania miejsca)',r and not BAD(r) and gq is None,(r,gq))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
