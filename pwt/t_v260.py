# Wersja 260: przełączniki nowych funkcji w ustawieniach – ostre zakręty, MOP-y i bramki, parking przy celu, nazwa drogi
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v260.html');VER=os.environ.get('VER','wersja 260')
OUT='/tmp/shots/v260';os.makedirs(OUT,exist_ok=True)
IDS=['cvOn','mopOn','pkOn','crOn']
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=await pg.evaluate("(ids)=>ids.map(id=>{const e=$(id),g=e&&e.closest('.sc');return [id,!!e&&e.checked,g&&g.dataset.g,(e&&e.closest('label')||{}).textContent.trim()]})",IDS)
        t('przełączniki w ustawieniach, domyślnie włączone: trzy w „Jazda i bateria”, nazwa drogi w „Wygląd i mapa”',[x[1] for x in q]==[True]*4 and [x[2] for x in q]==['drive','drive','drive','look'],q)
        t('opisy: „Ostrzegaj o ostrych zakrętach”, „MOP-y i bramki na trasie”, „Proponuj parking przy celu”, „Nazwa drogi nad paskiem dolnym”',[x[3] for x in q]==['Ostrzegaj o ostrych zakrętach','MOP-y i bramki na trasie','Proponuj parking przy celu','Nazwa drogi nad paskiem dolnym'],q)
        # wyłączenie: działanie i zapamiętanie
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        r=await pg.evaluate("""()=>{const a=routeAt(route,route.along+800);poi.push({id:'tm',kind:'mop',svc:true,lat:a[0],lon:a[1],name:''});poi.push({id:'tt',kind:'toll',lat:a[0],lon:a[1],name:''});
          const sv=curveAhead;curveAhead=()=>({st:1000,en:1050,d:100,ang:60,R:25});limV=null;
          const on={cv:!!curveCheck({speed:20,lat:0,lon:0}),mop:!!poiAhead('mop',5000),toll:!!poiAhead('toll',5000)};
          for(const id of ['cvOn','mopOn','pkOn','crOn']){const e=$(id);e.checked=false;e.dispatchEvent(new Event('change'))}
          cvLast=null;const off={cv:curveCheck({speed:20,lat:0,lon:0}),mop:poiAhead('mop',5000),toll:poiAhead('toll',5000),pk:(()=>{pkOffered='';parkCheck({lat:0,lon:0});return pkOffered})()};
          crK='5|test';crSeen=Date.now();crVis();off.cr=getComputedStyle($('curRoad')).display;
          curveAhead=sv;return {on,off,ls:['cvOn','mopOn','pkOn','crOn'].map(k=>localStorage.getItem(k))}}""")
        t('włączone: zakręt, MOP i bramki działają',r['on']=={'cv':True,'mop':True,'toll':True},r)
        t('wyłączone: bez ostrzeżenia o zakręcie, bez MOP-ów i bramek, bez propozycji parkingu, bez tabliczki drogi',r['off']=={'cv':None,'mop':None,'toll':None,'pk':'','cr':'none'},r)
        t('wybór zapisany',all(x is not None and 'false' in x for x in r['ls']),r['ls'])
        await b.close()
        # po ponownym uruchomieniu – wyłączone zostają wyłączone
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','cvOn':'false','mopOn':'false','pkOn':'true','crOn':'false'})
        q=await pg.evaluate("(ids)=>ids.map(id=>$(id).checked)",IDS)
        t('po ponownym uruchomieniu: zapamiętane położenie przełączników',q==[False,False,True,False],q)
        await b.close()
    t.end()
asyncio.run(main())
