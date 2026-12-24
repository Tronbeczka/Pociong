# Wersja 461: planer – „wyjazd za ok. 8 min omija je wg rozkładu” i przycisk „Ustaw wyjazd na HH:MM”: ustawia godzinę wyjazdu, trasa i prognoza
# od nowa; przy „za ok. 3 min” – bez przycisku (wyjazd bliżej niż za 5 min planer liczy jako „teraz”)
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v461.html');VER=os.environ.get('VER','wersja 461')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
# pociągi przy pierwszym przejeździe: __off – przesunięcia (s) względem chwili, w której auto byłoby tam przy wyjeździe od razu (liczone raz, przy pierwszym zapytaniu)
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];window.__xy=window.__xy||[at(.3),at(.7)];
  return {elements:window.__xy.map((a,i)=>({type:'node',id:9600+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}};
  gtfs=[];window.__T0=null;xDepartures=c=>{const R=route;if(!R||!R.pts||c.id!==9600)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2);
    if(window.__T0==null)window.__T0=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));return window.__off.map(o=>({t:window.__T0+o,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null}))}}"""
CONTRAST="""()=>{const w=$('rxinfo').querySelector('.fcGo');if(!w)return null;
  const P=s=>s.match(/[\\d.]+/g).map(Number),L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
  let e=w,bg=null;while(e){const c=P(getComputedStyle(e).backgroundColor);if(c.length<4||c[3]>0.99){bg=c;break}e=e.parentElement}if(!bg)bg=[255,255,255];
  const a=L(P(getComputedStyle(w).color)),b=L(bg);return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
def mins(h):a,b=h.split(':');return int(a)*60+int(b)
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def plan(pg,off):
    await pg.evaluate("(o)=>{window.__off=o;window.__T0=null;if($('pick').style.display!=='none')$('pickx').click()}",off);await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,"()=>!!$('rxDet')&&$('rxinfo').textContent.includes('omija je wg rozkładu')")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        ok=await plan(pg,[30]);await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>({tx:$('rxinfo').textContent,btn:!!$('rxinfo').querySelector('.fcGo')})")
        t('„wyjazd za ok. 3 min omija je” – bez przycisku (tak bliski wyjazd planer liczy jako „teraz”)',ok and 'wyjazd za ok. 3 min omija je wg rozkładu' in r['tx'] and not r['btn'],(ok,r))
        ok=await plan(pg,[30,210,330])
        ok2=await until(pg,"()=>!!$('rxinfo').querySelector('.fcGo')",8000)
        r=await pg.evaluate("()=>({tx:$('rxinfo').textContent,b:($('rxinfo').querySelector('.fcGo')||{}).textContent,exp:new Date(Math.round((Date.now()+480000)/60000)*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})})")
        m=re.search(r'Ustaw wyjazd na (\d\d:\d\d)$',r['b'] or '')
        t('„wyjazd za ok. 8 min omija je” i przycisk „Ustaw wyjazd na HH:MM” (za ok. 8 min)',ok and ok2 and 'wyjazd za ok. 8 min omija je wg rozkładu' in r['tx'] and bool(m) and abs((mins(m.group(1))-mins(r['exp'])+720)%1440-720)<=1,(ok,ok2,r))
        c1=await pg.evaluate(CONTRAST)
        await pg.evaluate("()=>document.body.classList.add('night')");await pg.wait_for_timeout(150)
        c2=await pg.evaluate(CONTRAST)
        await pg.evaluate("()=>document.body.classList.remove('night')")
        t('czytelny przycisk (kontrast ≥ 4,5 w dzień i w nocy)',bool(c1 and c2) and c1>=4.5 and c2>=4.5,(c1,c2))
        await pg.evaluate("()=>$('rxinfo').scrollIntoView({block:'center'})");await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/pwt/out/v461.png')
        await pg.evaluate("()=>$('rxinfo').querySelector('.fcGo').click()")
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&!!$('rxDet')&&$('rxinfo').textContent.includes('brak pociągów w Twoim czasie przejazdu')",20000)
        r2=await pg.evaluate("()=>({dep:$('dep').value,dt:planRoute.dt&&planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),btn:!!$('rxinfo').querySelector('.fcGo'),tx:$('rxinfo').textContent,x0:($('rxList').querySelector('.xt')||{}).textContent})")
        t('po dotknięciu: godzina wyjazdu ustawiona, trasa od nowa – „brak pociągów w Twoim czasie przejazdu”, przycisk znika',ok and bool(m) and r2['dt']==m.group(1) and r2['dep'].endswith('T'+m.group(1)) and not r2['btn'],(ok,r2))
        t('… lista przejazdów z godzinami od tego wyjazdu',bool(m) and bool(r2['x0']) and 0<=(mins(r2['x0'])-mins(m.group(1)))%1440<=30,r2)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
