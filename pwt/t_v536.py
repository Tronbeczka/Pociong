# Wersja 536: wyszukiwarka – odległość od auta przy ulubionych, domu, zaparkowanym aucie i ostatnich celach („160 m”, „1,6 km”, „21 km”),
# na końcu wiersza (przed ołówkiem i ✕), w dzień i w nocy czytelna (kontrast ≥ 4,5), wiersze się nie rozjeżdżają (320 px)
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v536.html');VER=os.environ.get('VER','wersja 536')
def hav(a,b,c,d):
    R=6371000;dl=math.radians(c-a);dn=math.radians(d-b);x=math.sin(dl/2)**2+math.cos(math.radians(a))*math.cos(math.radians(c))*math.sin(dn/2)**2
    return 2*R*math.asin(math.sqrt(x))
def fm(m):
    if m<995:return f'{max(10,int(m/10+0.5)*10)}\u00a0m'
    if m<9950:return f'{m/1000:.1f}'.replace('.',',')+'\u00a0km'
    return f'{int(m/1000+0.5)}\u00a0km'
P0=(51.1079,17.0385)
SET="""()=>{favs.length=0;favs.push({title:'Sky Tower',label:'Sky Tower, Wrocław',lat:51.0945,lon:17.0198});places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05};
  places.recent=[{label:'Kąty Wrocławskie, Wrocław',lat:51.03,lon:16.77}];localStorage.setItem('park',JSON.stringify({lat:51.109,lon:17.04,t:Date.now()}))}"""
ROWS="""()=>[...document.querySelectorAll('#srchFavs>div,#srchRec>div')].map(d=>{const r=d.getBoundingClientRect(),k=d.querySelector('small.rk'),B=$('srchBox').getBoundingClientRect();
  return {t:(d.querySelector('span')||{}).textContent,rk:k?k.textContent:null,ord:[...d.children].map(x=>x.tagName.toLowerCase()+(x.className?'.'+x.className:'')),
    inside:[...d.children].every(x=>{const q=x.getBoundingClientRect();return q.right<=B.right+0.5&&q.left>=B.left-0.5}),h:Math.round(r.height)}})"""
CON="""()=>{const k=document.querySelector('#srchFavs small.rk');if(!k)return null;const c=getComputedStyle(k).color;let e=k,bg='rgba(0, 0, 0, 0)';
  while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
  const P=s=>s.match(/[\\d.]+/g).map(Number),L=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*L(a[0])+.7152*L(a[1])+.0722*L(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return {c,bg,r:(Math.max(a,b)+.05)/(Math.min(a,b)+.05)}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=320,h=700,dpr=1,lat=P0[0],lon=P0[1],app=APP,night=night,ls={'wxMap':'false','xhint':'true'})
            if not night:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,P0[0],P0[1],hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await fix(pg,P0[0],P0[1],30,0)
            await pg.evaluate(SET)
            await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(500)
            R=await pg.evaluate(ROWS)
            byt={(x['t'] or '')[:12]:x for x in R}
            exp={'Sky Tower':fm(hav(*P0,51.0945,17.0198)),'Dom':fm(hav(*P0,51.12,17.05)),'Kąty Wrocła':fm(hav(*P0,51.03,16.77)),'Zaparkowane':fm(hav(*P0,51.109,17.04))}
            got={k:next((x['rk'] for x in R if (x['t'] or '').startswith(k)),None) for k in exp}
            nm='noc' if night else 'dzień'
            t(f'{nm}: odległości przy miejscach (ulubione, dom, ostatni cel, auto)',got==exp,(got,exp))
            fav=next((x for x in R if (x['t'] or '').startswith('Sky Tower')),None)
            t(f'{nm}: ulubione – odległość przed ołówkiem i ✕',fav is not None and fav['ord'][:2]==['span','small.rk'] and len(fav['ord'])==4,fav)
            t(f'{nm}: wiersze mieszczą się w oknie (320 px), wysokość jak dotąd',all(x['inside'] for x in R) and all(x['h']<=72 for x in R),R)
            c=await pg.evaluate(CON)
            t(f'{nm}: kontrast odległości ≥ 4,5',c is not None and c['r']>=4.5,c)
            if not night:await pg.screenshot(path='/tmp/pwt/out/v536_srch.png')
            else:await pg.screenshot(path='/tmp/pwt/out/v536_srch_n.png')
            err=[l for l in logs if 'pageerror' in l]
            t(f'{nm}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
