# Wersja 280: „Co nowego” – raz po aktualizacji, nie w czasie jazdy, nie po świeżej instalacji; na żądanie w ustawieniach
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v280.html');VER=os.environ.get('VER','wersja 280');APPV=int(VER.split()[-1])   # (wersja 284) testowana wersja – lista i zapamiętana wersja zależą od niej
EXP="(s)=>{const L=NEWS.filter(x=>x[0]>s).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>'• '+x[1]).concat(L.length>7?['• …i więcej drobniejszych poprawek']:[])}"   # oczekiwana lista nowości od wersji s
DLG="()=>$('dlg').classList.contains('open')?{t:$('dlgT').textContent,p:[...$('dlgP').querySelectorAll('.nw')].map(x=>'• '+x.textContent).join('\\n')||$('dlgP').textContent,no:getComputedStyle($('dlgNo')).display}:null"
async def ready(pg):
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
async def waitdlg(pg,sec):
    for _ in range(sec*2):
        q=await pg.evaluate(DLG)
        if q:return q
        await pg.wait_for_timeout(500)
    return None
async def main():
    t=T()
    async with async_playwright() as p:
        # 1) dotychczasowy użytkownik (wstęp widziany), wersja z zapisaną 274 – lista nowości od 275
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'274'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=await waitdlg(pg,12)
        exp=await pg.evaluate(EXP,274)
        t('po aktualizacji z 274: „Co nowego w aplikacji” – nowości od 275, bez „Anuluj”',q and q['t']=='Co nowego w aplikacji' and 'Szukanie miejsca w czasie jazdy' not in q['p'] and q['no']=='none',q)
        lines=q['p'].split('\n') if q else []
        t('lista: punkty „• …”, najnowsze pierwsze, najwyżej 7 (i „…więcej”)',lines==exp and len(lines)<=8,(lines,exp))
        await pg.evaluate("()=>$('dlgOk').click()");await pg.wait_for_timeout(300)
        t('po „OK” zapamiętana wersja',await pg.evaluate("()=>LSget('seenVer',0)")==APPV)
        await pg.goto(ORIGIN,wait_until='load');await ready(pg)
        q=await waitdlg(pg,8)
        t('ponowne uruchomienie: bez listy',q is None,q)
        # na żądanie – ustawienia
        await pg.evaluate("()=>{$('setfab').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>$('newsOpen').click()");q=await waitdlg(pg,3)
        t('ustawienia → „Co nowego w aplikacji”: pełna lista (7 najnowszych i „…więcej”)',q and len(q['p'].split('\n'))==8 and q['p'].split('\n')[-1].startswith('• …i więcej'),q)
        await pg.evaluate("()=>$('dlgOk').click()")
        # podpowiedź o znaku przejazdu nie wyskakuje nad otwartym okienkiem
        await pg.evaluate("()=>{$('setBack').click()}");await pg.wait_for_timeout(200)
        q=await pg.evaluate("()=>{dlg({ic:'info',title:'Test',text:'x',ok:'OK',no:false});return uiBusy()}")
        t('otwarte okienko: uiBusy() (podpowiedzi czekają)',q is True,q)
        await pg.evaluate("()=>$('dlgOk').click()")
        await b.close()
        # 2) nowa instalacja (wstęp niewidziany) – bez listy, wersja zapamiętana
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':None,'intro1':None})
        await pg.wait_for_timeout(1500)
        q=await pg.evaluate(DLG);sv=await pg.evaluate("()=>LSget('seenVer',0)")
        t('nowa instalacja: bez listy nowości, wersja zapamiętana',q is None and sv==APPV,(q,sv))
        await b.close()
        # 3) dotychczasowy użytkownik bez zapisanej wersji – nowości od 261; w czasie jazdy lista czeka
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':None})
        early=await pg.evaluate("()=>{const o=$('dlg').classList.contains('open');showPlanner();return o}")   # planer od razu – lista ma czekać
        t('(test) planer otwarty przed pierwszym sprawdzeniem',not early)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await plan(pg,51.03,16.77)
        for _ in range(40):
            if await pg.evaluate("()=>!!route"):break
            await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){};if($('dlg').classList.contains('open'))window.__early=1}")
        q=await waitdlg(pg,8)
        t('w czasie jazdy: lista czeka',q is None and not await pg.evaluate("()=>window.__early||0"),q)
        await pg.evaluate("()=>clearRoute()")
        q=await waitdlg(pg,8)
        t('po jeździe: lista (od 261 – siedem najnowszych i „…więcej”)',q and q['t']=='Co nowego w aplikacji' and q['p'].split('\n')[-1].startswith('• …i więcej'),q)
        await b.close()
    t.end()
asyncio.run(main())
