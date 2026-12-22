# dostępność (axe-core) nowych elementów 379–401: wyszukiwarka z ulubionymi, zaparkowanym autem i ostatnimi celami, podpowiedzi z własnymi
# miejscami (planer i wyszukiwarka), przystanki z ✕, Historia i dane (dom, praca, ostatnie cele); dzień i noc
import asyncio,sys,json,time,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
from x281axe import scan
APP=sys.argv[1]
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'},{'title':'Dom babci','lat':51.08,'lon':17.1,'label':'Dom babci'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':{'label':'Legnicka 10, Wrocław','lat':51.115,'lon':17.0},'recent':[{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032},{'label':'Sky Tower, Wrocław','lat':51.0945,'lon':17.019}]}
GEO="""()=>{geocode=async q=>[{title:q+' 1',sub:'Wrocław',label:q+' 1, Wrocław',lat:51.2,lon:17.2}]}"""
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            acc=collections.defaultdict(lambda:{'n':0,'where':set(),'ex':[]})
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=night,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL),'park':json.dumps({'lat':51.1,'lon':17.03,'t':int(time.time()*1000)})})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=800)
            await pg.evaluate(GEO)
            await pg.click('#srchfab');await pg.wait_for_timeout(600);await scan(pg,'wyszukiwarka: ulubione i ostatnie',acc)
            await pg.keyboard.type('dom',delay=5);await pg.wait_for_timeout(700);await scan(pg,'wyszukiwarka: wyniki z własnymi miejscami',acc)
            await pg.evaluate("()=>$('srchX').click()")
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
            await pg.click('#to');await pg.keyboard.type('dom',delay=5);await pg.wait_for_timeout(700);await scan(pg,'planer: podpowiedzi',acc)
            await pg.evaluate("()=>{$('sug').innerHTML='';F.via.el.value='Rynek';F.via.pt={lat:51.11,lon:17.032,label:'Rynek'};$('addvia').click();$('addvia').click();document.activeElement.blur()}");await pg.wait_for_timeout(300)
            await scan(pg,'planer: przystanki z ✕',acc)
            await pg.evaluate("()=>{$('pickx').click();openSettings();setCat('data')}");await pg.wait_for_timeout(700);await scan(pg,'Historia i dane',acc)
            print('== podsumowanie','noc' if night else 'dzień')
            for k,v in acc.items():print('  ',k,v['n'],sorted(v['where']))
            print('błędy strony:',[l for l in logs if 'pageerror' in l][:3])
            await b.close()
asyncio.run(main())
