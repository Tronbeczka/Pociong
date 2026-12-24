# przegląd dostępności (axe-core 4) na głównych ekranach: mapa bez trasy, nawigacja z listą „Przed nami”, planer, wyszukiwarka, ustawienia, tablica przejazdu;
# dzień i noc. Wypisuje naruszenia (reguła, waga, liczba, przykłady elementów).
import asyncio,sys,json,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];NIGHT='night' in sys.argv[2:]
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run(document,{resultTypes:['violations'],rules:{region:{enabled:false}}});
  return r.violations.map(v=>({id:v.id,imp:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,6).map(n=>(n.target||[]).join(' ')+' | '+String(n.html||'').slice(0,110)+' | '+String(n.failureSummary||'').replace(/\\s+/g,' ').slice(0,140))}))}"""
async def scan(pg,name,acc):
    await pg.add_script_tag(content=AXE) if not await pg.evaluate("()=>!!window.axe") else None
    try:await pg.wait_for_function("()=>document.getAnimations().every(a=>a.playState!=='running'||((a.effect&&a.effect.getTiming&&a.effect.getTiming().iterations)===Infinity))",timeout=3000)   # (wersja 487) bez pomiaru w trakcie animacji (np. pojawianie się okna)
    except Exception:pass
    v=await pg.evaluate(RUN)
    for x in v:
        k=(x['id'],x['imp'],x['help']);acc[k]['n']+=x['n'];acc[k]['where'].add(name);acc[k]['ex']+=x['ex']
    print(name,':',', '.join('%s(%d)'%(x['id'],x['n']) for x in v),flush=True)
    for x in v:
        for e in x['ex'][:4]:print('     ',x['id'],'|',e[:330],flush=True)
async def main():
    acc=collections.defaultdict(lambda:{'n':0,'where':set(),'ex':[]})
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        await scan(pg,'mapa',acc)
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(1500);await scan(pg,'wyszukiwarka',acc);await pg.evaluate("()=>pdClose()")
        await pg.evaluate("()=>$('setfab').click()");await pg.wait_for_timeout(600);await scan(pg,'ustawienia',acc);await pg.evaluate("()=>$('setBack').click()")
        await pg.evaluate("()=>{const x=(typeof xAll!=='undefined'&&xAll&&xAll[0]);if(x)showBoard(x)}");await pg.wait_for_timeout(600);await scan(pg,'tablica',acc);await pg.evaluate("()=>{$('xBoard').style.display='none'}")
        await pg.evaluate("()=>$('repfab').click()");await pg.wait_for_timeout(500);await scan(pg,'zgłoś',acc);await pg.evaluate("()=>{try{$('repSheet').style.display='none'}catch(e){}}")
        await plan(pg,51.03,16.77);await pg.wait_for_timeout(2500);await scan(pg,'planer',acc)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(800);await scan(pg,'nawigacja',acc)
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(500);await scan(pg,'przed nami',acc);await pg.evaluate("()=>stepListClose()")
        await pg.evaluate("()=>$('hudBtn').click()");await pg.wait_for_timeout(500);await scan(pg,'HUD',acc);await pg.evaluate("()=>$('hudX').click()")
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const b=$('srchAlong').querySelector('.ch button');if(b)b.click()}");await pg.wait_for_timeout(300);await scan(pg,'po drodze',acc);await pg.evaluate("()=>pdClose()")
        await pg.evaluate("()=>placePick({lat:51.1101,lon:17.0322,title:'Rynek',label:'Rynek, Wrocław'})");await pg.wait_for_timeout(300);await scan(pg,'pytanie przystanek',acc);await pg.evaluate("()=>{const c=[...$('evB').children];if(c.length)c[c.length-1].click()}")
        await pg.evaluate("()=>{newsShow(0)}");await pg.wait_for_timeout(400);await scan(pg,'co nowego',acc);await pg.evaluate("()=>$('dlgOk').click()")
        if await pg.evaluate("()=>typeof showWhere==='function'"):
            await pg.evaluate("()=>{showWhere()}");await pg.wait_for_timeout(1500);await scan(pg,'gdzie jestem',acc);await pg.evaluate("()=>$('xBoardX').click()")
        if await pg.evaluate("()=>typeof voiceHelp==='function'"):
            await pg.evaluate("()=>{voiceHelp()}");await pg.wait_for_timeout(400);await scan(pg,'polecenia głosowe',acc);await pg.evaluate("()=>$('dlgOk').click()")
        await pg.evaluate("()=>{$('hist').click()}");await pg.wait_for_timeout(400);await scan(pg,'historia',acc);await pg.evaluate("()=>{$('histbox').style.display='none'}")
        if await pg.evaluate("()=>!!$('sFind')"):
            await pg.evaluate("()=>{$('setfab').click()}");await pg.wait_for_timeout(300);await pg.fill('#sFind','głos');await pg.wait_for_timeout(300);await scan(pg,'szukaj w ustawieniach',acc);await pg.evaluate("()=>closeSettings()")
        await b.close()
    print('\n== podsumowanie')
    for (i,imp,h),d in sorted(acc.items(),key=lambda kv:({'critical':0,'serious':1,'moderate':2,'minor':3}.get(kv[0][1],4),-kv[1]['n'])):
        print('%-28s %-9s %4d  %s  [%s]'%(i,imp,d['n'],h,', '.join(sorted(d['where']))))
        seen=set()
        for e in d['ex']:
            k=e.split(' | ')[0]
            if k in seen:continue
            seen.add(k);print('      ',e[:300])
            if len(seen)>=8:break
asyncio.run(main())
