# Wersja 456: tablica przejazdu z „Listy przejazdów” w planerze – „Będziesz tu ok. HH:MM (według trasy)”; przy „możliwym pociągu” – ten sam pociąg
# w zdaniu i wyróżniony wiersz; zostaje po odświeżeniu tablicy (10 s); tablica otwarta inaczej – bez tego zdania; wyjazd jutro – „jutro ok. …”
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v456.html');VER=os.environ.get('VER','wersja 456')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9800+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    return [{t:eta+(c.id===9800?30:400),late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null},{t:eta+1500,late:0,name:'KD 66100 → Legnica',live:false,along:null,sp:null}]}}"""
BOARD="""()=>{const B=$('xBoard'),l=B.querySelector('.xme');return {open:getComputedStyle(B).display!=='none',line:l?l.textContent:null,hit:!!l&&l.classList.contains('hit'),
  me:[...B.querySelectorAll('.xr.me')].map(r=>r.querySelector('.xt').textContent+'|'+r.querySelector('.xn').textContent)}}"""
ROW="(i)=>{const b=$('rxList').querySelectorAll('.rxr')[i],w=b.querySelector('.tw');return {xt:b.querySelector('.xt').textContent,tw:w?w.textContent:null}}"
CONTRAST="""()=>{const w=$('xBoard').querySelector('.xme.hit');if(!w)return null;
  const P=s=>s.match(/[\\d.]+/g).map(Number),L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
  const a=L(P(getComputedStyle(w).color)),b=L(P(getComputedStyle(w).backgroundColor));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2&&$('rxList').querySelectorAll('.tw').length===1")
        await pg.click('#rxDet summary');await pg.wait_for_timeout(300)
        r0=await pg.evaluate(ROW,0)
        await pg.click('#rxList .rxr >> nth=0');await pg.wait_for_timeout(500)
        bd=await pg.evaluate(BOARD)
        r0=await pg.evaluate(ROW,0)   # (wersja 520) wiersz odczytany po otwarciu tablicy – od 507 odświeżany razem z nią (wcześniej: minuta różnicy na granicy minuty)
        tw=(r0['tw'] or '').replace('możliwy pociąg ok. ','')
        # (wersja 644) prognoza odświeża się co 10 s – godzina pociągu na tablicy i na liście może się różnić o minutę na granicy minuty
        mm=lambda x:(int(x[:2])*60+int(x[3:5])) if re.match(r'^\d\d:\d\d',x or '') else None
        near=lambda a,b:a is not None and b is not None and min(abs(a-b),1440-abs(a-b))<=1
        m=re.match(r'^Będziesz tu ok\. (\d\d:\d\d) \(według trasy\) – możliwy pociąg ok\. (\d\d:\d\d)$',bd['line'] or '')
        t('z listy, przejazd z możliwym pociągiem: „Będziesz tu ok. HH:MM (według trasy) – możliwy pociąg ok. HH:MM”, wyróżnione',
          ok and bd['open'] and m is not None and near(mm(m.group(1)),mm(r0['xt'])) and near(mm(m.group(2)),mm(tw)) and bd['hit'],(ok,r0,bd))
        tm=re.search(r'(\d\d:\d\d) · ',bd['me'][0]) if len(bd['me'])==1 else None
        t('… na liście pociągów wyróżniony ten jeden pociąg',len(bd['me'])==1 and bool(tw) and tm is not None and near(mm(tm.group(1)),mm(tw)) and 'IC 6101' in bd['me'][0],bd['me'])
        c1=await pg.evaluate(CONTRAST)
        await pg.evaluate("()=>document.body.classList.add('night')");await pg.wait_for_timeout(150)
        c2=await pg.evaluate(CONTRAST)
        await pg.evaluate("()=>document.body.classList.remove('night')")
        t('czytelne wyróżnienie (kontrast ≥ 4,5 w dzień i w nocy)',bool(c1 and c2) and c1>=4.5 and c2>=4.5,(c1,c2))
        await pg.screenshot(path='/tmp/pwt/out/v456_board.png')
        await pg.wait_for_timeout(10800)
        bd2=await pg.evaluate(BOARD)
        def tm(l):
            m=re.fullmatch(r'Będziesz tu ok\. (\d\d):(\d\d) \(według trasy\) – możliwy pociąg ok\. (\d\d):(\d\d)',l or '')
            return [int(m.group(1))*60+int(m.group(2)),int(m.group(3))*60+int(m.group(4))] if m else None
        a1,a2=tm(bd['line']),tm(bd2['line'])   # zegar mógł przeskoczyć minutę w ciągu tych 10 s
        t('po odświeżeniu tablicy (10 s) – zdanie i wyróżnienie zostają',bool(a1 and a2) and all(abs((x-y+720)%1440-720)<=1 for x,y in zip(a1,a2)) and bd2['hit'] and len(bd2['me'])==1,(bd['line'],bd2))
        await pg.click('#xBoardX');await pg.wait_for_timeout(300)
        r1=await pg.evaluate(ROW,1)
        await pg.click('#rxList .rxr >> nth=1');await pg.wait_for_timeout(500)
        bd=await pg.evaluate(BOARD)
        _m=re.fullmatch(r'Będziesz tu ok\. (\d\d:\d\d) \(według trasy\)',bd['line'] or '')   # (wersja 503) wiersz listy odświeżany co 30 s – na granicy minuty ±1
        _ok=bool(_m) and bool(r1['xt']) and abs((int(_m.group(1)[:2])*60+int(_m.group(1)[3:])-int(r1['xt'][:2])*60-int(r1['xt'][3:])+720)%1440-720)<=1
        t('przejazd bez możliwego pociągu: samo „Będziesz tu ok. HH:MM (według trasy)”',bd['open'] and _ok and not bd['hit'] and bd['me']==[],(r1,bd))
        await pg.click('#xBoardX');await pg.wait_for_timeout(300)
        await pg.evaluate("()=>showBoard(xAll.get(9800))");await pg.wait_for_timeout(400)
        bd=await pg.evaluate(BOARD)
        t('tablica otwarta inaczej (np. z mapy) – bez zdania o trasie',bd['open'] and bd['line'] is None and bd['me']==[],bd)
        await pg.click('#xBoardX');await pg.wait_for_timeout(300)
        dep=(datetime.datetime.now()+datetime.timedelta(days=1)).replace(hour=8,minute=0,second=0,microsecond=0)
        await pg.evaluate("(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",dep.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2&&$('rxList').querySelector('.xt').textContent.startsWith('08:')",20000)
        await pg.wait_for_timeout(500)
        if not await pg.evaluate("()=>$('rxDet').open"):await pg.click('#rxDet summary');await pg.wait_for_timeout(300)
        r0=await pg.evaluate(ROW,0)
        await pg.click('#rxList .rxr >> nth=0');await pg.wait_for_timeout(500)
        bd=await pg.evaluate(BOARD)
        t('wyjazd jutro o 8:00 – „Będziesz tu jutro ok. 08:…”, bez możliwego pociągu (rozkład tylko na 3 h)',ok and bd['line']==f"Będziesz tu jutro ok. {r0['xt']} (według trasy)" and not bd['hit'],(ok,r0,bd))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
