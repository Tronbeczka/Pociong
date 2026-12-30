# Wersja 693: lista „Przed nami” – granica państwa: trasa z Polski do Czech (16 km, granica ok. 8,4 km od startu według obrysów) – „Wjazd do Czech” ·
# „granica: Polska – Czechy” ok. 8,4 km; słownie „granica, wjazd do Czech”; po minięciu – znika; trasa w Polsce – bez pozycji
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v693.html');VER=os.environ.get('VER','wersja 693')
OUT='/tmp/shots/v693';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('async def main');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
def km(s):
    m=re.match(r'^([\d,]+) km$',s or '');return float(m.group(1).replace(',','.')) if m else None
async def main():
    t=T()
    async with async_playwright() as p:
        A=(50.4500,16.3000);B=(50.3800,16.1000)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await fix(pg,A[0],A[1],240,20);await pg.wait_for_timeout(400)
        r=await pg.evaluate(D['SL']);g=[x for x in r if x[0] and x[0].startswith('Wjazd do')]
        t('„Przed nami”: „Wjazd do Czech” · „granica: Polska – Czechy” ok. 8,4 km (ikona flagi)',ok and len(g)==1 and g[0][0]=='Wjazd do Czech' and g[0][1]=='granica: Polska – Czechy' and km(g[0][2]) is not None and abs(km(g[0][2])-8.4)<=0.3 and ' g' in ' '+g[0][3],(ok,r))
        if not g:
            await br.close();t.end();return
        await pg.evaluate("()=>stepListOpen()");await pg.wait_for_timeout(300);await pg.screenshot(path=f'{OUT}/lista_{VER.split()[-1]}.png');await pg.evaluate("()=>stepListClose()")
        s=await pg.evaluate("()=>aheadSay(8)")
        t('„co przed nami” słownie – „granica, wjazd do Czech”','granica, wjazd do Czech' in s,s)
        # jazda za granicę (kroki po 40 m)
        L=await pg.evaluate("()=>route.len")
        for k in range(1,240):
            d=k*40
            if d>9000:break
            q=await pg.evaluate("(d)=>routeAt(route,d)",d)
            await fix(pg,q[0],q[1],240,40);await pg.wait_for_timeout(25)
        await pg.wait_for_timeout(400)
        al=await pg.evaluate("()=>Math.round(route.along||0)")
        r=await pg.evaluate(D['SL']);g=[x for x in r if x[0] and x[0].startswith('Wjazd do')]
        t('po minięciu granicy – pozycji już nie ma',al>8600 and not g,(al,r))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await br.close()
        # trasa w Polsce
        A=(51.1079,17.0385);B=(51.1079,17.0385+6000/70000)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await fix(pg,A[0],A[1],90,15);await pg.wait_for_timeout(400)
        r=await pg.evaluate(D['SL'])
        t('trasa w Polsce – bez pozycji „Wjazd do …”',ok and not [x for x in r if x[0] and x[0].startswith('Wjazd do')],(ok,r))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (Polska)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
