import asyncio,sys,json,os,time
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=sys.argv[1];H.APP=APP
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,service_workers='block',
            geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
        await ctx.route('**/*',H.handler)
        await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
        await ctx.add_init_script("""(()=>{window.__tl=[];const T=()=>Math.round(performance.now());let pv=undefined,pl=undefined;const iv=setInterval(()=>{try{const v=typeof vecData!=='undefined'&&!!vecData,l=typeof last!=='undefined'&&!!last;if(v!==pv){__tl.push(['vecData',v,T()]);pv=v}if(l!==pl){__tl.push(['last',l,T()]);pl=l}}catch(e){}},50);
          const F=window.fetch;window.fetch=function(u,o){const s=T(),k=String(u).slice(0,90);const pr=F.apply(this,arguments);pr.then(()=>__tl.push(['fetch',k,s,T()]),()=>__tl.push(['fetchERR',k,s,T()]));return pr}})()""")
        pg=await ctx.new_page()
        t0=time.time()
        await pg.goto(H.ORIGIN,wait_until='load')
        await pg.wait_for_timeout(8000)
        tl=await pg.evaluate("()=>__tl")
        for x in tl[:80]:print(x)
        await b.close()
asyncio.run(main())
