# Wersja 428: planer – „Lista przejazdów” na wybranej trasie: kolejno od startu, rodzaj zabezpieczenia, tory, odległość; dotknięcie –
# tablica przejazdu (nad planerem); inna trasa – lista od nowa (rozwinięcie zostaje); bez trasy / bez przejazdów – bez listy
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v428.html');VER=os.environ.get('VER','wersja 428')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{window.__xsDelay=0;window.__xsNone=false;xStaticRoute=async P=>{await new Promise(r=>setTimeout(r,window.__xsDelay||0));if(window.__xsNone)return {elements:[],full:true};
  const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))],a=at(.7),b=at(.2),c=at(.45);
  return {elements:[{type:'node',id:9101,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}},
    {type:'node',id:9102,lat:b[0],lon:b[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}},
    {type:'node',id:9103,lat:c[0],lon:c[1],tags:{railway:'level_crossing','crossing:light':'yes'}}],full:true}}}"""
ROWS="()=>[...$('rxList').querySelectorAll('.rxr')].map(b=>[b.querySelector('b').textContent,b.querySelector('small').textContent,(b.querySelector('.rd b')||b.querySelector('.rd')).textContent,b.className,b.getAttribute('aria-label'),b.offsetHeight>0])"
def km(t):
    m=re.match(r'([\d,]+) (km|m)$',t);v=float(m.group(1).replace(',','.'));return v*1000 if m.group(2)=='km' else v
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&$('rxinfo').textContent.startsWith('Przejazdy kolejowe na trasie: 3')&&!!$('rxDet')")
        r=await pg.evaluate(ROWS);op=await pg.evaluate("()=>$('rxDet').open")
        exp=[['Z zaporami','Przejazd kolejowy · 2 tory','rxr'],['Ze światłami','Przejazd kolejowy','rxr'],['Bez zapór i świateł','Przejazd kolejowy','rxr nb']]
        t('lista przejazdów: kolejno od startu, rodzaj, tory; bez zapór – wyróżniony; zwinięta',ok and [[x[0],x[1],x[3]] for x in r]==exp and not op,(ok,r,op))
        d=[km(x[2]) for x in r] if len(r)==3 else []
        t('odległości od startu rosną; opis dla czytnika',len(d)==3 and d[0]<d[1]<d[2] and re.fullmatch(r'Z zaporami, '+re.escape(r[0][2])+r' od startu(, ok\. \d\d:\d\d)?, 2 tory – najbliższe pociągi',r[0][4]),(d,r[:1]))
        await pg.click('#rxDet summary');await pg.wait_for_timeout(300)
        r=await pg.evaluate(ROWS)
        t('rozwinięcie – wiersze widoczne',len(r)==3 and all(x[5] for x in r),r)
        await pg.evaluate("()=>{$('rxList').querySelectorAll('.rxr')[2].scrollIntoView()}");await pg.wait_for_timeout(200)
        await pg.click('#rxList .rxr.nb');await pg.wait_for_timeout(600)
        xb=await pg.evaluate("()=>{const B=$('xBoard');if(getComputedStyle(B).display==='none')return null;const q=B.getBoundingClientRect(),e=document.elementFromPoint(q.left+q.width/2,q.top+Math.min(q.height/2,60));return [B.contains(e),B.textContent.slice(0,80)]}")
        t('dotknięcie – tablica przejazdu nad planerem',bool(xb) and xb[0] and 'Przejazd kolejowy' in xb[1],xb)
        await pg.evaluate("()=>window.backClose()");await pg.wait_for_timeout(400)
        st=await pg.evaluate("()=>[getComputedStyle($('xBoard')).display,$('pick').style.display!=='none',$('rxDet').open]")
        t('„Wstecz” – tablica zamknięta, planer z rozwiniętą listą',st==['none',True,True],st)
        n=await pg.evaluate("()=>(planRoute.alts||[]).length")
        if n>=2:
            await pg.evaluate("()=>{window.__xsDelay=1500;applyAlt(planRoute.alts.indexOf(planRoute.r)===0?1:0)}");await pg.wait_for_timeout(200)
            e0=await pg.evaluate("()=>$('rxList').children.length")
            ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===3",8000)
            op=await pg.evaluate("()=>$('rxDet').open")
            t('inna trasa – lista poprzedniej znika od razu, potem nowa (rozwinięcie zostaje)',e0==0 and ok and op,(e0,ok,op))
        else:
            t('inna trasa (brak tras do wyboru w danych testowych)',False,n)
        await pg.evaluate("()=>{window.__xsDelay=0;$('pickx').click()}");await pg.wait_for_timeout(400)
        st=await pg.evaluate("()=>[!!route,$('rxList').children.length,$('rxList').dataset.open||'']")
        t('zamknięcie planera (trasa porzucona) – bez listy',st==[False,0,''],st)
        await pg.evaluate("()=>{window.__xsNone=true;showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&$('rxinfo').textContent.startsWith('Przejazdy kolejowe na trasie: 0')")
        t('trasa bez przejazdów – bez listy',ok and await pg.evaluate("()=>!$('rxDet')&&$('rxList').children.length===0"),ok)
        await pg.evaluate("()=>{window.__xsNone=false;$('pickx').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')")
        t('nowa trasa po zamknięciu planera – lista zwinięta',ok and not await pg.evaluate("()=>$('rxDet').open"),ok)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
