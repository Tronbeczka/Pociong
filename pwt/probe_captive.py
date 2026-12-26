import asyncio,sys,json,os
sys.path.insert(0,'/tmp/pwt')
import h as H
from playwright.async_api import async_playwright
APP=sys.argv[1];MODE=sys.argv[2] if len(sys.argv)>2 else 'html'
H.APP=APP
HTML='<!DOCTYPE html><html><head><title>Logowanie</title></head><body><h1>Zaloguj się do sieci Wi-Fi</h1></body></html>'
async def cap(route,req):
    u=req.url
    if u.startswith(H.ORIGIN) and (u==H.ORIGIN or u.split('?')[0].endswith(('/','index.html'))):
        return await route.fulfill(status=200,content_type='text/html; charset=utf-8',body=open(APP,'rb').read())
    if MODE=='html':return await route.fulfill(status=200,content_type='text/html; charset=utf-8',body=HTML)
    if MODE=='503':return await route.fulfill(status=503,content_type='text/html',body='<html>Service Unavailable</html>')
    if MODE=='empty':return await route.fulfill(status=200,content_type='application/json',body='')
    if MODE=='json':return await route.fulfill(status=200,content_type='application/json',body='{"error":"x"}')
    return await route.abort()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--disable-gpu-vsync','--ignore-gpu-blocklist'])
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True,service_workers='block',
            geolocation={'latitude':51.1079,'longitude':17.0385,'accuracy':5},permissions=['geolocation'],locale='pl-PL',timezone_id='Europe/Warsaw')
        await ctx.route('**/*',cap)
        await ctx.add_init_script("(()=>{try{const L={'intro1':'1','autonight':'0','seenVer':'9999','hintSL':'1','xhint':'true','hint104':'1'};for(const k in L)if(localStorage.getItem(k)==null)localStorage.setItem(k,L[k])}catch(e){}})()")
        pg=await ctx.new_page();logs=[]
        pg.on('pageerror',lambda e:logs.append('pageerror: '+str(e)[:300]))
        pg.on('console',lambda m:logs.append('console: '+m.text[:200]) if m.type=='error' and 'net::ERR' not in m.text and 'Failed to load resource' not in m.text else None)
        await pg.goto(H.ORIGIN,wait_until='load')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.wait_for_timeout(9000)
        st=await pg.evaluate("""()=>{const r={};
          try{r.info=$('info')?$('info').textContent.slice(0,200):''}catch(e){}
          try{r.toasts=[...document.querySelectorAll('#evToast,.toast,#note')].filter(x=>x.offsetParent).map(x=>x.textContent.slice(0,160))}catch(e){}
          try{r.gstat=$('gstat')?$('gstat').textContent.slice(0,200):''}catch(e){}
          try{r.splash=$('splash')?getComputedStyle($('splash')).display+'/'+$('splash').className:''}catch(e){}
          return r}""")
        print(MODE,'START',json.dumps(st,ensure_ascii=False))
        await pg.screenshot(path=f'/tmp/shots/cap_{MODE}_start.png')
        # wyszukiwanie adresu
        try:
            await pg.evaluate("()=>{$('srchfab').click()}")
        except Exception as e:print('srch',e)
        await pg.wait_for_timeout(600)
        try:
            await pg.fill('#srchIn','Kąty Wrocławskie')
            await pg.wait_for_timeout(5000)
            s2=await pg.evaluate("()=>{const r={};try{r.sug=$('srchSug')?$('srchSug').textContent.slice(0,200):''}catch(e){}try{r.st=[...document.querySelectorAll('#srchSt,#srchMsg,.srchErr')].map(x=>x.textContent.slice(0,150))}catch(e){}return r}")
            print(MODE,'SZUKAJ',json.dumps(s2,ensure_ascii=False))
            await pg.screenshot(path=f'/tmp/shots/cap_{MODE}_szukaj.png')
        except Exception as e:print('fill',e)
        try:await pg.evaluate("()=>{try{srchClose()}catch(e){}try{$('srchX').click()}catch(e){}}")
        except Exception:pass
        await pg.wait_for_timeout(500)
        # planer + trasa do punktu
        try:
            await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
        except Exception as e:print('plan',e)
        await pg.wait_for_timeout(12000)
        s3=await pg.evaluate("""()=>{const r={};try{r.route=!!route;r.rer=typeof rerouting!=='undefined'?rerouting:null}catch(e){}
          try{r.pick=[...document.querySelectorAll('#pick .err,#pickErr,#rinfo,#rxSum,#planMsg,#pick .note')].filter(x=>x.offsetParent).map(x=>x.textContent.slice(0,200))}catch(e){}
          try{r.status=$('status')?$('status').textContent.slice(0,200):''}catch(e){}
          return r}""")
        print(MODE,'PLAN',json.dumps(s3,ensure_ascii=False))
        await pg.screenshot(path=f'/tmp/shots/cap_{MODE}_plan.png')
        print('logi:',logs[:10])
        await b.close()
asyncio.run(main())
