# Wersja 705: przypomnienie przed granicą krótsze – bdTx dla 15 krajów; okienko z tym tekstem na ekranie 320×568 i 390×844 nie jest ucięte (drugi wiersz
# bez „…” – mieści się w 4 liniach); Niemcy – zdanie o fotoradarach, Rumunia i Bułgaria – o e-winiecie
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v705.html');VER=os.environ.get('VER','wersja 705')
OUT='/tmp/shots/v705';os.makedirs(OUT,exist_ok=True)
KS=['PL','DE','CZ','SK','AT','HU','SI','CH','LT','HR','IT','BA','RS','RO','BG']
EXP={'DE':'Limity: 50 w zabudowie, 100 poza, autostrady zwykle bez limitu. Fotoradary: bez ostrzeżeń (zakaz).',
     'RO':'Limity: 50 w zabudowie, 90 poza, 130 na autostradach. Potrzebna e‑winieta (rovinieta).',
     'BG':'Limity: 50 w zabudowie, 90 poza, 140 na autostradach. Potrzebna e‑winieta.',
     'CZ':'Limity: 50 w zabudowie, 90 poza, 130 na autostradach.'}
async def main():
    t=T()
    async with async_playwright() as p:
        for (w,h) in ((320,568),(390,844)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if (w,h)==(320,568):
                t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
                r=await pg.evaluate("(K)=>typeof bdTx==='function'?K.map(k=>bdTx(k)):null",KS)
                if r is None:
                    t('bdTx',False,r);await b.close();t.end();return
                d=dict(zip(KS,r))
                t('teksty: Czechy, Niemcy (fotoradary), Rumunia i Bułgaria (e-winieta)',all(d[k]==v for k,v in EXP.items()),{k:d[k] for k in EXP})
                t('wszystkie 15 krajów: „Limity: … na autostradach…”',all(x.startswith('Limity: 50 w zabudowie, ') and 'autostrad' in x for x in r),r)
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
            bad=[]
            for k in KS:
                o=await pg.evaluate("(k)=>{evToast('🏁 Za 2,9 km: '+CTRY_NM[k],bdTx(k),null,20000);const e=$('evT2');return {k,clip:e.scrollHeight>e.clientHeight+1,h:e.clientHeight,lines:Math.round(e.scrollHeight/parseFloat(getComputedStyle(e).lineHeight))}}",k)
                if o['clip']:bad.append(o)
                if k in ('DE','RO'):await pg.screenshot(path=f'{OUT}/okienko_{k}_{w}_{VER.split()[-1]}.png')
                await pg.wait_for_timeout(60)
            t(f'{w}×{h}: okienko przypomnienia nie jest ucięte dla żadnego z 15 krajów',not bad,bad)
            err=[l for l in logs if 'pageerror' in l];t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
