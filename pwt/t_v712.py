# Wersja 712: terminy auta – pola „Koniec OC” i „Termin przeglądu” w ustawieniach (Samochód), zapis daty; przypomnienie: za 5 dni / jutro / dziś /
# termin minął wczoraj / 3 dni temu; 20 dni przed i 31 dni po – bez; raz dziennie (drugie sprawdzenie – nic), zmiana daty – znowu; w czasie jazdy i przy
# otwartych ustawieniach – nie; po uruchomieniu aplikacji okienko pojawia się samo (po ok. 20 s); kopia danych bez stanu przypomnień; noc – zrzut
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v712.html');VER=os.environ.get('VER','wersja 712')
OUT='/tmp/shots/v712';os.makedirs(OUT,exist_ok=True)
D=lambda n:(datetime.date.today()+datetime.timedelta(days=n)).isoformat()
SPY="()=>{window.__ts=[];const o=evToast;evToast=function(a,b,c,d){window.__ts.push({t1:String(a),t2:String(b)});return o.apply(this,arguments)}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        if not await pg.evaluate("()=>typeof dtCheck==='function'&&!!$('dtOC')"):
            t('terminy auta (dtCheck, pola dat)',False);await b.close();t.end();return
        await pg.evaluate(SPY)
        # ustawienia → Samochód
        await pg.evaluate("()=>{openSettings();setCat('car')}");await pg.wait_for_timeout(400)
        s=await pg.evaluate("""()=>{const r=id=>{const e=$(id),l=e&&e.closest('label'),b=e&&e.getBoundingClientRect();return e?{lab:l?l.firstElementChild.textContent:'',type:e.type,vis:b.width>60&&b.height>=30&&getComputedStyle(e).visibility!=='hidden',sec:!!e.closest('[data-g="car"]')}:null};
          return {oc:r('dtOC'),pr:r('dtPrz'),info:($('dtInfo')||{}).textContent||''}}""")
        t('ustawienia → Samochód: „Koniec OC” i „Termin przeglądu” (pola daty) z opisem',bool(s['oc']) and bool(s['pr']) and s['oc']['lab']=='Koniec OC' and s['pr']['lab']=='Termin przeglądu' and s['oc']['type']=='date' and s['oc']['vis'] and s['pr']['vis'] and s['oc']['sec']
          and s['info']=='Przypomnienie 14 dni przed terminem, potem raz dziennie – nie w czasie jazdy.',s)
        await pg.screenshot(path=f'{OUT}/ustawienia_{VER.split()[-1]}.png')
        await pg.fill('#dtOC',D(5));await pg.dispatch_event('#dtOC','change')
        ls=await pg.evaluate("()=>[localStorage.getItem('dtOC'),localStorage.getItem('dtPrz')]")
        t('data zapisana (OC – za 5 dni), przegląd pusty',ls==[json.dumps(D(5)),None],ls)
        r0=await pg.evaluate("()=>dtCheck()")
        t('przy otwartych ustawieniach – bez przypomnienia',r0 is False and await pg.evaluate("()=>window.__ts.length")==0,r0)
        await pg.evaluate("()=>closeSettings()");await pg.wait_for_timeout(300)
        r1=await pg.evaluate("()=>[dtCheck(),window.__ts.slice()]")
        dd=await pg.evaluate("(v)=>sctDate(v)",D(5))
        t('okienko „📅 Koniec OC za 5 dni” · „Termin: … Datę zmienisz w ustawieniach (Samochód).”',r1[0] is True and r1[1]==[{'t1':'📅 Koniec OC za 5 dni','t2':'Termin: '+dd+'. Datę zmienisz w ustawieniach (Samochód).'}],(r1,dd))
        dom=await pg.evaluate("()=>({t1:$('evT1').textContent,ic:$('evIc').innerHTML.length>20,on:$('evToast').style.display==='block'})")
        t('okienko na ekranie z ikoną kalendarza',dom['on'] and dom['t1']=='Koniec OC za 5 dni' and dom['ic'],dom)
        await pg.screenshot(path=f'{OUT}/okienko_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        r2=await pg.evaluate("()=>{window.__ts=[];return [dtCheck(),window.__ts.length]}")
        t('drugie sprawdzenie tego samego dnia – nic',r2==[False,0],r2)
        await pg.evaluate("(v)=>{localStorage.setItem('dtPrz',JSON.stringify(v))}",D(-1))
        r3=await pg.evaluate("()=>{window.__ts=[];const r=dtCheck();$('evToast').style.display='none';return [r,window.__ts.map(x=>x.t1)]}")
        t('przegląd – termin wczoraj: „📅 Termin przeglądu minął wczoraj”',r3==[True,['📅 Termin przeglądu minął wczoraj']],r3)
        # zmiana daty w ustawieniach – przypomnienie znowu (jutro)
        await pg.evaluate("()=>{openSettings();setCat('car')}");await pg.wait_for_timeout(200)
        await pg.fill('#dtOC',D(1));await pg.dispatch_event('#dtOC','change')
        await pg.evaluate("()=>closeSettings()");await pg.wait_for_timeout(200)
        r4=await pg.evaluate("()=>{window.__ts=[];const r=dtCheck();$('evToast').style.display='none';return [r,window.__ts.map(x=>x.t1)]}")
        t('po zmianie daty na jutro – „📅 Koniec OC jutro” (jeszcze tego samego dnia)',r4==[True,['📅 Koniec OC jutro']],r4)
        q=await pg.evaluate("(a)=>a.map(([k,v])=>{const n=dtDays(v);return n==null||n>14||n<-30?null:dtTitle(k,n)})",
          [['dtOC',D(0)],['dtOC',D(2)],['dtOC',D(14)],['dtOC',D(15)],['dtOC',D(20)],['dtOC',D(-3)],['dtOC',D(-30)],['dtOC',D(-31)],['dtPrz',D(0)],['dtPrz',D(7)],['dtPrz',D(-12)],['dtOC','2027-02-30'],['dtOC','']])
        t('teksty: dziś, za 2 dni, za 14 dni, (15 i 20 dni – bez), minął 3 dni temu, 30 dni temu, (31 – bez); przegląd: dziś, za 7 dni, minął 12 dni temu; zła data i pusta – bez',
          q==['📅 Koniec OC dziś','📅 Koniec OC za 2 dni','📅 Koniec OC za 14 dni',None,None,'📅 OC – termin minął 3 dni temu','📅 OC – termin minął 30 dni temu',None,'📅 Przegląd techniczny dziś','📅 Przegląd techniczny za 7 dni','📅 Termin przeglądu minął 12 dni temu',None,None],q)
        # w czasie jazdy – nie
        await pg.evaluate("()=>{localStorage.removeItem('dtSaid')}")
        await fix(pg,51.1079,17.0385,0,20);await pg.wait_for_timeout(200)
        r5=await pg.evaluate("()=>{window.__ts=[];return [dtCheck(),window.__ts.length]}")
        t('w czasie jazdy (72 km/h) – bez przypomnienia',r5==[False,0],r5)
        # kopia danych – daty są, stanu przypomnień – nie
        await pg.evaluate("()=>{localStorage.setItem('dtSaid',JSON.stringify({dtOC:'x'}));openSettings();setCat('data')}");await pg.wait_for_timeout(500)
        async with pg.expect_download() as dl:
            await pg.click('#bkOut')
        d=await dl.value;o=json.load(open(await d.path(),encoding='utf-8'));ls=o.get('ls',{})
        t('kopia danych: daty OC i przeglądu są, stan przypomnień (dtSaid) – nie',ls.get('dtOC')==json.dumps(D(1)) and ls.get('dtPrz')==json.dumps(D(-1)) and 'dtSaid' not in ls,sorted(k for k in ls if k.startswith('dt')))
        await pg.evaluate("()=>closeSettings()")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # po uruchomieniu – samo (ok. 20 s)
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','dtOC':json.dumps(D(3)),'dtPrz':json.dumps(D(40))})
            await pg.evaluate(SPY)
            got=None
            for _ in range(60):
                got=await pg.evaluate("()=>window.__ts.filter(x=>x.t1.startsWith('📅'))")
                if got:break
                await pg.wait_for_timeout(1000)
            t(f'po uruchomieniu{" (noc)" if night else ""}: okienko „📅 Koniec OC za 3 dni” pojawia się samo; przegląd za 40 dni – bez',bool(got) and [x['t1'] for x in got]==['📅 Koniec OC za 3 dni'],got)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{OUT}/start{"_noc" if night else ""}_{VER.split()[-1]}.png')
            if night:
                await pg.evaluate("()=>{$('evToast').style.display='none';openSettings();setCat('car')}");await pg.wait_for_timeout(400)
                await pg.screenshot(path=f'{OUT}/ustawienia_noc_{VER.split()[-1]}.png')
            err=[l for l in logs if 'pageerror' in l];t(f'bez błędów strony{" (noc)" if night else ""}',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
