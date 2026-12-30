# Wersja 677: w czasie jazdy – cel (apteka) zamknie się przed przyjazdem: komunikat „Cel może być zamknięty, gdy dojedziemy” z dopiskiem „Czynna wtedy apteka:
# Apteka Całodobowa – 1,5 km od celu.” i przyciskami „Nowy cel” / „OK”; „Nowy cel” – planer z tym celem i trasą; cel z godzinami z listy (rodzaj nieznany
# w pamięci) – rodzaj dociągnięty z OSM i ten sam dopisek; cel innego rodzaju (piekarnia) – komunikat jak dotąd, bez dopisku i przycisków
import asyncio,sys,os,json,math,re,urllib.parse
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v677.html');VER=os.environ.get('VER','wersja 677')
OUT='/tmp/shots/v677';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));B=(51.1079,17.0385+20000/KX)
TOAST="()=>({v:$('evToast').style.display==='block',t1:$('evT1').textContent,t2:$('evT2').textContent.replace(/\\u00a0/g,' '),b:[...$('evB').querySelectorAll('button')].map(x=>x.textContent)})"
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if re.search(r'\bnode\(4243\);out tags;',q):
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':4243,'tags':{'amenity':'pharmacy','name':'Apteka Druga','opening_hours':'Mo-Su 08:00-20:00'}}]}))
    if re.search(r'\bnode\(4244\);out tags;',q):
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':4244,'tags':{'shop':'bakery','name':'Piekarnia','opening_hours':'Mo-Su 08:00-20:00'}}]}))
    if re.search(r'\bnode\(4242\);out tags;',q):
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':4242,'tags':{'amenity':'pharmacy','name':'Apteka Cel','opening_hours':'Mo-Su 08:00-20:00'}}]}))
    if 'around:6000' in q and 'amenity=pharmacy' in q and '[opening_hours]' in q:
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':[{'type':'node','id':503,'lat':B[0]+1500/111195,'lon':B[1],'tags':{'amenity':'pharmacy','name':'Apteka Całodobowa','opening_hours':'24/7'}}]}))
    await route.fallback()
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def start(pg,pt):
    await pg.evaluate("(p)=>{F.to.pt=p;F.to.el.value=p.label;$('pick').style.display='flex';$('go').click()}",pt)
    for _ in range(80):
        if await pg.evaluate("()=>!!(route&&route.len>19000&&!window.planPend&&!window.preview&&$('pick').style.display==='none')"):return True
        await pg.wait_for_timeout(250)
    return False
POS={'km':0.0}
async def drive(pg,km):
    await pg.evaluate("()=>{if(route)route.ohChk=0;$('evToast').style.display='none'}")
    x=POS['km']
    while True:
        x=min(km,x+.05)
        await fix(pg,A[0],A[1]+x*1000/KX,90,12);await pg.wait_for_timeout(60)
        if x>=km:break
    POS['km']=km
async def toast(pg,f,ms=6000):
    for _ in range(ms//200):
        q=await pg.evaluate(TOAST)
        if f(q):return q
        await pg.wait_for_timeout(200)
    return await pg.evaluate(TOAST)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T19:40')
        ok=await start(pg,{'lat':B[0],'lon':B[1],'label':'Apteka Cel, Wrocław','osm':'N4242'})
        await drive(pg,1.2)
        q=await toast(pg,lambda q:q['v'] and 'Czynna wtedy' in q['t2'])
        t('o 19:40: „Cel może być zamknięty, gdy dojedziemy” – „Otwarte do 20:00, przyjazd ok. 20:0x (…). Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu.” + „Nowy cel”, „OK”',
          ok and q['v'] and q['t1'].endswith('Cel może być zamknięty, gdy dojedziemy') and re.match(r'^Otwarte do 20:00, przyjazd ok\. 20:\d\d \(godziny z OpenStreetMap\)\. Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu\.$',q['t2']) is not None and q['b']==['Nowy cel','OK'],(ok,q))
        if 'Czynna wtedy' not in q['t2']:
            await b.close();t.end();return
        await pg.screenshot(path=f'{OUT}/toast_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{[...$('evB').querySelectorAll('button')].find(x=>x.textContent==='Nowy cel').click()}")
        for _ in range(60):
            n=await pg.evaluate("()=>({pick:$('pick').style.display!=='none',to:F.to.el.value,osm:F.to.pt&&F.to.pt.osm,note:$('ohinfo').textContent.replace(/\\u00a0/g,' ')})")
            if n['pick'] and n['note'].startswith('Cel: otwarte całą dobę'):break
            await pg.wait_for_timeout(250)
        t('„Nowy cel”: planer z celem „Apteka Całodobowa” (N503) i trasą – „Cel: otwarte całą dobę …”',n['pick'] and n['to']=='Apteka Całodobowa' and n['osm']=='N503' and n['note'].startswith('Cel: otwarte całą dobę'),n)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        for osm,oh,nm,want in (('N4243','Mo-Su 08:00-20:00','Apteka Druga, Wrocław',True),('N4244',None,'Piekarnia, Wrocław',False)):
            POS['km']=0.0
            b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('**/api/interpreter',ovp)])
            await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
            await at(pg,'2027-01-11T19:40')
            pt={'lat':B[0],'lon':B[1],'label':nm,'osm':osm}
            if oh:pt['oh']=oh
            ox=await pg.evaluate("(k)=>OHX.has(k)",osm)   # przed startem: rodzaj celu nieznany
            await pg.evaluate("()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b),n:(c||[]).length});return o.apply(this,arguments)}}")
            ok=await start(pg,pt)
            await drive(pg,1.2)
            if want:
                q=await toast(pg,lambda q:q['v'] and 'Czynna wtedy' in q['t2'],20000)   # dwa zapytania po kolei (rodzaj celu, potem okolica) – podpowiedź może przyjść już po zniknięciu pierwszego komunikatu
                t('cel z godzinami z listy (rodzaj jeszcze nieznany) – rodzaj z OSM i dopisek „Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu.” + „Nowy cel”',
                  ok and not ox and q['v'] and q['t1'].endswith('Cel może być zamknięty, gdy dojedziemy') and q['t2'].endswith('Czynna wtedy apteka: Apteka Całodobowa – 1,5 km od celu.') and q['b']==['Nowy cel','OK'],(ok,ox,q))
            else:
                # zapis wszystkich komunikatów (pod obciążeniem komunikat mógł już zniknąć, zanim test zajrzy na ekran)
                for _ in range(40):
                    L=await pg.evaluate("()=>window.__ts||[]")
                    if any('Cel może być zamknięty' in x['t1'] for x in L):break
                    await pg.wait_for_timeout(250)
                await pg.wait_for_timeout(4000);L=await pg.evaluate("()=>window.__ts||[]")
                c=[x for x in L if 'Cel może być zamknięty' in x['t1']]
                t('cel innego rodzaju (piekarnia) – komunikat jak dotąd, bez dopisku i bez przycisków',
                  ok and len(c)==1 and c[0]['t2'].replace('\u00a0',' ').startswith('Otwarte do 20:00, przyjazd ok. 20:') and 'Czynna wtedy' not in c[0]['t2'] and c[0]['n']==0,(ok,L))
            err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
