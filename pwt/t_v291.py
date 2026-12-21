# Wersja 291: „Co nowego” – wpisy 285–290 (lista w okienku liczona z tablicy NEWS testowanej wersji – wersja 300)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v291.html');VER=os.environ.get('VER','wersja 291')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def news(p,seen):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':str(seen)})
    q=None
    for _ in range(24):
        q=await pg.evaluate(DLG)
        if q:break
        await pg.wait_for_timeout(500)
    v=await pg.evaluate("()=>document.getElementById('ver').textContent")
    exp=await pg.evaluate("(s)=>{const L=NEWS.filter(x=>x[0]>s).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}",seen)
    nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=285&&x[0]<=290).map(x=>x[0]+' '+x[1])")
    err=[l for l in logs if 'pageerror' in l]
    await b.close()
    return v,q,err,exp,nw
async def main():
    t=T()
    async with async_playwright() as p:
        v,q,err,exp,nw=await news(p,284)
        t('wersja',v==VER)
        # (wersja 300) lista rośnie z każdą wersją – wpisy 285–290 sprawdzamy w tablicy NEWS, okienko – z oczekiwaną listą z tej tablicy
        t('wpisy 285–290: „Przed nami” z godziną, „Gdzie jestem”, polszczyzna',[x[:3] for x in nw]==['290','289','287'] and nw[0].startswith('290 „Przed nami”: godzina przyjazdu') and nw[1].startswith('289 „Gdzie jestem”') and nw[2].startswith('287 Poprawniejsza polszczyzna'),nw)
        t('od 284: nowości od najnowszej',q==exp,(q,exp))
        v,q,err2,exp,nw=await news(p,280)
        t('od 280: najwyżej 7 nowości (i „…więcej”, gdy jest ich więcej)',q==exp and len(q)<=8,(q,exp))
        t('bez błędów strony',not err and not err2,(err+err2)[:3])
    t.end()
asyncio.run(main())
