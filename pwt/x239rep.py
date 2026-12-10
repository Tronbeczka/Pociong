import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=844,h=390,app=APP)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1.6,tilt=0,wait=800)
        await pg.evaluate("()=>$('repfab').click()");await pg.wait_for_timeout(700)
        r=await pg.evaluate("""()=>{const e=$('repSheet'),c=getComputedStyle(e),r=e.getBoundingClientRect(),g=getComputedStyle($('repGrid'));
          return {top:c.top,bottom:c.bottom,height:c.height,maxH:c.maxHeight,ov:c.overflowY,tr:c.transform,disp:c.display,rect:[r.top,r.bottom],sh:e.scrollHeight,ch:e.clientHeight,grid:g.gridTemplateColumns,gdisp:g.display,
            cancel:$('repCancel').getBoundingClientRect().bottom,zoom:c.zoom}}""")
        print(json.dumps(r))
        await b.close()
asyncio.run(main())
