# Wersja 462: zapowiedź na początku jazdy – „Według rozkładu możliwe czekanie na przejeździe za …” (przy pierwszym – „…już na pierwszym.”,
# przy jedynym – „Według rozkładu możliwe czekanie.”); bez pociągu w tym czasie i przy krótkich komunikatach – bez tego zdania
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v462.html');VER=os.environ.get('VER','wersja 462')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""(fr)=>{window.__xf=fr;xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:window.__xf.map((f,i)=>{const a=at(f);return {type:'node',id:9400+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    return [{t:eta+(c.id===9400+window.__hitI?20:900),late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null}]}}"""
SUM="()=>window.__sp.filter(x=>/przejazd/.test(x)&&/(Na trasie|na trasie)/.test(x))"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg,n):
    await pg.evaluate("()=>{for(const k in slXC)delete slXC[k];showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,f"()=>!!route&&!rerouting&&Array.isArray(route.xs)&&route.xs.length==={n}&&$('rinfo').textContent.indexOf('Trasa:')>=0")
async def go(pg):
    await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{window.__sp=[];for(const k in slXC)delete slXC[k]}");await pg.evaluate("()=>$('go').click()")
    for _ in range(4):await pg.wait_for_timeout(700);await fix(pg,51.1079,17.0385,30,0)
async def end(pg):
    await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}if(route)$('closeNav').click();if($('pick').style.display!=='none')$('pickx').click()}");await pg.wait_for_timeout(500)
EXP2="()=>{const al=route.along||0,L=route.xs.map(c=>({c,m:routeCross(c)})).filter(x=>x.m&&x.m.off<40&&x.m.along>al+30).sort((a,b)=>a.m.along-b.m.along);return L.map(x=>kmSay(x.m.along-al,100))}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{window.__hitI=1}");await pg.evaluate(STUB,[.2,.45,.7]);ok=await preview(pg,3)
        await go(pg);await pg.wait_for_timeout(4000);s=await pg.evaluate(SUM);d=await pg.evaluate(EXP2)
        exp=f'Na trasie są 3 przejazdy kolejowe. Pierwszy za {d[0]}. Według rozkładu możliwe czekanie na przejeździe za {d[1]}.' if len(d)==3 else None
        t('pociąg przy drugim przejeździe: „… Według rozkładu możliwe czekanie na przejeździe za …”',ok and s==[exp],(ok,s,exp))
        await end(pg)
        await pg.evaluate("()=>{window.__hitI=0}");ok=await preview(pg,3)
        await go(pg);await pg.wait_for_timeout(4000);s=await pg.evaluate(SUM)
        t('przy pierwszym: „… Według rozkładu możliwe czekanie już na pierwszym.”',ok and len(s)==1 and s[0].startswith('Na trasie są 3 przejazdy kolejowe. Pierwszy za ') and s[0].endswith('. Według rozkładu możliwe czekanie już na pierwszym.'),(ok,s))
        await end(pg)
        await pg.evaluate("()=>{window.__hitI=-1}");ok=await preview(pg,3)
        await go(pg);await pg.wait_for_timeout(4000);s=await pg.evaluate(SUM)
        t('bez pociągu w tym czasie – zapowiedź jak dotąd (bez zdania o czekaniu)',ok and len(s)==1 and s[0].startswith('Na trasie są 3 przejazdy kolejowe. Pierwszy za ') and 'czekanie' not in s[0],(ok,s))
        await end(pg)
        await pg.evaluate("()=>{window.__hitI=0}");await pg.evaluate(STUB,[.6]);ok=await preview(pg,1)
        await go(pg);await pg.wait_for_timeout(4000);s=await pg.evaluate(SUM)
        t('jedyny przejazd: „Na trasie jest jeden przejazd kolejowy – za …. Według rozkładu możliwe czekanie.”',ok and len(s)==1 and s[0].startswith('Na trasie jest jeden przejazd kolejowy – za ') and s[0].endswith('. Według rozkładu możliwe czekanie.'),(ok,s))
        await end(pg)
        await pg.evaluate("()=>{window.__hitI=0;vbose='short'}");await pg.evaluate(STUB,[.3,.6]);ok=await preview(pg,2)
        await go(pg);await pg.wait_for_timeout(4000);s=await pg.evaluate(SUM)
        t('krótkie komunikaty – bez zdania o czekaniu',ok and s==['2 przejazdy kolejowe na trasie.'],(ok,s))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
