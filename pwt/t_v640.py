# Wersja 640: ostatnie cele w wyszukiwarce – stan teraz pod nazwą, nad miejscowością („otwarte do 20:00”, czerwone „zamknięte – …”, zawija się);
# cele bez numeru obiektu – bez zmian; godziny ulubionych i ostatnich celów jednym zapytaniem; przy kolejnym otwarciu – z pamięci
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v640.html');VER=os.environ.get('VER','wersja 640')
OUT='/tmp/shots/v640';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
Q=[]
OH={'node11':'Mo-Fr 08:00-20:00','node55':'Mo-Su 10:00-18:00','way66':'24/7'}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'out tags;' in q and '(id:' in q:
        Q.append(q);E=[]
        for typ,ids in re.findall(r'\b(node|way|relation)\(id:([\d,]+)\);',q):
            for i in ids.split(','):E.append({'type':typ,'id':int(i),'tags':{'opening_hours':OH[typ+i]} if (typ+i) in OH else {}})
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':E}))
    await route.fallback()
FAVS=[{'title':'Apteka Ulubiona','sub':'','label':'Apteka Ulubiona, Wrocław','lat':51.11,'lon':17.03,'osm':'N11'}]
PLACES={'home':None,'work':None,'recent':[{'label':'Muzeum Testowe, Wrocław','lat':51.12,'lon':17.04,'osm':'N55'},{'label':'Stacja Całodobowa','lat':51.13,'lon':17.05,'osm':'W66'},
        {'label':'Rynek, Wrocław','lat':51.11,'lon':17.032}]}
ROWS="""()=>[...document.querySelectorAll('#srchRec>div>span')].map(s=>{const b=s.querySelector('b'),m=s.querySelector('small:not(.oh)'),o=s.querySelector('small.oh');return {n:b?b.textContent:'',s:m?m.textContent:null,oh:o?o.textContent.replace(/\\u00a0/g,' '):null,c:o?o.className:null,
  ord:[...s.children].map(x=>x.tagName+(x.classList.contains('oh')?'.oh':'')).join(','),ws:o?getComputedStyle(o).whiteSpace:null}})"""
async def rows(pg,n):
    for _ in range(40):
        R=await pg.evaluate(ROWS)
        if sum(1 for x in R if x['c'])>=n:return R
        await pg.wait_for_timeout(200)
    return await pg.evaluate(ROWS)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAVS),'places':json.dumps(PLACES)},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T19:00').getTime()-Date.now())/1000}")
        await pg.evaluate("()=>{$('srchfab').click()}")
        R=await rows(pg,2);g={x['n']:x for x in R}
        t('o 19:00: muzeum „zamknięte – otwarcie jutro o 10:00” (czerwone) pod nazwą, nad „Wrocław”; stacja „otwarte całą dobę”; Rynek – bez zmian („Wrocław”)',
          g.get('Muzeum Testowe',{}).get('oh')=='zamknięte – otwarcie jutro o 10:00' and g['Muzeum Testowe']['c']=='oh off' and g['Muzeum Testowe']['s']=='Wrocław' and g['Muzeum Testowe']['ord']=='B,SMALL.oh,SMALL'
          and g.get('Stacja Całodobowa',{}).get('oh')=='otwarte całą dobę' and g['Stacja Całodobowa']['c']=='oh on' and g['Stacja Całodobowa']['s'] is None
          and g.get('Rynek',{}).get('s')=='Wrocław' and g['Rynek']['oh'] is None,R)
        t('stan zawija się do następnego wiersza (godzina nie ginie za wielokropkiem)',g.get('Muzeum Testowe',{}).get('ws')=='normal',g.get('Muzeum Testowe'))
        t('jedno zapytanie: ulubione i ostatnie cele razem (node 11, 55; way 66)',len(Q)==1 and re.search(r'node\(id:11,55\);',Q[0]) and 'way(id:66);' in Q[0],Q)
        await pg.screenshot(path=f'{OUT}/rec_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{$('srchX').click();clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('srchfab').click()}")
        R=await rows(pg,2);g={x['n']:x for x in R}
        t('ponowne otwarcie (12:00): z pamięci, muzeum „otwarte do 18:00”',len(Q)==1 and g.get('Muzeum Testowe',{}).get('oh')=='otwarte do 18:00',(len(Q),R))
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
