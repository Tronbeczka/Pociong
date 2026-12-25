# Wersja 550: godziny słowami w poleceniach o czasie – ta sama odpowiedź i te same pola (przyjazd/wyjazd) co dla godziny cyframi:
# „na ósmą” = „na 8”, „ósmą trzydzieści” = „8:30”, „wpół do ósmej” = „7:30”, „siódmej czterdzieści pięć” = „7:45”,
# „dwudziestą pierwszą piętnaście” = „21:15”, „czy zdążymy na ósmą” = „czy zdążymy na 8”, „ósmą wieczorem” = „20:00”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v550.html');VER=os.environ.get('VER','wersja 550')
PAIRS=[('chcę być na ósmą','chcę być na 8'),('chcę być na ósmą trzydzieści','chcę być na 8:30'),('wyjazd o wpół do ósmej','wyjazd o 7:30'),
 ('wyjazd o siódmej czterdzieści pięć','wyjazd o 7:45'),('chcę być na dwudziestą pierwszą piętnaście','chcę być na 21:15'),
 ('czy zdążymy na ósmą','czy zdążymy na 8'),('chcę być na ósmą wieczorem','chcę być na 20:00')]
RESET="()=>{try{$('arrBy').value='';$('dep').value='';moreSum()}catch(e){}window.arrGoal=null;try{$('evToast').style.display='none'}catch(e){}try{if($('pick').style.display!=='none')$('pickx').click()}catch(e){}window.__sp=[]}"
async def run(pg,txt):
    await pg.evaluate(RESET);await pg.wait_for_timeout(300)
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(1500)
    return await pg.evaluate("()=>({sp:window.__sp.slice(),arr:$('arrBy').value,dep:$('dep').value,goal:window.arrGoal?window.arrGoal.t:null})")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await fix(pg,51.1079,17.0385,30,0)
        for a,d in PAIRS:
            rd=await run(pg,d);ra=await run(pg,a)
            ok=ra==rd and rd['sp'] and not any('Nie rozumiem' in x for x in rd['sp'])
            t(f'„{a}” = „{d}”',ok,(ra,rd))
        await pg.evaluate(RESET)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
