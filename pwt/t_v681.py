# Wersja 681: „wkrótce zamknięcie” – miejsce otwarte, które zamyka się w ciągu godziny, ma stan na pomarańczowo (data-soon; tekst i klasy bez zmian):
# lista „W pobliżu”, pigułka w podglądzie miejsca (opis z minutami do zamknięcia, odświeżany bez przebudowy), „Cel: …” w planerze (od chwili przyjazdu),
# wyniki wyszukiwania; dalej niż godzina, całą dobę i zamknięte – jak dotąd; czytelny w dzień i w nocy
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v681.html');VER=os.environ.get('VER','wersja 681')
OUT='/tmp/shots/v681';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
def el(i,kind,name,dn,oh):
    t={'amenity':kind,'name':name}
    if oh:t['opening_hours']=oh
    return {'type':'node','id':910000+i,'lat':LA+dn/111195,'lon':LO,'tags':t}
NB=[el(1,'fuel','Stacja Wkrótce',300,'Mo-Su 06:00-22:00'),el(2,'fuel','Stacja Całodobowa',600,'24/7'),el(3,'fuel','Stacja Późna',900,'Mo-Su 06:00-23:45'),
    el(4,'fuel','Stacja Zamknięta',1200,'Mo-Su 06:00-21:00')]
FEAT=[{'type':'Feature','geometry':{'type':'Point','coordinates':[LO,LA+700/111195]},'properties':{'name':'Apteka Wieczorna','city':'Wrocław','osm_type':'N','osm_id':921,'osm_key':'amenity','osm_value':'pharmacy'}},
      {'type':'Feature','geometry':{'type':'Point','coordinates':[LO,LA+900/111195]},'properties':{'name':'Apteka Nocna','city':'Wrocław','osm_type':'N','osm_id':922,'osm_key':'amenity','osm_value':'pharmacy'}}]
TAGS={'921':{'amenity':'pharmacy','opening_hours':'Mo-Su 08:00-22:00'},'922':{'amenity':'pharmacy','opening_hours':'24/7'}}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'around:6000' in q and 'charging_station' in q:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':NB}))
    if '(id:' in q:
        el_=[{'type':'node','id':int(i),'tags':TAGS[i]} for i in re.findall(r'\d+',(re.search(r'node\(id:([\d,]+)\)',q) or re.search('()','')).group(1)) if i in TAGS]
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':el_}))
    await route.fallback()
