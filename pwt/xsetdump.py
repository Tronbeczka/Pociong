import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,app=APP)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=0,wait=800)
        await pg.evaluate("()=>{OWNER=true;try{ownApply()}catch(e){}}")
        r=await pg.evaluate("""()=>{const out=[];for(const sc of document.querySelectorAll('#settings .sc')){const g=sc.dataset.g||sc.id||'?';
          for(const c of sc.children){const tag=c.tagName.toLowerCase();let d=tag+(c.id?'#'+c.id:'')+(c.className?'.'+String(c.className).split(' ').join('.'):'');
            const sel=c.tagName==='SELECT'?c:c.querySelector('select'),inp=c.querySelector&&c.querySelector('input');
            let info='';if(sel)info='SELECT['+(sel.id||'')+'] '+[...sel.options].slice(0,3).map(o=>o.text).join(' | ');else if(inp)info='INPUT['+inp.type+'#'+inp.id+']';
            out.push(g+' :: '+d+' :: '+(c.textContent||'').trim().replace(/\\s+/g,' ').slice(0,60)+' :: '+info)}}return out}""")
        print('\n'.join(r))
        await b.close()
asyncio.run(main())
