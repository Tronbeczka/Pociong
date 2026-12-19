# Wersja 281: dostępność – lista „Przed nami” z klawiatury i czytnika ekranu (fokus w liście, przejazdy jako przyciski),
# górny pasek przy trasie jako przycisk (Enter/Spacja), Escape zamyka listę i oddaje fokus paskowi, kontrast stopki planu trasy (axe-core)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v281.html');VER=os.environ.get('VER','wersja 281')
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
BAN="()=>({role:$('banner').getAttribute('role'),ti:$('banner').getAttribute('tabindex'),title:$('banner').title})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.wait_for_timeout(1700)
        r=await pg.evaluate(BAN)
        t('bez trasy: pasek nie udaje przycisku',r['role'] is None and r['ti'] is None and not r['title'],r)
        # stopka planu trasy – kontrast (axe)
        await pg.evaluate("()=>{$('pick').style.display='flex'}");await pg.wait_for_timeout(500)
        await pg.add_script_tag(content=AXE)
        v=await pg.evaluate("async()=>{const r=await axe.run('#pick .pkFoot',{runOnly:['color-contrast']});return r.violations.map(v=>v.id+':'+v.nodes.length)}")
        t('stopka planu (wersja, źródła): kontrast co najmniej 4,5:1',v==[],v)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        # trasa – nawigacja
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500);await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(1800)
        # dwa przejazdy na trasie (jak w teście wersji 266) – po wczytaniu przejazdów trasy (inaczej wczytane nadpisałyby dodane)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&Array.isArray(route.xs))"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("""()=>{const al=route.along||0,mkx=(id,d,o)=>{const p=routeAt(route,al+d);return Object.assign({id,lat:p[0],lon:p[1]},o)};
          const add=[mkx('a281',900,{br:'full'}),mkx('b281',2600,{li:'yes'})];route.xs=(route.xs||[]).concat(add);xAdd(add)}""")
        r=await pg.evaluate(BAN)
        t('z trasą: pasek = przycisk (rola, fokus, opis „Przed nami…”)',r['role']=='button' and r['ti']=='0' and r['title'].startswith('Przed nami'),r)
        await pg.focus('#banner');await pg.keyboard.press('Enter');await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>{const L=document.querySelector('#stepList .slL');return {open:$('stepList').style.display,ti:L&&L.tabIndex,lab:L&&L.getAttribute('aria-label'),act:document.activeElement===L,n:L?L.children.length:0}}")
        t('Enter na pasku: lista otwarta, fokus w liście (przewijanie strzałkami)',r['open']=='flex' and r['ti']==0 and r['act'] and bool(r['lab']) and r['n']>0,r)
        rows=await pg.evaluate("()=>[...document.querySelectorAll('#stepList .slL>div.x')].map(x=>[x.getAttribute('role'),x.tabIndex])")
        t('przejazdy na liście: przyciski osiągalne klawiszem Tab (%d)'%len(rows),len(rows)>0 and all(a=='button' and c==0 for a,c in rows),rows)
        v=await pg.evaluate("async()=>{const r=await axe.run('#stepList',{rules:{region:{enabled:false}}});return r.violations.map(v=>v.id+':'+v.nodes.length+' '+v.nodes[0].target.join(' '))}")
        t('lista „Przed nami”: bez naruszeń (axe)',v==[],v)
        await pg.keyboard.press('Escape');await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>({open:$('stepList').style.display,act:document.activeElement&&document.activeElement.id})")
        t('Escape: lista zamknięta, fokus wraca na pasek',r['open']=='none' and r['act']=='banner',r)
        await pg.keyboard.press(' ');await pg.wait_for_timeout(400)
        t('Spacja na pasku też otwiera listę',await pg.evaluate("()=>$('stepList').style.display")=='flex')
        if rows:
            await pg.focus('#stepList .slL>div.x');await pg.keyboard.press('Enter');await pg.wait_for_timeout(600)
            r=await pg.evaluate("()=>({sl:$('stepList').style.display,xb:getComputedStyle($('xBoard')).display})")
            t('Enter na przejeździe: tablica przejazdu (jak dotknięcie)',r['sl']=='none' and r['xb']!='none',r)
            await pg.evaluate("()=>{$('xBoard').style.display='none'}")
        else:t('Enter na przejeździe: tablica przejazdu',False,'brak przejazdów na liście')
        # koniec trasy – pasek przestaje być przyciskiem
        await pg.evaluate("()=>clearRoute()");await pg.wait_for_timeout(1800)
        r=await pg.evaluate(BAN)
        t('po zakończeniu trasy: pasek bez roli przycisku',r['role'] is None and r['ti'] is None and not r['title'],r)
        err=[l for l in logs if 'pageerror' in l or 'TypeError' in l or 'ReferenceError' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
