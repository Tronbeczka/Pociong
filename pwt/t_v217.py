# Wersja 217: powiększenie skrzyżowania – większe okienko, wcześniej na szybszej drodze, linie pasów i strzałki, trasa na pasie.
# APP=/tmp/app/v217.html VER="wersja 217" python3 t_v217.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v217.html');VER=os.environ.get('VER','wersja 217')
async def drive(pg,speed,stop_at=None):
    """jazda trasą do miejsca: zwraca odległości, w których okienko pokazało się przed kolejnymi manewrami"""
    L=await pg.evaluate("route?route.len:0");d=0.0;first={};shot=None
    while d<L-20:
        q=await pg.evaluate("(d)=>{if(!route)return null;const a=routeAt(route,d),b=routeAt(route,Math.min(route.len,d+6));return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}",d)
        if q is None:break
        await fix(pg,q[0],q[1],q[2],speed);await pg.wait_for_timeout(260)
        r=await pg.evaluate("()=>({i:nav?nav.i:-1,d:nav?Math.round(nav.d):0,type:nav&&route.steps[nav.i]?route.steps[nav.i].type:'',on:$('jp').style.display==='block'})")
        if r['on'] and r['i'] not in first:first[r['i']]=(r['d'],r['type'])
        if stop_at and r['i']==stop_at[0] and stop_at[1][0]<=r['d']<=stop_at[1][1]:return first,r
        d+=9
    return first,None
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.8,tilt=50,wait=1500)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        sz=await pg.evaluate("()=>{const c=$('jp'),s=getComputedStyle(c);return {w:s.width,h:s.height,cw:c.width,ch:c.height}}")
        t('okienko 168 × 168 px (płótno 336 × 336)',sz=={'w':'168px','h':'168px','cw':336,'ch':336},sz)
        for k in range(4):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(700)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4000)
        await pg.evaluate("""()=>{window.__jl=0;window.__jo=0;window.__jt=[];const o=llDraw;llDraw=function(c){if(c.canvas&&c.canvas.id==='jp')window.__jl++;return o.apply(this,arguments)};
          const oo=llOffPx;llOffPx=function(){window.__jo++;return oo.apply(this,arguments)};const od=drawJunction;drawJunction=function(){const t0=performance.now(),a=jpAt;const r=od.apply(this,arguments);if(jpAt!==a)window.__jt.push(performance.now()-t0);return r}}""")
        f8,_=await drive(pg,8)
        P('8 m/s (29 km/h): okienko od',f8)
        t('wolno (29 km/h): okienko ok. 130 m przed manewrem (jak dotąd)',f8 and all(100<=v[0]<=135 or v[0]<100 for v in f8.values()) and max(v[0] for v in f8.values())>=100,f8)
        jl,jo,jt=await pg.evaluate("[window.__jl,window.__jo,window.__jt]")
        st=sorted(jt);P('rysowanie okienka (ms): mediana',st[len(st)//2] if st else None,'maks.',st[-1] if st else None,'ile:',len(st))
        t('w okienku rysowane są linie pasów i strzałki oraz trasa z planu pasów',jl>0 and jo>0,(jl,jo))
        t('rysowanie okienka szybkie (mediana < 8 ms)',st and st[len(st)//2]<8,st[:10])
        # szybciej: okienko wcześniej
        await pg.evaluate("()=>{try{endNav()}catch(e){};gpsOk=null}")   # skok z celu na start: następny odczyt GPS przyjmujemy jak pierwszy
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.8,tilt=50,wait=800)
        for k in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(500)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4000)
        P('  po ponownym wyznaczeniu:',await pg.evaluate("()=>({len:route?Math.round(route.len):null,nav:nav?nav.i:null,along:route?route.along:null,prev:!!window.preview,fc:freeCam})"))
        f25,_=await drive(pg,25)
        P('25 m/s (90 km/h): okienko od',f25)
        t('szybko (90 km/h): okienko wcześniej – ok. 11 s przed manewrem (do 280 m)',f25 and max(v[0] for v in f25.values())>=200 and all(v[0]<=285 for v in f25.values()),f25)
        # zrzut przed skrętem w lewo na Podwalu (4 pasy, dwa lewe)
        await pg.evaluate("()=>{try{endNav()}catch(e){};gpsOk=null}")   # skok z celu na start: następny odczyt GPS przyjmujemy jak pierwszy
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.8,tilt=50,wait=800)
        for k in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(500)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4000)
        _,r=await drive(pg,8,stop_at=(5,(60,90)))
        await pg.wait_for_timeout(600)
        if r:
            await pg.screenshot(path='/tmp/shots/v217_jp.png')
            box=await pg.evaluate("()=>{const b=$('jp').getBoundingClientRect();return [b.left,b.top,b.width,b.height]}")
            P('okienko:',box,r)
            o=await pg.evaluate("()=>{const r=[],b=[$('jp'),$('srchfab'),$('lanes'),$('top')].map(e=>e?e.getBoundingClientRect():null);return b.map(x=>x?[Math.round(x.left),Math.round(x.top),Math.round(x.right),Math.round(x.bottom)]:null)}")
            jp,sr,ln,tp=o
            ov=lambda a,c:a and c and a[0]<c[2] and c[0]<a[2] and a[1]<c[3] and c[1]<a[3] and c[2]>c[0]
            t('okienko nie zasłania lupki, panelu pasów ani belki u góry',not ov(jp,sr) and not ov(jp,tp) and not (ln and ln[2]>ln[0] and ov(jp,ln)),o)
        t('bez błędów strony',not logs,logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
