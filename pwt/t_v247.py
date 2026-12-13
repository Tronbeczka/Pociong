# Wersja 247: ostrzeżenia – karta pociągu (bez paska z boku, czas dojazdu zaraz po odległości, źródło czasu przy nazwie), alarm z lampami w obudowie.
# APP=/tmp/app/v247.html VER="wersja 247" python3 t_v247.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v247.html');VER=os.environ.get('VER','wersja 247')
CARD="""(along)=>{demo=true;const X={id:77,lat:last.lat+0.004,lon:last.lon};aheadList=[{c:X,d:450}];
 trains=[{id:'IC 3820 Karkonosze',lat:last.lat+0.01,lon:last.lon+0.02,speed:96,late:3,tr:{sh:[1]},sd:1}];
 gtfsApproach=()=>({passed:false,along,eta:along<1500?40:along<5000?130:380,q:'live'});
 updTrainCard({lat:last.lat,lon:last.lon});const c=$('tcard'),cs=getComputedStyle(c),m2=$('tmeta2');
 return {disp:cs.display,cls:c.className,sh:cs.boxShadow,name:$('tname').textContent,pillIn:!!$('tname').querySelector('.tq'),first:m2.firstChild&&m2.firstChild.nodeName,m2:m2.textContent,dist:$('tdist').textContent}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1079,lon=17.0385,app=APP)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=11,zoom=1,tilt=50,wait=1500)
        far=await pg.evaluate(CARD,8600);near=await pg.evaluate(CARD,1200)
        P('daleko',json.dumps(far,ensure_ascii=False));P('blisko',json.dumps(near,ensure_ascii=False))
        t('karta pociągu widoczna; bez paska z boku (dotąd cień „inset” 6 px)',far['disp']=='flex' and 'inset' not in far['sh'],far['sh'])
        t('blisko przejazdu: czerwona obwódka karty',near['cls']=='near' and 'rgb(211, 48, 42)' in near['sh'],near['sh'])
        t('źródło czasu („na żywo”) przy nazwie pociągu, czas dojazdu pierwszy w drugiej linii',near['pillIn'] and near['name'].startswith('na żywo') and near['first']=='B' and near['m2'].startswith('ok.\u00a040\u00a0s'),near)
        t('twarde spacje w czasie i prędkości – linia łamie się tylko na „ · ”','96\u00a0km/h' in near['m2'] and 'ok.\u00a040\u00a0s' in near['m2'],near['m2'])
        r=await pg.evaluate("()=>{$('alarmOn').checked=true;showAlarm(35,320,'t247');const L=document.querySelector('#alarm .lamps'),i=L.querySelector('i');return {bg:getComputedStyle(L).backgroundImage,lamp:getComputedStyle(i).backgroundImage,txt:$('alT').textContent}}")
        t('alarm: lampy w ciemnej obudowie, czerwone (dotąd białe kropki)','linear-gradient' in r['bg'] and 'radial-gradient' in r['lamp'] and '255, 90, 74' in r['lamp'] and r['txt']=='35 s',r)
        await pg.evaluate("()=>{$('alarm').style.display='none'}")
        t('bez błędów',(await pg.evaluate("errLog.length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
