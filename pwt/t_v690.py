# Wersja 690: Ustawienia → Jazda i bateria: „Przypominaj o e-winiecie przed płatną drogą za granicą” (domyślnie włączone, zapamiętywane);
# wyłączone – bez przypomnienia na ekranie i głosem, a pozycja „Płatna droga D1” na liście „Przed nami” zostaje; włączone – przypomnienie jak w 683
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v690.html');VER=os.environ.get('VER','wersja 690')
src=open('/tmp/pwt/t_v683.py').read();i=src.index('async def main');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),M)
M['APP']=APP
async def main():
    t=T()
    async with async_playwright() as p:
        A=(50.4400,16.2400);B=(50.4400+2000/111195,16.2400)
        # ustawienie
        br,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        q=await pg.evaluate("()=>{const e=$('vigWarn');if(!e)return null;const g=e.closest('[data-g]');return {chk:e.checked,lab:e.closest('label').textContent.trim(),g:g?g.getAttribute('data-g'):null}}")
        t('Ustawienia → Jazda i bateria: „Przypominaj o e-winiecie przed płatną drogą za granicą”, domyślnie włączone',q is not None and q['chk'] and q['lab']=='Przypominaj o e-winiecie przed płatną drogą za granicą' and q['g']=='drive',q)
        if not q:
            await br.close();t.end();return
        await pg.evaluate("()=>{const e=$('vigWarn');e.click()}");await pg.wait_for_timeout(200)
        s=await pg.evaluate("()=>localStorage.getItem('vigWarn')")
        t('wyłączenie zapamiętane',s=='false',s)
        await br.close()
        # wyłączone – bez przypomnienia, pozycja na liście zostaje
        M['SC'].update(a=A,b=B,st=[('',False),('D1',True)])
        br,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true','hintSL':'1','vigWarn':'false'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1,tilt=50,wait=500)
        ok=await M['start'](pg,B)
        for _ in range(8):
            await fix(pg,A[0],A[1],0,12);await pg.wait_for_timeout(400)
        q=await pg.evaluate(M['TOAST']);r=await pg.evaluate(M['SL']);v=[x for x in r if x[0] and x[0].startswith('Płatna droga')]
        said=await pg.evaluate("()=>!!(route&&route.vgSaid)")
        t('wyłączone: bez przypomnienia „Płatna droga D1 za …”, a na liście „Przed nami” nadal „Płatna droga D1”',ok and not (q['v'] and 'Płatna droga' in q['t1']) and not said and len(v)==1,(ok,q,said,r))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (wyłączone)',not err,err[:3])
        await br.close()
        # włączone (domyślnie) – przypomnienie jak dotąd
        br,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true','hintSL':'1'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1,tilt=50,wait=500)
        ok=await M['start'](pg,B)
        await fix(pg,A[0],A[1],0,12);await pg.wait_for_timeout(300)
        q=await M['toast'](pg,lambda q:q['v'] and 'Płatna droga' in q['t1'],pos=A)
        t('włączone: przypomnienie „Płatna droga D1 za 1,0 km” jak w 683',ok and q['v'] and q['t1'].endswith('Płatna droga D1 za 1,0 km'),(ok,q))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (włączone)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
