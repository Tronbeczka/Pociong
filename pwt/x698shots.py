# Wersja 698: zdjęcia planera z ramką „Przepisy za granicą” (Racibórz → Wiedeń w styczniu, z e-winietą) – mały, średni, poziomy ekran, dzień i noc,
# największy interfejs; sprawdza, czy nic nie wystaje poza ramkę i czy nagłówek ma co najmniej 44 px wysokości
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
src=open('/tmp/pwt/t_v682.py').read();i=src.index('CASES=[');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v682.html');VER=os.environ.get('VER','wersja 682')","APP=None;VER=None"),'t682','exec'),M)
APP=sys.argv[1] if len(sys.argv)>1 else '/tmp/app/v699.html'
OUT='/tmp/shots/x698';os.makedirs(OUT,exist_ok=True)
Y=datetime.date.today().year+1
A=(50.09,18.22);B=(48.21,16.37)
async def main():
    bad=0
    async with async_playwright() as p:
        for (w,h,night,ui) in ((320,568,False,0),(390,844,False,0),(390,844,True,0),(844,390,False,0),(844,390,True,0),(390,844,False,2)):
            M['SC'].update(a=A,b=B,st=[('',False),('D1',True)])
            ls={'wxMap':'false','xhint':'true'}
            if ui:ls['uiSize']=str(ui)
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=A[0],lon=A[1],app=APP,ls=ls,routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
            await goto(pg,A[0],A[1],hd=200,speed=0,zoom=1,tilt=50,wait=300)
            if night:await pg.evaluate("()=>{night=true;applyNight()}")
            await pg.evaluate("(d)=>{$('dep').value=d;showPlanner()}",f'{Y}-01-15T10:00');await pg.wait_for_timeout(300)
            await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Wiedeń',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(B))
            for _ in range(80):
                if await pg.evaluate("()=>!!$('zginfo').textContent&&!!$('vginfo').textContent"):break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(500)
            nm=f'{w}x{h}'+('_noc' if night else '')+(f'_ui{ui}' if ui else '')
            await pg.evaluate("()=>{$('zginfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(250)
            await pg.screenshot(path=f'{OUT}/ramka_{nm}.png')
            ov=await pg.evaluate("""()=>{const e=$('zginfo'),r=e.getBoundingClientRect(),s=e.querySelector('summary'),q=s&&s.getBoundingClientRect();
              return {w:Math.round(r.width),h:Math.round(r.height),sum:q?Math.round(q.height):0,open:!!(e.querySelector('details')||{}).open,sw:document.documentElement.scrollWidth>innerWidth,
                over:[...e.querySelectorAll('*')].some(x=>{const z=x.getBoundingClientRect();return z.right>r.right+1||z.left<r.left-1}),fs:getComputedStyle(e).fontSize}}""")
            good=ov['w']>0 and ov['open'] and ov['sum']>=44 and not ov['over'] and not ov['sw']
            if not good:bad+=1
            print(nm,'OK' if good else 'BŁĄD',ov,[l for l in logs if 'pageerror' in l][:2])
            await b.close()
    print('WYNIK:','OK' if not bad else f'BŁĘDÓW {bad}')
asyncio.run(main())
