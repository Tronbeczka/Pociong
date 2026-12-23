# Wersja 454: „Lista przejazdów” – „możliwy pociąg ok. HH:MM” przy przejeździe, przy którym wg prognozy trasy (rozkład i opóźnienia)
# pociąg może być wtedy co auto; te same przejazdy co w zdaniu „możliwy pociąg przy N przejazdach”; prognoza i lista od nowa co 30 s
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v454.html');VER=os.environ.get('VER','wersja 454')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9800+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}};
  window.__hit=[9800];window.__last={};gtfs=[];
  xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    const t=eta+(window.__hit.includes(c.id)?30:400);window.__last[c.id]=t;return [{t,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null}]}}"""
ROWS="""()=>[...$('rxList').querySelectorAll('.rxr')].map(b=>{const w=b.querySelector('.tw');return {tw:w?w.textContent:null,xt:b.querySelector('.xt').textContent,
  cls:b.className,lbl:b.getAttribute('aria-label'),vis:w?w.offsetHeight>0:null}})"""
def mins(h):a,b=h.split(':');return int(a)*60+int(b)
def warn_ok(r):   # ostrzeżenie: „możliwy pociąg ok. HH:MM” – pociąg 30 s po aucie, więc ta sama albo następna minuta co godzina przejazdu
    m=re.fullmatch(r'możliwy pociąg ok\. (\d\d:\d\d)',r['tw'] or '')
    return bool(m) and (mins(m.group(1))-mins(r['xt']))%1440 in (0,1) and 'xtr' in r['cls'].split() and r['lbl'].endswith('; '+r['tw'])
def clean(r):return r['tw'] is None and 'xtr' not in r['cls'].split() and 'możliwy' not in r['lbl']
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
CONTRAST="""()=>{const w=$('rxList').querySelector('.tw');if(!w)return null;
  const P=s=>{const m=s.match(/[\\d.]+/g).map(Number);return m},L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
  let e=$('rxDet'),bg=null;while(e){const c=P(getComputedStyle(e).backgroundColor);if(c.length<4||c[3]>0.99){bg=c;break}e=e.parentElement}
  if(!bg)bg=[255,255,255];const fg=P(getComputedStyle(w).color),a=L(fg),b=L(bg);return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2&&$('rxinfo').textContent.includes('możliwy pociąg przy 1 przejeździe')")
        await pg.click('#rxDet summary');await pg.wait_for_timeout(300)
        r=await pg.evaluate(ROWS);info=await pg.evaluate("()=>$('rxinfo').textContent")
        t('pociąg przy pierwszym przejeździe – ostrzeżenie w jego wierszu (także dla czytnika), drugi bez',ok and len(r)==2 and warn_ok(r[0]) and r[0]['vis'] and clean(r[1]),(ok,r,info))
        c1=await pg.evaluate(CONTRAST)
        await pg.evaluate("()=>document.body.classList.add('night')");await pg.wait_for_timeout(150)
        c2=await pg.evaluate(CONTRAST)
        await pg.evaluate("()=>document.body.classList.remove('night')")
        t('czytelny kolor ostrzeżenia (kontrast ≥ 4,5 w dzień i w nocy)',c1 and c2 and c1>=4.5 and c2>=4.5,(c1,c2))
        await pg.screenshot(path='/tmp/pwt/out/v454_list.png')
        await pg.evaluate("()=>{window.__hit=[9801]}")
        ok=await until(pg,"()=>{const q=$('rxList').querySelectorAll('.rxr');return q.length===2&&!q[0].querySelector('.tw')&&!!q[1].querySelector('.tw')}",36000)
        r=await pg.evaluate(ROWS);info=await pg.evaluate("()=>$('rxinfo').textContent")
        t('po 30 s nowa prognoza: ostrzeżenie przeniesione na drugi przejazd; zdanie nad listą zgodne',ok and clean(r[0]) and warn_ok(r[1]) and 'możliwy pociąg przy 1 przejeździe' in info,(ok,r,info))
        await pg.evaluate("()=>{window.__hit=[9800,9801]}")
        ok=await until(pg,"()=>$('rxList').querySelectorAll('.tw').length===2",36000)
        r=await pg.evaluate(ROWS);info=await pg.evaluate("()=>$('rxinfo').textContent")
        t('pociągi przy obu – oba wiersze i „przy 2 przejazdach”',ok and warn_ok(r[0]) and warn_ok(r[1]) and 'możliwy pociąg przy 2 przejazdach' in info,(ok,r,info))
        await pg.evaluate("()=>{window.__hit=[]}")
        ok=await until(pg,"()=>$('rxList').querySelectorAll('.tw').length===0",36000)
        r=await pg.evaluate(ROWS);info=await pg.evaluate("()=>$('rxinfo').textContent")
        t('brak pociągów – bez ostrzeżeń, zdanie „brak pociągów w Twoim czasie przejazdu”',ok and all(clean(x) for x in r) and 'brak pociągów' in info and 'możliwy' not in info,(ok,r,info))
        await pg.click('#rxList .rxr');await pg.wait_for_timeout(500)
        xb=await pg.evaluate("()=>getComputedStyle($('xBoard')).display!=='none'")
        t('dotknięcie wiersza – nadal tablica przejazdu',xb,xb)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
