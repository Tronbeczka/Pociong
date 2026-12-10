# Czy przyciski w ustawieniach otwierają panel, który widać (nie pod ustawieniami)?
# python3 x237pan.py APP TAG
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2]
OUT='/tmp/shots/pan237';os.makedirs(OUT,exist_ok=True)
BTN={'data':['hist','xstat','xwatch','share','sharePos','parkSave','parkShow','liveShare','gpxRoute'],'about':['about','report','bbList'],
     'diag':['liveChk','d3Chk','fpsCopy','errBtn','logan'],'drive':['hudBtn'],'comm':['evChk','grpGen']}
PANELS="['histbox','xBoard','repSheet','dlg','achv','srchBox','pick','hud','ownDlg','alarm','wait','bbBox','logPanel']"
CHK="""(id)=>{const P=%s;const vis=e=>{if(!e)return false;const c=getComputedStyle(e);if(c.display==='none'||c.visibility==='hidden')return false;const r=e.getBoundingClientRect();return r.width>20&&r.height>20};
  const out={settings:$('settings').classList.contains('open'),cat:$('settings').dataset.cat,open:[]};
  for(const p of P){const e=$(p);if(vis(e)){const r=e.getBoundingClientRect();const x=r.left+r.width/2,y=r.top+Math.min(r.height/2,60);const t=document.elementFromPoint(x,y);out.open.push({p,top:!!t&&(e===t||e.contains(t)),z:getComputedStyle(e).zIndex,hit:t?(t.id||t.className||t.tagName):null})}}
  // inne nowe elementy na wierzchu (np. dynamiczne panele): co jest w środku ekranu
  const t=document.elementFromPoint(innerWidth/2,innerHeight/2);out.center=t?((t.closest('[id]')||{}).id||t.tagName):null;
  out.toast=getComputedStyle($('evToast')).display!=='none'?$('evT1').textContent:null;
  return out}"""%PANELS
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,app=APP)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
        await pg.evaluate("()=>{OWNER=true;try{ownApply()}catch(e){}}")
        res=[]
        for cat,ids in BTN.items():
            for i in ids:
                await pg.evaluate("(c)=>{for(const p of %s){const e=$(p);if(e&&p!=='dlg'&&p!=='achv')e.style.display='none'}try{$('achv').classList.remove('open')}catch(e){}$('evToast').style.display='none';openSettings();setCat(c)}"%PANELS,cat)
                await pg.wait_for_timeout(250)
                ok=await pg.evaluate("(i)=>{const e=$(i);if(!e)return 'brak';const c=getComputedStyle(e);if(c.display==='none'||e.offsetParent===null)return 'ukryty';e.click();return 'klik'}",i)
                await pg.wait_for_timeout(900)
                r=await pg.evaluate(CHK,i)
                res.append((cat,i,ok,r));print(cat,i,ok,r,flush=True)
                await pg.screenshot(path=f'{OUT}/{TAG}_{cat}_{i}.png')
                # zamknij okno dialogowe, jeśli jest
                await pg.evaluate("()=>{const d=$('dlg');if(d&&getComputedStyle(d).display!=='none'){const b=d.querySelector('button.sec,button[data-no],button:last-child');if(b)b.click()}}")
                await pg.wait_for_timeout(200)
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m,e.w])"))
        await b.close()
asyncio.run(main())
