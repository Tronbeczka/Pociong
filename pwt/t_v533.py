# Wersja 533: głos – „jak daleko do Krakowa” / „ile do …” – odległość do wskazanego miejsca: w linii prostej z nazwą (bez trasy i w jeździe
# do innego celu – dotąd czas dojazdu do bieżącego celu), cel trasy – czas dojazdu, dom (bez adresu – podpowiedź), brak wyników, brak sieci,
# „ile do skrętu” – manewr, „ile do końca trasy” – jak „ile do celu”
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v533.html');VER=os.environ.get('VER','wersja 533')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
def hav(a,b,c,d):
    R=6371000;dl=math.radians(c-a);dn=math.radians(d-b);x=math.sin(dl/2)**2+math.cos(math.radians(a))*math.cos(math.radians(c))*math.sin(dn/2)**2
    return 2*R*math.asin(math.sqrt(x))
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt,ms=700):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return await pg.evaluate("()=>window.__sp.slice()")
GEO="(a)=>{geocode=async q=>{window.__gq=q;if(a==='err')throw new Error('offline');return a}}"
KRK=[{'title':'Kraków','sub':'małopolskie','label':'Kraków, małopolskie','lat':50.0614,'lon':19.9366}]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await fix(pg,51.1079,17.0385,30,0)
        await pg.evaluate(GEO,KRK)
        r=await say(pg,'jak daleko do Krakowa')
        km=round(hav(51.1079,17.0385,50.0614,19.9366)/1000)
        gq=await pg.evaluate("()=>window.__gq")
        t('„jak daleko do Krakowa” bez trasy – w linii prostej, z nazwą',r==[f'Kraków – w linii prostej około {km} kilometrów.'] and gq=='Krakowa',(r,km,gq))
        r=await say(pg,'ile do domu')
        t('„ile do domu” bez adresu – podpowiedź',r==['Adres domu nie jest zapisany. Zapisz go w planerze trasy.'],r)
        await pg.evaluate("()=>{places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05}}")
        r=await say(pg,'ile kilometrów do domu')
        t('„ile kilometrów do domu” – w linii prostej (1,6 km)',len(r)==1 and re.match(r'^Dom – w linii prostej około 1,[56] kilometra\.$',r[0]),r)
        await pg.evaluate(GEO,[])
        r=await say(pg,'ile do Opola')
        t('brak wyników – „Nie znaleziono: Opola.”',r==['Nie znaleziono: Opola.'],r)
        await pg.evaluate(GEO,'err')
        r=await say(pg,'ile do Opola')
        t('brak sieci – „Nie mogę teraz wyszukać…”',r==['Nie mogę teraz wyszukać „Opola” – brak połączenia z internetem.'],r)
        r=await say(pg,'ile do skrętu')
        t('„ile do skrętu” bez trasy – „Nie ma wyznaczonej trasy”',r==['Nie ma wyznaczonej trasy'],r)
        await pg.evaluate(GEO,KRK);await pg.evaluate("()=>{window.__gq=null}")
        r=await say(pg,'ile do najbliższego pociągu')
        gq=await pg.evaluate("()=>window.__gq")
        t('„ile do najbliższego pociągu” – nadal o pociągu (bez szukania miejsca)',gq is None and len(r)==1 and 'Nie znaleziono' not in r[0] and 'linii prostej' not in r[0],(r,gq))
        r=await say(pg,'ile do korka')
        j=await pg.evaluate("()=>jamVoice()")
        t('„ile do korka” – jak „czy są korki”',r==[j],(r,j))
        await pg.evaluate("()=>{window.__gq=null}")
        r=await say(pg,'ile do najbliższej apteki')
        gq=await pg.evaluate("()=>window.__gq")
        t('„ile do najbliższej apteki” – szukane „apteki”',gq=='apteki',(r,gq))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend",20000)
        await pg.evaluate("()=>{$('go').click()}")
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",15000)
        t('jazda do Kątów Wrocławskich',ok)
        await pg.evaluate(GEO,KRK)
        r=await say(pg,'jak daleko do Krakowa')
        t('w jeździe do innego celu – „jak daleko do Krakowa” to odległość do Krakowa (nie czas dojazdu do celu)',r==[f'Kraków – w linii prostej około {km} kilometrów.'],r)
        await pg.evaluate(GEO,[{'title':'Kąty Wrocławskie','sub':'dolnośląskie','label':'Kąty Wrocławskie, dolnośląskie','lat':51.031,'lon':16.771}])
        r=await say(pg,'ile do Kątów Wrocławskich')
        e=await pg.evaluate("()=>etaText()")
        t('cel trasy – czas dojazdu jak „ile do celu”',len(r)==1 and r[0]==e and r[0].startswith('Do celu'),(r,e))
        r=await say(pg,'ile do końca trasy')
        e=await pg.evaluate("()=>etaText()")
        t('„ile do końca trasy” – jak „ile do celu”',r==[e],(r,e))
        r=await say(pg,'ile do skrętu')
        n=await pg.evaluate("()=>navRepeatTxt()")
        t('„ile do skrętu” w jeździe – najbliższy manewr',bool(n) and n in r and all(x==n or x.startswith('Za ') for x in r),(r,n))
        r=await say(pg,'ile do zjazdu na autostradę')
        n=await pg.evaluate("()=>navRepeatTxt()")
        t('„ile do zjazdu na autostradę” – najbliższy manewr',bool(n) and n in r and all(x==n or x.startswith('Za ') for x in r),(r,n))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
