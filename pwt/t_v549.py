# Wersja 549: najbliższy komisariat policji – „gdzie jest policja?” (odpowiedź z nazwą i odległością, okienko „Policja w pobliżu” z „Prowadź”,
# ikona policji), zapytanie: amenity=police w promieniu 20 km, „jedź na policję” – trasa do komisariatu; samo „policja” – nadal pytanie
# o zgłoszenie (wersja 545); brak komisariatów – „W pobliżu nie ma komisariatów policji na mapie.”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v549.html');VER=os.environ.get('VER','wersja 549')
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent)}:null"
async def ask(pg,txt,n=1,ms=20000):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("(n)=>window.__sp.length>=n",n):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate(TOAST)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("""()=>{window.__q=[];window.__none=false;fetchOverpass=async q=>{window.__q.push(q);const la=last.lat,lo=last.lon;
          return {elements:/amenity=police/.test(q)&&!window.__none?[{type:'node',id:7,lat:la+0.01,lon:lo,tags:{amenity:'police',name:'Komisariat Policji Wrocław-Stare Miasto'}},{type:'node',id:8,lat:la+0.05,lon:lo,tags:{amenity:'police'}}]:[]}}}""")
        sp,q=await ask(pg,'gdzie jest policja')
        t('„gdzie jest policja” – najbliższy komisariat z nazwą i odległością',sp==['Najbliższy komisariat policji: Komisariat Policji Wrocław-Stare Miasto, kilometr stąd.'],sp)
        t('… okienko „Policja w pobliżu” z „Prowadź”',q is not None and q['t1']=='Policja w pobliżu' and q['b']==['Prowadź'] and q['t2'].startswith('Komisariat Policji Wrocław-Stare Miasto · 1,1 km'),q)
        qs=await pg.evaluate("()=>window.__q.slice()")
        t('… zapytanie: amenity=police w promieniu 20 km',len(qs)==1 and 'around:20000' in qs[0] and 'amenity=police' in qs[0],qs)
        sp,q=await ask(pg,'policja')
        t('samo „policja” – nadal pytanie o zgłoszenie',sp==['Zgłosić policję?'],sp)
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        sp,q=await ask(pg,'jedź na policję',2)
        ok=False
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!!endPt&&Math.abs(endPt.lat-(last.lat+0.01))<0.002"):ok=True;break
            await pg.wait_for_timeout(250)
        t('„jedź na policję” – trasa do najbliższego komisariatu',ok and sp[:1]==['Wyznaczam trasę: Komisariat Policji Wrocław-Stare Miasto, kilometr stąd.'],(ok,sp))
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){};nb2C={};window.__none=true}")
        sp,q=await ask(pg,'najbliższy komisariat')
        t('brak komisariatów – „W pobliżu nie ma komisariatów policji na mapie.”',sp==['W pobliżu nie ma komisariatów policji na mapie.'],sp)
        vh=await pg.evaluate("()=>VHELP[VHT.indexOf('W nagłej sytuacji')].includes('Gdzie jest policja?')")
        t('pomoc głosowa – „Gdzie jest policja?” w grupie „W nagłej sytuacji”',vh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
