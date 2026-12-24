# Wersja 510: godzina przyjazdu taka sama jak na dolnym pasku (zaokrąglona do minuty) – „Przed nami” (cel), udostępnianie przyjazdu i pozycji;
# przyjazd ustawiony na 40 s po pełnej minucie (dotąd lista i udostępnianie – minuta wcześniej niż pasek)
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v510.html');VER=os.environ.get('VER','wersja 510')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(600)
        # przyjazd: pełna minuta + 40 s (routeT podmienione tak, by koniec trasy wypadał w tej chwili)
        await pg.evaluate("""()=>{const r0=routeT,R=route,al=R.along||0,base=Date.now()+(r0(R,R.len)-r0(R,al))*1000,tg=Math.floor(base/60000)*60000+40000+120000,add=(tg-base)/1000;
          routeT=(Rr,x)=>r0(Rr,x)+(x>=Rr.len-1?add:0);window.__tg=tg}""")
        await pg.evaluate("()=>{barTrip()}");await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(500)
        r=await pg.evaluate("""()=>{const rows=[...document.querySelectorAll('#stepList .slL>div')].filter(x=>x.style.display!=='none'),last=rows[rows.length-1];
          const bar=/przyjazd (\\d\\d:\\d\\d)/.exec($('bsub').textContent),exp=new Date(Math.round(window.__tg/60000)*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
          return {b:last?last.querySelector('b').textContent:'',s:last?[...last.querySelectorAll('small')].map(x=>x.textContent):[],bar:bar&&bar[1],exp}}""")
        t('„Przed nami” – cel: „przyjazd ok. HH:MM” taka sama jak na pasku (zaokrąglona)',r['b'].startswith('Cel podróży') and r['s']==['przyjazd ok. '+r['exp']] and r['bar']==r['exp'],r)
        await pg.evaluate("()=>{try{stepListClose()}catch(e){}}")
        await pg.evaluate("()=>{window.__sh=[];navigator.share=async o=>{window.__sh.push(o.text||'')}}")
        await pg.evaluate("()=>$('share').click()");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>$('sharePos').click()");await pg.wait_for_timeout(400)
        sh=await pg.evaluate("()=>window.__sh.slice()")
        t('udostępnianie przyjazdu – „Przyjazd ok. HH:MM” jak na pasku',len(sh)>=1 and ('Przyjazd ok. '+r['exp']+' ') in sh[0],(sh,r['exp']))
        t('udostępnianie pozycji – „przyjazd ok. HH:MM” jak na pasku',len(sh)>=2 and ('przyjazd ok. '+r['exp']+' ') in sh[1],(sh,r['exp']))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
