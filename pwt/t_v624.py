# Wersja 624: godziny otwarcia z OpenStreetMap – parser (przypadki z życia: noc, święta PH, daty, komentarze, składnia nieobsługiwana)
# i lista „W pobliżu” (bez trasy): „otwarte całą dobę”, „otwarte do 22:00” (zielone), „zamknięte – otwarcie jutro o 06:00” (czerwone);
# bez godzin albo z nieznaną składnią – nic; po zmianie godziny stan się zmienia; czytelność w dzień i w nocy
import asyncio,sys,os,json,math,urllib.parse,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v624.html');VER=os.environ.get('VER','wersja 624')
OUT='/tmp/shots/v624';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
def el(i,kind,name,dn,oh):
    t={'amenity':kind,'name':name}
    if oh:t['opening_hours']=oh
    return {'type':'node','id':900000+i,'lat':LA+dn/111195,'lon':LO,'tags':t}
NB=[el(1,'fuel','Stacja A',300,'24/7'),el(2,'fuel','Stacja B',600,'Mo-Su 06:00-22:00'),el(3,'fuel','Stacja C',900,'Mo-Fr 06:00-09:00'),
    el(4,'fuel','Stacja D',1200,'sunrise-sunset'),el(5,'fuel','Stacja E',1500,None),
    el(6,'parking','Parking P',400,'Mo-Sa 08:30-21:00; Su 09:00-20:00'),el(7,'charging_station','Ładowarka Ł',700,'Mo-Fr 08:00-16:00')]
SEEN={'nb':0}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'around:6000' in q and 'charging_station' in q:
        SEEN['nb']+=1
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':NB}))
    await route.fallback()
