# Wersja 494: „czy zdążymy” w jeździe i ostrzeżenie o spóźnieniu – podana godzina przyjazdu zgadza się z podaną różnicą minut
# (przyjazd z sekundami: 8:01:40 przy celu 8:00 – „około 08:02, 2 minuty po czasie”, a nie „około 08:01, 2 minuty”)
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v494.html');VER=os.environ.get('VER','wersja 494')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(400)
    return await pg.evaluate("()=>window.__sp.slice()")
def mins(h):a,b=h.split(':');return int(a)*60+int(b)
def cdiff(a,b):return (mins(a)-mins(b)+720)%1440-720
def consistent(txt,target):   # godzina z odpowiedzi i liczba minut muszą do siebie pasować
    m=re.search(r'około (\d\d:\d\d)(?:, (?:(\d+) minut[y]?|minutę) (przed|po) (?:czasem|czasie))?',txt)
    if not m:return False
    eta=m.group(1);n=int(m.group(2)) if m.group(2) else (1 if 'minutę' in txt else 0)
    d=cdiff(target,eta)
    if 'na styk' in txt:return abs(d)<=1
    if m.group(3)=='przed':return d==n
    if m.group(3)=='po':return -d==n
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        t('jazda do celu',ok)
        # przyjazd ustawiony co do sekundy: routeRem podmienione
        await pg.evaluate("()=>{window.__rr0=routeRem;routeRem=(R,x)=>window.__fix!=null?Math.max(0,(window.__fix-Date.now())/1000):window.__rr0(R,x)}")
        T0=(datetime.datetime.now()+datetime.timedelta(minutes=40)).replace(second=0,microsecond=0)
        tg=T0.strftime('%H:%M')
        for off,name in [(100,'8:01:40 → „około 08:02, 2 minuty po czasie”'),(-140,'7:57:40 → „około 07:58, 2 minuty przed czasem”'),(20,'8:00:20 → „na styk”'),(-40,'7:59:20 → „na styk”'),(400,'8:06:40 → „około 08:07, 7 minut po czasie”')]:
            await pg.evaluate("(x)=>{window.__fix=x}",int((T0.timestamp()+off)*1000))
            sp=await say(pg,f'czy zdążymy na {T0.hour}:{T0.minute:02d}')
            t('„czy zdążymy” – przyjazd '+name.replace('8:0',str(T0.hour)+':0',0),bool(sp) and consistent(sp[0],tg),(off,sp,tg))
        # ostrzeżenie o spóźnieniu (arrChk) – ta sama zasada
        await pg.evaluate("(x)=>{window.arrGoal={t:x,lat:endPt.lat,lon:endPt.lon,w:0};window.__fix=x+400000;window.__sp=[];arrChk()}",int(T0.timestamp()*1000))
        await pg.wait_for_timeout(300)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('ostrzeżenie (przyjazd 6 min 40 s po czasie) – „około …:07 – 7 minut po czasie”',len(sp)==1 and consistent(sp[0].replace(' – ',', ',1),tg),(sp,tg))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
