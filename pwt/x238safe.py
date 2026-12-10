# Bezpieczne obszary iPhone’a (wcięcie/Dynamic Island, zaokrąglone rogi, pasek „home”): które przyciski i napisy wchodzą pod nie?
# Poziomo: lewo/prawo 59 px, dół 21 px; pionowo: góra 59 px, dół 34 px (iPhone 14 Pro). Zrzuty z zaznaczonymi strefami.
# python3 x238safe.py APP TAG
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2]
OUT='/tmp/shots/safe238';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1175,16.9900)
AUDIT="""(ins)=>{const W=innerWidth,H=innerHeight,out=[];
  const vis=e=>{const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden'||+cs.opacity<0.05)return false;const r=e.getBoundingClientRect();return r.width>2&&r.height>2&&r.right>0&&r.bottom>0&&r.left<W&&r.top<H};
  const all=[...document.querySelectorAll('button,a,input,select,label,[role=button],h2,h3,b,small,span,#limv,#bmain,#bsub,#spdv,.ic')];
  const seen=new Set();
  for(const e of all){if(!vis(e))continue;let p=e,ok=true;while(p&&p!==document.body){if(getComputedStyle(p).display==='none'){ok=false;break}p=p.parentElement}if(!ok)continue;
    if(e.closest('#vmap,.leaflet-container,#splash,#sbScrim'))continue;
    const r=e.getBoundingClientRect();
    const bad=[];if(r.left<ins.l-0.5)bad.push('L'+Math.round(ins.l-r.left));if(r.right>W-ins.r+0.5)bad.push('R'+Math.round(r.right-(W-ins.r)));if(r.top<ins.t-0.5)bad.push('T'+Math.round(ins.t-r.top));if(r.bottom>H-ins.b+0.5)bad.push('B'+Math.round(r.bottom-(H-ins.b)));
    if(!bad.length)continue;
    // tylko elementy z treścią (tekst, ikona) – pomijamy tła i kontenery na całą szerokość
    if(r.width>W*0.9&&!(e.tagName==='BUTTON'))continue;
    const host=e.closest('[id]');const k=(host?host.id:'?')+'>'+e.tagName.toLowerCase()+(e.id?'#'+e.id:'');if(seen.has(k))continue;seen.add(k);
    out.push({k,t:(e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,30),bad:bad.join(' '),r:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]})}
  return out}"""
async def setins(pg,t,l,b,r):
    cdp=await pg.context.new_cdp_session(pg)
    await cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':t,'topMax':t,'left':l,'leftMax':l,'bottom':b,'bottomMax':b,'right':r,'rightMax':r}})
    await pg.wait_for_timeout(300);await pg.evaluate("()=>{try{window.fitUI&&window.fitUI()}catch(e){}}");await pg.wait_for_timeout(300)
async def mark(pg,ins):
    await pg.evaluate("""(i)=>{let d=document.getElementById('__safe');if(!d){d=document.createElement('div');d.id='__safe';d.style.cssText='position:fixed;inset:0;pointer-events:none;z-index:99999';document.body.appendChild(d)}
      d.innerHTML='';const z=(css)=>{const e=document.createElement('div');e.style.cssText='position:absolute;background:rgba(255,0,180,.28);'+css;d.appendChild(e)};
      if(i.l)z('left:0;top:0;bottom:0;width:'+i.l+'px');if(i.r)z('right:0;top:0;bottom:0;width:'+i.r+'px');if(i.t)z('left:0;right:0;top:0;height:'+i.t+'px');if(i.b)z('left:0;right:0;bottom:0;height:'+i.b+'px')}""",ins)
async def unmark(pg):
    await pg.evaluate("()=>{const d=document.getElementById('__safe');if(d)d.remove()}")
async def main():
    res={}
    async with async_playwright() as p:
        for ori,(w,h),ins in (('poziomo',(844,390),{'t':0,'l':59,'b':21,'r':59}),('pionowo',(390,844),{'t':59,'l':0,'b':34,'r':0})):
            b,pg,logs=await launch(p,w=w,h=h,lat=A[0],lon=A[1],app=APP)
            await setins(pg,ins['t'],ins['l'],ins['b'],ins['r'])
            await goto(pg,A[0],A[1],hd=270,speed=0,zoom=2.0,tilt=50,wait=1500)
            await plan(pg,B[0],B[1]);await pg.wait_for_timeout(3000)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
            for k in range(4):await fix(pg,A[0],A[1]-0.0002*k,270,9);await pg.wait_for_timeout(500)
            async def st(nm,js=None,wait=600):
                if js:await pg.evaluate(js)
                await pg.wait_for_timeout(wait)
                r=await pg.evaluate(AUDIT,ins);res[(ori,nm)]=r
                await mark(pg,ins);await pg.screenshot(path=f'{OUT}/{TAG}_{ori}_{nm}.png');await unmark(pg)
            await st('jazda')
            await st('komunikat',"()=>{evToast('Zapisano miejsce parkowania','Znajdziesz je pod lupą',null,9000)}")
            await st('ustawienia',"()=>{$('evToast').style.display='none';openSettings()}")
            await st('ustawienia_wyglad',"()=>{setCat('look')}")
            await st('planer',"()=>{closeSettings();try{showPlanner()}catch(e){$('pick').style.display='flex'}}")
            await st('szukaj',"()=>{$('pick').style.display='none';$('srchfab').click()}")
            await st('zgloszenie',"()=>{$('srchBox').style.display='none';$('repfab').click()}")
            await st('tablica',"()=>{$('repSheet').style.display='none';let b=null,bd=1e9;for(const c of xAll.values()){const d=dist(last.lat,last.lon,c.lat,c.lon);if(d<bd){bd=d;b=c}}if(b)showBoard(b)}")
            await st('alarm',"()=>{$('xBoard').style.display='none';showAlarm(23,180,'t1')}",300)
            await st('historia',"()=>{$('alarm').style.display='none';$('hist').click()}")
            await b.close()
    for (ori,nm),r in res.items():
        print('=====',ori,nm,len(r))
        for x in r:print('   ',x['bad'],'|',x['k'],'|',x['t'],'|',x['r'])
asyncio.run(main())
