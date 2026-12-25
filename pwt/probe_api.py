# stany brzegowe API: localStorage rzuca wyjątkiem, IndexedDB niedostępne, brak speechSynthesis, brak geolocation, brak ResizeObserver, brak AudioContext
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=sys.argv[1];H.APP=APP
CASES={
 'ls_rzuca':"(()=>{const E=()=>{const e=new Error('QuotaExceededError');e.name='QuotaExceededError';throw e};Storage.prototype.setItem=E;})()",
 'ls_brak':"(()=>{Object.defineProperty(window,'localStorage',{get(){throw new Error('SecurityError: access denied')}})})()",
 'idb_brak':"(()=>{Object.defineProperty(window,'indexedDB',{get(){return {open(){const r={};setTimeout(()=>{r.error=new Error('InvalidStateError');r.onerror&&r.onerror({target:r})},5);return r}}}})})()",
 'mowa_brak':"(()=>{try{delete window.speechSynthesis}catch(e){}Object.defineProperty(window,'speechSynthesis',{value:undefined});Object.defineProperty(window,'SpeechSynthesisUtterance',{value:undefined})})()",
 'audio_brak':"(()=>{Object.defineProperty(window,'AudioContext',{value:undefined});Object.defineProperty(window,'webkitAudioContext',{value:undefined})})()",
 'ro_brak':"(()=>{Object.defineProperty(window,'ResizeObserver',{value:undefined})})()",
 'vib_brak':"(()=>{Object.defineProperty(Navigator.prototype,'vibrate',{value:undefined})})()",
}
async def run(p,name,js):
    br=await p.chromium.launch()
    ctx=await br.new_context(viewport={'width':390,'height':780},is_mobile=True,has_touch=True,service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
    await ctx.route('**/*',H.handler)
    if name!='ls_brak' and name!='ls_rzuca':
        await ctx.add_init_script("(()=>{try{for(const [k,v] of Object.entries({intro1:'1',seenVer:'9999',xhint:'true',hintSL:'1',wxMap:'false'}))if(localStorage.getItem(k)==null)localStorage.setItem(k,v)}catch(e){}})()")
    await ctx.add_init_script(js)
    pg=await ctx.new_page();L=[];pg.on('pageerror',lambda e:L.append(str(e)[:160]))
    C=[];pg.on('console',lambda m:C.append(m.text[:160]) if m.type=='error' and 'net::ERR' not in m.text and 'Failed to load' not in m.text else None)
    await pg.goto(H.ORIGIN);await pg.wait_for_timeout(5000)
    st={}
    try:
        st['start']=await pg.evaluate("()=>({ver:$('ver').textContent,last:!!last,vec:!!vecData,intro:getComputedStyle($('intro')).display})")
        if st['start']['intro']!='none':await pg.evaluate("()=>$('introOk').click()");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        ok=False
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!!window.planPend"):ok=True;break
            await pg.wait_for_timeout(250)
        st['trasa']=ok
        await pg.evaluate("()=>{$('go').click()}");await pg.wait_for_timeout(1500)
        for i in range(8):
            await pg.evaluate("(i)=>{const p=routeAt(route,40+i*25);onPos({coords:{latitude:p[0],longitude:p[1],accuracy:5,speed:12,heading:null},timestamp:Date.now()})}",i)
            await pg.wait_for_timeout(500)
        st['jazda']=await pg.evaluate("()=>({nav:!!nav,along:Math.round(route.along||0),big:$('big').textContent})")
        await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{$('achOpen')&&$('achOpen').click()}");await pg.wait_for_timeout(400)
    except Exception as e:st['wyjątek']=str(e)[:200]
    print(f'== {name}: błędy strony {L[:4]} konsola {C[:3]}\n   {st}')
    await br.close()
async def main():
    async with async_playwright() as p:
        for n,js in CASES.items():
            if len(sys.argv)>2 and n not in sys.argv[2:]:continue
            await run(p,n,js)
asyncio.run(main())
