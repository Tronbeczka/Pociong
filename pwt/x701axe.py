# axe: ekrany z wersji 696–700 – planer z trasą Racibórz → Wiedeń w styczniu (opis trasy z krajami, e-winieta, rozwinięta ramka „Przepisy za granicą”),
# ta sama ramka zwinięta (lipiec), tablica przejazdu w Czechach i przy granicy, przypomnienie przed granicą z Niemcami; dzień albo noc.
# Użycie: python3 x701axe.py APP [night]
import asyncio,sys,json,collections,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
src=open('/tmp/pwt/x589axe.py').read();i=src.index('async def main');X={};exec(compile(src[:i].replace("APP=sys.argv[1];NIGHT='night' in sys.argv[2:]","APP=None;NIGHT=False"),'x589','exec'),X)
src=open('/tmp/pwt/t_v682.py').read();i=src.index('CASES=[');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v682.html');VER=os.environ.get('VER','wersja 682')","APP=None;VER=None"),'t682','exec'),M)
APP=sys.argv[1];NIGHT='night' in sys.argv[2:]
Y=datetime.date.today().year+1
async def plan(pg,a,b,dep):
    M['SC'].update(a=a,b=b,st=[('',False),('D1',True)])
    await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
    await pg.evaluate("(d)=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('dep').value=d;showPlanner()}",dep);await pg.wait_for_timeout(300)
    await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Wiedeń',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(b))
    for _ in range(80):
        if await pg.evaluate("()=>!!planRoute.r&&!!$('zginfo').textContent&&!!$('vginfo').textContent"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(500)
async def main():
    acc=collections.defaultdict(lambda:{'n':0,'where':set(),'ex':[]})
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=50.09,lon=18.22,night=NIGHT,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        await plan(pg,(50.09,18.22),(48.21,16.37),f'{Y}-01-15T10:00')
        await X['scan'](pg,'planer: Racibórz → Wiedeń w styczniu (kraje, e-winieta, ramka rozwinięta)',acc)
        await plan(pg,(50.09,18.22),(48.21,16.37),f'{Y}-07-15T10:00')
        await X['scan'](pg,'planer: ta sama trasa w lipcu (ramka zwinięta)',acc)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for nm,la,lo in (('w Czechach',50.21,15.83),('przy granicy (Görlitz)',51.1465,14.9750)):
            await pg.evaluate("(x)=>{gtfs=[];xDepartures=()=>[];showBoard({id:'ax'+x[0],lat:x[0],lon:x[1],br:'full',tr:1})}",[la,lo]);await pg.wait_for_timeout(400)
            await X['scan'](pg,'tablica przejazdu '+nm,acc)
            await pg.evaluate("()=>$('xBoardX').click()");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>evToast('🏁 Za 2,9 km: Niemcy','Limity prędkości: 50 w zabudowie, 100 poza, na autostradach zwykle bez limitu (zalecane 130). Fotoradarów aplikacja tu nie pokazuje – w Niemczech korzystanie z ostrzeżeń o nich jest zakazane.',null,20000)");await pg.wait_for_timeout(600)
        await X['scan'](pg,'przypomnienie przed granicą z Niemcami',acc)
        await b.close()
    print('== podsumowanie')
    for k,v in sorted(acc.items(),key=lambda kv:-kv[1]['n']):
        print(f"{k[0]} [{k[1]}] {k[2]} – {v['n']} ({', '.join(sorted(v['where']))})")
        for e in v['ex'][:4]:print('   ',e)
asyncio.run(main())
