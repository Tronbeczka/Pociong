# Wersja 526: głos – „zatankuj”, samo „do domu”/„praca”/„dom” (bez adresu: podpowiedź; ulubione „Dom” – nadal ulubione), „jak szybko
# jedziemy”, „jak długo jeszcze”, powitania, samo „dodaj przystanek” (bez trasy i w jeździe)
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v526.html');VER=os.environ.get('VER','wersja 526')
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt,ms=700):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(ms)
    return [x for x in await pg.evaluate("()=>window.__sp.slice()") if not re.match(r'^(Za \d|Proszę |Teraz |Na rondzie|Zaraz )',x)]   # bez zapowiedzi nawigacji w czasie jazdy
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await fix(pg,51.1079,17.0385,30,0)
        r=await say(pg,'zatankuj',2500)
        t('„zatankuj” – szukanie stacji paliw (nie nazwa miejsca, nie „Nie rozumiem”)',r and not any(('Nie rozumiem' in x or 'wyszukać' in x) for x in r),r)
        r=await say(pg,'do domu')
        t('„do domu” bez zapisanego adresu – podpowiedź',r==['Adres domu nie jest zapisany. Zapisz go w planerze trasy.'],r)
        r=await say(pg,'praca')
        t('„praca” bez zapisanego adresu – podpowiedź',r==['Adres pracy nie jest zapisany. Zapisz go w planerze trasy.'],r)
        await pg.evaluate("()=>{favs.push({title:'Dom',label:'Dom, Wrocław',lat:51.12,lon:17.05})}")
        r=await say(pg,'dom',1200)
        t('„dom” bez adresu, z ulubionym „Dom” – pytanie o ulubione',r==['Jechać do: Dom?'],r)
        await pg.evaluate("()=>{favs.pop();$('evToast').style.display='none'}")
        r=await say(pg,'jak szybko jedziemy')
        t('„jak szybko jedziemy” – prędkość',len(r)==1 and (r[0].startswith('Stoimy') or r[0].startswith('Jedziemy') or 'GPS' in r[0]),r)
        r=await say(pg,'cześć')
        t('„cześć” – powitanie z przykładem',r==['Cześć! Powiedz na przykład „jedź do domu” albo „pomoc”.'],r)
        r=await say(pg,'dzień dobry')
        t('„dzień dobry” – „Dzień dobry!”',len(r)==1 and r[0].startswith('Dzień dobry!'),r)
        r=await say(pg,'dodaj przystanek')
        t('„dodaj przystanek” bez trasy – najpierw trasa',r==['Najpierw wyznacz trasę – przystanek dopiszę do niej.'],r)
        r=await say(pg,'jak długo jeszcze')
        t('„jak długo jeszcze” bez trasy – odpowiedź o dojeździe (nie „Nie rozumiem”)',len(r)==1 and 'Nie rozumiem' not in r[0],r)
        await pg.evaluate("()=>{places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05}}")
        await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("()=>{window.voiceCmd('do domu')}")
        ok=await until(pg,"()=>window.__sp.includes('Trasa do domu gotowa')",20000)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„do domu” z zapisanym adresem – prowadzi do domu',ok and sp[0]=='Prowadzę do domu',sp)
        await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}}")
        await pg.evaluate("()=>{$('go').click()}")
        ok=await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",15000)
        t('jazda do domu',ok)
        r=await say(pg,'dodaj przystanek')
        t('„dodaj przystanek” w jeździe – pytanie „Gdzie?” z przykładem',len(r)==1 and r[0].startswith('Gdzie? Powiedz na przykład „dodaj przystanek w Opolu”'),r)
        r=await say(pg,'cześć')
        t('„cześć” w jeździe – przykład „co przed nami”',r==['Cześć! Powiedz na przykład „co przed nami” albo „pomoc”.'],r)
        r=await say(pg,'jak długo jeszcze')
        t('„jak długo jeszcze” w jeździe – czas dojazdu',len(r)==1 and ('minut' in r[0] or 'Dojedziemy' in r[0] or 'celu' in r[0]) and 'Nie rozumiem' not in r[0],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
