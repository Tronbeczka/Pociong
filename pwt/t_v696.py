# Wersja 696: ok. 3 km przed granicą – jednorazowe przypomnienie „Za 2,9 km: Czechy” · „Limity prędkości: 50 w zabudowie, 90 poza, 130 na autostradach.”;
# 4 km przed – jeszcze nic; po pokazaniu – bez powtórki; trasa w Polsce – nic
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v696.html');VER=os.environ.get('VER','wersja 696')
OUT='/tmp/shots/v696';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v683.py').read();i=src.index('async def main');D={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v683.html');VER=os.environ.get('VER','wersja 683')","APP=None;VER=None"),'t683','exec'),D)
D['APP']=APP
async def drive(pg,a,b,log=None):
    for d in range(a,b,40):
        q=await pg.evaluate("(d)=>routeAt(route,d)",d)
        await fix(pg,q[0],q[1],240,30);await pg.wait_for_timeout(25)
async def main():
    t=T()
    async with async_playwright() as p:
        A=(50.4500,16.3000);B=(50.3800,16.1000)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b),n:(c||[]).length,al:Math.round(route.along||0)});return o.apply(this,arguments)}}")
        bd=await pg.evaluate("()=>{const g=slBorders(route)[0];return g?Math.round(g.al):null}")
        t('granica na trasie ok. 8,4 km od startu',ok and bd is not None and abs(bd-8400)<300,(ok,bd))
        if bd is None:
            await br.close();t.end();return
        await drive(pg,0,bd-4000,0)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Czechy'))")
        t('4 km przed granicą – jeszcze bez przypomnienia',L==[],L)
        await drive(pg,bd-4000,bd-2000,0)
        await pg.wait_for_timeout(500)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Czechy'))")
        ok1=len(L)==1 and re.search(r'Za \d,\d km: Czechy$',L[0]['t1'].replace('\u00a0',' ')) is not None and L[0]['t2']==('Limity: 50 w zabudowie, 90 poza, 130 na autostradach.' if (int(VER.split()[-1]) if VER.split()[-1].isdigit() else 0)>=705 else 'Limity prędkości: 50 w zabudowie, 90 poza, 130 na autostradach.') and L[0]['n']==0 and bd-3050<=L[0]['al']<=bd-150
        t('ok. 3 km przed granicą: „Za 2,9 km: Czechy” · „Limity prędkości: 50 w zabudowie, 90 poza, 130 na autostradach.”',ok1,(bd,L))
        if L:await pg.screenshot(path=f'{OUT}/toast_{VER.split()[-1]}.png')
        await drive(pg,bd-2000,bd-300,99)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('Czechy'))")
        t('bez powtórki aż do granicy',len(L)==1,L)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await br.close()
        # trasa w Polsce
        A=(51.1079,17.0385);B=(51.1079,17.0385+6000/70000)
        br,pg,logs,ok=await D['scen'](p,A,B,[('',False)])
        await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a)});return o.apply(this,arguments)}}")
        for k in range(0,40):
            q=await pg.evaluate("(d)=>routeAt(route,d)",k*40)
            await fix(pg,q[0],q[1],90,15);await pg.wait_for_timeout(20)
        L=await pg.evaluate("()=>(window.__ts||[]).filter(x=>x.t1.includes('🏁'))")
        t('trasa w Polsce – bez przypomnienia o granicy',ok and L==[],(ok,L))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (Polska)',not err,err[:3])
        await br.close()
    t.end()
asyncio.run(main())
