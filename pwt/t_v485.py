# Wersja 485: przyjazd na godzinę w czasie jazdy – ostrzeżenie o spóźnieniu: od 3 min, potem co kolejne 10 min, po powrocie na czas od nowa;
# spóźnienie znane przy starcie / z odpowiedzi „chcę być na …” – bez ostrzeżenia; inny cel i koniec jazdy – bez ostrzeżeń; bez godziny – nic
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v485.html');VER=os.environ.get('VER','wersja 485')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
# routeRem podmienione: + __add s (korek); __add tak, żeby przyjazd był o m minut po godzinie celu
LATE="(m)=>{if(!window.__rr0){window.__rr0=routeRem;routeRem=(R,x)=>window.__rr0(R,x)+(window.__add||0)}window.__add=0;const g=window.arrGoal;if(!g)return null;window.__add=Math.max(0,(g.t+m*60000-Date.now())/1000-window.__rr0(route));return window.__add}"
async def chk(pg,m):
    a=await pg.evaluate(LATE,m)
    await pg.evaluate("()=>{window.__sp=[];window.__ts=[];arrChk()}");await pg.wait_for_timeout(200)
    return a,await pg.evaluate("()=>({sp:window.__sp.slice(),ts:window.__ts.slice(),w:window.arrGoal&&window.arrGoal.w})")
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];window.__ts=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)};const e=evToast;evToast=function(a,b){window.__ts.push(a+' | '+b);return e.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        a=(datetime.datetime.now()+datetime.timedelta(minutes=50)).replace(second=0,microsecond=0)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(v)=>{const e=$('arrBy');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}",dstr(a))
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&/Wyjedź|Trasa/.test($('rinfo').textContent)",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        await pg.evaluate("()=>{window.__sp=[];arrChk()}")
        g=await pg.evaluate("()=>window.arrGoal&&{t:new Date(window.arrGoal.t).toTimeString().slice(0,5),w:window.arrGoal.w}")
        t('jazda z „Przyjazd na godzinę” – cel zapamiętany, pierwsze sprawdzenie bez ostrzeżenia',ok and bool(g) and g['t']==a.strftime('%H:%M') and g['w']==0 and await pg.evaluate("()=>window.__sp.length")==0,(ok,g))
        _,r=await chk(pg,5)
        mt=re.match(r'^Uwaga: dojedziemy około (\d\d:\d\d) – ([456]) minut[y]? po czasie\.$',r['sp'][0] if r['sp'] else '')
        t('korek: 5 min po czasie – „Uwaga: dojedziemy około HH:MM – 5 minut po czasie.”',bool(mt) and len(r['sp'])==1,r)
        ts=[x.replace('\xa0',' ') for x in r['ts']]   # od wersji 489 godziny ze spacją nierozdzielającą
        t('… i krótko na ekranie (cel HH:MM)',len(ts)==1 and ts[0].startswith('⏰ Spóźnienie | Przyjazd ok. ') and ts[0].endswith('(cel '+a.strftime('%H:%M')+')'),r['ts'])
        _,r=await chk(pg,6)
        t('dalej ok. 6 min po czasie – bez powtórki',r['sp']==[] and r['ts']==[],r)
        _,r=await chk(pg,16)
        t('16 min po czasie (o 10 więcej) – ostrzeżenie znowu',len(r['sp'])==1 and bool(re.match(r'^Uwaga: dojedziemy około \d\d:\d\d – 1[567] minut po czasie\.$',r['sp'][0])),r)
        _,r=await chk(pg,-4)
        t('znów na czas – bez komunikatu',r['sp']==[] and r['w']==0,r)
        _,r=await chk(pg,4)
        t('i znowu 4 min po czasie – ostrzeżenie od nowa',len(r['sp'])==1 and r['sp'][0].startswith('Uwaga: dojedziemy około '),r)
        _,r=await chk(pg,75)
        t('ponad godzinę – „… godzinę i 15 minut po czasie.”',len(r['sp'])==1 and bool(re.search(r' – godzinę i 1[456] minut po czasie\.$',r['sp'][0])),r)
        # odpowiedź „chcę być na …” w czasie jazdy – nowa godzina, spóźnienie z odpowiedzi nie jest ostrzeżeniem
        await pg.evaluate("()=>{window.__add=0}")
        hm=await pg.evaluate("()=>{const d=new Date(Date.now()+window.__rr0(route)*1000-6*60000);return [d.getHours(),d.getMinutes()]}")
        await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",f'chcę być na {hm[0]}:{hm[1]:02d}');await pg.wait_for_timeout(500)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        g=await pg.evaluate("()=>window.arrGoal&&{h:new Date(window.arrGoal.t).getHours(),m:new Date(window.arrGoal.t).getMinutes(),w:window.arrGoal.w}")
        t('„chcę być na …” (6 min za wcześnie) – „Nie zdążymy…”, nowa godzina celu',bool(sp) and sp[0].startswith('Nie zdążymy') and bool(g) and [g['h'],g['m']]==hm,(sp,g,hm))
        _,r=await chk(pg,6)
        t('… pierwsze sprawdzenie – bez ostrzeżenia (spóźnienie już podane)',r['sp']==[] and r['w'] in (6,7),r)
        _,r=await chk(pg,17)
        t('… o 10 min więcej – ostrzeżenie',len(r['sp'])==1 and r['sp'][0].startswith('Uwaga: dojedziemy około '),r)
        # inny cel – bez ostrzeżeń (i bez godziny z planera – pole wyczyszczone)
        await pg.evaluate("()=>{const e=$('arrBy');e.value='';const o=endPt;window.__ep=o;endPt={lat:o.lat+.05,lon:o.lon+.05}}")
        _,r=await chk(pg,40)
        t('inny cel – cel godzinowy porzucony, bez ostrzeżenia',r['sp']==[] and await pg.evaluate("()=>window.arrGoal===null"),r)
        await pg.evaluate("()=>{endPt=window.__ep}")
        # bez godziny – nic
        _,r=await chk(pg,40)
        t('bez godziny przyjazdu – nic',r['sp']==[] and await pg.evaluate("()=>window.arrGoal===null"),r)
        # koniec jazdy – godzina porzucona
        await pg.evaluate("()=>{window.arrGoal={t:Date.now()+60000,lat:endPt.lat,lon:endPt.lon,w:0};$('closeNav').click()}");await pg.wait_for_timeout(300)
        t('koniec jazdy – bez godziny celu',await pg.evaluate("()=>window.arrGoal===null&&!route"))
        await pg.evaluate("()=>{window.__sp=[];arrChk()}")
        t('bez trasy – sprawdzenie nic nie mówi',await pg.evaluate("()=>window.__sp.length===0"))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
