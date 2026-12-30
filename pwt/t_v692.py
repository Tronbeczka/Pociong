# Wersja 692: winiety w Austrii (A…, S…), Słowenii (A…, H…) i Szwajcarii (A…, N…): planer – zdanie z oficjalnym sklepem (Austria – z uwagą o 18 dniach),
# znaczek „E-winieta” na karcie; Niemcy A8 bez opłat i płatna włoska A22 – nic; D1 + A5 – oba zdania; w czasie jazdy (Austria): przypomnienie,
# „Przed nami” – „winieta – Austria”, słownie „potrzebna winieta”
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v692.html');VER=os.environ.get('VER','wersja 692')
OUT='/tmp/shots/v692';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v682.py').read();i=src.index('CASES=[');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v682.html');VER=os.environ.get('VER','wersja 682')","APP=None;VER=None"),'t682','exec'),M)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('async def main');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
AT='W Austrii (A1) potrzebna jest winieta, kupiona przed wjazdem na autostradę. Oficjalny sklep: shop.asfinag.at. Uwaga: roczna i dwumiesięczna kupione przez internet są ważne dopiero od 18. dnia.'
CASES=[('Austria – A1 (płatna)',(48.30,14.30),(48.25,14.60),[('',False),('A1',True)],AT,[['shop.asfinag.at','https://shop.asfinag.at/']]),
       ('Słowenia – A1 (płatna)',(46.05,14.20),(46.00,14.50),[('',False),('A1',True)],'W Słowenii (A1) potrzebna jest e\u2011winieta, kupiona przed wjazdem na autostradę. Oficjalny sklep: evinjeta.dars.si.',[['evinjeta.dars.si','https://evinjeta.dars.si/']]),
       ('Szwajcaria – A1 (płatna)',(47.38,8.50),(47.30,8.20),[('',False),('A1',True)],'W Szwajcarii (A1) potrzebna jest winieta, kupiona przed wjazdem na autostradę. Oficjalny sklep: e-vignette.ch.',[['e-vignette.ch','https://www.e-vignette.ch/']]),
       ('Niemcy – A8 (bez opłat)',(48.10,11.80),(47.90,12.30),[('A8',False)],'',[]),
       ('Włochy – A22 (płatna, Bolzano)',(46.80,11.40),(46.60,11.35),[('A22',True)],'',[]),
       ('Czechy D1 i Austria A5',(49.20,16.60),(48.40,16.45),[('D1',True),('A5',True)],
        'Trasa prowadzi płatną drogą D1 za granicą – w Czechach i na Słowacji potrzebna jest e\u2011winieta, kupiona przed wjazdem na płatny odcinek. Oficjalne sklepy: edalnice.cz (Czechy), eznamka.sk (Słowacja). W Austrii (A5) potrzebna jest winieta, kupiona przed wjazdem na autostradę. Oficjalny sklep: shop.asfinag.at. Uwaga: roczna i dwumiesięczna kupione przez internet są ważne dopiero od 18. dnia.',None)]
NOTE="()=>{const e=$('vginfo');return e?{t:[...e.childNodes].filter(n=>!(n.nodeType===1&&n.tagName==='BUTTON')).map(n=>n.textContent).join(''),a:[...e.querySelectorAll('a')].map(x=>[x.textContent,x.href]),tag:[...document.querySelectorAll('#altlist .tg')].filter(g=>g.textContent==='E-winieta').map(g=>g.title)}:null}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=48.30,lon=14.30,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        first=True
        for nm,a,bb,steps,exp,links in CASES:
            M['SC'].update(a=a,b=bb,st=steps)
            await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('vginfo')&&($('vginfo').textContent='');showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(bb))
            for _ in range(80):
                if await pg.evaluate("(x)=>!!(planRoute.r&&F.to.pt&&Math.abs(F.to.pt.lat-x[0])<1e-6&&$('rinfo').textContent.includes('Trasa'))",list(bb)):break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(400)
            v=await pg.evaluate(NOTE)
            if first and not (v and v['t']==exp):
                t(f'{nm}: zdanie o winiecie',False,v);await b.close();t.end();return
            first=False
            ok=v is not None and v['t']==exp
            if links is not None:ok=ok and v['a']==links
            if exp:ok=ok and len(v['tag'])>=1
            else:ok=ok and v['tag']==[]
            t(f'{nm}: '+('„…'+exp[-70:]+'”' if exp else 'bez notatki i bez znaczka'),ok,v)
            if 'Austria – A1' in nm:await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (planer)',not err,err[:3])
        await b.close()
        # w czasie jazdy – Austria
        A=(48.3000,14.3000);B=(48.3000+2000/111195,14.3000)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False),('A1',True)])
        await fix(pg,A[0],A[1],0,12);await pg.wait_for_timeout(300)
        q=await D['toast'](pg,lambda q:q['v'] and 'Płatna droga' in q['t1'],pos=A)
        r=await pg.evaluate(D['SL']);v=[x for x in r if x[0] and x[0].startswith('Płatna droga')]
        s=await pg.evaluate("()=>aheadSay(6)")
        t('w czasie jazdy (Austria): „Płatna droga A1 za 1,0 km” – „W Austrii potrzebna jest winieta, kupiona przed wjazdem na autostradę (shop.asfinag.at).”; „Przed nami” – „winieta – Austria”; słownie „potrzebna winieta”',
          ok and q['v'] and q['t1'].endswith('Płatna droga A1 za 1,0 km') and q['t2']=='W Austrii potrzebna jest winieta, kupiona przed wjazdem na autostradę (shop.asfinag.at).' and len(v)==1 and v[0][1]=='winieta – Austria' and 'płatna droga A1, potrzebna winieta' in s,(ok,q,r,s))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (jazda)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
