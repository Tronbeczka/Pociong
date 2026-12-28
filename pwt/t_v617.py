# Wersja 617: przyciski podglądu miejsca („Prowadź tutaj”, „Zapisz to miejsce”, „Wróć do mojej pozycji (GPS)”) nie nachodzą na siebie ani na
# przyciski mapy – na różnych ekranach i przy powiększonym interfejsie; dotąd zachodziły na siebie (9–61 px)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v617.html');VER=os.environ.get('VER','wersja 617')
JS="""()=>{const ids=['brwGo','brwFav','brwBack'],R=ids.map(id=>{const r=$(id).getBoundingClientRect();return {id,l:r.left,t:r.top,r:r.right,b:r.bottom}});
  const others=[...document.querySelectorAll('button,a')].filter(e=>!ids.includes(e.id)&&!e.closest('#brwGo,#brwFav,#brwBack,#evToast')&&getComputedStyle(e).display!=='none'&&getComputedStyle(e).visibility!=='hidden'&&e.offsetParent!==null)
    .map(e=>{const r=e.getBoundingClientRect();return {id:e.id||e.className||e.tagName,l:r.left,t:r.top,r:r.right,b:r.bottom}}).filter(o=>o.r-o.l>4&&o.b-o.t>4&&o.b>0&&o.t<innerHeight);
  const hit=[];for(const a of R)for(const o of others){const ix=Math.min(a.r,o.r)-Math.max(a.l,o.l),iy=Math.min(a.b,o.b)-Math.max(a.t,o.t);if(ix>1&&iy>1)hit.push(a.id+'×'+String(o.id).slice(0,20))}
  for(let i=0;i<2;i++)if(R[i].b>R[i+1].t+.5)hit.push(R[i].id+'×'+R[i+1].id+' '+Math.round(R[i].b-R[i+1].t));
  const vis=R.every(a=>a.l>=0&&a.r<=innerWidth&&a.t>=0&&a.b<=innerHeight);
  return {hit,vis,R:R.map(a=>[a.id,Math.round(a.l),Math.round(a.t),Math.round(a.r-a.l),Math.round(a.b-a.t)])}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        first=True
        for w,h,ui in ((390,844,'0'),(360,740,'0'),(320,568,'0'),(412,915,'0'),(390,844,'2')):
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','uiSize':ui})
            if first:t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER);first=False
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=0,wait=600)
            await pg.evaluate("()=>{enterBrowse({title:'Rynek',sub:'',label:'Rynek, Wrocław',lat:51.1099,lon:17.0326})}")
            await pg.wait_for_timeout(1300)
            await pg.evaluate("()=>{$('evToast').style.display='none'}")
            r=await pg.evaluate(JS)
            t(f'{w}×{h}'+(' (duży interfejs)' if ui=='2' else '')+': przyciski podglądu nie nachodzą na siebie ani na przyciski mapy, całe na ekranie',not r['hit'] and r['vis'],r)
            if w==390 and ui=='0':
                # obrót ekranu (zmiana rozmiaru) – nadal bez nachodzenia
                await pg.set_viewport_size({'width':360,'height':740});await pg.wait_for_timeout(700)
                r=await pg.evaluate(JS)
                t('po zmianie rozmiaru okna (390→360) – nadal bez nachodzenia',not r['hit'] and r['vis'],r)
                await pg.evaluate("()=>{$('brwFav').click()}");await pg.wait_for_timeout(1900)
                r=await pg.evaluate(JS)
                t('po „Zapisz to miejsce” (napis „Zapisano” i z powrotem) – bez nachodzenia',not r['hit'],r)
            err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
