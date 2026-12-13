# karta pociągu (wypełniona ręcznie – do oceny wyglądu): daleko / średnio / blisko, dzień i noc; przekroczenie prędkości
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
OUT='/tmp/shots/alert';os.makedirs(OUT,exist_ok=True);N='n' if NIGHT else 'd'
FILL="""(k)=>{const c=$('tcard');c.style.display='flex';c.className=k;$('tarr').style.visibility='visible';$('tname').textContent='IC 3820 Karkonosze';$('tdist').textContent=k==='near'?'1,2 km':k==='mid'?'3,4 km':'8,6 km';
 $('tmeta').textContent='po torze do przejazdu (za 450 m)';const m2=$('tmeta2');m2.textContent='';const pill=document.createElement('i');pill.className='tq live';pill.textContent='na żywo';const nw=document.querySelector('#alarm')&&/wersja 24[0-6]/.test($('ver').textContent);if(nw){m2.append(pill);m2.append('96 km/h · ')}else $('tname').prepend(pill);const b=document.createElement('b');b.textContent=k==='near'?'ok. 40 s':k==='mid'?'ok. 2 min':'ok. 6 min';m2.append(b);if(!nw)m2.append(' · 96 km/h · opóźnienie 3 min');try{window.fitUI&&fitUI()}catch(e){}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1079,lon=17.0385,night=NIGHT,app=APP)
        await goto(pg,51.1079,17.0385,hd=0,speed=11,zoom=1,tilt=50,wait=1500)
        await pg.evaluate("()=>{window.updTrainCard=()=>{}}")
        for k in ('far','mid','near'):
            await pg.evaluate(FILL,k);await pg.wait_for_timeout(400);await pg.screenshot(path=f'{OUT}/{TAG}_{N}_tc_{k}.png')
        await pg.evaluate("()=>{const s=$('speed');s.classList.add('over');$('spd').textContent='67'}");await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/{TAG}_{N}_over.png')
        print('errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m]).slice(-4)"),logs[:3])
        await b.close()
asyncio.run(main())
