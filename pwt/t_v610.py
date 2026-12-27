# Wersja 610: w czasie jazdy po trasie – komunikat ok. 800 m przed wjazdem do strefy czystego transportu (napis i głos), raz na strefę
# (także po ponownym policzeniu stref trasy); nie przykrywa alarmu; strefa zapowiedziana i start w strefie – bez komunikatu
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v610.html');VER=os.environ.get('VER','wersja 610')
OUT='/tmp/shots/v610';os.makedirs(OUT,exist_ok=True)
C=(51.081269,17.008625)
def zone(c,dy=.0045,dx=.0072,**tags):
    la,lo=c;r=[lo-dx,la-dy,lo+dx,la-dy,lo+dx,la+dy,lo-dx,la+dy,lo-dx,la-dy]
    return {'id':'rTEST','tags':dict({'name':'Strefa Czystego Transportu','website':'https://example.org/sct','start_date':'2024-01-01'},**tags),'bb':[lo-dx,la-dy,lo+dx,la+dy],'o':[r],'i':[]}
INJ="(z)=>{SCT=sctPrep({t:'2026-12-27',z:z});sctNext=Date.now()+1e9}"
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
SPY="""()=>{window.__ts=[];if(!window.__etO){window.__etO=evToast;evToast=function(a,b){window.__ts.push([a,b]);return window.__etO.apply(this,arguments)}}
  window.__said=[];if(!window.__sayO){window.__sayO=say;say=function(k,t){window.__said.push(t);return window.__sayO.apply(this,arguments)}}}"""
ST="()=>({ts:window.__ts.slice(),said:window.__said.filter(x=>/strefa czystego/i.test(x)),al:Math.round(route?route.along||0:-1),sct:route&&route.sct?route.sct.map(x=>Math.round(x.al)):null,t1:$('evT1').textContent,t2:$('evT2').textContent,k:$('evToast').dataset.k,leaf:$('evIc').innerHTML.includes(ICO.leaf.slice(0,20))})"
async def start(p,z):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','mopOn':'false','pkOn':'false'})   # bez propozycji MOP i parkingu (pytania na ekranie)
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await pg.evaluate(INJ,z)
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    await pg.wait_for_timeout(500)
    await pg.evaluate(SPY)
    return b,pg,logs
async def drive(pg,a,b,step=40):
    pts=await pg.evaluate(PTS,{'from':a,'to':b,'step':step})
    for k in range(0,len(pts),4):
        await pg.evaluate(FEED,{'pts':pts[k:k+4],'dt':3000,'v':13});await pg.wait_for_timeout(60)
    await pg.wait_for_timeout(300)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await start(p,[zone(C)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate(ST);E=(r['sct'] or [0])[0]
        t('trasa: wjazd do strefy ok. 3,5 km od startu',bool(r['sct']) and 3200<=E<=3800,r['sct'])
        await drive(pg,40,E-900)   # od startu, co 40 m (bez skoku pozycji)
        r=await pg.evaluate(ST)
        t('ponad 800 m przed strefą – bez komunikatu',not [x for x in r['ts'] if 'Strefa czystego' in (x[0] or '')] and not r['said'],r)
        await drive(pg,E-860,E-620)
        r=await pg.evaluate(ST);T1=[x for x in r['ts'] if 'Strefa czystego' in (x[0] or '')]
        m=re.fullmatch(r'Strefa czystego transportu za (\d+) m',r['t1'])
        t('ok. 800 m przed wjazdem: „🌿 Strefa czystego transportu za … m” (zielony, ikona liścia), pod spodem miasto i wymaganie',len(T1)==1 and bool(m) and 600<=int(m.group(1))<=800 and r['k']=='ok' and r['leaf']
          and r['t2']=='Wrocław – wjadą tylko auta spełniające jej wymagania (normy emisji spalin).',r)
        t('głosem: „Za … metrów strefa czystego transportu.”',len(r['said'])==1 and bool(re.fullmatch(r'Za (600|650|700|750|800) metrów strefa czystego transportu\.',r['said'][0])),r['said'])
        await pg.screenshot(path=f'{OUT}/t_toast_{VER.split()[-1]}.png')
        await drive(pg,E-580,E+300)
        r=await pg.evaluate(ST)
        t('dalej, aż do wjazdu i w strefie – bez powtórzenia',len([x for x in r['ts'] if 'Strefa czystego' in (x[0] or '')])==1 and len(r['said'])==1,r)
        if not await pg.evaluate("()=>typeof sctAhead==='function'"):   # (poprzednia wersja – bez komunikatu: dalsze kroki nie mają sensu)
            await b.close();t.end();return
        r2=await pg.evaluate("()=>{route.sct=sctLine(route.pts);sctAhead(route.sct[0].al-500);return window.__ts.filter(x=>/Strefa czystego/.test(x[0]||'')).length}")
        t('strefy trasy policzone od nowa (np. nowa trasa) – bez powtórzenia przez pół godziny',r2==1,r2)
        # alarm na ekranie – komunikat czeka
        r3=await pg.evaluate("""async()=>{for(const k in sctSaidAt)delete sctSaidAt[k];showAlarm(30,300,'demo');sctAhead(route.sct[0].al-500);const a=window.__ts.filter(x=>/Strefa czystego/.test(x[0]||'')).length;
          $('alarm').style.display='none';sctAhead(route.sct[0].al-490);const b=window.__ts.filter(x=>/Strefa czystego/.test(x[0]||'')).length;return [a,b]}""")
        t('przy alarmie o pociągu komunikat czeka, po zamknięciu – jest',r3==[1,2],r3)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # strefa zapowiedziana – bez komunikatu
        b,pg,logs=await start(p,[zone(C,start_date='2099-03-01')])
        q=await pg.evaluate("()=>{sctAhead(route.sct[0].al-500);return window.__ts.length}")
        t('strefa zapowiedziana (od 2099) – bez komunikatu',q==0,q)
        await b.close()
        # start w strefie – bez komunikatu
        b,pg,logs=await start(p,[zone((51.1079,17.0385))])
        q=await pg.evaluate("()=>{const s=route.sct&&route.sct.map(x=>Math.round(x.al));sctAhead(100);return {s,n:window.__ts.length}}")
        t('start w strefie (wjazd „po 0 m”) – bez komunikatu',q['s']==[0] and q['n']==0,q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
