# Wersja 658: wyszukiwarka – po wpisaniu „apteka”, „stacja (paliw)”, „ładowarka”, „parking”, „MOP” na górze skrót „Apteki w pobliżu” / „Stacje paliw po drodze”…;
# dotknięcie – pole puste, lista „W pobliżu” / „Po drodze” z tą kategorią (także gdy lista dopiero się wczytuje); bez skrótu: „stacja kolejowa”, „ul. Parkingowa”,
# krótkie wpisy, kategorie spoza listy (MOP bez trasy, apteki w czasie jazdy) i puste kategorie
import asyncio,sys,os,json,math,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v658.html');VER=os.environ.get('VER','wersja 658')
A=(51.1079,17.0385);B=(51.1079,17.0385+20000/(111195*math.cos(math.radians(51.1079))))
NBQ={'n':0}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'amenity=pharmacy' in q and 'around:3000' in q:
        NBQ['n']+=1
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':777,'lat':A[0]+500/111195,'lon':A[1],'tags':{'amenity':'pharmacy','name':'Apteka Z Sieci','opening_hours':'24/7'}}]}))
    await route.fallback()
CAT="()=>{const b=document.querySelector('#srchCat button');return b?{t:b.querySelector('b').textContent,s:b.querySelector('small').textContent}:null}"
ST="""()=>{const on=document.querySelector('#srchAlong .ch button.on');return {v:$('srchIn').value,cat:$('srchCat').children.length,al:getComputedStyle($('srchAlong')).display,
  h:(document.querySelector('#srchAlong b.h')||{}).textContent||null,on:on?on.dataset.k:null,f:document.activeElement===on&&!!on,rows:[...document.querySelectorAll('#srchAlong .ls>div .t b')].map(b=>b.textContent)}}"""
NB="""(L)=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:L.map((x,i)=>({id:i+1,kind:x[0],name:x[1],lat:last.lat+x[2]/111195,lon:last.lon,oh:x[3]||undefined,osm:'N'+(9000+i)}))}}"""
async def typ(pg,q):
    await pg.fill('#srchIn',q);await pg.wait_for_timeout(120)
    return await pg.evaluate(CAT)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate(NB,[['pharm','Apteka Centralna',300,'24/7'],['pharm','Apteka Druga',900],['fuel','Orlen',500,'24/7'],['parking','Parking A',200]])
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        c=await typ(pg,'apteka')
        t('„apteka”: skrót „Apteki w pobliżu” – „najbliższe, z godzinami otwarcia”',c=={'t':'Apteki w pobliżu','s':'najbliższe, z godzinami otwarcia'},c)
        if not c:
            await b.close();t.end();return
        await pg.click('#srchCat button');await pg.wait_for_timeout(300)
        s=await pg.evaluate(ST)
        t('dotknięcie: pole puste, bez skrótu, lista „W pobliżu” z wybranymi aptekami (fokus na kategorii)',s['v']=='' and s['cat']==0 and s['al']=='block' and s['h'].startswith('W pobliżu') and s['on']=='pharm' and s['f'] and s['rows']==['Apteka Centralna','Apteka Druga'],s)
        R={}
        for q in ['Apte','stacja paliw','tankowanie','parking','ładowarka','Stacja kolejowa','ul. Parkingowa','ap','mop','Legnicka']:R[q]=await typ(pg,q)
        g={q:(v['t'] if v else None) for q,v in R.items()}
        exp={'Apte':'Apteki w pobliżu','stacja paliw':'Stacje paliw w pobliżu','tankowanie':'Stacje paliw w pobliżu','parking':'Parkingi w pobliżu','ładowarka':None,
             'Stacja kolejowa':None,'ul. Parkingowa':None,'ap':None,'mop':None,'Legnicka':None}
        t('dopasowania: początek słowa, „stacja paliw”, „tankowanie”, „parking”; bez skrótu: brak ładowarek w pobliżu, „Stacja kolejowa”, „ul. Parkingowa”, „ap”, MOP bez trasy, ulica',g==exp,g)
        # lista „W pobliżu” jeszcze niewczytana – skrót, a po wczytaniu wybrana kategoria
        await pg.evaluate("()=>{$('srchX').click();nbC=null}");await pg.wait_for_timeout(150)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(200)
        c=await typ(pg,'apteki');await pg.click('#srchCat button')
        for _ in range(40):
            s=await pg.evaluate(ST)
            if s['on']:break
            await pg.wait_for_timeout(200)
        t('lista wczytywana dopiero po dotknięciu: po wczytaniu wybrane apteki',c is not None and NBQ['n']>=1 and s['on']=='pharm' and s['rows']==['Apteka Z Sieci'],(c,NBQ,s))
        await pg.evaluate("()=>{$('srchX').click()}")
        # podgląd miejsca – list nie ma, więc i skrótu
        await pg.evaluate("()=>{enterBrowse({title:'Rynek',sub:'',label:'Rynek',lat:51.11,lon:17.03})}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        c=await typ(pg,'apteka')
        t('w podglądzie miejsca – bez skrótu (nie ma tam list)',c is None,c)
        await pg.evaluate("()=>{$('srchX').click();$('brwBack').click()}");await pg.wait_for_timeout(500)
        # w czasie jazdy – „Po drodze”
        await plan(pg,*B)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.len>19000)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al);return {lat:a[0]+s/111195,lon:a[1]}};const A=R.along||0;
          poi=poi.filter(x=>x.kind!=='fuel');poi.push(Object.assign({id:'f1',kind:'fuel',name:'Stacja 6 km',oh:'24/7'},mk(A+6000,30)))}""")
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        c=await typ(pg,'stacja')
        t('w czasie jazdy „stacja”: „Stacje paliw po drodze” – „przed nami na trasie, z godzinami otwarcia”',c=={'t':'Stacje paliw po drodze','s':'przed nami na trasie, z godzinami otwarcia'},c)
        if c:
            await pg.click('#srchCat button');await pg.wait_for_timeout(300);s=await pg.evaluate(ST)
            t('dotknięcie: lista „Po drodze” ze stacjami',s['v']=='' and s['h'].startswith('Po drodze') and s['on']=='fuel' and s['rows']==['Stacja 6 km'],s)
        c=await typ(pg,'apteka')
        t('w czasie jazdy „apteka” – bez skrótu (aptek nie ma na liście „Po drodze”)',c is None,c)
        await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(150)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(200)
        n=await pg.evaluate("()=>$('srchCat').children.length")
        t('po ponownym otwarciu wyszukiwarki – bez starego skrótu',n==0,n)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