CASES=[
 ['24/7','2026-12-28T10:00','otwarte całą dobę'],
 ['Mo-Fr 08:00-16:00','2026-12-28T17:00','zamknięte – otwarcie jutro o 08:00'],
 ['Mo-Fr 08:00-16:00','2026-12-31T17:00','zamknięte'],
 ['Mo-Fr 08:00-16:00','2027-01-01T10:00',''],
 ['Mo-Fr 08:00-16:00','2027-01-02T10:00','zamknięte – otwarcie w poniedziałek o 08:00'],
 ['Mo-Fr 22:00-05:00','2026-12-29T02:00','otwarte do 05:00'],
 ['Mo-Su 07:00-01:00','2026-12-28T00:30','otwarte do 01:00'],
 ['Mo-Su 07:00-24:00','2026-12-28T20:00','otwarte do północy'],
 ['Mo-Fr 10:00-18:00; We 10:00-17:00','2026-12-30T17:30','zamknięte – otwarcie jutro o 10:00'],
 ['Mo-Sa 08:00-20:00, Su 10:00-18:00','2026-12-27T12:00','otwarte do 18:00'],
 ['Mo-Sa 06:30-22:00; Su 09:00-19:00 "tylko niedziele handlowe"','2026-12-27T12:00',''],
 ['Apr 1-Oct 31: Mo-Su 07:00-21:00, Nov 1-Mar 31: 07:00-17:00','2026-12-28T16:00','otwarte do 17:00'],
 ['Mo-Fr 08:00-18:00; PH off','2027-01-01T10:00','zamknięte – otwarcie w poniedziałek o 08:00'],
 ['Mo-Fr 06:30-22:00; Sa 07:00-21:00; Su 08:00-21:00; PH off; May 02, Dec 24, Dec 31 off','2026-12-31T10:00','zamknięte – otwarcie w sobotę o 07:00'],
 ['Mo-Fr 8.00-16.00','2026-12-28T10:00','otwarte do 16:00'],
 ['Mo-Fr 18:00+','2026-12-28T10:00',''],
 ['sunrise-sunset','2026-12-28T10:00',''],
 ['Mo-Su 00:00-24:00','2026-12-28T10:00','otwarte całą dobę'],
 ['Mo-Fr 00:00-24:00','2027-01-13T20:00','otwarte do północy w piątek'],
 ['Su 10:00-12:00','2027-01-11T13:00','zamknięte – otwarcie w niedzielę o 10:00'],
 ['Mo-Sa 06:00-22:00; PH off','2026-12-24T10:00','zamknięte – otwarcie w poniedziałek o 06:00'],
 ['Mo-Su 01:00-03:00','2026-03-29T01:30','otwarte do 03:00'],
]
LIST="""()=>[...document.querySelectorAll('#srchAlong .ls>div')].map(r=>{const s=r.querySelector('.t small'),o=s&&s.querySelector('.oh'),n=x=>x.replace(/\\u00a0/g,' ');return {n:r.querySelector('.t b').textContent,s:s?n(s.textContent):'',oh:o?n(o.textContent):null,c:o?o.className:null,nb:o?o.textContent.includes('o\\u00a006:00'):null}})"""
CON="""(sel)=>{const k=document.querySelector(sel);if(!k)return null;let e=k,bg='rgba(0, 0, 0, 0)';while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return {c,bg,r:Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}}"""
async def at(pg,iso):   # czas aplikacji (nowT) ustawiony na daną chwilę czasu polskiego
    await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        has=await pg.evaluate("()=>typeof ohParse==='function'&&typeof ohState==='function'&&typeof ohTxt==='function'")
        t('parser godzin otwarcia w aplikacji',has)
        if has:
            r=await pg.evaluate("(C)=>C.map(([s,t,e])=>{const ms=new Date(t).getTime();const x=ohTxt(ohState(ohParse(s),ms),ms).replace(/\\u00a0/g,' ');return x===e?null:[s,t,x,e]}).filter(Boolean)",CASES)
            t(f'parser: {len(CASES)} przypadków (noc, święta, daty, komentarze, składnia nieobsługiwana)',r==[],r)
            hol=await pg.evaluate("()=>[2026,2027].map(y=>[...plHol(y)].sort((a,b)=>a-b).join(' '))")
            t('polskie dni wolne (Wielkanoc, Boże Ciało, Wigilia od 2025)',hol==['101 106 405 406 501 503 524 604 815 1101 1111 1224 1225 1226','101 106 328 329 501 503 516 527 815 1101 1111 1224 1225 1226'],hol)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T10:00')
        await pg.evaluate("()=>{$('srchfab').click()}")
        ok=False
        for _ in range(60):
            if await pg.evaluate("()=>document.querySelectorAll('#srchAlong .ch button').length>0"):ok=True;break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k==='fuel');b&&b.click()}");await pg.wait_for_timeout(200)
        t('lista „W pobliżu” z miejscami',ok and SEEN['nb']>0,SEEN)
        L=await pg.evaluate(LIST)
        g={x['n']:x for x in L}
        exp={'Stacja A':('otwarte całą dobę','on'),'Stacja B':('otwarte do 22:00','on'),'Stacja C':('zamknięte – otwarcie jutro o 06:00','off'),'Stacja D':(None,None),'Stacja E':(None,None)}
        bad=[(k,g.get(k)) for k,(o,c) in exp.items() if not g.get(k) or g[k]['oh']!=o or (c and g[k]['c']!='oh '+c) or (o and not g[k]['s'].endswith(' stąd · '+o))]
        t('stacje paliw o 10:00: całą dobę / do 22:00 / zamknięte – otwarcie jutro o 06:00; bez godzin i z nieznaną składnią – nic',not bad,(bad,L))
        t('„o 06:00” z twardą spacją (bez „o” na końcu wiersza)',g.get('Stacja C',{}).get('nb') is True,g.get('Stacja C'))
        k1=await pg.evaluate(CON,"#srchAlong .oh.on");k2=await pg.evaluate(CON,"#srchAlong .oh.off")
        t('dzień: stan czytelny (kontrast ≥ 4,5)',k1 and k2 and k1['r']>=4.5 and k2['r']>=4.5,(k1,k2))
        await pg.screenshot(path=f'{OUT}/nb_{VER.split()[-1]}.png')
        # kliknięcie – podpis miejsca z godzinami
        sub=await pg.evaluate("()=>{let it=null;const o=enterBrowse;enterBrowse=x=>{it=x};try{const e=[...document.querySelectorAll('#srchAlong .ls>div .t')][1];e&&e.click()}finally{enterBrowse=o}return it&&{sub:it.sub,oh:it.oh}}")
        t('wybrane miejsce niesie godziny otwarcia (podpis i dane)',sub and sub['sub'].endswith(' · otwarte do 22:00') and sub['oh']=='Mo-Su 06:00-22:00',sub)
        # parkingi i ładowarki
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(400)
        for k,nm,o in (('parking','Parking P','otwarte do 21:00'),('charge','Ładowarka Ł','otwarte do 16:00')):
            await pg.evaluate("(k)=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k===k);b&&b.click()}",k);await pg.wait_for_timeout(200)
            L=await pg.evaluate(LIST);x=[i for i in L if i['n']==nm]
            t(f'{nm}: „{o}”',len(x)==1 and x[0]['oh']==o and x[0]['c']=='oh on',L)
        # wieczorem
        await at(pg,'2027-01-11T22:30')
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k==='fuel');b&&b.click()}");await pg.wait_for_timeout(200)
        L=await pg.evaluate(LIST);g={x['n']:x for x in L}
        t('o 22:30: Stacja B „zamknięte – otwarcie jutro o 06:00”, Stacja A nadal całą dobę',g.get('Stacja B',{}).get('oh')=='zamknięte – otwarcie jutro o 06:00' and g.get('Stacja A',{}).get('oh')=='otwarte całą dobę',L)
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        k1=await pg.evaluate(CON,"#srchAlong .oh.on");k2=await pg.evaluate(CON,"#srchAlong .oh.off")
        t('noc: stan czytelny (kontrast ≥ 4,5)',k1 and k2 and k1['r']>=4.5 and k2['r']>=4.5,(k1,k2))
        await pg.screenshot(path=f'{OUT}/nb_night_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
