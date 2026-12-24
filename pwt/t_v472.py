# Wersja 472: „Zgłoś zdarzenie” przy 320 px – kafelki mieszczą się na ekranie (ikona nad napisem do 340 px), 390 px – jak dotąd w wierszu,
# w poziomie – trzy kolumny; obserwowane przejazdy – „pokaż”/„usuń” czytelne w nocy (kolor motywu)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v472.html');VER=os.environ.get('VER','wersja 472')
GRID="()=>{const g=$('repGrid'),bs=[...g.querySelectorAll('button')].filter(b=>b.offsetParent),r=bs.map(b=>b.getBoundingClientRect());return {W:innerWidth,minL:Math.min(...r.map(x=>x.left)),maxR:Math.max(...r.map(x=>x.right)),cols:new Set(r.map(x=>Math.round(x.left))).size,dir:getComputedStyle(bs[0]).flexDirection,n:bs.length}}"
CONTRAST="""()=>{const w=$('histbox').querySelector('a.wl');if(!w)return null;
  const P=s=>s.match(/[\\d.]+/g).map(Number),L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
  let e=w,bg=null;while(e){const c=P(getComputedStyle(e).backgroundColor);if(c.length<4||c[3]>0.99){bg=c;break}e=e.parentElement}if(!bg)bg=[255,255,255];
  const a=L(P(getComputedStyle(w).color)),b=L(bg);return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=320,h=700,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','xwatch':json.dumps([{'lat':51.1101,'lon':17.0402,'nm':'Przejazd testowy'}])})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>$('repfab').click()");await pg.wait_for_timeout(500)
        g=await pg.evaluate(GRID)
        t('320 px: kafelki na ekranie, równe marginesy, ikona nad napisem',g['n']==6 and g['minL']>=8 and g['maxR']<=g['W']-8 and abs(g['minL']-(g['W']-g['maxR']))<=2 and g['dir']=='column' and g['cols']==2,g)
        await pg.set_viewport_size({'width':390,'height':844});await pg.wait_for_timeout(500)
        g=await pg.evaluate(GRID)
        t('390 px: jak dotąd – dwie kolumny, ikona obok napisu',g['maxR']<=g['W']-8 and g['dir']=='row' and g['cols']==2,g)
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(600)
        g=await pg.evaluate(GRID)
        t('poziomo 844×390: trzy kolumny (wersja 373)',g['cols']==3 and g['maxR']<=g['W'],g)
        await pg.set_viewport_size({'width':390,'height':844});await pg.wait_for_timeout(300)
        await pg.evaluate("()=>$('repCancel').click()");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{openSettings();setCat('data');$('xwatch').click()}");await pg.wait_for_timeout(500)
        c1=await pg.evaluate(CONTRAST)
        await pg.evaluate("()=>document.body.classList.add('night')");await pg.wait_for_timeout(200)
        c2=await pg.evaluate(CONTRAST)
        t('obserwowane: „pokaż”/„usuń” czytelne w dzień i w nocy (kontrast ≥ 4,5)',bool(c1 and c2) and c1>=4.5 and c2>=4.5,(c1,c2))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
