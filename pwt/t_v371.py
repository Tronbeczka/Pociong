# Wersja 371: ustawienia w poziomie – działy w dwóch kolumnach (więcej widać bez przewijania), wyszukiwarka i „Osiągnięcia” tej samej szerokości co lista;
# w pionie – jedna kolumna jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v371.html');VER=os.environ.get('VER','wersja 371')
ST="""()=>{const L=$('setHome'),rows=[...L.querySelectorAll('.setRow')].filter(r=>getComputedStyle(r).display!=='none'),H=innerHeight;
  const cols=getComputedStyle(L).gridTemplateColumns.split(' ').filter(x=>x&&x!=='none').length;
  const vis=rows.filter(r=>{const q=r.getBoundingClientRect();return q.top>=0&&q.bottom<=H+1}).length;
  const w=id=>{const e=$(id);return e?Math.round(e.getBoundingClientRect().width):0};
  const ws=rows.map(r=>Math.round(r.getBoundingClientRect().width)),same=Math.max(...ws)-Math.min(...ws)<=2;   // (ukryty dział nie psuje układu – wszystkie w jednej kolumnie siatki)
  return {cols,n:rows.length,vis,same,wl:Math.round(L.getBoundingClientRect().width),ws:w('sFindW'),wa:w('achOpen')}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        res={}
        for W,H in ((844,390),(640,360),(390,844)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==844:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(600)
            r=await pg.evaluate(ST);res[W]=r
            if W>H:
                t(f'{W}×{H}: działy w dwóch kolumnach (każdy w jednej kolumnie), widać co najmniej 4 bez przewijania',r['cols']==2 and r['vis']>=4 and r['same'],r)
                t(f'{W}×{H}: wyszukiwarka i „Osiągnięcia” tej samej szerokości co lista',abs(r['ws']-r['wl'])<=2 and abs(r['wa']-r['wl'])<=2,r)
            else:
                t(f'{W}×{H}: w pionie – jedna kolumna',r['cols']<=1,r)
            await pg.evaluate("()=>{setFind('głos')}");await pg.wait_for_timeout(300)
            q=await pg.evaluate("()=>{const R=$('sFindRes');return {d:getComputedStyle(R).display,n:R.querySelectorAll('.setRow').length}}")
            t(f'{W}×{H}: wyniki wyszukiwania widoczne',q['d']!='none' and q['n']>0,q)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W}×{H}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
