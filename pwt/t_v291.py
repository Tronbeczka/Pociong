# Wersja 291: „Co nowego” – wpisy 285–290 (od 284: trzy nowe; od 280: sześć, bez „…więcej”)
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
    err=[l for l in logs if 'pageerror' in l]
    await b.close()
    return v,q,err
async def main():
    t=T()
    async with async_playwright() as p:
        v,q,err=await news(p,284)
        t('wersja',v==VER)
        t('od 284: „Przed nami” z godziną, „Gdzie jestem”, polszczyzna – od najnowszej',q and len(q)==3 and q[0].startswith('„Przed nami”: godzina przyjazdu') and q[1].startswith('„Gdzie jestem”') and q[2].startswith('Poprawniejsza polszczyzna'),q)
        v,q,err2=await news(p,280)
        t('od 280: sześć nowości, bez „…więcej”',q and len(q)==6 and not any(x.startswith('…') for x in q),q)
        t('bez błędów strony',not err and not err2,(err+err2)[:3])
    t.end()
asyncio.run(main())
