# Wersja 704: e-winiety w Rumunii i Bułgarii (kraj z obrysów): planer Budapeszt → Warna – zdania „W Rumunii na drogach krajowych potrzebna jest e‑winieta
# (rovinieta)… erovinieta.ro” i „W Bułgarii na autostradach i drogach krajowych… bgtoll.bg”, bez przycisku „Trasa bez dróg płatnych”, znaczek „E-winieta”
# (tytuł „E-winieta: Rumunia, Bułgaria”); trasa w Polsce – nic; przed granicą Węgry → Rumunia – przypomnienie z limitami i zdaniem o e-winiecie
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v704.html');VER=os.environ.get('VER','wersja 704')
OUT='/tmp/shots/v704';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');X={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),X)
X['D']['APP']=APP
RO='W Rumunii na drogach krajowych potrzebna jest e‑winieta (rovinieta), kupiona przed wjazdem. Oficjalny sklep: erovinieta.ro.'
BG='W Bułgarii na autostradach i drogach krajowych potrzebna jest e‑winieta, kupiona przed wjazdem. Oficjalny sklep: bgtoll.bg.'
VG="()=>{const e=$('vginfo');return {t:[...e.childNodes].filter(n=>!(n.nodeType===1&&n.tagName==='BUTTON')).map(n=>n.textContent).join(''),btn:!!e.querySelector('.vgAv'),a:[...e.querySelectorAll('a')].map(x=>[x.textContent,x.href]),tag:[...document.querySelectorAll('#altlist .tg.toll')].map(x=>[x.textContent,x.title])}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=47.50,lon=19.04,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',X['K']['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        ok=await X['plan'](pg,X['VARNA'])
        await pg.wait_for_timeout(400)
        v=await pg.evaluate(VG)
        if v['t']!=RO+' '+BG:
            t('Budapeszt → Warna: e-winiety w Rumunii i Bułgarii',False,(ok,v));await b.close();t.end();return
        t('Budapeszt → Warna: „'+RO+'” i „'+BG+'”, bez przycisku „Trasa bez dróg płatnych”',ok and not v['btn'] and v['a']==[['erovinieta.ro','https://www.erovinieta.ro/'],['bgtoll.bg','https://www.bgtoll.bg/']],(ok,v))
        t('karta trasy: znaczek „E-winieta” (tytuł „E-winieta: Rumunia, Bułgaria”)',['E-winieta','E-winieta: Rumunia, Bułgaria'] in v['tag'],v['tag'])
        await pg.evaluate("()=>{$('vginfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
        await pg.screenshot(path=f'{OUT}/planer_{VER.split()[-1]}.png')
        ok=await X['plan'](pg,[(51.10,17.03),(50.67,17.93)])
        await pg.wait_for_timeout(300)
        v=await pg.evaluate(VG)
        t('trasa w Polsce – bez notatki i znaczka',ok and v['t']=='' and v['tag']==[],(ok,v))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # przed granicą Węgry → Rumunia
        A=(46.198,20.69);B=(46.19,21.05)
        br,pg,logs,ok=await X['D']['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?[Math.round(g.al),g.from,g.to]:null}")
        if bd:
            for dd in range(0,bd[0]-300,40):
                q=await pg.evaluate("(d)=>routeAt(route,d)",dd)
                await fix(pg,q[0],q[1],95,30);await pg.wait_for_timeout(25)
            await pg.wait_for_timeout(400)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Rumunia'))")
        exp='Limity prędkości: 50 w zabudowie, 90 poza, 100 na drogach europejskich (E), 120 na drogach ekspresowych, 130 na autostradach. Na drogach krajowych potrzebna jest e‑winieta (rovinieta).'
        if (int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0)>=705:exp='Limity: 50 w zabudowie, 90 poza, 130 na autostradach. Potrzebna e‑winieta (rovinieta).'   # od 705 krótszy tekst
        t('przed granicą Węgry → Rumunia: limity i zdanie o e-winiecie (rovinieta)',ok and bd is not None and bd[1:]==['HU','RO'] and len(L)==1 and L[0]['t2']==exp,(ok,bd,L))
        if L:await pg.screenshot(path=f'{OUT}/granica_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
