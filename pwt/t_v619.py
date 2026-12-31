# Wersja 619: przypomnienie przed wjazdem do strefy – raz dziennie dla strefy, pamiętane po ponownym uruchomieniu (następnego dnia znowu);
# przełącznik „Przypominaj przed wjazdem do strefy” (bez przypomnień: informacja w planerze zostaje); stan przypomnień poza kopią danych
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v619.html');VER=os.environ.get('VER','wersja 619')
C=(51.081269,17.008625)
def zone(c,dy=.0045,dx=.0072,**tags):
    la,lo=c;r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','website':'https://example.org/sct','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
SPY="()=>{window.__ts=[];if(!window.__etO){window.__etO=evToast;evToast=function(a,b){window.__ts.push([a,b]);return window.__etO.apply(this,arguments)}}}"
N="()=>window.__ts.filter(x=>/Strefa czystego/.test(x[0]||'')).length"
async def start(p,ctx=None,ls=None):
    L={'wxMap':'false','mopOn':'false','pkOn':'false'};L.update(ls or {})
    b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls=L)
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await pg.evaluate(INJ,[zone(C)])
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3&&route.sct)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    await pg.evaluate(SPY)
    return b,pg,logs
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await start(p)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        q=await pg.evaluate("()=>{const e=$('sctWarn');if(!e)return null;const g=e.closest('[data-g]');return {chk:e.checked,lab:e.closest('label').textContent.trim(),g:g?g.getAttribute('data-g'):null}}")
        t('ustawienia (Jazda i bateria): „Przypominaj przed wjazdem do strefy” – włączone',bool(q) and q['chk'] and q['lab']=='Przypominaj przed wjazdem do strefy' and q['g']=='drive',q)
        if not q:
            await b.close();t.end();return
        await pg.evaluate("()=>{sctAhead(route.sct[0].al-500)}")
        r=await pg.evaluate("()=>({n:window.__ts.filter(x=>/Strefa czystego/.test(x[0]||'')).length,ls:JSON.parse(localStorage.getItem('sctSaid')||'null'),day:sctDay()})")
        t('przypomnienie – raz; dzień zapisany w pamięci telefonu',r['n']==1 and r['ls']=={'rTEST':r['day']},r)
        day=r['day']
        await b.close()
        # ponowne uruchomienie tego samego dnia (pamięć telefonu jak po pierwszym uruchomieniu) – bez przypomnienia
        b,pg,logs=await start(p,ls={'sctSaid':json.dumps({'rTEST':day})})
        await pg.evaluate("()=>{sctAhead(route.sct[0].al-500)}")
        t('po ponownym uruchomieniu tego samego dnia – bez przypomnienia',await pg.evaluate(N)==0)
        await b.close()
        # następnego dnia – znowu (wpis z wczoraj; stare wpisy usuwane)
        b,pg,logs=await start(p,ls={'sctSaid':json.dumps({'rTEST':'2000-01-01','rOLD':'2000-01-01'})})
        await pg.evaluate("()=>{sctAhead(route.sct[0].al-500)}")
        r=await pg.evaluate("()=>({n:window.__ts.filter(x=>/Strefa czystego/.test(x[0]||'')).length,ls:JSON.parse(localStorage.getItem('sctSaid')||'null'),day:sctDay()})")
        t('innego dnia – przypomnienie znowu; w pamięci tylko dzisiejszy wpis',r['n']==1 and r['ls']=={'rTEST':r['day']},r)
        await b.close()
        # przypomnienia wyłączone – bez komunikatu, ale wiersz w planerze i „Przed nami” zostają
        b,pg,logs=await start(p,ls={'sctWarn':'false'})
        await pg.evaluate("()=>{sctAhead(route.sct[0].al-500)}")
        q=await pg.evaluate("()=>{showPlanner();return {n:window.__ts.filter(x=>/Strefa czystego/.test(x[0]||'')).length,row:(document.querySelector('#altlist .rcz')||{}).textContent||'',z:stepsAhead().some(i=>i.k==='z')}}")
        t('przypomnienia wyłączone – bez komunikatu; informacja w planerze i na liście „Przed nami” zostaje',q['n']==0 and q['row']=='Strefa czystego transportu: Wrocław' and q['z'],q)
        nox=await pg.evaluate("()=>/const NOX=\\/\\^\\((?:\\w+\\|)*sctSaid(?:\\|\\w+)*\\)\\$\\//.test(String(document.documentElement.innerHTML))")   # 714: lista kluczy może rosnąć (712: dtSaid)
        t('stan przypomnień (sctSaid) poza kopią danych',nox)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
