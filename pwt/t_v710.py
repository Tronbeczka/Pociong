# Wersja 710: korytarz życia – lanesDir (pasy w kierunku jazdy z OSM); ekspresowa = trunk z motorroad=yes; 1,5 km przed bramkami – bez; w Polsce na autostradzie (2 pasy): szybka jazda, potem ≥ 12 s poniżej 15 km/h – okienko
# „Korek – korytarz życia” (ikona, tekst o lewym pasie) i głos „Korek. Zostaw korytarz życia.”; potem przez 20 min – nie; bez okienka: droga ekspresowa
# z 1 pasem, Czechy, bez wcześniejszej szybkiej jazdy, wyłączone w ustawieniach; w Niemczech – jest; ustawienie w „Jazda i bateria”; okienko na 320 px nie
# jest ucięte (także nocą)
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v710.html');VER=os.environ.get('VER','wersja 710')
OUT='/tmp/shots/v710';os.makedirs(OUT,exist_ok=True)
T2='Pojazdy na lewym pasie – do lewej krawędzi, na pozostałych – do prawej.'
# droga (tagi) przez punkt (la, lo) z północy na południe – SP liczone względem danych mapy (vecData)
SETSP="""(a)=>{const [tags,la,lo]=a,D=vecData;const g=[{lat:la-0.02,lon:lo},{lat:la+0.02,lon:lo}];
  D.SP=buildSP({elements:[{type:'way',id:7100,tags,geometry:g}]},D.lat,D.lon);D.spOk=true;return D.SP.length}"""
