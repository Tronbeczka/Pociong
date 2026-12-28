# „małpa” ze strefą czystego transportu (sztuczna strefa przy Rynku we Wrocławiu; wersja 622) – losowe działania użytkownika (panele, ustawienia, planer, jazda, noc, obrót, zbliżanie, wyszukiwarka, zgłoszenia, HUD, legenda)
# przez kilka minut – szukanie błędów strony i zablokowanych stanów. Użycie: python3 chaos.py APP [ziarno] [kroki]
import asyncio,sys,random,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];SEED=int(sys.argv[2]) if len(sys.argv)>2 else 1;N=int(sys.argv[3]) if len(sys.argv)>3 else 150
A=[
 ("planer","()=>{showPlanner()}"),
 ("strefa: przegląd trasy","()=>{try{route&&routeOverview()}catch(e){}}"),
 ("strefa: dotknij napisu","()=>{const L=drawSct.lab;if(L&&window.mapTap)window.mapTap(L.x,L.y)}"),
 ("strefa: przełącz","()=>{const e=$('sctOn');if(e){e.checked=!e.checked;e.dispatchEvent(new Event('change'))}}"),
 ("strefa: przypomnienia","()=>{const e=$('sctWarn');if(e){e.checked=!e.checked;e.dispatchEvent(new Event('change'))}}"),
 ("strefa: podgląd miejsca","()=>{enterBrowse({title:'Miejsce w strefie',sub:'',label:'Miejsce w strefie, Wrocław',lat:51.112,lon:17.03})}"),
 ("strefa: oddal mocno","()=>{try{setZoom(-3)}catch(e){}}"),
 ("strefa: jazda w strefę","()=>{(async()=>{for(let k=0;k<6;k++){window.__T=Math.max((window.__T||Date.now())+1000,Date.now());onPos({coords:{latitude:51.1075+k*.0006,longitude:17.031,speed:12,heading:0,accuracy:5},timestamp:window.__T});await new Promise(r=>setTimeout(r,120))}})()}"),
 ("zamknij planer","()=>{$('pickx').click()}"),
 ("cel","()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Wrocław',label:'Kąty Wrocławskie, Wrocław',lat:51.03,lon:16.77}],'to');$('sug').firstChild&&$('sug').firstChild.click()}"),
 ("cel2","()=>{showPlanner();showSug([{title:'Rynek',sub:'Wrocław',label:'Rynek, Wrocław',lat:51.11,lon:17.032}],'to');$('sug').firstChild&&$('sug').firstChild.click()}"),
 ("jedź","()=>{$('go').click()}"),
 ("zakończ","()=>{$('closeNav').click()}"),
 ("ustawienia","()=>{openSettings()}"),
 ("kategoria","()=>{const c=['look','legend','snd','car','drive','data','about'];setCat(c[Math.floor(Math.random()*c.length)])}"),
 ("wstecz ust.","()=>{$('setBack').click()}"),
 ("zamknij ust.","()=>{closeSettings()}"),
 ("noc","()=>{$('night').click()}"),
 ("północ","()=>{setNorthUp(!northUp)}"),
 ("3D","()=>{$('tilt').click()}"),
 ("zbliż","()=>{$('zoomin')&&$('zoomin').click()}"),
 ("oddal","()=>{$('zoomout')&&$('zoomout').click()}"),
 ("wyszukiwarka","()=>{$('srchfab').click()}"),
 ("zamknij szukanie","()=>{$('srchX').click()}"),
 ("zgłoszenie","()=>{$('repfab').click()}"),
 ("anuluj zgł.","()=>{$('repCancel')&&$('repCancel').click()}"),
 ("osiągnięcia","()=>{openSettings();$('achOpen').click()}"),
 ("wstecz osiąg.","()=>{$('achBack').click()}"),
 ("HUD","()=>{$('hudBtn').onclick()}"),
 ("zamknij HUD","()=>{$('hudX')&&$('hudX').click()}"),
 ("przykład alarmu","()=>{alarmDemo()}"),
 ("widzę","()=>{const b=document.querySelector('#alarm button');b&&b.click()}"),
 ("okno OK","()=>{if($('dlg').classList.contains('open'))$('dlgOk').click()}"),
 ("Escape","()=>{document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))}"),
 ("kompas","()=>{$('compass').click()}"),
 ("do auta","()=>{$('recenter')&&$('recenter').click()}"),
 ("tło/powrót","()=>{Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true});document.dispatchEvent(new Event('visibilitychange'));Object.defineProperty(document,'visibilityState',{value:'visible',configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"),
]
async def main():
    random.seed(SEED)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        r=[17.022,51.1095,17.036,51.1095,17.036,51.117,17.022,51.117,17.022,51.1095]
        await pg.evaluate("(z)=>{SCT=sctPrep({t:'2026-12-27',z:[z]});sctNext=Date.now()+1e9}",{'id':'rTEST','tags':{'name':'Strefa Czystego Transportu','website':'https://example.org/sct','start_date':'2024-01-01'},'bb':[17.022,51.1095,17.036,51.117],'o':[r],'i':[]})
        await pg.evaluate("()=>{window.open=()=>null}")
        hist=[];la,lo=51.1079,17.0385
        for i in range(N):
            nm,js=random.choice(A)
            try:await asyncio.wait_for(pg.evaluate(js),10)
            except Exception as e:hist.append((i,nm,'wyjątek: '+str(e)[:80]))
            else:hist.append((i,nm,''))
            if random.random()<.4:
                la+=random.uniform(-.0004,.0004);lo+=random.uniform(-.0006,.0006)
                try:await fix(pg,la,lo,random.uniform(0,359),random.uniform(0,20))
                except Exception as e:pass
            await pg.wait_for_timeout(random.choice([50,150,300,700]))
            err=[l for l in logs if 'pageerror' in l]
            if err:print('BŁĄD po kroku',i,nm,err[-1][:300]);break
        # czy aplikacja działa po wszystkim
        await pg.evaluate("()=>{try{$('dlg').classList.contains('open')&&$('dlgOk').click()}catch(e){};try{closeSettings()}catch(e){};try{$('hudX')&&$('hudX').click()}catch(e){}}")
        await pg.wait_for_timeout(500)
        ok=await pg.evaluate("()=>{showPlanner();return getComputedStyle($('pick')).display!=='none'}")
        fr=await pg.evaluate("()=>new Promise(r=>{let n=0;const f=()=>{n++;if(n<10)requestAnimationFrame(f);else r(n)};requestAnimationFrame(f)})")
        el=await pg.evaluate("()=>(errLog||[]).map(e=>(e.src||e.s||'')+' | '+String(e.msg||e.m||e.e||JSON.stringify(e)).slice(0,160))")
        ex=[h for h in hist if h[2]]
        print(f'ziarno {SEED}: kroków {len(hist)}, wyjątków w testowych wywołaniach {len(ex)} {ex[:3]}, planer działa: {ok}, klatki: {fr}, błędy strony: {[l for l in logs if "pageerror" in l][:3]}');print('  złapane (errNote):',el[:8])
        await b.close()
asyncio.run(main())
