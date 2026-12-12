import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
import t_v242 as T42
from h import *
async def main():
    async with async_playwright() as p:
        b,pg,logs,at,dd=await T42.scene(p,True,int(sys.argv[1]) if len(sys.argv)>1 else 50,False,(844,390))
        r=await pg.evaluate("()=>({sky:window.__sky(),cy:cyCur,fn:farNeed,fon:farOn,S:$('rot').clientWidth,top:$('top').getBoundingClientRect().bottom})")
        print(json.dumps(r))
        await pg.screenshot(path='/tmp/shots/land242.png')
        await b.close()
asyncio.run(main())
