# Wersja 293: w nocy białe napisy na akcencie – tło #2563eb (kontrast ≥ 4,5:1): „Dodaj” w „Po drodze”, „Prowadź”, przycisk główny karty, znacznik trasy
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v293.html');VER=os.environ.get('VER','wersja 293')
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=True,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("""()=>{const bg=e=>getComputedStyle(e).backgroundColor;const x=document.createElement('button');x.className='pri';$('xBoard').append(x);const a=bg(x);x.remove();
          return {night:document.body.classList.contains('night'),brw:bg($('brwGo')),pri:a}}""")
        t('noc: „Prowadź” i przycisk główny karty – #2563eb',r['night'] and r['brw']=='rgb(37, 99, 235)' and r['pri']=='rgb(37, 99, 235)',r)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const b=$('srchAlong').querySelector('.ch button');if(b)b.click()}")
        n=0
        for _ in range(30):
            n=await pg.evaluate("()=>$('srchAlong').querySelectorAll('.ls button.add').length")
            if n:break
            await pg.wait_for_timeout(300)
        t('„Po drodze”: wyniki z przyciskiem „Dodaj”',n>0,n)
        if n:
            c=await pg.evaluate("()=>getComputedStyle($('srchAlong').querySelector('.ls button.add')).backgroundColor")
            await pg.add_script_tag(content=AXE)
            v=await pg.evaluate("async()=>{const r=await axe.run('#srchAlong',{runOnly:['color-contrast']});return r.violations.map(v=>v.id+':'+v.nodes.length+' '+v.nodes[0].target.join(' '))}")
            t('„Dodaj” w nocy: #2563eb, kontrast bez naruszeń (axe)',c=='rgb(37, 99, 235)' and v==[],(c,v))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