async def photon(route,req):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'type':'FeatureCollection','features':FEAT}))
LIST="""()=>[...document.querySelectorAll('#srchAlong .ls>div')].map(r=>{const o=r.querySelector('.t small .oh');return {n:r.querySelector('.t b').textContent,oh:o?o.textContent.replace(/\\u00a0/g,' '):null,c:o?o.className:null,soon:o?o.dataset.soon||null:null,col:o?getComputedStyle(o).color:null}})"""
CON="""(k)=>{if(typeof k==='string')k=document.querySelector(k);if(!k)return null;let e=k,bg='rgba(0, 0, 0, 0)';while(e&&/rgba\\(.*, 0\\)$|transparent/.test(bg=getComputedStyle(e).backgroundColor))e=e.parentElement;
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
PILL="""()=>{const e=$('brwOh');if(!e||getComputedStyle(e).display==='none')return null;return {t:e.textContent.replace(/\\u00a0/g,' '),c:e.className.replace(/\\s*\\bcmp\\b/,''),soon:e.dataset.soon||null,al:e.getAttribute('aria-label'),bg:getComputedStyle(e).backgroundColor,same:!!(e.querySelector('.tx')&&e.querySelector('.tx').__m)}}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp),('https://photon.komoot.io/**',photon)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        # 1) lista „W pobliżu” o 21:35
        await at(pg,'2027-01-11T21:35')
        await pg.evaluate("()=>{$('srchfab').click()}")
        for _ in range(60):
            if await pg.evaluate("()=>document.querySelectorAll('#srchAlong .ch button').length>0"):break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k==='fuel');b&&b.click()}");await pg.wait_for_timeout(300)
        L=await pg.evaluate(LIST);g={x['n']:x for x in L}
        w,c24,lt,z=g.get('Stacja Wkrótce'),g.get('Stacja Całodobowa'),g.get('Stacja Późna'),g.get('Stacja Zamknięta')
        ok=bool(w and c24 and lt and z) and w['oh']=='otwarte do 22:00' and w['c']=='oh on' and w['soon']=='1' and c24['soon'] is None and lt['oh']=='otwarte do 23:45' and lt['soon'] is None and z['c']=='oh off' and z['soon'] is None
        t('„W pobliżu” o 21:35: „otwarte do 22:00” – wkrótce zamknięcie (klasa i tekst jak dotąd); całą dobę, do 23:45 i zamknięta – bez',ok,L)
        if not (w and w['soon']):
            await b.close();t.end();return
        t('kolor: pomarańczowy przy „wkrótce”, zielony przy „do 23:45”',w['col']!=lt['col'] and w['col']=='rgb(161, 92, 0)',(w['col'],lt['col']))
        k1=await pg.evaluate(CON,"#srchAlong .oh[data-soon]")
        await pg.screenshot(path=f'{OUT}/nb_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        k2=await pg.evaluate(CON,"#srchAlong .oh[data-soon]")
        await pg.screenshot(path=f'{OUT}/nb_night_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(300)
        t('czytelny (kontrast ≥ 4,5) w dzień i w nocy',k1 and k2 and k1>=4.5 and k2>=4.5,(k1,k2))
        # 2) wyniki wyszukiwania o 21:35
        await pg.fill('#srchIn','apteka')
        for _ in range(40):
            if await pg.evaluate("()=>document.querySelectorAll('#srchSug small.oh').length>=2"):break
            await pg.wait_for_timeout(200)
        S=await pg.evaluate("()=>[...document.querySelectorAll('#srchSug>div')].filter(d=>d.querySelector('b')).map(d=>{const o=d.querySelector('small.oh');return [d.querySelector('b').textContent,o&&o.textContent,o&&(o.dataset.soon||null)]})")
        t('wyniki wyszukiwania: „Apteka Wieczorna” (do 22:00) – wkrótce, „Apteka Nocna” (całą dobę) – nie',sorted(S)==[['Apteka Nocna','otwarte całą dobę',None],['Apteka Wieczorna','otwarte do 22:00','1']],S)
        k3=await pg.evaluate(CON,"#srchSug small.oh[data-soon]")
        t('wyniki wyszukiwania: czytelny',k3 and k3>=4.5,k3)
        await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(300)
        # 3) pigułka w podglądzie miejsca
        await at(pg,'2027-01-11T18:58')
        await pg.evaluate("()=>{placePick({title:'Apteka Testowa',sub:'',label:'Apteka Testowa',lat:51.1079+30/111195,lon:17.0385+0.01,oh:'Mo-Su 08:00-20:00'})}")
        q=None
        for _ in range(30):
            q=await pg.evaluate(PILL)
            if q:break
            await pg.wait_for_timeout(200)
        t('pigułka o 18:58 (zamknięcie za ponad godzinę): „Otwarte do 20:00”, zielona, bez minut w opisie',q is not None and q['t']=='Otwarte do 20:00' and q['c']=='on' and q['soon'] is None and q['al']=='Otwarte do 20:00 – godziny otwarcia w całym tygodniu',q)
        await at(pg,'2027-01-11T19:01');await pg.evaluate("()=>{ohPlace.upd()}");await pg.wait_for_timeout(200)
        q2=await pg.evaluate(PILL)
        t('o 19:01: ten sam tekst i klasa, pomarańczowa; opis „…, zamknięcie za 59 minut – …”',q2 is not None and q2['t']=='Otwarte do 20:00' and q2['c']=='on' and q2['soon']=='1' and q2['al']=='Otwarte do 20:00, zamknięcie za 59 minut – godziny otwarcia w całym tygodniu' and q2['bg']!=q['bg'],(q,q2))
        k4=await pg.evaluate(CON,'#brwOh .tx')
        await pg.screenshot(path=f'{OUT}/pill_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{$('brwOh').querySelector('.tx').__m=1}")
        await at(pg,'2027-01-11T19:58:30');await pg.evaluate("()=>{ohPlace.upd()}");await pg.wait_for_timeout(200)
        q3=await pg.evaluate(PILL)
        t('o 19:58:30: opis „zamknięcie za 2 minuty”, bez przebudowy pigułki (czytnik ekranu nie czyta jej co minutę)',q3 is not None and q3['al']=='Otwarte do 20:00, zamknięcie za 2 minuty – godziny otwarcia w całym tygodniu' and q3['same'] and q3['soon']=='1',q3)
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        k5=await pg.evaluate(CON,'#brwOh .tx')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(300)
        t('pigułka czytelna w dzień i w nocy',k4 and k5 and k4>=4.5 and k5>=4.5,(k4,k5))
        await at(pg,'2027-01-11T20:00:20');await pg.evaluate("()=>{ohPlace.upd()}");await pg.wait_for_timeout(200)
        q4=await pg.evaluate(PILL)
        t('po 20:00: „Zamknięte – otwarcie jutro o 08:00”, czerwona, bez „wkrótce”',q4 is not None and q4['t']=='Zamknięte – otwarcie jutro o 08:00' and q4['c']=='off' and q4['soon'] is None,q4)
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(500)
        # 4) planer – „Cel: …” (przyjazd ok. kilka minut)
        for tm,want in (('2027-01-11T19:20',True),('2027-01-11T17:00',False)):
            await at(pg,tm)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(a)=>{showSug([{title:'Apteka Cel',sub:'Wrocław',label:'Apteka Cel, Wrocław',lat:a[0],lon:a[1],oh:'Mo-Su 08:00-20:00'}],'to');$('sug').firstChild.click()}",[LA+0.01,LO+0.01])
            n=None
            for _ in range(60):
                n=await pg.evaluate("()=>{const e=$('ohinfo');return e&&e.textContent?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className,soon:e.dataset.soon||null,col:getComputedStyle(e).color}:null}")
                if n:break
                await pg.wait_for_timeout(250)
            if want:
                t('planer o 19:20 (przyjazd przed 20:00): „Cel: otwarte do 20:00 …” na pomarańczowo',n is not None and n['t'].startswith('Cel: otwarte do 20:00') and n['c']=='on' and n['soon']=='1' and n['col']=='rgb(161, 92, 0)',n)
                await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
            else:
                t('planer o 17:00: „Cel: otwarte do 20:00 …” zielony, bez „wkrótce”',n is not None and n['t'].startswith('Cel: otwarte do 20:00') and n['c']=='on' and n['soon'] is None,n)
            await pg.evaluate("()=>{try{clearRoute()}catch(e){}$('pick').style.display='none';F.to.el.value='';F.to.pt=null;$('ohinfo').textContent='';$('ohinfo').className='';delete $('ohinfo').dataset.soon}");await pg.wait_for_timeout(300)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
