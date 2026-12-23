# Wersja 378: ulubione – po ✕ „Usunięto z ulubionych” z „Cofnij”; „Cofnij” przywraca na to samo miejsce listy; bez „Cofnij” – usunięte na stałe
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v378.html');VER=os.environ.get('VER','wersja 378')
F=[{'title':'Galeria Dominikańska','lat':51.108,'lon':17.04,'label':'Galeria Dominikańska'},{'title':'Sky Tower','lat':51.094,'lon':17.019,'label':'Sky Tower'},{'title':'Dworzec Główny','lat':51.098,'lon':17.036,'label':'Dworzec Główny'}]
L="()=>({ui:[...$('srchFavs').querySelectorAll('div>span')].map(x=>x.textContent).filter(x=>!x.startsWith('🅿')),ls:JSON.parse(localStorage.getItem('favs')||'[]').map(x=>x.title),toast:getComputedStyle($('evToast')).display!=='none'?[$('evT1').textContent,$('evT2').textContent,[...$('evB').children].map(b=>b.textContent)]:null,al:[...$('srchFavs').querySelectorAll('div>button:not(.fe)')].map(b=>b.getAttribute('aria-label'))})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(F)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(400)
        r=await pg.evaluate(L)
        t('przyciski ✕ z nazwą miejsca dla czytnika',r['al'][:3]==['Usuń z ulubionych: '+f['title'] for f in F],r['al'])
        await pg.evaluate("()=>{[...$('srchFavs').querySelectorAll('div>button:not(.fe)')][1].click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(L)
        t('✕ przy „Sky Tower” – usunięte, okienko „Usunięto z ulubionych · Sky Tower” z „Cofnij”',r['ui']==['Galeria Dominikańska','Dworzec Główny'] and r['ls']==r['ui'] and r['toast']==['Usunięto z ulubionych','Sky Tower',['Cofnij']],r)
        await pg.evaluate("()=>{$('evB').querySelector('button').click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(L)
        t('„Cofnij” – „Sky Tower” wraca na to samo miejsce (także w pamięci)',r['ui']==[f['title'] for f in F] and r['ls']==r['ui'],r)
        await pg.evaluate("()=>{[...$('srchFavs').querySelectorAll('div>button:not(.fe)')][0].click()}");await pg.wait_for_timeout(7600)
        r=await pg.evaluate(L)
        t('bez „Cofnij” – po chwili okienko znika, miejsce usunięte na stałe',not r['toast'] and r['ls']==['Sky Tower','Dworzec Główny'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