# stan po szybkiej jeździe i 13 s wolno – jeden odczyt (sprawdzenie warunków bez czekania)
POKE="""(a)=>{const n=Date.now();window.__ts=[];rgCheck.s={fast:n-20000,slow:n-13000,said:a[3]?n-60000:0};lastH=0;rgCheck({lat:a[0],lon:a[1],speed:a[2]});return window.__ts.map(x=>x.t1)}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        if not await pg.evaluate("()=>typeof rgCheck==='function'&&typeof lanesDir==='function'"):
            t('rgCheck i lanesDir',False);await b.close();t.end();return
        q=await pg.evaluate("""()=>[lanesDir({highway:'motorway'}),lanesDir({highway:'motorway',lanes:'3'}),lanesDir({highway:'motorway',lanes:'x'}),lanesDir({highway:'trunk',oneway:'yes',lanes:'2'}),
          lanesDir({highway:'trunk',oneway:'yes'}),lanesDir({highway:'trunk',lanes:'4'}),lanesDir({highway:'trunk',lanes:'2'}),lanesDir({highway:'primary','lanes:forward':'2','lanes:backward':'2'}),
          lanesDir({highway:'primary','lanes:forward':'2','lanes:backward':'1'}),lanesDir({highway:'trunk',oneway:'-1',lanes:'2'}),lanesDir({highway:'motorway',lanes:'1'})]""")
        t('lanesDir: autostrada bez tagu 2, „3” 3, błędny tag 2; ekspresowa jednokierunkowa „2” 2, bez tagu – nie wiadomo; dwukierunkowa „4” 2, „2” – nie wiadomo; 2+2 → 2, 2+1 → 1',
          q==[2,3,2,2,None,2,None,2,1,2,1],q)
        s=await pg.evaluate("()=>{const e=$('rgWarn');if(!e)return null;const sec=e.closest('[data-sec],section,details,div');return {on:e.checked,lab:e.parentElement.textContent.trim(),inDrive:!!document.querySelector('#rgWarn')&&[...document.querySelectorAll('[id]')].some(x=>x.contains(e)&&x.contains($('vigWarn'))&&x!==document.body)}}")
        t('ustawienie „Przypominaj o korytarzu życia w korku na autostradzie” – domyślnie włączone, obok przypomnienia o e-winiecie',bool(s) and s['on'] and s['lab']=='Przypominaj o korytarzu życia w korku na autostradzie' and s['inDrive'],s)
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)};window.__sp=[];const o2=say;say=function(k,x){window.__sp.push([k,x]);return o2.apply(this,arguments)}}")
        # jazda w Polsce: autostrada A4 (2 pasy), 90 km/h, potem korek
        LA,LO=51.05,17.10
        await goto(pg,LA,LO,hd=0,speed=25,zoom=1,tilt=50,wait=300)
        for _ in range(80):   # mapa już wczytana wokół auta (po skoku z Wrocławia), a dane ograniczeń – też: nie nadpiszą testowej drogi
            if await pg.evaluate("(a)=>!!(vecData&&vecData.spOk&&dist(vecData.lat,vecData.lon,a[0],a[1])<600)",[LA,LO]):break
            await fix(pg,LA,LO,0,25);await pg.wait_for_timeout(250)
        n=await pg.evaluate(SETSP,[{'highway':'motorway','ref':'A4','lanes':'2','maxspeed':'140'},LA,LO])
        await pg.evaluate("()=>{window.__ts=[];window.__sp=[];rgCheck.s=null}")
        la=LA
        for i in range(6):
            la+=25/111195;await fix(pg,la,LO,0,25);await pg.wait_for_timeout(200)
        n=min(n,await pg.evaluate(SETSP,[{'highway':'motorway','ref':'A4','lanes':'2','maxspeed':'140'},LA,LO]))
        mid=None
        for i in range(18):
            la+=1/111195;await fix(pg,la,LO,0,1);await pg.wait_for_timeout(1000)
            if i==8:mid=await pg.evaluate("()=>window.__ts.length")
        ts=await pg.evaluate("()=>window.__ts.filter(x=>x.t1.includes('korytarz'))");sp=await pg.evaluate("()=>window.__sp.filter(x=>x[0]==='rg')")
        dom=await pg.evaluate("()=>({t1:$('evT1').textContent,t2:$('evT2').textContent,ic:$('evIc').innerHTML.length>20,shown:$('evToast').style.display==='block'})")
        t('Polska, autostrada 2 pasy: po szybkiej jeździe i ok. 12 s wolno – okienko „Korek – korytarz życia” z tekstem o lewym pasie i głos „Korek. Zostaw korytarz życia.” (wcześniej – nic)',
          n==1 and mid==0 and len(ts)==1 and ts[0]['t1']=='🚑 Korek – korytarz życia' and ts[0]['t2']==T2 and sp==[['rg','Korek. Zostaw korytarz życia.']] and dom['t1']=='Korek – korytarz życia' and dom['t2']==T2 and dom['ic'] and dom['shown'],(n,mid,ts,sp,dom))
        await pg.screenshot(path=f'{OUT}/korytarz_{VER.split()[-1]}.png')
        # dalej w korku, potem znowu szybko i znowu korek – w ciągu 20 min bez powtórzenia
        for sp_ in (25,25,25,1,1):
            la+=sp_/111195;await fix(pg,la,LO,0,sp_);await pg.wait_for_timeout(150)
        await pg.evaluate("()=>{rgCheck.s.slow=Date.now()-13000}")
        la+=1/111195;await fix(pg,la,LO,0,1);await pg.wait_for_timeout(200)
        ts2=await pg.evaluate("()=>window.__ts.filter(x=>x.t1.includes('korytarz')).length")
        t('drugi korek w ciągu 20 min – bez powtórzenia',ts2==1,ts2)
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        # warunki bez czekania
        r={}
        await pg.evaluate(SETSP,[{'highway':'trunk','ref':'S8','motorroad':'yes','oneway':'yes','lanes':'1'},LA,LO]);r['S8 1 pas']=await pg.evaluate(POKE,[LA,LO,1,False])
        await pg.evaluate(SETSP,[{'highway':'trunk','ref':'8','oneway':'yes','lanes':'2'},LA,LO]);r['trunk 2 pasy bez motorroad']=await pg.evaluate(POKE,[LA,LO,1,False])
        await pg.evaluate(SETSP,[{'highway':'trunk','ref':'S8','motorroad':'yes','oneway':'yes','lanes':'2'},LA,LO]);r['S8 2 pasy']=await pg.evaluate(POKE,[LA,LO,1,False])
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        r['S8 2 pasy, 30 km/h']=await pg.evaluate(POKE,[LA,LO,8.4,False])
        await pg.evaluate(SETSP,[{'highway':'primary','lanes:forward':'2','lanes:backward':'2'},LA,LO]);r['droga krajowa 2+2']=await pg.evaluate(POKE,[LA,LO,1,False])
        await pg.evaluate(SETSP,[{'highway':'motorway','ref':'D1','lanes':'2'},50.08,14.44]);r['Czechy']=await pg.evaluate(POKE,[50.08,14.44,1,False])
        await pg.evaluate(SETSP,[{'highway':'motorway','ref':'A10','lanes':'3'},52.40,13.20]);r['Niemcy']=await pg.evaluate(POKE,[52.40,13.20,1,False])
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        await pg.evaluate(SETSP,[{'highway':'motorway','ref':'A4','lanes':'2'},LA,LO])
        r['bez wcześniejszej szybkiej jazdy']=await pg.evaluate("(a)=>{window.__ts=[];rgCheck.s={fast:0,slow:Date.now()-13000,said:0};rgCheck({lat:a[0],lon:a[1],speed:1});return window.__ts.map(x=>x.t1)}",[LA,LO])
        await pg.evaluate("()=>{$('rgWarn').checked=false}");r['wyłączone w ustawieniach']=await pg.evaluate(POKE,[LA,LO,1,False]);await pg.evaluate("()=>{$('rgWarn').checked=true}")
        r['powiedziane minutę temu']=await pg.evaluate(POKE,[LA,LO,1,True])
        await pg.evaluate("(a)=>{window.__poi0=poi;poi=[{id:1,kind:'toll',lat:a[0]+800/111195,lon:a[1]}]}",[LA,LO]);r['bramki 800 m dalej']=await pg.evaluate(POKE,[LA,LO,1,False])
        await pg.evaluate("(a)=>{poi=[{id:1,kind:'toll',lat:a[0]+3000/111195,lon:a[1]}]}",[LA,LO]);r['bramki 3 km dalej']=await pg.evaluate(POKE,[LA,LO,1,False]);await pg.evaluate("()=>{poi=window.__poi0}")
        K='🚑 Korek – korytarz życia'
        t('bez okienka: ekspresowa z 1 pasem, dwujezdniowa „trunk” bez motorroad, 30 km/h, droga 2+2, Czechy, bez szybkiej jazdy, wyłączone, minutę po poprzednim, 800 m przed bramkami; jest: ekspresowa z 2 pasami, Niemcy, 3 km przed bramkami',
          r['S8 1 pas']==[] and r['trunk 2 pasy bez motorroad']==[] and r['S8 2 pasy']==[K] and r['S8 2 pasy, 30 km/h']==[] and r['droga krajowa 2+2']==[] and r['Czechy']==[] and r['Niemcy']==[K]
          and r['bez wcześniejszej szybkiej jazdy']==[] and r['wyłączone w ustawieniach']==[] and r['powiedziane minutę temu']==[] and r['bramki 800 m dalej']==[] and r['bramki 3 km dalej']==[K],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        for night in (False,True):
            b,pg,logs=await launch(p,w=320,h=568,dpr=2,lat=51.05,lon=17.10,app=APP,night=night,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.05,17.10,hd=0,speed=0,zoom=1,tilt=50,wait=300)
            o=await pg.evaluate("()=>{evToast('🚑 Korek – korytarz życia','"+T2+"',null,20000);const e=$('evT2'),a=$('evT1');return {clip:e.scrollHeight>e.clientHeight+1||a.scrollHeight>a.clientHeight+1}}")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/okienko_320{"_noc" if night else ""}_{VER.split()[-1]}.png')
            t(f'320×568{" (noc)" if night else ""}: okienko nie jest ucięte',not o['clip'],o)
            err=[l for l in logs if 'pageerror' in l];t(f'320×568{" (noc)" if night else ""}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
