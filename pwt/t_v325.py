# Wersja 325: trasa wyznaczona głosem przy otwartym planerze rusza sama po 8 s („Jedź · 8” … „Jedź · 1”), dotknięcie planera zatrzymuje odliczanie;
# przy schowanym planerze (jazda) – bez odliczania
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v325.html');VER=os.environ.get('VER','wersja 325')
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'type':'Feature','geometry':{'type':'Point','coordinates':[17.0195,51.0945]},'properties':{'name':'Sky Tower','city':'Wrocław'}}]}))
async def ask(pg,txt,n=2,ms=20000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("(n)=>window.__sp.length>=n",n):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(200)
    return await pg.evaluate("()=>window.__sp.slice()")
ST="()=>({go:$('go').textContent,pick:getComputedStyle($('pick')).display,route:!!route,w:watchId!=null,pv:!!window.preview})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05};places.work={label:'Praca, Wrocław',lat:51.09,lon:17.0}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        # ekran startowy: planer otwarty, GPS wyłączony
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400)
        s0=await pg.evaluate(ST)
        sp=await ask(pg,'jedź do domu')
        s1=await pg.evaluate(ST)
        t('„jedź do domu” przy otwartym planerze: „Trasa do domu gotowa”, na przycisku odliczanie „Jedź · 8”',sp==['Prowadzę do domu','Trasa do domu gotowa'] and s1['pick']!='none' and s1['go'] in ('Jedź · 8','Jedź · 7'),(s0,sp,s1))
        await pg.wait_for_timeout(2100)
        s2=await pg.evaluate(ST)
        t('… odliczanie trwa („Jedź · 6” / „· 5”)',s2['go'] in ('Jedź · 6','Jedź · 5') and s2['pick']!='none',s2)
        await pg.wait_for_timeout(6800)
        s3=await pg.evaluate(ST)
        t('… po 8 s jazda: planer schowany, GPS włączony, trasa, napis „Jedź” wrócił',s3['pick']=='none' and s3['w'] and s3['route'] and not s3['pv'] and s3['go']=='Jedź',s3)
        # dotknięcie planera zatrzymuje odliczanie
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400)
        sp=await ask(pg,'jedź do pracy')
        s1=await pg.evaluate(ST)
        await pg.evaluate("()=>{$('pick').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))}");await pg.wait_for_timeout(300)
        s2=await pg.evaluate(ST)
        await pg.wait_for_timeout(8800)
        s3=await pg.evaluate(ST)
        t('dotknięcie planera: odliczanie zatrzymane, planer zostaje',s1['go'] in ('Jedź · 8','Jedź · 7') and s2['go']=='Jedź' and s3['pick']!='none' and s3['go']=='Jedź',(s1,s2,s3))
        # „jedź do Sky Tower” – także odliczanie
        sp=await ask(pg,'jedź do Sky Tower')
        s1=await pg.evaluate(ST)
        t('„jedź do Sky Tower”: odliczanie na „Jedź”',[x.lower() for x in sp[:1]]+sp[1:]==['szukam: sky tower','Trasa do: Sky Tower'] and s1['go'] in ('Jedź · 8','Jedź · 7'),(sp,s1))
        await pg.wait_for_timeout(9000)
        s2=await pg.evaluate(ST)
        t('… po 8 s jazda',s2['pick']=='none' and s2['w'] and s2['route'],s2)
        # w czasie jazdy (planer schowany) – bez odliczania
        sp=await ask(pg,'jedź do domu')
        s1=await pg.evaluate(ST)
        t('w czasie jazdy: nowa trasa bez odliczania (planer schowany)',sp==['Prowadzę do domu','Trasa do domu gotowa'] and s1['go']=='Jedź' and s1['pick']=='none' and s1['route'],(sp,s1))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
