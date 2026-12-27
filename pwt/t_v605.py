# Wersja 605: teksty bez rodzaju gramatycznego przy dojeździe – baner „Na miejscu” (dotąd „Dojechaliśmy”) z nazwą celu pod spodem;
# głos „Jesteśmy na miejscu…”, „Jesteśmy na parkingu…”, „Jesteśmy przy przystanku…”; pomoc głosowa: „Zróbmy przerwę”, „Ile kilometrów dziś?”
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v605.html');VER=os.environ.get('VER','wersja 605')
OUT='/tmp/shots/v605';os.makedirs(OUT,exist_ok=True)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
SAY="()=>{window.__said=[];if(!window.__sayO){window.__sayO=say;say=function(k,t){window.__said.push(t);return window.__sayO.apply(this,arguments)}}}"
async def start(p):
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
    await plan(pg,51.03,16.77)
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
        await pg.wait_for_timeout(500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    return b,pg,logs
async def arrive(pg):
    L=await pg.evaluate("()=>route.len")
    pts=await pg.evaluate(PTS,{'from':L-400,'to':L-400,'step':20});la,lo,hh=pts[0]
    await goto(pg,la,lo,hd=hh,speed=10,zoom=1,tilt=50,wait=600)
    pts=await pg.evaluate(PTS,{'from':L-380,'to':L-5,'step':15})
    for k in range(0,len(pts),5):
        await pg.evaluate(FEED,{'pts':pts[k:k+5],'dt':1500,'v':10});await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(600)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await start(p)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("""()=>{const all=VHELP.flat(),sl=ALL_SLOTS.filter(x=>x[0]==='arrive'||x[0]==='arriveVia').map(x=>x[2]);
          return {vh:['Zróbmy przerwę','Ile kilometrów dziś?'].map(x=>all.includes(x)),old:['Jestem zmęczony','Ile dziś przejechaliśmy?'].filter(x=>all.includes(x)),dup:all.length-new Set(all).size,
            sl,ns:navSay({type:'arrive',mod:''}),code:[...document.scripts].some(s=>/'Dojechali/.test(s.text)),
            an:typeof arrName==='function'?['Galeria Dominikańska, plac Dominikański 3, Wrocław','Cel','Punkt 51.1091, 17.0326','Celulozowa 5, Kraków','51.1, 17.0','Wskazany punkt','  Dworzec Główny  '].map(arrName):null}}""")
        t('pomoc głosowa: „Zróbmy przerwę” i „Ile kilometrów dziś?” zamiast „Jestem zmęczony” i „Ile dziś przejechaliśmy?”, bez powtórzeń',r['vh']==[True,True] and not r['old'] and r['dup']==0,r)
        t('własne nagrania – teksty do nagrania: „Jesteśmy na miejscu.”, „Jesteśmy przy przystanku.”',r['sl']==['Jesteśmy na miejscu.','Jesteśmy przy przystanku.'],r['sl'])
        t('w kodzie aplikacji nie ma już tekstów „Dojechaliśmy…”',r['ns']=='Jesteśmy na miejscu' and not r['code'],r)
        t('nazwa celu na banerze: do pierwszego przecinka; „Cel”, same współrzędne, „Wskazany punkt” – bez nazwy',r['an']==['Galeria Dominikańska','','','Celulozowa 5','','','Dworzec Główny'],r['an'])
        # przykłady z pomocy głosowej działają
        for ph in ['Zróbmy przerwę','Ile kilometrów dziś?']:
            await pg.evaluate("()=>{window.__sp=[];const o=window.__spo||speak;window.__spo=o;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
            await pg.evaluate("(x)=>window.voiceCmd(x)",ph);await pg.wait_for_timeout(700)
            sp=await pg.evaluate("()=>window.__sp.slice()")
            t(f'„{ph}” – rozpoznane',bool(sp) and not any(x.startswith('Nie rozumiem') for x in sp),sp)
        await pg.evaluate("()=>{try{$('dlgOk').click()}catch(e){}speak=window.__spo}")
        # przystanek po drodze – głos
        await pg.evaluate(SAY)
        await pg.evaluate("()=>{viaSay()}");await pg.wait_for_timeout(300)
        sd=await pg.evaluate("()=>window.__said.slice()")
        t('przystanek: „Jesteśmy przy przystanku. Prowadzę dalej do celu.”','Jesteśmy przy przystanku. Prowadzę dalej do celu.' in sd,sd)
        # dojazd do celu (nazwa celu z planera)
        await pg.evaluate("()=>{F.to.el.value='Galeria Dominikańska, plac Dominikański 3, Wrocław';window.__said=[]}")
        await arrive(pg)
        q=await pg.evaluate("()=>({r:!!route,big:$('big').textContent,sub:$('sub').textContent,bm:($('bmain')||{}).textContent,said:window.__said.slice(),lv:bannerLv})")
        t('dojazd: baner „Na miejscu”, pod nim nazwa celu „Galeria Dominikańska”',not q['r'] and q['big']=='Na miejscu' and q['sub'].startswith('Galeria Dominikańska') and 'Wrocław' not in q['sub'],q)
        t('dojazd: głos „Jesteśmy na miejscu…”, bez „Dojechaliśmy”',any(x.startswith('Jesteśmy na miejscu') for x in q['said']) and not any('Dojechali' in x for x in q['said']),q['said'])
        await pg.screenshot(path=f'{OUT}/t_arrive_{VER.split()[-1]}.png')
        txt=await pg.evaluate("()=>document.body.innerText")
        t('na ekranie nie ma „Dojechaliśmy”','Dojechali' not in txt)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # parking obok celu, w planerze ogólny „Cel”
        b,pg,logs=await start(p)
        await pg.evaluate(SAY)
        await pg.evaluate("()=>{pkGoal={lat:endPt.lat+120/111195,lon:endPt.lon}}")
        await arrive(pg)
        q=await pg.evaluate("()=>({r:!!route,big:$('big').textContent,sub:$('sub').textContent,pk:pkGoal,said:window.__said.slice()})")
        mm=[re.fullmatch(r'Jesteśmy na parkingu\. Do celu jest około (\d+) metrów pieszo\.',x) for x in q['said']]
        t('parking: „Jesteśmy na parkingu. Do celu jest około … metrów pieszo.”',not q['r'] and q['pk'] is None and any(m and 60<=int(m.group(1))<=200 for m in mm),q)
        t('parking: baner „Na miejscu”, pod nim „Parking – do celu ok. … m pieszo”',q['big']=='Na miejscu' and q['sub'].startswith('Parking – do celu ok. '),q)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
