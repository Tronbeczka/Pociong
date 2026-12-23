# Wersja 434: przeglądarka bez roundRect (Safari przed 16 – iOS 15) – zastępcza funkcja: zaokrąglone prostokąty rysują się (płótno i Path2D),
# etykiety tras do wyboru na mapie są, bez błędów rysowania; przeglądarka z roundRect – jej własna funkcja (bez podmiany)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v434.html');VER=os.environ.get('VER','wersja 434')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
PIX="""()=>{const out={};for(const kind of ['ctx','path']){const c=document.createElement('canvas');c.width=60;c.height=40;const g=c.getContext('2d');g.fillStyle='#000';
  if(kind==='ctx'){g.beginPath();g.roundRect(10,10,40,20,8);g.fill()}else{const P=new Path2D();P.roundRect(10,10,40,20,8);g.fill(P)}
  const a=(x,y)=>g.getImageData(x,y,1,1).data[3];out[kind]=[a(10,10),a(30,20),a(11,20),a(48,20),a(30,11),a(49,29),a(5,5)]}return out}"""
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
def pixok(v):return v[0]==0 and v[1]==255 and v[2]==255 and v[3]==255 and v[4]==255 and v[5]==0 and v[6]==0
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        nat=await pg.evaluate("()=>[String(CanvasRenderingContext2D.prototype.roundRect).includes('[native code]'),String(Path2D.prototype.roundRect).includes('[native code]')]")
        t('przeglądarka z roundRect – jej własna funkcja (bez podmiany)',nat==[True,True],nat)
        await pg.context.add_init_script("try{delete CanvasRenderingContext2D.prototype.roundRect;delete Path2D.prototype.roundRect}catch(e){}")
        await pg.reload();await pg.wait_for_timeout(1500)
        t('wersja po ponownym wczytaniu',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        st=await pg.evaluate("()=>[typeof CanvasRenderingContext2D.prototype.roundRect,typeof Path2D.prototype.roundRect,String(CanvasRenderingContext2D.prototype.roundRect).includes('[native code]')]")
        t('bez roundRect w przeglądarce – zastępcza funkcja (płótno i Path2D)',st==['function','function',False],st)
        px=await pg.evaluate(PIX)
        t('zastępcza funkcja rysuje zaokrąglony prostokąt (rogi puste, środek i boki wypełnione)',pixok(px['ctx']) and pixok(px['path']),px)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{errLog.length=0}")
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        await pg.click('#pkMap');await pg.wait_for_timeout(2200)
        lb=await pg.evaluate("()=>[(window.__altLb||[]).length,(planRoute.alts||[]).length,errLog.map(e=>e.s+': '+e.m)]")
        t('trasa na mapie z planera: etykiety tras do wyboru narysowane, bez błędów rysowania',ok and lb[1]>=2 and lb[0]==lb[1] and not lb[2],(ok,lb))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
