# Wersja 524: głos – „stop”/„przestań”/„wystarczy” przerywają komunikat (bez wyciszania, bez odpowiedzi); „włącz dźwięk” po „wycisz” –
# komunikaty włączone; „pokaż mapę” poza planerem zamyka okna (ustawienia), bez okien – „Mapa jest na ekranie.”; w planerze z trasą –
# nadal trasa na mapie
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v524.html');VER=os.environ.get('VER','wersja 524')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[];window.__vc=0}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(500)
    return await pg.evaluate("()=>({sp:window.__sp.slice(),vc:window.__vc})")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)};const c=vCancel;vCancel=function(){window.__vc=(window.__vc||0)+1;return c.apply(this,arguments)};clipAudio.pause=function(){window.__cp=(window.__cp||0)+1;return HTMLMediaElement.prototype.pause.call(this)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        m0=await pg.evaluate("()=>typeof sndMode==='function'?sndMode():null")
        for ph in ['stop','przestań','wystarczy','cicho']:
            r=await say(pg,ph)
            t(f'„{ph}” – przerwany komunikat, bez odpowiedzi',r['vc']>=1 and r['sp']==[],r)
        cp=await pg.evaluate("()=>window.__cp||0")
        t('… i zatrzymane własne nagranie (clipAudio.pause)',cp>=4,cp)
        m1=await pg.evaluate("()=>typeof sndMode==='function'?sndMode():null")
        t('… bez wyciszania (tryb komunikatów bez zmian)',m0==m1,(m0,m1))
        await say(pg,'wycisz')
        r=await say(pg,'włącz dźwięk')
        m2=await pg.evaluate("()=>typeof sndMode==='function'?sndMode():null")
        t('„włącz dźwięk” po „wycisz” – „Komunikaty włączone”',r['sp']==['Komunikaty włączone'] and m2=='all',(r,m2))
        await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(300)
        r=await say(pg,'pokaż mapę')
        st=await pg.evaluate("()=>$('settings').classList.contains('open')")
        t('„pokaż mapę” z otwartymi ustawieniami – zamknięte, „Pokazuję mapę.”',r['sp']==['Pokazuję mapę.'] and not st,(r,st))
        r=await say(pg,'mapa')
        t('„mapa” bez okien – „Mapa jest na ekranie.”',r['sp']==['Mapa jest na ekranie.'],r)
        await pg.evaluate("()=>{freeCam=true;openSettings()}");await pg.wait_for_timeout(300)
        r=await say(pg,'wróć do mapy')
        st=await pg.evaluate("()=>({s:$('settings').classList.contains('open'),f:freeCam})")
        t('„wróć do mapy” przy przesuniętej mapie – zamyka ustawienia, mapa zostaje przesunięta',r['sp']==['Pokazuję mapę.'] and not st['s'] and st['f'],(r,st))
        await pg.evaluate("()=>{recenter()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        r=await say(pg,'pokaż mapę')
        pm=await pg.evaluate("()=>!!window.planMap")
        t('w planerze z trasą – „pokaż mapę” nadal pokazuje trasę na mapie',ok and pm,(ok,r,pm))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
