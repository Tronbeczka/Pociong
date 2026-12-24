# Wersja 484: „Enter” w polu celu (szukanie trwa) i zaraz zamknięcie planera (✕ albo „Wstecz”) – wynik nie wybiera celu, bez trasy i podglądu
# przy schowanym planerze, przycisk planowania wraca; bez zamknięcia – po staremu (cel i trasa)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v484.html');VER=os.environ.get('VER','wersja 484')
GEO="""(ms)=>{window.__gq=0;geocode=async q=>{window.__gq++;await new Promise(r=>setTimeout(r,ms));return [{title:'Sky Tower',sub:'Wrocław',label:'Sky Tower, Wrocław',lat:51.0943,lon:17.0193}]}}"""
ST="""()=>({route:!!route,pend:!!window.planPend,pick:$('pick').style.display,sug:$('sug').children.length,to:!!F.to.pt,fab:$('planfab').style.display,gq:window.__gq})"""
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def enter(pg,close):
    await pg.evaluate("()=>{if($('pick').style.display==='none')showPlanner();F.to.el.value='';F.to.pt=null;$('sug').innerHTML=''}");await pg.wait_for_timeout(300)
    await pg.click('#to');await pg.keyboard.type('Sky Tower',delay=5);await pg.keyboard.press('Enter')
    await pg.wait_for_timeout(120)
    if close=='x':await pg.evaluate("()=>$('pickx').click()")
    elif close=='back':await pg.evaluate("()=>history.back()")
    await pg.wait_for_timeout(2500)
    return await pg.evaluate(ST)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(GEO,900)
        r=await enter(pg,'x')
        t('Enter, zaraz ✕ – bez celu, bez trasy i podglądu, planer schowany, bez podpowiedzi',r['gq']>=1 and not r['to'] and not r['route'] and not r['pend'] and r['pick']=='none' and r['sug']==0,r)
        t('… przycisk planowania trasy widoczny',r['fab']=='flex',r)
        r=await enter(pg,'back')
        t('Enter, zaraz „Wstecz” – też bez celu i trasy',not r['to'] and not r['route'] and not r['pend'] and r['pick']=='none',r)
        r=await enter(pg,None)
        ok=await until(pg,"()=>!!route&&!!window.planPend&&!!F.to.pt",15000)
        r=await pg.evaluate(ST)
        t('Enter bez zamykania – cel wybrany, trasa wyznaczona (podgląd w planerze)',ok and r['pick']!='none' and r['to'],r)
        await pg.evaluate("()=>$('pickx').click()");await pg.wait_for_timeout(700)
        r=await pg.evaluate(ST)
        t('zamknięcie planera z podglądem – trasa porzucona (po staremu)',not r['route'] and not r['pend'],r)
        # pisanie (podpowiedzi po chwili) i zamknięcie – podpowiedzi nie pojawiają się w schowanym planerze
        await pg.evaluate("()=>{showPlanner();F.to.el.value='';F.to.pt=null}");await pg.wait_for_timeout(300)
        await pg.click('#to');await pg.keyboard.type('Sky',delay=5);await pg.evaluate("()=>$('pickx').click()");await pg.wait_for_timeout(2500)
        r=await pg.evaluate(ST)
        t('pisanie i ✕ – po chwili bez podpowiedzi i bez trasy',r['sug']==0 and not r['route'],r)
        await pg.evaluate("()=>showPlanner()");await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>({pick:$('pick').style.display,sug:$('sug').children.length})")
        t('planer otwarty ponownie – działa (widoczny)',r['pick']!='none',r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
