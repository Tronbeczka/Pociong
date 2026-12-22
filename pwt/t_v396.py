# Wersja 396: uszkodzone dane w pamięci (ulubione, dom, praca, ostatnie cele) – błędne wpisy pomijane, aplikacja działa bez błędów
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v396.html');VER=os.environ.get('VER','wersja 396')
CASES=[
 ('ulubione nie listą, miejsca – lista',{'favs':'{"a":1}','places':'[1,2]'},{'favs':[],'home':None,'work':None,'rec':[]}),
 ('wpisy bez współrzędnych / z tekstem zamiast liczb',{'favs':json.dumps([None,{'title':'X'},{'title':'Ok','lat':'51.1','lon':'17.0'},{'lat':51,'lon':17},{'title':'Zle','lat':None,'lon':17}]),
   'places':json.dumps({'home':{'label':'Dom','lat':'abc','lon':1},'work':5,'recent':[{'label':'R','lat':51.1,'lon':17},{'label':'','lat':1,'lon':1},{'lat':51,'lon':17},'x']})},
   {'favs':[['Ok',51.1,17],['Miejsce',51,17]],'home':None,'work':None,'rec':['R']}),
 ('ostatnie cele nie listą',{'favs':'[]','places':json.dumps({'home':{'label':'Kasztanowa 5','lat':51.12,'lon':17.0},'recent':'abc'})},{'favs':[],'home':'Kasztanowa 5','work':None,'rec':[]}),
]
async def main():
    t=T()
    async with async_playwright() as p:
        for name,ls,exp in CASES:
            L={'wxMap':'false','xhint':'true'};L.update(ls)
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls=L)
            if name==CASES[0][0]:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            r=await pg.evaluate("()=>({favs:favs.map(f=>[f.title,f.lat,f.lon]),home:places.home&&places.home.label,work:places.work&&places.work.label,rec:places.recent.map(x=>x.label),num:favs.every(f=>typeof f.lat==='number')})")
            t(f'{name}: błędne wpisy pominięte, współrzędne liczbami',r['favs']==exp['favs'] and r['home']==exp['home'] and r['work']==exp['work'] and r['rec']==exp['rec'] and r['num'],r)
            await pg.click('#srchfab');await pg.wait_for_timeout(300)
            await pg.keyboard.type('ok',delay=5);await pg.keyboard.type('a',delay=5);await pg.wait_for_timeout(200)
            await pg.evaluate("()=>$('srchX').click()")
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(200)
            await pg.click('#to');await pg.keyboard.type('mie',delay=5);await pg.wait_for_timeout(200)
            await pg.evaluate("()=>{$('pickx').click()}")
            for ph in ['pokaż ulubione','zamknij','ostatnie cele','zamknij','jedź do ostatniego celu']:
                await pg.evaluate("(x)=>window.voiceCmd(x)",ph);await pg.wait_for_timeout(250)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{name}: wyszukiwarka, podpowiedzi i polecenia bez błędów',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
