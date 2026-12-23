# Wersja 436: wyszukiwarka – „Dom” i „Praca” (gdy zapisane) na górze listy miejsc, z adresem; dotknięcie – podgląd miejsca z „Prowadź”;
# bez zapisanych – bez wierszy; zaparkowane auto nad nimi
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v436.html');VER=os.environ.get('VER','wersja 436')
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':{'label':'Legnicka 10, Wrocław','lat':51.115,'lon':16.99},'recent':[]}
FAV=[{'title':'Siłownia','sub':'','label':'Rynek, Oława','lat':50.94,'lon':17.29}]
ROWS="()=>[...$('srchFavs').children].map(d=>d.classList&&d.classList.contains('h')?'#'+d.textContent:(()=>{const s=d.querySelector('span');return s?[s.className,s.querySelector('b')?s.querySelector('b').textContent:s.textContent,(s.querySelector('small')||{}).textContent||'',s.getAttribute('role')]:null})())"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','places':json.dumps(PL),'favs':json.dumps(FAV)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.click('#srchfab');await pg.wait_for_timeout(500)
        r=await pg.evaluate(ROWS)
        t('wyszukiwarka: na górze „Dom” i „Praca” z adresami (przyciski dla czytnika), potem ulubione',len(r)>=4 and r[0]==['plhome','Dom','Kasztanowa 5, Wrocław','button'] and r[1]==['plwork','Praca','Legnicka 10, Wrocław','button'] and r[2]=='#Ulubione miejsca' and r[3][1]=='Siłownia',r)
        await pg.click('#srchFavs span.plhome');await pg.wait_for_timeout(800)
        st=await pg.evaluate("()=>({box:$('srchBox').style.display,br:!!window.browse,it:window.browseIt?[window.browseIt.title,+window.browseIt.lat,+window.browseIt.lon]:null})")
        t('dotknięcie „Dom” – podgląd miejsca (Dom, jego współrzędne)',st['box']=='none' and st['br'] and st['it']==['Dom',51.12,17.0],st)
        await pg.evaluate("()=>{try{$('brwBack').click()}catch(e){}}");await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{localStorage.setItem('park',JSON.stringify({lat:51.1,lon:17.03,t:Date.now()}));places.work=null}")
        await pg.click('#srchfab');await pg.wait_for_timeout(500)
        r=await pg.evaluate(ROWS)
        t('zaparkowane auto nad domem; bez pracy – bez jej wiersza',len(r)>=3 and r[0][0]=='pkCar' and r[1][:2]==['plhome','Dom'] and r[2]=='#Ulubione miejsca',r)
        await pg.evaluate("()=>{$('srchX').click();localStorage.removeItem('park');places.home=null;favs.length=0}");await pg.wait_for_timeout(300)
        await pg.click('#srchfab');await pg.wait_for_timeout(500)
        r=await pg.evaluate(ROWS)
        t('bez domu, pracy i ulubionych – lista pusta',r==[],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
