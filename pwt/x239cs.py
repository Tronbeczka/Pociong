# odczyt obliczonych wartości CSS w poziomie (bez marginesów iPhone’a) – podstawa do calc() w wersji 239
import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];W=int(sys.argv[2]) if len(sys.argv)>2 else 844;H_=int(sys.argv[3]) if len(sys.argv)>3 else 390
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H_,app=APP)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1.6,tilt=0,wait=800)
        r=await pg.evaluate("""()=>{const q=(sel,props)=>{const e=document.querySelector(sel);if(!e)return null;const c=getComputedStyle(e);const o={};for(const p of props)o[p]=c[p];return o};
          return {bl:q('#bl',['width','paddingLeft','paddingRight','boxSizing']),strip:q('#strip',['paddingLeft','paddingRight']),
            sHead:q('#settings .sHead',['paddingLeft','paddingRight']),sBody:q('#settings .sBody',['paddingLeft','paddingRight']),
            aHead:q('#achv .sHead',['paddingLeft','paddingRight']),aBody:q('#achv .sBody',['paddingLeft','paddingRight']),
            srch:q('#srchBox',['paddingLeft','paddingRight']),xb:q('#xBoard',['paddingLeft','paddingRight','right','left']),rs:q('#repSheet',['paddingLeft','paddingRight','right']),
            hud:q('#hudCtl',['left','right']),attr:q('#attr',['right','bottom','marginRight']),
            m:['#lfab','#speed','#lim','#limn','#jp','#nextStrip','#bar','#rfab','#setfab','#repfab','#sndfab','#compass','#attr','#tcard','#histbox'].map(s=>{const e=document.querySelector(s);if(!e)return s+':brak';const c=getComputedStyle(e);return s+':'+c.marginLeft+'/'+c.marginRight+'/'+c.marginBottom})}}""")
        import json;print(json.dumps(r,ensure_ascii=False,indent=0))
        await b.close()
asyncio.run(main())
