# Wersja 469: karta „Awaria przejazdu” – współrzędne w ramce z podpisem, rodzaj i odległość, przyciski z ikonami (jak „Gdzie jestem”)
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v469.html');VER=os.environ.get('VER','wersja 469')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{xAdd([xParse({type:'node',id:9101,lat:51.1101,lon:17.0402,tags:{railway:'level_crossing','crossing:barrier':'full'}}),xParse({type:'node',id:9102,lat:51.1111,lon:17.0412,tags:{railway:'level_crossing'}})]);showBoard(xAll.get(9101))}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>$('xFail').click()");await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>{const B=$('xBoard');return {rows:[...B.querySelectorAll('.whr>div')].map(d=>[d.querySelector('small').textContent,d.querySelector('b').textContent]),btn:['xShr','xRep'].map(id=>[!!$(id).querySelector('svg.ic'),$(id).textContent.trim()]),tel:$('xTel').getAttribute('href')}}")
        t('współrzędne w ramce z podpisem „Współrzędne przejazdu”',len(r['rows'])>=1 and r['rows'][0]==['Współrzędne przejazdu','51.11010, 17.04020'],r)
        t('rodzaj i odległość: „z zaporami · … m stąd”',len(r['rows'])==2 and r['rows'][1][0]=='Rodzaj' and re.fullmatch(r'z zaporami · [\d,]+ (m|km) stąd',r['rows'][1][1]) is not None,r)
        t('przyciski z ikonami, te same napisy; 112 bez zmian',r['btn']==[[True,'Udostępnij współrzędne'],[True,'Powiadom kierowców w aplikacji']] and r['tel']=='tel:112',r)
        await pg.evaluate("()=>{$('xBoardX').click();showBoard(xAll.get(9102))}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>$('xFail').click()");await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>[...$('xBoard').querySelectorAll('.whr>div')].map(d=>[d.querySelector('small').textContent,d.querySelector('b').textContent])")
        t('rodzaj nieznany – sama odległość („Odległość: … stąd”)',len(r)==2 and r[1][0]=='Odległość' and r[1][1].endswith(' stąd'),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
