# Wersja 734: planer z jazdą z przyczepą – opis trasy „Trasa: … z przyczepą · … km”; po wyborze innej trasy „Wybrana trasa: … z przyczepą · …”; bez przyczepy – bez dopisku
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v734.html');VER=os.environ.get('VER','wersja 734')
OUT='/tmp/shots/v734';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v729.py').read();i=src.index('\nasync def main(');G={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v729.html');VER=os.environ.get('VER','wersja 729')","APP=None;VER=None"),'t729','exec'),G)
F=G['F'];SC=G['SC'];A=G['A'];B=G['B'];TOW=G['TOW'];waitR=G['waitR'];fm=G['fm'];LA=G['LA'];LB=G['LB']
RI="()=>$('rinfo').textContent"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0][0],lon=A[0][1],app=APP,ls={'wxMap':'false','xhint':'true','trlOn':'true'},routes=[('https://router.project-osrm.org/route/**',G['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        SC['R']=[(A,120/3.6),(B,75/3.6)]
        ok=await F['plan'](pg,A[0],A[-1]);ok=ok and await waitR(pg,"()=>$('altlist').querySelectorAll('.alt').length===2")
        ri=await pg.evaluate(RI);tB=LB/(75/3.6);tA=LA/(80/3.6)
        if ' z przyczepą · ' not in ri:
            t('opis trasy z dopiskiem „z przyczepą”',False,ri);await b.close();t.end();return
        t(f'opis trasy: „Trasa: {fm(tB)} z przyczepą · … km”',ok and ri.startswith(f'Trasa: {fm(tB)} z przyczepą · '),ri)
        await pg.evaluate("()=>{$('altlist').querySelectorAll('.alt')[1].click()}");await pg.wait_for_timeout(500)
        ri=await pg.evaluate(RI)
        t(f'po wyborze drugiej trasy: „Wybrana trasa: {fm(tA)} z przyczepą · …”',ri.startswith(f'Wybrana trasa: {fm(tA)} z przyczepą · '),ri)
        await pg.screenshot(path=f'{OUT}/planer_z_przyczepa_{VER.split()[-1]}.png')
        await pg.evaluate(TOW,[False,False])
        ok=await waitR(pg,"()=>!!(planRoute.r&&planRoute.r.d0==null&&/^Trasa: /.test($('rinfo').textContent))")
        ri=await pg.evaluate(RI)
        t(f'po wyłączeniu przyczepy (trasa od nowa): „Trasa: {fm(LA/(120/3.6))} · …” bez dopisku',ok and ri.startswith(f'Trasa: {fm(LA/(120/3.6))} · ') and 'przyczep' not in ri,(ok,ri))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
