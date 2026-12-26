import asyncio,sys,json,os,time
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=sys.argv[1];RATE=float(sys.argv[2]) if len(sys.argv)>2 else 6
H.APP=APP
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block',
            geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
        await ctx.route('**/*',H.handler)
        await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
        pg=await ctx.new_page();logs=[]
        pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
        cdp=await ctx.new_cdp_session(pg)
        await cdp.send('Emulation.setCPUThrottlingRate',{'rate':RATE})
        t0=time.time()
        await pg.goto(H.ORIGIN,wait_until='load')
        t1=time.time()
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=60000)
        t2=time.time()
        # splash znika?
        try:
            await pg.wait_for_function("()=>{const s=document.getElementById('splash');return !s||getComputedStyle(s).display==='none'||s.classList.contains('gone')||getComputedStyle(s).opacity==='0'}",timeout=60000)
        except Exception as e:print('splash timeout')
        t3=time.time()
        try:
            await pg.wait_for_function("()=>{try{return !!vd||!!vf}catch(e){return false}}",timeout=60000)
        except Exception as e:print('vd timeout')
        t4=time.time()
        m=await pg.evaluate("()=>{const n=performance.getEntriesByType('navigation')[0];return {dcl:Math.round(n.domContentLoadedEventEnd),load:Math.round(n.loadEventEnd)}}")
        print(f'rate={RATE} goto(load)={t1-t0:.2f}s ready={t2-t0:.2f}s splash={t3-t0:.2f}s mapa={t4-t0:.2f}s nav={m}')
        lt=await pg.evaluate("""()=>new Promise(r=>{const out=[];try{const po=new PerformanceObserver(l=>{for(const e of l.getEntries())out.push(Math.round(e.duration))});po.observe({type:'longtask',buffered:true});setTimeout(()=>{po.disconnect();r(out)},300)}catch(e){r(['brak'])}})""")
        print('long tasks (ms):',sorted(lt,reverse=True)[:12],'suma',sum(x for x in lt if isinstance(x,int)))
        print('logi',logs[:5])
        await b.close()
asyncio.run(main())
