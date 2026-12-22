# Każdy przykład z pomocy głosowej (VHELP) w trzech stanach: bez trasy, w czasie jazdy z trasą, w podglądzie miejsca – odpowiedź aplikacji;
# wypisuje „Nie rozumiem” i błędy strony. Użycie: python3 x394vhelp.py APP
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':{'label':'Legnicka 10, Wrocław','lat':51.115,'lon':17.0},'recent':[{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032}]}
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'geometry':{'type':'Point','coordinates':[16.77,51.03]},'properties':{'name':'Testowe','city':'Wrocław'}}]}))
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL)},routes=[('https://photon.komoot.io/api/**',photon)])
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        V=await pg.evaluate("()=>VHELP.flat()")
        bad=[];n=0
        async def reset(state):
            await pg.evaluate("()=>{try{voiceGo.stop&&voiceGo.stop()}catch(e){}try{if(getComputedStyle($('alarm')).display!=='none')$('alarm').style.display='none'}catch(e){}for(let i=0;i<6;i++){try{if(!window.backClose())break}catch(e){break}}}")
            if state=='bez trasy':
                await pg.evaluate("()=>{try{if(route||window.preview)$('closeNav').click()}catch(e){}$('pick').style.display='none'}")
                await fix(pg,51.1079,17.0385,30,0)
            elif state=='jazda':
                ok=await pg.evaluate("()=>!!route&&!!nav&&!window.preview")
                if not ok:
                    await pg.evaluate("()=>{try{if(window.preview)$('closeNav').click()}catch(e){}}")
                    await plan(pg,51.03,16.77)
                    await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
                await pg.evaluate("()=>{$('pick').style.display='none'}")
                await fix(pg,51.1079,17.0385,30,10)
            else:
                await pg.evaluate("()=>{try{if(route)$('closeNav').click()}catch(e){}$('pick').style.display='none';enterBrowse({title:'Hala Stulecia',sub:'Wrocław',label:'Hala Stulecia, Wrocław',lat:51.107,lon:17.077})}")
            await pg.wait_for_timeout(300)
        for state in ('bez trasy','jazda','podgląd'):
            for ph in V:
                await reset(state)
                await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
                l0=len(logs)
                try:await pg.evaluate("(x)=>window.voiceCmd(x)",ph)
                except Exception as e:bad.append((state,ph,'wyjątek '+str(e)[:80]))
                await pg.wait_for_timeout(900)
                sp=await pg.evaluate("()=>window.__sp.slice()");n+=1
                if any(x.startswith('Nie rozumiem') for x in sp):bad.append((state,ph,sp))
                if len(logs)>l0:bad.append((state,ph,logs[l0:]))
                print(f'{state:10s} | {ph:32s} | {" / ".join(sp)[:150]}',flush=True)
        print('poleceń:',n,'problemów:',len(bad))
        for x in bad:print('  PROBLEM',x)
        await b.close()
asyncio.run(main())
