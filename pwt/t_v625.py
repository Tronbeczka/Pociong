# Wersja 625: „Po drodze” w czasie jazdy – godziny otwarcia w chwili dojazdu do miejsca (ETA), nie teraz:
# o 21:50 stacja „06:00-22:00” 6 km przed autem – „otwarte do 22:00”, taka sama 12 km dalej – „zamknięte, gdy dojedziemy – otwarcie jutro o 06:00”;
# 24/7 – „otwarte całą dobę”; bez godzin – nic; parking przy celu – stan w chwili przyjazdu do celu; godziny z odpowiedzi Overpass trafiają do listy
import asyncio,sys,os,json,math,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v625.html');VER=os.environ.get('VER','wersja 625')
OUT='/tmp/shots/v625';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))   # 20 km na wschód
SEEN={'poi':0}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'toll_booth' in q:   # zapytanie o miejsca na trasie (loadPoi)
        SEEN['poi']+=1
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':990001,'lat':A[0]+30/111195,'lon':A[1]+.05,'tags':{'amenity':'fuel','name':'Z Overpass','opening_hours':'Mo-Su 06:00-22:00'}}]}))
    await route.fallback()
LIST="""()=>[...document.querySelectorAll('#srchAlong .ls>div')].map(r=>{const s=r.querySelector('.t small'),o=s&&s.querySelector('.oh'),n=x=>x.replace(/\\u00a0/g,' ');return {n:r.querySelector('.t b').textContent,s:s?n(s.textContent):'',oh:o?n(o.textContent):null,c:o?o.className:null}})"""
async def cat(pg,k):
    await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(400)
    await pg.evaluate("(k)=>{const b=[...document.querySelectorAll('#srchAlong .ch button')].find(x=>x.dataset.k===k);b&&b.click()}",k);await pg.wait_for_timeout(200)
    return await pg.evaluate(LIST)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        for _ in range(40):
            if await pg.evaluate("()=>window._poiR===route"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        g=await pg.evaluate("()=>(poi||[]).filter(x=>x.name==='Z Overpass').map(x=>x.oh)")
        t('godziny otwarcia z odpowiedzi Overpass (miejsca na trasie)',SEEN['poi']>0 and g==['Mo-Su 06:00-22:00'],(SEEN,g))
        # stan kontrolowany: miejsca wstawione przy trasie, czas aplikacji 21:50 (poniedziałek)
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel'&&x.kind!=='parking'&&x.kind!=='charge');
          poi.push(Object.assign({id:'f1',kind:'fuel',name:'Stacja 6 km',oh:'Mo-Su 06:00-22:00'},mk(A+6000,30)));
          poi.push(Object.assign({id:'f2',kind:'fuel',name:'Stacja 9 km',oh:'24/7'},mk(A+9000,30)));
          poi.push(Object.assign({id:'f3',kind:'fuel',name:'Stacja 12 km',oh:'Mo-Su 06:00-22:00'},mk(A+12000,30)));
          poi.push(Object.assign({id:'f4',kind:'fuel',name:'Stacja 15 km'},mk(A+15000,30)));
          poi.push({id:'p1',kind:'parking',name:'Parking przy celu',fee:'no',oh:'Mo-Sa 08:30-22:00',lat:endPt.lat+150/111195,lon:endPt.lon});
          clkOff=(new Date('2027-01-11T21:50').getTime()-Date.now())/1000}""")
        eta=await pg.evaluate("()=>[6000,12000].map(d=>new Date(xEtaS(route,(route.along||0)+d)*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}))")
        L=await cat(pg,'fuel');g={x['n']:x for x in L}
        exp={'Stacja 6 km':('otwarte do 22:00','oh on'),'Stacja 9 km':('otwarte całą dobę','oh on'),'Stacja 12 km':('zamknięte, gdy dojedziemy – otwarcie jutro o 06:00','oh off'),'Stacja 15 km':(None,None)}
        bad=[(k,g.get(k)) for k,(o,c) in exp.items() if not g.get(k) or g[k]['oh']!=o or g[k]['c']!=c]
        t(f'o 21:50 (dojazd: {eta[0]} i {eta[1]}): 6 km – „otwarte do 22:00”, 12 km – „zamknięte, gdy dojedziemy – otwarcie jutro o 06:00”, 24/7, bez godzin – nic',eta==['21:58','22:06'] and not bad,(eta,bad,L))
        t('podpis: „za 6,0 km · otwarte do 22:00”',g.get('Stacja 6 km',{}).get('s')=='za 6,0 km · otwarte do 22:00',g.get('Stacja 6 km'))
        await pg.screenshot(path=f'{OUT}/along_{VER.split()[-1]}.png')
        L=await cat(pg,'parking')
        t('parking przy celu – stan w chwili przyjazdu do celu (ok. 22:18): „zamknięte, gdy dojedziemy – otwarcie jutro o 08:30”',len(L)==1 and L[0]['oh']=='zamknięte, gdy dojedziemy – otwarcie jutro o 08:30' and L[0]['s'].startswith('150 m od celu · bezpłatny · '),L)
        sub=await pg.evaluate("()=>{let it=null;const o=placePick;placePick=x=>{it=x};try{const e=document.querySelector('#srchAlong .ls>div .t');e&&e.click()}finally{placePick=o}return it&&{sub:it.sub.replace(/\\u00a0/g,' '),oh:it.oh}}")
        t('wybrany parking niesie godziny (podpis i dane)',sub and sub['sub'].endswith(' · zamknięte, gdy dojedziemy – otwarcie jutro o 08:30') and sub['oh']=='Mo-Sa 08:30-22:00',sub)
        # wcześniej – wszystkie czynne
        await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000}")
        L=await cat(pg,'fuel');g={x['n']:x for x in L}
        t('w południe: obie stacje „otwarte do 22:00”',g.get('Stacja 6 km',{}).get('oh')=='otwarte do 22:00' and g.get('Stacja 12 km',{}).get('oh')=='otwarte do 22:00',L)
        await pg.evaluate("()=>{clkOff=0;$('srchX').click()}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
