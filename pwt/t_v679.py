# Wersja 679: wyniki wyszukiwania (wyszukiwarka na mapie i pole celu w planerze) – pod nazwą miejsca stan godzin otwarcia teraz („zamknięte – otwarcie
# jutro o 08:00” czerwony, „otwarte całą dobę” zielony); miejsce bez godzin i ulica – bez dopisku; jedno wspólne zapytanie dla wszystkich wyników,
# kolejne wyszukiwania tych samych miejsc – z pamięci; dopisek nie nachodzi na odległość; czytelny w dzień i w nocy
import asyncio,sys,os,json,math,re,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v679.html');VER=os.environ.get('VER','wersja 679')
OUT='/tmp/shots/v679';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
def f(name,dn,de,**p):
    pr={'name':name,'city':'Wrocław'};pr.update(p)
    return {'type':'Feature','geometry':{'type':'Point','coordinates':[LO+de/(111195*math.cos(math.radians(LA))),LA+dn/111195]},'properties':pr}
FEAT=[f('Apteka Gemini',600,0,osm_type='N',osm_id=901,osm_key='amenity',osm_value='pharmacy'),
      f('Apteka Nocna',0,1500,osm_type='N',osm_id=902,osm_key='amenity',osm_value='pharmacy'),
      f('Sklep Bez Godzin',-900,0,osm_type='W',osm_id=903,osm_key='shop',osm_value='supermarket'),
      f('Aptekarska',0,-2500,osm_type='W',osm_id=904,osm_key='highway',osm_value='residential',type='street')]
QB=[];QS=[]
TAGS={'node901':{'amenity':'pharmacy','name':'Apteka Gemini','opening_hours':'Mo-Su 08:00-20:00'},'node902':{'amenity':'pharmacy','name':'Apteka Nocna','opening_hours':'24/7'},'way903':{'shop':'supermarket','name':'Sklep Bez Godzin'}}
async def photon(route,req):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'type':'FeatureCollection','features':FEAT}))
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if '(id:' in q:
        QB.append(q);el=[]
        for ty,ids in re.findall(r'\b(node|way|relation)\(id:([\d,]+)\)',q):
            for i in ids.split(','):
                k=ty+i
                if k in TAGS:el.append({'type':ty,'id':int(i),'tags':TAGS[k]})
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':el}))
    m=re.search(r'\b(node|way|relation)\((\d+)\);out tags;',q)
    if m:
        QS.append(m.group(1)+m.group(2));k=m.group(1)+m.group(2)
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':m.group(1),'id':int(m.group(2)),'tags':TAGS.get(k,{})}]}))
    await route.fallback()
ROWS="""(sel)=>[...document.querySelectorAll(sel)].filter(d=>d.querySelector('b')).map(d=>{const o=d.querySelector('small.oh'),rd=d.getBoundingClientRect(),ro=o&&o.getBoundingClientRect();
  return {n:d.querySelector('b').textContent,oh:o?o.textContent.replace(/\\u00a0/g,' '):null,c:o?o.className:null,second:d.children[1]===o,sub:[...d.querySelectorAll('small:not(.oh)')].map(x=>x.textContent).join('|'),
    fit:o?(ro.right<=rd.right-70&&ro.left>=rd.left):null}})"""
