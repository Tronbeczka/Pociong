import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await pg.evaluate("()=>$('hudBtn').onclick()");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{alarmDemo()}catch(e){console.error(e)}}");await pg.wait_for_timeout(1500)
        r=await pg.evaluate("""()=>{const a=$('alarm'),h=$('hud');const sa=getComputedStyle(a),sh=getComputedStyle(h);
           const top=document.elementFromPoint(195,422);return {alarm:sa.display,az:sa.zIndex,hud:sh.display,hz:sh.zIndex,hudCls:h.className,top:top&&(top.id||top.className),msg:$('hudMsg').textContent,ban:$('banner').className,big:$('big').textContent}}""")
        print(r)
        await pg.screenshot(path='/tmp/shots/hudalarm.png')
        await b.close()
asyncio.run(main())
