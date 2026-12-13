# Wersja 248: szerokie ekrany – baner, pasek stanu i dolny najwyżej 640 px; telefony bez zmian; kolorowe kafelki nagłówków ustawień.
# APP=/tmp/app/v248.html VER="wersja 248" python3 t_v248.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v248.html');VER=os.environ.get('VER','wersja 248')
G="""()=>{const r=id=>{const x=$(id).getBoundingClientRect();return [Math.round(x.left),Math.round(x.width)]};return {ban:r('banner'),strip:r('strip'),bar:r('bar'),W:vpW()}}"""
async def scene(p,w,h):
    b,pg,logs=await launch(p,w=w,h=h,lat=51.1079,lon=17.0385,app=APP)
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
    await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2200)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    await goto(pg,51.1079,17.0385,hd=30,speed=11,zoom=1,tilt=50,wait=1000)
    return b,pg,logs
async def main():
    async with async_playwright() as p:
        res={}
        for (w,h) in ((1180,820),(820,1180),(390,844),(844,390)):
            b,pg,logs=await scene(p,w,h)
            if (w,h)==(1180,820):t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
            res[(w,h)]=await pg.evaluate(G);P(w,h,res[(w,h)])
            if (w,h)==(1180,820):
                t('bez błędów (tablet)',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
            await b.close()
        r=res[(1180,820)];t('tablet poziomo: baner i pasek stanu 640 px od 12 px, pasek dolny 640 px (dotąd cała szerokość 1180 px)',r['ban']==[12,640] and r['strip']==[12,640] and r['bar'][1]==640,r)
        r=res[(820,1180)];t('tablet pionowo: baner 640 px, pasek dolny 640 px',r['ban']==[12,640] and r['bar'][1]==640,r)
        r=res[(390,844)];t('telefon pionowo bez zmian: baner na całą szerokość, pasek dolny 370 px',r['ban']==[0,390] and r['bar']==[10,370],r)
        r=res[(844,390)];t('telefon poziomo bez zmian: baner 58% szerokości od lewej krawędzi',r['ban'][0]==0 and abs(r['ban'][1]-round(844*.58))<=1,r)
        b,pg,logs=await launch(p,app=APP)
        r=await pg.evaluate("()=>{openSettings();setCat('look');const i=document.querySelector('#settings section[data-cat=look] h3>i');const c=getComputedStyle(i);return {cls:i.className,bg:c.backgroundImage.slice(0,40),svg:!!i.querySelector('svg')}}")
        t('nagłówek działu w ustawieniach: ikona na kafelku w kolorze kategorii',r['cls']=='sIc' and 'linear-gradient' in r['bg'] and r['svg'],r)
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
