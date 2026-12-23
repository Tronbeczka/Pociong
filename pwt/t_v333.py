# Wersja 333: „unikaj autostrad”, „bez dróg płatnych”, „autostrady dozwolone”, „płatne dozwolone” – opcje „Unikaj” głosem; w czasie jazdy nowa trasa od razu;
# „jedź do domu bez autostrad” – opcja przed wyznaczeniem trasy
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v333.html');VER=os.environ.get('VER','wersja 333')
async def ask(pg,txt,n=1,ms=20000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("(n)=>window.__sp.length>=n",n):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()")
OP="()=>({mw:!!opts.mw,toll:!!opts.toll,cMw:$('avMw').checked,cToll:$('avToll').checked,ls:JSON.parse(localStorage.getItem('opts')||'{}')})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await ask(pg,'bez dróg płatnych');o=await pg.evaluate(OP)
        t('bez trasy „bez dróg płatnych”: „Unikam dróg płatnych. Dotyczy następnych tras.”, opcja zaznaczona i zapamiętana',sp==['Unikam dróg płatnych. Dotyczy następnych tras.'] and o['toll'] and o['cToll'] and o['ls'].get('toll') is True,(sp,o))
        sp=await ask(pg,'unikaj opłat')
        t('ponownie: „Unikam dróg płatnych.”',sp==['Unikam dróg płatnych.'],sp)
        sp=await ask(pg,'płatne dozwolone');o=await pg.evaluate(OP)
        t('„płatne dozwolone”: „Drogi płatne dozwolone. Dotyczy następnych tras.”, opcja odznaczona',sp==['Drogi płatne dozwolone. Dotyczy następnych tras.'] and not o['toll'] and not o['cToll'] and o['ls'].get('toll') is False,(sp,o))
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{const f=fetchRoute;window.__fr=f;fetchRoute=async(...a)=>{window.__oa=JSON.stringify(opts);return f(...a)};window.__old=route}")
        sp=await ask(pg,'unikaj autostrad');r=await pg.evaluate("()=>({oa:window.__oa,ch:route!==window.__old&&!!route,rr:rerouting})");o=await pg.evaluate(OP)
        t('w czasie jazdy „unikaj autostrad”: „Unikam autostrad. Nowa trasa jest gotowa.”, trasa wyznaczona z opcją',sp==['Unikam autostrad. Nowa trasa jest gotowa.'] and r['oa'] and json.loads(r['oa']).get('mw') is True and r['ch'] and not r['rr'] and o['mw'] and o['cMw'],(sp,r,o))
        await pg.evaluate("()=>{window.__old=route}")
        sp=await ask(pg,'jedź autostradą');r=await pg.evaluate("()=>({oa:window.__oa,ch:route!==window.__old&&!!route})");o=await pg.evaluate(OP)
        t('„jedź autostradą”: „Autostrady dozwolone. Nowa trasa jest gotowa.”',sp==['Autostrady dozwolone. Nowa trasa jest gotowa.'] and json.loads(r['oa']).get('mw') is False and r['ch'] and not o['mw'],(sp,r,o))
        await pg.evaluate("()=>{fetchRoute=window.__fr}")
        sp=await ask(pg,'jedź do domu bez autostrad',3);o=await pg.evaluate(OP)
        t('„jedź do domu bez autostrad”: „Unikam autostrad.”, potem trasa do domu',sp[:3]==['Unikam autostrad.','Prowadzę do domu','Trasa do domu gotowa'] and o['mw'],(sp,o))   # potem może już paść pierwsza wskazówka
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
