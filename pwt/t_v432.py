# Wersja 432: głos – „nie unikaj autostrad” / „nie omijaj dróg płatnych” zezwalają (dotąd włączały unikanie); „omijaj przejazdy kolejowe”,
# „mniej przejazdów” – opcja „Mniej przejazdów kolejowych” (w planerze z trasą – nowa trasa od razu); „przejazdy dozwolone” – wyłączona
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v432.html');VER=os.environ.get('VER','wersja 432')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
OPT="()=>[opts.mw,opts.toll,opts.x===true,$('avMw').checked,$('avToll').checked,$('avX').checked,JSON.parse(localStorage.getItem('opts')).x===true]"
async def say(pg,txt,wait=600):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','xoff84':'1','opts':json.dumps({'mw':True,'toll':True,'x':False})})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'nie unikaj autostrad');o=await pg.evaluate(OPT)
        t('„nie unikaj autostrad” – autostrady dozwolone (dotąd odwrotnie)',sp==['Autostrady dozwolone. Dotyczy następnych tras.'] and o[0]==False and o[3]==False,(sp,o))
        sp=await say(pg,'nie omijaj dróg płatnych');o=await pg.evaluate(OPT)
        t('„nie omijaj dróg płatnych” – drogi płatne dozwolone',sp==['Drogi płatne dozwolone. Dotyczy następnych tras.'] and o[1]==False and o[4]==False,(sp,o))
        sp=await say(pg,'unikaj autostrad');o=await pg.evaluate(OPT)
        t('„unikaj autostrad” – jak dotąd',sp==['Unikam autostrad. Dotyczy następnych tras.'] and o[0]==True,(sp,o))
        sp=await say(pg,'omijaj przejazdy kolejowe');o=await pg.evaluate(OPT)
        sm=await pg.evaluate("()=>document.querySelector('#more summary small').textContent")
        t('„omijaj przejazdy kolejowe” – opcja włączona (pole, zapis, opis „Więcej opcji”)',sp==['Wybieram trasy z mniejszą liczbą przejazdów kolejowych. Dotyczy następnych tras.'] and o[2] and o[5] and o[6] and 'mniej przejazdów' in sm,(sp,o,sm))
        sp=await say(pg,'mniej przejazdów');o=await pg.evaluate(OPT)
        t('„mniej przejazdów” – już włączone (bez dopisku)',sp==['Wybieram trasy z mniejszą liczbą przejazdów kolejowych.'] and o[2],(sp,o))
        sp=await say(pg,'przejazdy dozwolone');o=await pg.evaluate(OPT)
        t('„przejazdy dozwolone” – opcja wyłączona',sp==['Przejazdy kolejowe nie wpływają na wybór trasy. Dotyczy następnych tras.'] and not o[2] and not o[5] and not o[6],(sp,o))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        s0=await pg.evaluate("()=>planRoute.seq||0")
        sp=await say(pg,'unikaj przejazdów',300)
        ok2=await until(pg,f"()=>(planRoute.seq||0)>{s0}",5000);o=await pg.evaluate(OPT)
        t('planer z trasą: „unikaj przejazdów” – nowa trasa od razu',ok and sp==['Wybieram trasy z mniejszą liczbą przejazdów kolejowych. Wyznaczam trasę od nowa.'] and ok2 and o[2],(ok,sp,ok2,o))
        sp=await say(pg,'nie omijaj przejazdów',300);o=await pg.evaluate(OPT)
        t('„nie omijaj przejazdów” – wyłączona',sp==['Przejazdy kolejowe nie wpływają na wybór trasy. Wyznaczam trasę od nowa.'] and not o[2],(sp,o))
        vh=await pg.evaluate("()=>VHELP.flat().includes('Omijaj przejazdy kolejowe')")
        t('pomoc głosowa – „Omijaj przejazdy kolejowe”',vh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
