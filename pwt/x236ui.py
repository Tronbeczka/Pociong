# Przegląd ekranów: ustawienia (każda kategoria, przewijane), planowanie trasy, wyszukiwanie, tablica przejazdu – dzień i noc
# python3 x236ui.py APP TAG [noc 0/1]
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2];NIGHT=len(sys.argv)>3 and sys.argv[3]=='1'
OUT='/tmp/shots/ui236';os.makedirs(OUT,exist_ok=True)
CATS=['look','snd','car','drive','comm','data','about','adv','clips','diag','own']
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,app=APP,night=NIGHT)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
        await pg.evaluate("()=>{OWNER=true;try{ownApply()}catch(e){}}")
        await pg.evaluate("()=>openSettings()");await pg.wait_for_timeout(500)
        n=0
        await pg.screenshot(path=f'{OUT}/{TAG}_{"n" if NIGHT else "d"}_00_home.png')
        for c in CATS:
            await pg.evaluate("(c)=>setCat(c)",c);await pg.wait_for_timeout(350)
            H=await pg.evaluate("()=>{const b=document.querySelector('#settings .sBody');return [b.scrollHeight,b.clientHeight]}")
            pages=min(4,max(1,-(-H[0]//max(1,H[1]-80))))
            for k in range(pages):
                await pg.evaluate("(y)=>{document.querySelector('#settings .sBody').scrollTop=y}",k*(H[1]-80));await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{OUT}/{TAG}_{"n" if NIGHT else "d"}_{CATS.index(c)+1:02d}_{c}_{k}.png');n+=1
        await pg.evaluate("()=>closeSettings()");await pg.wait_for_timeout(300)
        # planowanie trasy
        await pg.evaluate("()=>{try{showPlanner()}catch(e){$('pick').style.display='flex'}}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/{TAG}_{"n" if NIGHT else "d"}_20_planner.png')
        await pg.evaluate("()=>{try{hidePlanner()}catch(e){$('pick').style.display='none'}}");await pg.wait_for_timeout(300)
        # wyszukiwanie
        await pg.evaluate("()=>{try{$('srchfab').click()}catch(e){}}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/{TAG}_{"n" if NIGHT else "d"}_21_search.png')
        print(TAG,'zrzutów',n+3,'errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m,e.w])"),'logs',logs[:3])
        await b.close()
asyncio.run(main())
