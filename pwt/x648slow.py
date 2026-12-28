# Sonda (wersja 648, z 618): przyciski nachodzące na siebie – na „wolnym telefonie” (procesor 6× wolniejszy przez CDP, czekanie ×4).
# Konflikt = dwa widoczne elementy do dotknięcia (button, a, input, select), których prostokąty się przecinają (≥ 3×3 px), a oba są na wierzchu
# w swoim środku (nie przykrywa ich panel) i nie leżą jeden w drugim. Użycie: python3 x618coll.py APP.html [night]
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];NIGHT=len(sys.argv)>2 and sys.argv[2]=='night'
JS="""()=>{const sel='button,a[href],input:not([type=hidden]),select,[role=button]';
  const V=[...document.querySelectorAll(sel)].filter(e=>{const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden'||+s.opacity<.05||e.offsetParent===null&&s.position!=='fixed')return false;
    const r=e.getBoundingClientRect();if(r.width<6||r.height<6||r.bottom<=0||r.right<=0||r.top>=innerHeight||r.left>=innerWidth)return false;
    const cx=Math.min(innerWidth-1,Math.max(0,r.left+r.width/2)),cy=Math.min(innerHeight-1,Math.max(0,r.top+r.height/2)),t=document.elementFromPoint(cx,cy);
    return !!t&&(t===e||e.contains(t))});   // na wierzchu w swoim środku (przodek w tym miejscu = coś go przykrywa albo jest ukryty, np. zamknięte <details>)
  const nm=e=>(e.id?'#'+e.id:e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.split(' ')[0]:''))+' „'+(e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,24)+'”';
  const out=[];
  for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++){const a=V[i],b=V[j];if(a.contains(b)||b.contains(a))continue;
    const p=a.getBoundingClientRect(),q=b.getBoundingClientRect(),ix=Math.min(p.right,q.right)-Math.max(p.left,q.left),iy=Math.min(p.bottom,q.bottom)-Math.max(p.top,q.top);
    if(ix>=3&&iy>=3)out.push(nm(a)+' × '+nm(b)+' ('+Math.round(ix)+'×'+Math.round(iy)+')')}
  return out}"""
STATES=[
 ('mapa',None),
 ('trasa',"async()=>{F.to.pt={lat:51.03,lon:16.77,label:'Kobierzyce'};F.to.el.value='Kobierzyce';$('pick').style.display='flex';$('go').click();for(let i=0;i<40&&!(route&&route.steps&&route.steps.length>3);i++)await new Promise(r=>setTimeout(r,500));await new Promise(r=>setTimeout(r,800));try{$('pick').style.display='none'}catch(e){}}"),
 ('przegląd trasy',"async()=>{try{routeOverview()}catch(e){}await new Promise(r=>setTimeout(r,3600))}"),
 ('lista „Przed nami”',"async()=>{try{routeOverview()}catch(e){}await new Promise(r=>setTimeout(r,1200));stepListOpen();await new Promise(r=>setTimeout(r,2000))}"),
 ('planer',"async()=>{try{stepListClose()}catch(e){}showPlanner();await new Promise(r=>setTimeout(r,3200))}"),
 ('podgląd miejsca',"async()=>{try{$('pick').style.display='none'}catch(e){}enterBrowse({title:'Rynek',sub:'',label:'Rynek, Wrocław',lat:51.1099,lon:17.0326});await new Promise(r=>setTimeout(r,5200))}"),
]
async def main():
    async with async_playwright() as p:
        tot=0
        for w,h,ui in ((390,844,'0'),(360,740,'0'),(320,568,'0'),(412,915,'0'),(390,844,'1'),(390,844,'2'),(844,390,'0'),(740,360,'0')):
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','uiSize':ui,'mopOn':'false','pkOn':'false'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
            cdp=await pg.context.new_cdp_session(pg);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':6})
            for nm,js in STATES:
                try:
                    if js:await pg.evaluate(js)
                    await pg.evaluate("()=>{$('evToast').style.display='none'}")
                    r=await pg.evaluate(JS)
                except Exception as e:r=['BŁĄD sondy: '+str(e)[:120]]
                tot+=len(r)
                print(f'{w}×{h} ui{ui} {nm}:',('OK' if not r else ''),*(('\n   '+x) for x in r))
            await b.close()
        print('== podsumowanie: konfliktów',tot)
asyncio.run(main())
