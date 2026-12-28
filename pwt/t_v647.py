# Wersja 647: podgląd miejsca w poziomie z powiększonym interfejsem – wiersz „Zapisz to miejsce” / „Wróć do mojej pozycji” nie wchodzi
# na znak ograniczenia prędkości (przesunięty w prawo), mieści się między kolumnami przycisków; bez znaku na drodze – na środku jak w 646
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v647.html');VER=os.environ.get('VER','wersja 647')
GEO="""()=>{const q=id=>{const e=$(id);if(!e)return null;const r=e.getBoundingClientRect(),s=getComputedStyle(e);return {l:r.left,t:r.top,r:r.right,b:r.bottom,on:s.display!=='none'&&s.visibility!=='hidden'&&r.width>0}};
  return {lim:q('lim'),fav:q('brwFav'),back:q('brwBack'),go:q('brwGo'),ban:q('banner'),W:innerWidth}}"""
def ov(a,b):return a and b and a['on'] and b['on'] and min(a['r'],b['r'])-max(a['l'],b['l'])>1 and min(a['b'],b['b'])-max(a['t'],b['t'])>1
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=844,h=390,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{document.body.classList.add('ui2')}")
        await pg.evaluate("()=>{enterBrowse({title:'Sklep z dość długą nazwą',sub:'',label:'Sklep',lat:51.11,lon:17.03})}");await pg.wait_for_timeout(1100)
        g=await pg.evaluate(GEO)
        t('znak ograniczenia prędkości widoczny (warunek testu)',g['lim'] and g['lim']['on'],g['lim'])
        t('„Zapisz to miejsce” nie wchodzi na znak, „Wróć” mieści się przed prawą kolumną (≤ szerokość − 74 px)',not ov(g['lim'],g['fav']) and not ov(g['lim'],g['back']) and g['back']['r']<=g['W']-74+1,g)
        t('„Prowadź tutaj” nadal nad wierszem i pod paskiem',g['go']['b']<=min(g['fav']['t'],g['back']['t']) and g['go']['t']>=g['ban']['b']-1,g)
        # znak schowany – wiersz na środku
        await pg.evaluate("()=>{$('lim').style.display='none';brwStack()}");await pg.wait_for_timeout(200)
        g=await pg.evaluate(GEO)
        mid=(g['fav']['l']+g['back']['r'])/2
        t('bez znaku – wiersz na środku',abs(mid-g['W']/2)<=2,(mid,g))
        await pg.evaluate("()=>{$('lim').style.display=''}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
