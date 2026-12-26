import asyncio,sys,json,os
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=sys.argv[1];MODE=sys.argv[2] if len(sys.argv)>2 else 'ls'
H.APP=APP
INIT={
 'ls':"(()=>{const E=()=>{throw new DOMException('The operation is insecure.','SecurityError')};Object.defineProperty(window,'localStorage',{get:E,configurable:true});Object.defineProperty(window,'sessionStorage',{get:E,configurable:true})})()",
 'idb':"(()=>{Object.defineProperty(window,'indexedDB',{get(){return {open(){throw new DOMException('A mutation operation was attempted on a database that did not allow mutations.','InvalidStateError')},deleteDatabase(){throw new DOMException('x','InvalidStateError')}}},configurable:true})})()",
 'both':None,
 'quota':"(()=>{const S=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(String(v).length>20)throw new DOMException('The quota has been exceeded.','QuotaExceededError');return S.call(this,k,v)}})()",
 'nosw':"(()=>{try{Object.defineProperty(navigator,'serviceWorker',{get(){return undefined},configurable:true})}catch(e){}})()",
}
INIT['both']=INIT['ls']+';'+INIT['idb']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,service_workers='block',
            geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
        await ctx.route('**/*',H.handler)
        if MODE in('quota',):
            await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
        await ctx.add_init_script(INIT[MODE])
        pg=await ctx.new_page();logs=[]
        pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
        pg.on('console',lambda m:logs.append('console: '+m.text[:200]) if m.type=='error' and 'net::ERR' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto(H.ORIGIN,wait_until='load')
        ok=False
        try:
            await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000);ok=True
        except Exception as e:print('NIE GOTOWA')
        await pg.wait_for_timeout(4000)
        st=await pg.evaluate("""()=>{const r={};try{r.ver=document.getElementById('ver').textContent}catch(e){}
          try{r.gps=typeof gpsOk!=='undefined'?gpsOk:'?'}catch(e){r.gps='err'}
          try{r.splash=!!document.querySelector('#splash:not(.gone)')&&getComputedStyle(document.getElementById('splash')).display!=='none'}catch(e){}
          try{r.dlg=[...document.querySelectorAll('dialog[open],.dlg.open,#dlg.open')].map(d=>d.textContent.slice(0,120))}catch(e){}
          try{r.info=document.getElementById('info')?document.getElementById('info').textContent.slice(0,140):''}catch(e){}
          try{const c=document.querySelector('canvas');r.canvas=c?c.width+'x'+c.height:'brak'}catch(e){}
          return r}""")
        print(MODE,'gotowa' if ok else 'NIEGOTOWA',json.dumps(st,ensure_ascii=False))
        await pg.screenshot(path=f'/tmp/shots/nols_{MODE}.png')
        # spróbuj zaplanować trasę
        try:
            await pg.evaluate("()=>{H=0}") 
        except Exception:pass
        print('logi:',logs[:8])
        await b.close()
asyncio.run(main())
