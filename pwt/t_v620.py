# Wersja 620: dotknięcie napisu „Strefa czystego transportu” na mapie – komunikat o strefie (miasto, wymaganie; zapowiedziana – „Obowiązuje od …”)
# z przyciskiem „Zasady” (strona miasta w nowej karcie); dotknięcie obok napisu – bez komunikatu
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v620.html');VER=os.environ.get('VER','wersja 620')
def zone(la,lo,dy,dx,**tags):
    r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','website':'https://example.org/sct','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
TOAST="()=>({vis:$('evToast').style.display==='block',t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').querySelectorAll('button')].map(x=>x.textContent)})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=0,wait=1200)
        LA,LO,DY,DX=51.1079,17.0385+.0016,.0018,.0012
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX)]);await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{$('evToast').style.display='none';window.__open=[];window.open=(u,n,f)=>{window.__open.push([u,n,f]);return null}}")
        L=await pg.evaluate("()=>drawSct.lab&&{x:drawSct.lab.x,y:drawSct.lab.y,w:drawSct.lab.w}")
        t('napis strefy na mapie',bool(L),L)
        has=await pg.evaluate("()=>typeof sctTap==='function'")
        t('mapa obsługuje dotknięcie napisu strefy',has)
        if not L or not has:   # (poprzednia wersja – dalsze kroki nie mają sensu)
            await b.close();t.end();return
        await pg.mouse.click(L['x']-L['w']/2-40,L['y']);await pg.wait_for_timeout(400)   # obok napisu
        r=await pg.evaluate(TOAST)
        t('dotknięcie obok napisu – bez komunikatu o strefie',not (r['vis'] and 'Strefa czystego' in r['t1']),r)
        await pg.mouse.click(L['x'],L['y']);await pg.wait_for_timeout(400)
        r=await pg.evaluate(TOAST)
        t('dotknięcie napisu: „Strefa czystego transportu – Wrocław”, wymaganie, przyciski „Zasady” i „OK”',r['vis'] and r['t1']=='Strefa czystego transportu – Wrocław'
          and r['t2']=='Wjadą tylko auta spełniające jej wymagania (normy emisji spalin).' and r['b']==['Zasady','OK'],r)
        await pg.evaluate("()=>{[...$('evB').querySelectorAll('button')][0].click()}");await pg.wait_for_timeout(200)
        o=await pg.evaluate("()=>window.__open")
        t('„Zasady” – strona miasta w nowej karcie',o==[['https://example.org/sct','_blank','noopener']],o)
        # strefa zapowiedziana, bez strony
        await pg.evaluate(INJ,[zone(LA,LO,DY,DX,start_date='2099-03-01',website='')]);await pg.wait_for_timeout(800)
        L=await pg.evaluate("()=>drawSct.lab&&{x:drawSct.lab.x,y:drawSct.lab.y,w:drawSct.lab.w}")
        await pg.mouse.click(L['x'],L['y']);await pg.wait_for_timeout(400)
        r=await pg.evaluate(TOAST)
        t('strefa zapowiedziana: „Obowiązuje od 1 marca 2099. Wjadą tylko…”, bez strony – bez przycisków',r['vis'] and r['t2']=='Obowiązuje od 1 marca 2099. Wjadą tylko auta spełniające jej wymagania (normy emisji spalin).' and r['b']==[],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
