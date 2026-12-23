# ikony na początku przycisków / napisów ([data-ic] i .ic przed tekstem): odstęp ikona–tekst < 4 px albo nachodzenie – w kilku stanach interfejsu
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
GAP="""(st)=>{const out=[];
  for(const ic of document.querySelectorAll('svg.ic')){
    const el=ic.parentElement;if(!el)continue;const r=ic.getBoundingClientRect();if(!r.width||!r.height)continue;
    const cs=getComputedStyle(el);if(cs.visibility==='hidden')continue;
    let n=ic.nextSibling;while(n&&n.nodeType===3&&!n.textContent.trim())n=n.nextSibling;if(!n)continue;
    let q=null;
    if(n.nodeType===3){const R=document.createRange();R.setStart(n,0);R.setEnd(n,Math.min(1,n.textContent.length));q=R.getBoundingClientRect()}
    else if(n.nodeType===1){const t=n.textContent.trim();if(!t)continue;q=n.getBoundingClientRect()}
    if(!q||!q.width)continue;
    if(Math.abs((q.top+q.bottom)/2-(r.top+r.bottom)/2)>r.height)continue;   // tekst pod ikoną, nie obok
    const g=q.left-r.right;
    if(g<4&&g>-r.width)out.push(st+' | '+(el.id?'#'+el.id:el.tagName.toLowerCase()+'.'+[...el.classList].join('.'))+' | gap '+g.toFixed(1)+' | '+(n.textContent||'').trim().slice(0,40))}
  return out}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':json.dumps([{'t':1766400000000,'to':'Kąty','km':25.9,'min':23,'est':21,'x':3,'xw':240,'lat':51.03,'lon':16.77}])})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        res=[]
        async def st(name,js,wait=500):
            try:await pg.evaluate(js)
            except Exception as e:print('!',name,str(e)[:100])
            await pg.wait_for_timeout(wait);res.extend(await pg.evaluate(GAP,name))
        await st('mapa',"()=>{}")
        await st('szukaj',"()=>$('srchfab').click()",900);await pg.evaluate("()=>$('srchX').click()")
        await st('zgłoszenia',"()=>$('repfab').click()",600);await pg.evaluate("()=>$('repCancel').click()")
        await st('ustawienia',"()=>openSettings()",600)
        for c in ['look','snd','car','drive','comm','data','about']:await st('ust:'+c,f"()=>setCat('{c}')",400)
        await pg.evaluate("()=>closeSettings()")
        await st('historia',"()=>$('hist').click()",500);await pg.evaluate("()=>{$('histbox').style.display='none'}")
        await st('planer',"()=>{showPlanner()}",500)
        await st('planer z trasą',"()=>{showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}",6000)
        await st('planer – opcje',"()=>{const m=$('more');if(m)m.open=true}",400)
        print('\n'.join(sorted(set(res))) or '(brak)');print('błędy strony:',[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
