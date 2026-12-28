# Wersja 637: ulubione w wyszukiwarce – pod nazwą stan teraz („otwarte do 20:00” zielone, „zamknięte – otwarcie jutro o 06:00” czerwone,
# „otwarte całą dobę”) dla miejsc z numerem obiektu OSM; wszystkie jednym zapytaniem „node(id:…)/way(id:…)”, przy kolejnym otwarciu – z pamięci;
# ulubione bez numeru albo bez godzin – sama nazwa; nazwa nadal skracana wielokropkiem; czytelne w dzień i w nocy
import asyncio,sys,os,json,math,urllib.parse,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v637.html');VER=os.environ.get('VER','wersja 637')
OUT='/tmp/shots/v637';os.makedirs(OUT,exist_ok=True)
LA,LO=51.1079,17.0385
Q=[]
OH={'node11':'Mo-Fr 08:00-20:00','way22':'Mo-Su 06:00-21:00','node33':'24/7'}
async def ovp(route,req):
    q=urllib.parse.parse_qs(req.post_data or '').get('data',[''])[0] if req.method=='POST' else ''
    if 'out tags;' in q and '(id:' in q:
        Q.append(q)
        E=[]
        for typ,ids in re.findall(r'\b(node|way|relation)\(id:([\d,]+)\);',q):
            for i in ids.split(','):
                tg={'opening_hours':OH[typ+i]} if (typ+i) in OH else {}
                E.append({'type':typ,'id':int(i),'tags':tg})
        return await route.fulfill(status=200,content_type='application/json',body=json.dumps({'elements':E}))
    await route.fallback()
FAVS=[{'title':'Apteka Ulubiona','sub':'','label':'Apteka Ulubiona, Wrocław','lat':51.11,'lon':17.03,'osm':'N11'},
      {'title':'Sklep z bardzo długą nazwą, która nie mieści się w jednym wierszu listy','sub':'','label':'Sklep','lat':51.10,'lon':17.04,'osm':'W22'},
      {'title':'Stacja Całodobowa','sub':'','label':'Stacja','lat':51.12,'lon':17.05,'osm':'N33'},
      {'title':'Działka','sub':'','label':'Działka','lat':51.13,'lon':17.06},
      {'title':'Bez godzin','sub':'','label':'Bez godzin','lat':51.14,'lon':17.07,'osm':'N44'}]
ROWS="""()=>[...document.querySelectorAll('#srchFavs>div>span')].filter(s=>!/^pl/.test(s.className)).map(s=>{const o=s.querySelector('small.oh'),ft=s.querySelector('.ft');return {n:ft?ft.textContent:s.textContent,oh:o?o.textContent.replace(/\\u00a0/g,' '):null,c:o?o.className:null,
  ell:ft?getComputedStyle(ft).textOverflow:null,ov:ft?ft.scrollWidth>ft.clientWidth:null}})"""
CON="""(sel)=>{const k=document.querySelector(sel);if(!k)return null;let e=k,bg='rgba(0, 0, 0, 0)';while(e&&(bg==='rgba(0, 0, 0, 0)'||bg==='transparent')){bg=getComputedStyle(e).backgroundColor;e=e.parentElement}
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def rows(pg,n=3):
    for _ in range(40):
        R=await pg.evaluate(ROWS)
        if sum(1 for x in R if x['oh'])>=n:return R
        await pg.wait_for_timeout(200)
    return await pg.evaluate(ROWS)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=LA,lon=LO,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAVS)},routes=[('**/api/interpreter',ovp)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,LA,LO,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{clkOff=(new Date('2027-01-11T21:00').getTime()-Date.now())/1000}")
        await pg.evaluate("()=>{$('srchfab').click()}")
        R=await rows(pg)
        g={x['n']:x for x in R}
        t('jedno zapytanie o godziny wszystkich ulubionych z numerem (node 11, 33, 44; way 22)',len(Q)==1 and re.search(r'node\(id:11,33,44\);',Q[0]) and 'way(id:22);' in Q[0],Q)
        exp={'Apteka Ulubiona':('zamknięte – otwarcie jutro o 08:00','oh off'),'Stacja Całodobowa':('otwarte całą dobę','oh on'),'Działka':(None,None),'Bez godzin':(None,None)}
        bad=[(k,g.get(k)) for k,(o,c) in exp.items() if not g.get(k) or g[k]['oh']!=o or g[k]['c']!=c]
        long=[x for x in R if x['n'].startswith('Sklep z bardzo')]
        t('o 21:00: apteka „zamknięte – otwarcie jutro o 08:00” (czerwone), stacja „otwarte całą dobę”, bez numeru i bez godzin – sama nazwa',not bad,(bad,R))
        t('długa nazwa: „otwarte do 21:00”? nie – o 21:00 sklep 06–21 „zamknięte – otwarcie jutro o 06:00”; nazwa skracana wielokropkiem',
          len(long)==1 and long[0]['oh']=='zamknięte – otwarcie jutro o 06:00' and long[0]['ell']=='ellipsis' and long[0]['ov'],long)
        k=await pg.evaluate(CON,"#srchFavs small.oh.off");t('dzień: stan czytelny (kontrast ≥ 4,5)',k is not None and k>=4.5,k)
        await pg.screenshot(path=f'{OUT}/favs_{VER.split()[-1]}.png')
        # ponowne otwarcie – z pamięci, stan na nowo (12:00)
        await pg.evaluate("()=>{$('srchX').click();clkOff=(new Date('2027-01-11T12:00').getTime()-Date.now())/1000}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('srchfab').click()}")
        R=await rows(pg);g={x['n']:x for x in R}
        t('ponowne otwarcie: bez nowego zapytania; o 12:00 apteka „otwarte do 20:00” (zielone)',len(Q)==1 and g.get('Apteka Ulubiona',{}).get('oh')=='otwarte do 20:00' and g['Apteka Ulubiona']['c']=='oh on',(len(Q),R))
        c=await pg.evaluate("()=>{let it=null;const o=placePick;placePick=x=>{it=x};try{const e=[...document.querySelectorAll('#srchFavs>div>span')].find(s=>s.textContent.startsWith('Apteka Ulubiona'));e&&e.click()}finally{placePick=o}return it&&it.title}")
        t('dotknięcie ulubionego z godzinami – podgląd tego miejsca',c=='Apteka Ulubiona',c)
        await pg.evaluate("()=>{night=true;applyNight();$('srchfab').click()}");await rows(pg)
        k=await pg.evaluate(CON,"#srchFavs small.oh.on");t('noc: stan czytelny (kontrast ≥ 4,5)',k is not None and k>=4.5,k)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
