# Wersja 240: baner w czasie nawigacji bez „Potem: …” – pełne zdanie o przejazdach zamiast samego dopisku
# („Cel podróży / W najbliższych 1,2 km wg danych, które mamy” → „Brak przejazdów kolejowych w najbliższych 1,2 km”).
# APP=/tmp/app/v240.html VER="wersja 240" python3 t_v240.py
import asyncio,sys,os,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v240.html');VER=os.environ.get('VER','wersja 240')
async def main():
    import osrm
    a,o,hd,_=roadpos(51.1637,16.9720,('motorway',))
    k=111195*math.cos(math.radians(a))
    d=6000;ta,to=a+d*math.cos(math.radians(hd))/111195,o+d*math.sin(math.radians(hd))/k
    b2,b3,_,_=roadpos(ta,to,('motorway',))
    j=osrm.osrm(f'https://router.project-osrm.org/route/v1/driving/{o},{a};{b3},{b2}?x')
    co=[(c[1],c[0]) for c in j['routes'][0]['geometry']['coordinates']]
    cum,at=poly(co)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=co[0][0],lon=co[0][1],app=APP)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        la,lo,h=at(0)
        await goto(pg,la,lo,hd=h,speed=0,zoom=2.0,tilt=50,wait=1500)
        await plan(pg,co[-1][0],co[-1][1]);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        dd=50
        for i in range(16):
            la,lo,h=at(dd);await fix(pg,la,lo,h,33.3);await pg.wait_for_timeout(330);dd+=33
        await pg.wait_for_timeout(800)
        r=await pg.evaluate("()=>({big:$('big').textContent,sub:$('sub').textContent,then:nav&&nav.then,lv:bannerLv,ban:$('bar').dataset.ban})")
        P('A8',r)
        t('autostrada, ostatni odcinek do celu (bez „Potem”), brak przejazdów: pod „Cel podróży” pełne zdanie „Brak przejazdów kolejowych w najbliższych …”',r['big'].startswith('Cel podróży') and not r['then'] and r['ban']=='0 przejazdów kolejowych' and re.fullmatch(r'Brak przejazdów kolejowych w (najbliższych [\d,]+\s(km|m)|pobliżu)',r['sub'].replace(' ',' ')) is not None,r)
        # dalszy przejazd w czasie nawigacji bez „Potem”
        r=await pg.evaluate("()=>{setBanner('ok','Przejazd w oddali','za '+fmtKm(1500),'Przejazd kolejowy za '+fmtKm(1500));return {big:$('big').textContent,sub:$('sub').textContent}}")
        t('przejazd w oddali w czasie nawigacji bez „Potem”: „Przejazd kolejowy za 1,5 km” (nie samo „za 1500 m” pod wskazówką)',r['sub'].replace(' ',' ')=='Przejazd kolejowy za 1,5 km' and r['big'].startswith('Cel podróży'),r)
        # z „Potem: …” bez zmian
        r=await pg.evaluate("()=>{const th=nav.then;nav.then='Potem: Skręć w prawo';setBanner('ok','0 przejazdów kolejowych','W najbliższych 1,2 km wg danych, które mamy','Brak przejazdów kolejowych w najbliższych 1,2 km');const o={sub:$('sub').textContent};nav.then=th;return o}")
        t('z kolejnym manewrem pod wskazówką nadal „Potem: …”',r['sub']=='Potem: Skręć w prawo',r)
        # bez nawigacji: tytuł i dopisek jak dawniej
        r=await pg.evaluate("()=>{const n0=nav;nav=null;setBanner('ok','0 przejazdów kolejowych','W najbliższych 1,2 km wg danych, które mamy','Brak przejazdów kolejowych w najbliższych 1,2 km');const o={big:$('big').textContent,sub:$('sub').textContent};nav=n0;return o}")
        t('bez trasy: „0 przejazdów kolejowych / W najbliższych 1,2 km wg danych, które mamy” jak dawniej',r['big']=='0 przejazdów kolejowych' and r['sub'].replace(' ',' ')=='W najbliższych 1,2 km wg danych, które mamy',r)
        t('brak błędów strony',not [l for l in logs if l.startswith('pageerror')] and await pg.evaluate("()=>errLog.length")==0,[l for l in logs][:3])
        await b.close()
    t.end()
asyncio.run(main())
