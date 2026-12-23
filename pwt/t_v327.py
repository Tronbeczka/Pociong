# Wersja 327: planer – „Najszybsza” tylko przy jednej trasie (druga o mniej niż pół minuty wolniejsza: „Podobny czas”), ostatnie cele bez powtórki
# domu i pracy, „Zapisz jako Dom” schowane, gdy cel już jest domem
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v327.html');VER=os.environ.get('VER','wersja 327')
TG="()=>[...document.querySelectorAll('#altlist .alt')].map(b=>[...b.querySelectorAll('.tg')].map(e=>e.textContent))"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!planRoute.r",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='flex'}")
        tg=await pg.evaluate("()=>{const a=planRoute.r,b=Object.assign({},a,{duration:a.duration+20,distance:a.distance+100,_xf:null}),c=Object.assign({},a,{duration:a.duration+150,distance:a.distance+900,_xf:null});planRoute.alts=[a,b,c];renderAlts();return null}")
        tg=await pg.evaluate(TG)
        t('„Najszybsza” tylko raz; trasa o 20 s wolniejsza – „Podobny czas”; o 150 s – „+3 min”',len(tg)==3 and tg[0][0]=='Najszybsza' and tg[1][0]=='Podobny czas' and tg[2][0]=='+3 min' and sum(x.count('Najszybsza') for x in tg)==1,tg)
        await pg.evaluate("()=>{const a=planRoute.r,b=Object.assign({},a,{duration:a.duration+20,distance:a.distance-600,_xf:null});planRoute.alts=[a,b];renderAlts()}")
        tg=await pg.evaluate(TG)
        t('podobny czas i wyraźnie krótsza: „Podobny czas” i „Najkrótsza”',len(tg)==2 and tg[0][0]=='Najszybsza' and tg[1][:2]==['Podobny czas','Najkrótsza'],tg)
        r=await pg.evaluate("""()=>{places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05};places.work=null;
          places.recent=[{label:'Dom, Wrocław',lat:51.12001,lon:17.05002},{label:'Rynek, Wrocław',lat:51.11,lon:17.032}];
          F.to.pt={lat:51.12,lon:17.05,label:'Dom, Wrocław'};renderChips();
          return {c:[...$('chips').querySelectorAll('button span')].map(x=>x.textContent),s:[...$('savebar').querySelectorAll('button span')].map(x=>x.textContent)}}""")
        t('ostatnie cele bez powtórki domu: „Dom”, „Praca”, „Rynek”',r['c']==['Dom','Praca','Rynek'],r)
        t('cel = dom: bez „Zapisz jako Dom”, jest „Zapisz jako Praca”',[x for x in r['s'] if x!='Zapisz w ulubionych']==['Zapisz jako Praca'],r)   # (wersja 416: obok także „Zapisz w ulubionych”)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
