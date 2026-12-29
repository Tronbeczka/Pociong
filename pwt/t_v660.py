# Wersja 660: święto, a godziny z OSM bez reguły na święta – na listach szary dopisek „święto – godziny niepewne” zamiast pustki:
# „W pobliżu”, „Po drodze” („przyjazd w święto – godziny niepewne”), ulubione, ostatnie cele; z regułą PH i w zwykłe dni – bez zmian
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v660.html');VER=os.environ.get('VER','wersja 660')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
OH={'node11':'Mo-Fr 08:00-20:00','node55':'Mo-Su 10:00-18:00; PH off'}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'out tags;' in q and '(id:' in q:
        E=[]
        for typ,ids in re.findall(r'\b(node|way|relation)\(id:([\d,]+)\);',q):
            for i in ids.split(','):E.append({'type':typ,'id':int(i),'tags':{'opening_hours':OH[typ+i]} if (typ+i) in OH else {}})
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':E}))
    await route.fallback()
FAVS=[{'title':'Apteka Ulubiona','sub':'','label':'Apteka Ulubiona, Wrocław','lat':51.11,'lon':17.03,'osm':'N11'}]
PLACES={'home':None,'work':None,'recent':[{'label':'Muzeum Testowe, Wrocław','lat':51.12,'lon':17.04,'osm':'N55'},{'label':'Sklep Testowy, Wrocław','lat':51.13,'lon':17.05,'osm':'N11'}]}
NB="""(L)=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:L.map((x,i)=>({id:i+1,kind:x[0],name:x[1],lat:last.lat+x[2]/111195,lon:last.lon,oh:x[3]||undefined,osm:'N'+(9000+i)}))}}"""
LST="()=>Object.fromEntries([...document.querySelectorAll('#srchAlong .ls>div .t')].map(t=>{const o=t.querySelector('.oh');return [t.querySelector('b').textContent,o?[o.textContent.replace(/\\u00a0/g,' '),o.className]:null]}))"
FAV="()=>[...document.querySelectorAll('#srchFavs>div>span small.oh')].map(o=>[o.textContent.replace(/\\u00a0/g,' '),o.className])"
REC="()=>Object.fromEntries([...document.querySelectorAll('#srchRec>div>span')].map(s=>{const o=s.querySelector('small.oh');return [s.querySelector('b').textContent,o?[o.textContent.replace(/\\u00a0/g,' '),o.className]:null]}))"
CON="""(sel)=>{const P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  return [...document.querySelectorAll(sel)].map(k=>{let e=k,bg='rgba(0, 0, 0, 0)';while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent'||P(bg)[3]===0)){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
    const a=Y(P(getComputedStyle(k).color)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100})}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def openS(pg):
    await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(150)
    await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(350)
async def chip(pg,k):
    await pg.evaluate("(k)=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k===k);b&&b.click()}",k);await pg.wait_for_timeout(150)
async def waitf(pg,js,f,ms=6000):
    for _ in range(ms//200):
        r=await pg.evaluate(js)
        if f(r):return r
        await pg.wait_for_timeout(200)
    return await pg.evaluate(js)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAVS),'places':json.dumps(PLACES)},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-01T10:00')
        await pg.evaluate(NB,[['pharm','A',300,'Mo-Sa 08:00-20:00'],['pharm','B',600,'Mo-Sa 08:00-20:00; PH off'],['pharm','C',900,'24/7'],['pharm','D',1200]])
        await openS(pg);await chip(pg,'pharm');L=await pg.evaluate(LST)
        exp={'A':['święto – godziny niepewne','oh unk'],'B':['zamknięte – otwarcie jutro o 08:00','oh off'],'C':['otwarte całą dobę','oh on'],'D':None}
        t('„W pobliżu” 1 stycznia: bez PH – szare „święto – godziny niepewne”; z PH off – zamknięte; 24/7; bez godzin – nic',L==exp,L)
        f=await waitf(pg,FAV,lambda r:len(r)>0)
        t('ulubione: „święto – godziny niepewne” (szare)',f==[['święto – godziny niepewne','oh unk']],f)
        r=await waitf(pg,REC,lambda r:all(v for v in r.values()))
        t('ostatnie cele: bez PH – „święto – godziny niepewne”; z PH off – „zamknięte – otwarcie jutro o 10:00”',r=={'Muzeum Testowe':['zamknięte – otwarcie jutro o 10:00','oh off'],'Sklep Testowy':['święto – godziny niepewne','oh unk']},r)
        c=await pg.evaluate(CON,'#srchAlong .ls .oh.unk, #srchFavs small.oh.unk, #srchRec small.oh.unk')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(200)
        cn=await pg.evaluate(CON,'#srchAlong .ls .oh.unk, #srchFavs small.oh.unk, #srchRec small.oh.unk')
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(200)
        t('kontrast szarego dopisku ≥ 4,5 w dzień i w nocy',len(c)==3 and all(x>=4.5 for x in c+cn),(c,cn))
        await at(pg,'2027-01-11T10:00');await openS(pg);await chip(pg,'pharm');L=await pg.evaluate(LST)
        t('zwykły dzień – bez zmian: „otwarte do 20:00”',L.get('A')==['otwarte do 20:00','oh on'] and L.get('B')==['otwarte do 20:00','oh on'],L)
        await pg.evaluate("()=>{$('srchX').click()}")
        # „Po drodze” – dojazd w święto
        await at(pg,'2027-01-01T10:00')
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel');poi.push(Object.assign({id:'f1',kind:'fuel',name:'Stacja 6 km',oh:'Mo-Sa 06:00-22:00'},mk(A+6000,30)));
          poi.push(Object.assign({id:'f2',kind:'fuel',name:'Stacja 9 km',oh:'Mo-Sa 06:00-22:00; PH off'},mk(A+9000,30)))}""")
        await openS(pg);await chip(pg,'fuel');L=await pg.evaluate(LST)
        t('„Po drodze” w święto: „przyjazd w święto – godziny niepewne”; z PH off – „zamknięte, gdy dojedziemy …”',L.get('Stacja 6 km')==['przyjazd w święto – godziny niepewne','oh unk'] and L.get('Stacja 9 km') and L['Stacja 9 km'][0].startswith('zamknięte, gdy dojedziemy') and L['Stacja 9 km'][1]=='oh off',L)
        await pg.evaluate("()=>{clkOff=0;$('srchX').click()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
