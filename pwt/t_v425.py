# Wersja 425: głos – „pokaż trasę na mapie” / „trasa na mapie” (dotąd szukało miejsca „mapie”); w planerze z wyznaczoną trasą „pokaż (całą)
# trasę” / „pokaż na mapie” – trasa na mapie; na mapie z planera „wróć (do planera)”; przy planerze otwartym w jeździe – planer schowany
# i cała trasa; „otwórz planer”, „zaplanuj trasę”, „nowa trasa”, „zmień cel” – planer; samo „wróć” – jak „wstecz”; przykłady w pomocy
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v425.html');VER=os.environ.get('VER','wersja 425')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
ST="()=>({pm:!!window.planMap,pend:!!window.planPend,pick:$('pick').style.display!=='none',r:!!route,to:F.to.el.value,ovw:!!ovw||!!(panGlide&&panGlide.keep)})"
async def say(pg,txt,wait=600):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!!document.querySelector('#altlist .alt')")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)};window.__gq=[];const g=geocode;geocode=function(q){window.__gq.push(q);return g.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'pokaż trasę na mapie',1200);st=await pg.evaluate(ST);gq=await pg.evaluate("()=>window.__gq.slice()")
        t('bez trasy „pokaż trasę na mapie” – „Nie ma wyznaczonej trasy” (bez szukania miejsca „mapie”)',sp==['Nie ma wyznaczonej trasy'] and not st['r'] and 'mapie' not in st['to'] and not gq,(sp,st,gq))
        sp=await say(pg,'trasa na mapie',1200);gq=await pg.evaluate("()=>window.__gq.slice()")
        t('„trasa na mapie” – też bez szukania',sp==['Nie ma wyznaczonej trasy'] and not gq,(sp,gq))
        for ph in ('otwórz planer','zaplanuj trasę','nowa trasa','zmień cel'):
            await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(200)
            sp=await say(pg,ph);st=await pg.evaluate(ST)
            t(f'„{ph}” – planer („Dokąd jedziemy?”)',sp==['Dokąd jedziemy?'] and st['pick'],(sp,st))
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(200)
        ok=await preview(pg)
        sp=await say(pg,'pokaż trasę na mapie',1200);st=await pg.evaluate(ST)
        t('planer z trasą: „pokaż trasę na mapie” – trasa na mapie',ok and sp==['Pokazuję trasę na mapie'] and st['pm'] and not st['pick'] and st['pend'],(ok,sp,st))
        sp=await say(pg,'pokaż na mapie',1200);st=await pg.evaluate(ST)
        t('na mapie: „pokaż na mapie” – cała trasa (zostaje na mapie)',sp==['Pokazuję całą trasę'] and st['pm'] and st['ovw'],(sp,st))
        sp=await say(pg,'wróć do planera');st=await pg.evaluate(ST)
        t('„wróć do planera” – planer, podgląd zostaje',sp==['Wracam do planera.'] and not st['pm'] and st['pick'] and st['pend'],(sp,st))
        sp=await say(pg,'pokaż całą trasę',1200);st=await pg.evaluate(ST)
        t('planer z trasą: „pokaż całą trasę” – trasa na mapie (dotąd pod planerem)',sp==['Pokazuję trasę na mapie'] and st['pm'] and not st['pick'],(sp,st))
        sp=await say(pg,'wróć');st=await pg.evaluate(ST)
        t('„wróć” na mapie z planera – planer',sp==['Wracam do planera.'] and not st['pm'] and st['pick'],(sp,st))
        sp=await say(pg,'mapa',1200);st=await pg.evaluate(ST)
        t('planer z trasą: „mapa” – trasa na mapie',sp==['Pokazuję trasę na mapie'] and st['pm'],(sp,st))
        sp=await say(pg,'wstecz');st=await pg.evaluate(ST)
        t('„wstecz” na mapie z planera – „Wracam do planera.”',sp==['Wracam do planera.'] and not st['pm'] and st['pick'],(sp,st))
        sp=await say(pg,'pokaż trasę na mapie',1200);st=await pg.evaluate(ST)
        await pg.click('#pkMapGo');await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{window.__gq=[]}")
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(400)
        sp=await say(pg,'pokaż trasę',1500);st=await pg.evaluate(ST)
        t('w jeździe przy otwartym planerze: „pokaż trasę” – planer schowany, cała trasa (trasa zostaje)',sp==['Pokazuję całą trasę'] and st['r'] and not st['pick'] and not st['pend'] and st['ovw'],(sp,st))
        sp=await say(pg,'wróć',2200);st=await pg.evaluate(ST)   # powrót kamery do auta trwa do ok. 1,5 s
        fc=await pg.evaluate("()=>freeCam")
        t('samo „wróć” w jeździe po „pokaż trasę” – jak „wstecz”: powrót do jazdy (bez szukania miejsca), trasa zostaje',sp==['Wracam do jazdy.'] and st['r'] and not st['pm'] and not fc and not await pg.evaluate("()=>window.__gq.length"),(sp,st,fc))
        sp=await say(pg,'wróć');st=await pg.evaluate(ST)
        t('„wróć”, gdy nic nie jest otwarte – „Nie ma otwartego okna”',sp==['Nie ma otwartego okna'] and st['r'],(sp,st))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        sp=await say(pg,'wróć');st=await pg.evaluate(ST)
        t('„wróć” przy otwartym planerze w jeździe – planer zamknięty, trasa zostaje',sp==['Zamknięte'] and not st['pick'] and st['r'],(sp,st))
        vh=await pg.evaluate("()=>[VHELP.flat().includes('Otwórz planer'),VHELP.flat().includes('Pokaż trasę na mapie')]")
        t('pomoc głosowa – „Otwórz planer”, „Pokaż trasę na mapie”',vh==[True,True],vh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
