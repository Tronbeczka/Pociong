# Wersja 646: podgląd miejsca na niskim ekranie – przyciski nie wchodzą pod górny pasek: „Zapisz to miejsce” i „Wróć do mojej pozycji” w jednym
# wierszu, „Prowadź tutaj” tuż nad nimi, godziny otwarcia nad nim (albo obok, albo schowane, gdy brak miejsca); pionowo – kolumna jak dotąd;
# po obróceniu ekranu układ liczony od nowa
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v646.html');VER=os.environ.get('VER','wersja 646')
OUT='/tmp/shots/v646';os.makedirs(OUT,exist_ok=True)
GEO="""()=>{const q=id=>{const e=$(id);if(!e)return null;const r=e.getBoundingClientRect(),s=getComputedStyle(e);return {l:r.left,t:r.top,r:r.right,b:r.bottom,cx:(r.left+r.right)/2,cy:(r.top+r.bottom)/2,
  on:s.display!=='none'&&s.visibility!=='hidden'}};return {ban:q('banner'),go:q('brwGo'),fav:q('brwFav'),back:q('brwBack'),oh:q('brwOh'),W:innerWidth,H:innerHeight}}"""
def ov(a,b):return a and b and a['on'] and b['on'] and min(a['r'],b['r'])-max(a['l'],b['l'])>1 and min(a['b'],b['b'])-max(a['t'],b['t'])>1
async def browse(pg):
    await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000;enterBrowse({title:'Sklep z dość długą nazwą',sub:'',label:'Sklep',lat:51.11,lon:17.03,oh:'Mo-Sa 06:00-22:00'})}")
    await pg.wait_for_timeout(1100)
    return await pg.evaluate(GEO)
def ok_common(g):
    items=[g['go'],g['fav'],g['back']]+([g['oh']] if g['oh'] and g['oh']['on'] else [])
    under=[k for k in ('go','fav','back','oh') if g[k] and g[k]['on'] and g[k]['t']<g['ban']['b']-1]
    pairs=[(a,b) for i,a in enumerate(('go','fav','back','oh')) for b in ('go','fav','back','oh')[i+1:] if ov(g[a],g[b])]
    inside=all(x['l']>=0 and x['r']<=g['W'] and x['t']>=0 and x['b']<=g['H'] for x in items)
    return under,pairs,inside
async def main():
    t=T()
    async with async_playwright() as p:
        # poziomo, powiększony interfejs
        b,pg,logs=await launch(p,w=844,h=390,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{document.body.classList.add('ui2')}")
        g=await browse(pg);u,pr,ins=ok_common(g)
        t('poziomo, powiększony interfejs: żaden przycisk pod górnym paskiem, bez nachodzenia, w ekranie',not u and not pr and ins,(u,pr,ins,g))
        t('„Zapisz” i „Wróć” w jednym wierszu (środki na tej samej wysokości), „Prowadź tutaj” nad nimi',abs(g['fav']['cy']-g['back']['cy'])<=2 and g['go']['b']<=min(g['fav']['t'],g['back']['t']),g)
        await pg.screenshot(path=f'{OUT}/land_ui2_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{$('brwBack').click();document.body.classList.remove('ui2')}");await pg.wait_for_timeout(400)
        g=await browse(pg);u,pr,ins=ok_common(g)
        t('poziomo: godziny otwarcia widoczne, nic pod paskiem, bez nachodzenia',g['oh']['on'] and not u and not pr and ins,(u,pr,g))
        await pg.screenshot(path=f'{OUT}/land_{VER.split()[-1]}.png')
        # obrót do pionu – kolumna
        await pg.set_viewport_size({'width':390,'height':844});await pg.wait_for_timeout(900)
        g=await pg.evaluate(GEO);u,pr,ins=ok_common(g)
        col=all(abs(g[k]['cx']-g['W']/2)<=2 for k in ('go','fav','back','oh')) and g['oh']['b']<=g['go']['t'] and g['go']['b']<=g['fav']['t'] and g['fav']['b']<=g['back']['t']
        t('po obróceniu do pionu: kolumna na środku (godziny, „Prowadź”, „Zapisz”, „Wróć”), bez nachodzenia',col and not u and not pr and ins,(u,pr,g))
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(900)
        g=await pg.evaluate(GEO);u,pr,ins=ok_common(g)
        t('z powrotem poziomo: znowu bez nachodzenia i bez przycisków pod paskiem',not u and not pr and ins,(u,pr,g))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await pg.evaluate("()=>{clkOff=0}")
        await b.close()
        # wolny telefon (procesor 6× wolniejszy): układ liczony po animacji wejścia – też bez nachodzenia
        b,pg,logs=await launch(p,w=844,h=390,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{document.body.classList.add('ui2')}")
        cdp=await pg.context.new_cdp_session(pg);await cdp.send('Emulation.setCPUThrottlingRate',{'rate':6})
        await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000;enterBrowse({title:'Sklep z dość długą nazwą',sub:'',label:'Sklep',lat:51.11,lon:17.03,oh:'Mo-Sa 06:00-22:00'})}")
        await pg.wait_for_timeout(3500)
        await cdp.send('Emulation.setCPUThrottlingRate',{'rate':1});await pg.wait_for_timeout(300)
        g=await pg.evaluate(GEO);u,pr,ins=ok_common(g)
        t('wolny telefon (procesor 6× wolniejszy), poziomo z powiększonym interfejsem: bez nachodzenia i bez przycisków pod paskiem',not u and not pr and ins,(u,pr,g))
        await pg.evaluate("()=>{clkOff=0}")
        await b.close()
        # pionowo od początku – układ jak dotąd (kolumna)
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        g=await browse(pg)
        st=await pg.evaluate("()=>['brwGo','brwFav','brwBack','brwOh'].map(id=>[$(id).style.left,$(id).style.transform])")
        t('pionowo: kolumna bez zmian (bez przesunięć w bok)',all(x==['',''] for x in st),st)
        await b.close()
    t.end()
asyncio.run(main())
