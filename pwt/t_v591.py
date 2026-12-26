# Wersja 591: „Sprawdź telefon przed jazdą” – ikona stanu każdego wiersza z rolą obrazka i opisem dla czytnika ekranu (w porządku / do sprawdzenia /
# problem / informacja); axe na liście (dzień i noc) bez naruszeń.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v591.html');VER=os.environ.get('VER','wersja 591')
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
RUN="""async()=>{const r=await axe.run($('histbox'),{resultTypes:['violations']});return r.violations.map(v=>v.id+'('+v.nodes.length+'): '+v.nodes.slice(0,2).map(n=>String(n.html).slice(0,80)).join(' ; '))}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{$('alarmOn').checked=false;chkPhone()}");await pg.wait_for_timeout(900)
        r=await pg.evaluate("""()=>[...$('histbox').querySelectorAll('.it.chk')].map(d=>{const i=d.querySelector(':scope>i');return [d.classList[2],i.getAttribute('role'),i.getAttribute('aria-label'),i.querySelector('svg').getAttribute('aria-hidden')]})""")
        M={'ok':'w porządku','warn':'do sprawdzenia','bad':'problem','info':'informacja'}
        t('każda ikona stanu: rola obrazka i opis zgodny ze stanem (svg ukryte)',len(r)>=8 and all(x[1]=='img' and x[2]==M[x[0]] and x[3]=='true' for x in r),r)
        t('w liście są stany: w porządku, do sprawdzenia (alarm), problem (rozkład)',{'ok','warn','bad'}<=set(x[0] for x in r),[x[0] for x in r])
        await pg.add_script_tag(content=AXE)
        v=await pg.evaluate(RUN);t('axe na liście (dzień) – bez naruszeń',not v,v)
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(400)
        v=await pg.evaluate(RUN);t('axe na liście (noc) – bez naruszeń',not v,v)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