CON="""(sel)=>{const k=document.querySelector(sel);if(!k)return null;const c=getComputedStyle(k).color;let e=k,bg='rgba(0, 0, 0, 0)';
  while(e&&/rgba\\(.*, 0\\)$|transparent/.test(bg=getComputedStyle(e).backgroundColor))e=e.parentElement;
  const P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def wait_oh(pg,sel,n,ms=6000):
    # tylko nowe wiersze (stare – z poprzedniego wyszukiwania – oznaczone przez find() przed wpisaniem tekstu)
    for _ in range(ms//200):
        if await pg.evaluate("(s)=>{const R=[...document.querySelectorAll(s+'>div')].filter(d=>d.querySelector('b'));return R.length&&R.every(d=>!d.__old)?R.filter(d=>d.querySelector('small.oh')).length:0}",sel)>=n:break
        await pg.wait_for_timeout(200)
    await pg.wait_for_timeout(400)
    return await pg.evaluate(ROWS,sel+'>div')
async def find(pg,inp,q,sel,n):
    await pg.evaluate("(s)=>document.querySelectorAll(s+'>div').forEach(d=>{d.__old=1})",sel)
    await pg.fill(inp,q)
    return await wait_oh(pg,sel,n)
def ok_rows(R):
    d={x['n']:x for x in R}
    g,n,s,u=d.get('Apteka Gemini'),d.get('Apteka Nocna'),d.get('Sklep Bez Godzin'),d.get('Aptekarska')
    return bool(g and n and s and u and g['oh']=='zamknięte – otwarcie jutro o 08:00' and g['c']=='oh off' and n['oh']=='otwarte całą dobę' and n['c']=='oh on'
      and s['oh'] is None and u['oh'] is None and g['second'] and n['second'] and 'Wrocław' in g['sub'])
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/**',photon),('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T21:00')
        await pg.click('#srchfab');await pg.wait_for_timeout(300)
        R=await find(pg,'#srchIn','apteka','#srchSug',2)
        t('wyszukiwarka o 21:00: „Apteka Gemini” – „zamknięte – otwarcie jutro o 08:00” (czerwony), „Apteka Nocna” – „otwarte całą dobę” (zielony), pod nazwą, nad opisem; sklep bez godzin i ulica – bez dopisku',ok_rows(R),R)
        if not any(x['oh'] for x in R):
            await b.close();t.end();return
        ids=sorted(re.findall(r'(node|way)\(id:([\d,]+)\)',QB[0])) if QB else []
        t('jedno wspólne zapytanie o 3 miejsca z numerem OSM (bez ulicy), bez pojedynczych',len(QB)==1 and ids==[('node','901,902'),('way','903')] and QS==[],(QB,QS))
        t('dopisek nie nachodzi na odległość z prawej',all(x['fit'] for x in R if x['oh']),R)
        k1=await pg.evaluate(CON,'#srchSug small.oh.off');k1b=await pg.evaluate(CON,'#srchSug small.oh.on')
        await pg.screenshot(path=f'{OUT}/srch_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        k2=await pg.evaluate(CON,'#srchSug small.oh.off');k2b=await pg.evaluate(CON,'#srchSug small.oh.on')
        await pg.screenshot(path=f'{OUT}/srch_night_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(300)
        t('czytelny (kontrast ≥ 4,5) w dzień i w nocy',all(x and x>=4.5 for x in (k1,k1b,k2,k2b)),(k1,k1b,k2,k2b))
        R=await find(pg,'#srchIn','apteka n','#srchSug',2)
        t('kolejne wyszukiwanie tych samych miejsc – dopiski z pamięci, bez nowego zapytania',ok_rows(R) and len(QB)==1 and QS==[],(R,QB,QS))
        await pg.evaluate("()=>{$('srchX').click();showPlanner()}");await pg.wait_for_timeout(300)
        R=await find(pg,'#to','apteka','#sug',2)
        t('planer (pole celu): te same dopiski, bez nowego zapytania',ok_rows(R) and len(QB)==1 and QS==[] and all(x['fit'] for x in R if x['oh']),(R,QB,QS))
        k3=await pg.evaluate(CON,'#sug small.oh.off')
        await pg.screenshot(path=f'{OUT}/plan_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300)
        k4=await pg.evaluate(CON,'#sug small.oh.off');k4b=await pg.evaluate(CON,'#sug small.oh.on')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(300)
        t('planer: czytelny w dzień i w nocy',all(x and x>=4.5 for x in (k3,k4,k4b)),(k3,k4,k4b))
        await at(pg,'2027-01-12T10:00')
        R=await find(pg,'#to','apteka g','#sug',2)
        g=[x for x in R if x['n']=='Apteka Gemini']
        t('następnego dnia o 10:00: „Apteka Gemini” – „otwarte do 20:00” (zielony)',g and g[0]['oh']=='otwarte do 20:00' and g[0]['c']=='oh on',R)
        await pg.evaluate("()=>{[...$('sug').children].find(d=>d.querySelector('b')&&d.querySelector('b').textContent==='Apteka Gemini').click()}")
        for _ in range(40):
            n=await pg.evaluate("()=>$('ohinfo').textContent.replace(/\\u00a0/g,' ')")
            if n.startswith('Cel:'):break
            await pg.wait_for_timeout(250)
        t('wybór z listy działa jak dotąd (planer: „Cel: otwarte …”, bez dodatkowych zapytań)',n.startswith('Cel: otwarte') and QS==[] and len(QB)==1,(n,QB,QS))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
