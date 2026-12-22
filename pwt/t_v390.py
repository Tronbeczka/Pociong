# Wersja 390: szerokie ekrany – „Osiągnięcia” szerokości listy ustawień, wyszukiwarka jako panel z lewej od 700 px, zgłoszenia i tablica
# odjazdów wyśrodkowane na tablecie; na telefonie bez zmian
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v390.html');VER=os.environ.get('VER','wersja 390')
R="(id)=>{const r=$(id).getBoundingClientRect();return [Math.round(r.left),Math.round(r.width)]}"
async def main():
    t=T()
    async with async_playwright() as p:
        for (w,h) in ((1024,768),(768,1024),(390,844),(844,390)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if w==1024:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(600)
            a=await pg.evaluate(R,'achOpen');l=await pg.evaluate("()=>{const e=[...document.querySelectorAll('#settings .setList')].find(x=>x.getBoundingClientRect().width>0);const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.width)]}")
            t(f'{w}×{h}: „Osiągnięcia” tej samej szerokości co lista działów',abs(a[0]-l[0])<=1 and abs(a[1]-l[1])<=1,(a,l))
            await pg.evaluate("()=>closeSettings()");await pg.wait_for_timeout(400)
            await pg.click('#srchfab');await pg.wait_for_timeout(400)
            s=await pg.evaluate(R,'srchBox')
            t(f'{w}×{h}: wyszukiwarka '+('panel z lewej do 640 px' if w>=700 else 'na całą szerokość'),s==([0,640] if w>=700 else [0,w]),s)
            await pg.evaluate("()=>$('srchX').click()");await pg.wait_for_timeout(300)
            await pg.click('#repfab');await pg.wait_for_timeout(500)
            r=await pg.evaluate(R,'repSheet')
            if w>=900 and h>540:ok=r==[(w-680)//2,680]
            elif h<=540:ok=r[0]+r[1]==w and r[1]<w   # telefon w poziomie: panel z prawej (bez zmian)
            else:ok=r==[0,w]
            t(f'{w}×{h}: „Zgłoś zdarzenie” '+('wyśrodkowane, 680 px' if w>=900 and h>540 else 'bez zmian'),ok,r)
            await pg.evaluate("()=>$('repCancel').click()")
            err=[x for x in logs if 'pageerror' in x]
            t(f'{w}×{h}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
