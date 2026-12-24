# Wersja 362: sama nazwa miejsca głosem – „Jechać do: Kraków?” (okienko „Jedź” / „Nie”, odpowiedź „tak”); wynik niepasujący do wypowiedzi,
# polecenia i pytania – „Nie rozumiem” jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v362.html');VER=os.environ.get('VER','wersja 362')
async def ask(pg,txt,ms=5000):
    await pg.evaluate("()=>{window.__sp=[];window.__gq=null}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()")
STUB="""()=>{const R={'kraków':[{lat:50.0614,lon:19.9366,title:'Kraków',sub:'małopolskie',label:'Kraków'}],'dzień dobry':[{lat:51.1,lon:17.0,title:'Dobra',sub:'Wrocław',label:'Dobra, Wrocław'}],'piękny dzień':[{lat:51.1,lon:17.0,title:'Dobra',sub:'Wrocław',label:'Dobra, Wrocław'}],
  'galeria dominikańska':[{lat:51.108,lon:17.04,title:'Galeria Dominikańska',sub:'Wrocław',label:'Galeria Dominikańska, Wrocław'}]};
  geocode=async q=>{window.__gq=q;return R[q.toLowerCase()]||[]};planRoute=async()=>{window.__pl=F.to.el.value;return true};voiceGo=()=>{window.__vg=(window.__vg||0)+1}}"""
TO="()=>({vis:getComputedStyle($('evToast')).display!=='none',t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent)})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate(STUB)
        sp=await ask(pg,'Kraków');q=await pg.evaluate(TO)
        t('„Kraków” – pytanie „Jechać do: Kraków?” głosem i w okienku z „Jedź” i „Nie”, z odległością',sp==['Jechać do: Kraków?'] and q['vis'] and q['t1']=='Jechać do: Kraków?' and q['b']==['Jedź','Nie'] and 'km stąd' in q['t2'] and 'małopolskie' in q['t2'],(sp,q))
        sp=await ask(pg,'tak');await pg.wait_for_timeout(400)
        r=await pg.evaluate("()=>({pl:window.__pl,vg:window.__vg,to:F.to.pt&&F.to.pt.lat})");sp=await pg.evaluate("()=>window.__sp.slice()")
        t('… „tak” – trasa do Krakowa i odliczanie do ruszenia',r['pl']=='Kraków' and r['vg']==1 and abs(r['to']-50.0614)<1e-6 and 'Trasa do: Kraków' in sp,(r,sp))
        sp=await ask(pg,'Galeria Dominikańska');q=await pg.evaluate(TO)
        t('„Galeria Dominikańska” – pytanie o nazwę z dwóch słów',sp==['Jechać do: Galeria Dominikańska?'] and q['vis'],(sp,q))
        sp=await ask(pg,'nie');q=await pg.evaluate(TO);r=await pg.evaluate("()=>window.__vg")
        t('… „nie” – okienko znika, bez trasy',not q['vis'] and r==1,(sp,q,r))
        sp=await ask(pg,'piękny dzień')
        t('„piękny dzień” (wynik „Dobra” nie pasuje do wypowiedzi) – „Nie rozumiem”',len(sp)==1 and sp[0].startswith('Nie rozumiem'),sp)   # od wersji 526 „dzień dobry” to powitanie (bez szukania miejsca) – dopasowanie wyniku sprawdza inna fraza
        sp=await ask(pg,'zrób mi kawę');gq=await pg.evaluate("()=>window.__gq")
        t('„zrób mi kawę” – „Nie rozumiem”, bez szukania miejsca',len(sp)==1 and sp[0].startswith('Nie rozumiem') and gq is None,(sp,gq))
        sp=await ask(pg,'ile mam paliwa w baku teraz')
        t('pytanie („ile …”) – bez szukania miejsca',await pg.evaluate("()=>window.__gq")is None,sp)
        sp=await ask(pg,'Abcdefgh')
        t('nieznana nazwa (brak wyników) – „Nie rozumiem”',len(sp)==1 and sp[0].startswith('Nie rozumiem'),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
