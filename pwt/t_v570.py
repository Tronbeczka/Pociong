# Wersja 570: (A) prośba o blokadę wygaszania, która nigdy nie dostaje odpowiedzi – GPS i tak rusza (przy starcie aplikacji i przy starcie
# jazdy), pozycja i mapa są; (B) tryb HUD – ta sama blokada co w jeździe: przy trwającej blokadzie bez nowej prośby, po zwolnieniu przez
# system – ponowienie; bez błędów strony
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v570.html');VER=os.environ.get('VER','wersja 570')
HANG="(()=>{window.__wl=0;Object.defineProperty(Navigator.prototype,'wakeLock',{configurable:true,get(){return {request:()=>{window.__wl++;return new Promise(()=>{})}}}})})()"
FAKE="""(()=>{window.__wl=0;window.__wlS=[];Object.defineProperty(Navigator.prototype,'wakeLock',{configurable:true,get(){return {request:async(t)=>{window.__wl++;
  const S=new EventTarget();S.released=false;S.type=t;S.release=async()=>{S.released=true;S.dispatchEvent(new Event('release'))};window.__wlS.push(S);return S}}}})})()"""
async def ctx_page(p,init):
    br=await p.chromium.launch()
    ctx=await br.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1',wxMap:'false'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
    await ctx.add_init_script(init)
    pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:200]))
    await pg.goto(H.ORIGIN)
    return br,ctx,pg,L
async def main():
    t=T();H.APP=APP
    async with async_playwright() as p:
        br,ctx,pg,L=await ctx_page(p,HANG)
        ok=False
        for _ in range(40):
            await pg.wait_for_timeout(250)
            if await pg.evaluate("()=>watchId!=null&&!!last"):ok=True;break
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("()=>({w:window.__wl,watch:watchId!=null,last:!!last})")
        t('(A) prośba o blokadę wisi – samoczynny start GPS i tak rusza (pozycja jest)',ok and r['w']>=1,r)
        await ctx.set_geolocation({'latitude':51.1085,'longitude':17.0400,'accuracy':5})
        await pg.evaluate("()=>{$('start').click()}")
        ok2=False
        for _ in range(40):
            await pg.wait_for_timeout(250)
            if await pg.evaluate("()=>!!last&&Math.abs(last.lat-51.1085)<1e-4"):ok2=True;break
        t('(A) start jazdy przy wiszącej prośbie – śledzenie działa (nowa pozycja dociera)',ok2,await pg.evaluate("()=>last&&[last.lat,last.lon]"))
        t('(A) bez błędów strony',not L,L[:3])
        await br.close()
        br,ctx,pg,L=await ctx_page(p,FAKE)
        await pg.wait_for_timeout(2500)
        n0=await pg.evaluate("()=>window.__wl")
        await pg.evaluate("()=>{$('hudBtn').onclick()}");await pg.wait_for_timeout(500)
        n1=await pg.evaluate("()=>window.__wl")
        t('(B) HUD przy trwającej blokadzie – bez nowej prośby',n0>=1 and n1==n0,(n0,n1))
        await pg.evaluate("()=>{const S=window.__wlS[window.__wlS.length-1];S.release()}");await pg.wait_for_timeout(1800)
        n2=await pg.evaluate("()=>window.__wl")
        t('(B) system zwolnił blokadę w trybie HUD – ponowienie',n2==n1+1,(n1,n2))
        t('(B) bez błędów strony',not L,L[:3])
        await br.close()
    t.end()
asyncio.run(main())
