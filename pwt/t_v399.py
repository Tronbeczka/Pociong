# Wersja 399: szybki wybór podpowiedzi (Enter / dotknięcie własnego miejsca przed wynikami z internetu) – lista nie wraca po chwili
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v399.html');VER=os.environ.get('VER','wersja 399')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':None,'recent':[{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032}]}
GEO="""()=>{geocode=async q=>{await new Promise(r=>setTimeout(r,300));return [{title:q+' 1',sub:'Wrocław',label:q+' 1, Wrocław',lat:51.2,lon:17.2}]}}"""
async def typ(pg,sel,txt):
    await pg.click(sel);await pg.keyboard.press('Control+A');await pg.keyboard.press('Backspace');await pg.keyboard.type(txt,delay=5)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(GEO)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await typ(pg,'#to','dom');await pg.keyboard.press('Enter');await pg.wait_for_timeout(1200)
        r=await pg.evaluate("()=>({to:F.to.pt&&F.to.pt.label,sug:$('sug').children.length})")
        t('Enter od razu po wpisaniu „dom” – wybrany Dom, lista nie wraca',r=={'to':'Kasztanowa 5, Wrocław','sug':0},r)
        await typ(pg,'#via','dzia');await pg.wait_for_timeout(60);await pg.click('#sug>div:first-child');await pg.wait_for_timeout(1200)
        r=await pg.evaluate("()=>({via:F.via.pt&&F.via.pt.label,sug:$('sug').children.length})")
        t('dotknięcie własnego miejsca przed wynikami – lista nie wraca',r=={'via':'Działka','sug':0},r)
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(300)
        await pg.click('#srchfab');await pg.wait_for_timeout(300)
        await pg.keyboard.type('ryn',delay=5);await pg.wait_for_timeout(60);await pg.click('#srchSug>div:first-child');await pg.wait_for_timeout(1200)
        r=await pg.evaluate("()=>({box:$('srchBox').style.display,sug:$('srchSug').children.length})")
        t('wyszukiwarka: wybór przed wynikami – okno zamknięte, bez spóźnionych wyników',r=={'box':'none','sug':0},r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
