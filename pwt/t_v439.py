# Wersja 439: Ustawienia → Historia i dane – „Wyczyść historię przejazdów” (liczba podróży, potwierdzenie; „Anuluj” – zostaje; pusta – podpowiedź)
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v439.html');VER=os.environ.get('VER','wersja 439')
now=int(time.time()*1000)
H=[{'t':now-86400000*i,'to':'Cel '+str(i),'km':10.0+i,'min':12,'est':11} for i in range(3)]
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
ST="""()=>({v:$('mpHist')?$('mpHist').querySelector('.val').textContent:null,vis:!!$('mpHist')&&$('mpHist').getBoundingClientRect().height>0,
  order:[...document.querySelector('#settings .sc[data-g="data"]').children].map(x=>x.id).filter(i=>/^mp/.test(i)),
  dlg:$('dlg').classList.contains('open')?[$('dlgT').textContent,$('dlgP').textContent,$('dlgOk').textContent]:null,
  toast:getComputedStyle($('evToast')).display!=='none'?[$('evT1').textContent,$('evT2').textContent]:null,
  hist:(JSON.parse(localStorage.getItem('hist')||'[]')||[]).length,favs:JSON.parse(localStorage.getItem('favs')||'[]').length})"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','hist':json.dumps(H),'favs':json.dumps(FAV)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(600)
        r=await pg.evaluate(ST)
        t('Historia i dane: „Wyczyść historię przejazdów” z liczbą podróży, po „Wyczyść ostatnie cele”',r['v']=='3' and r['vis'] and r['order']==['mpHome','mpWork','mpRec','mpHist'],r)
        await pg.click('#mpHist');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('pytanie z liczbą („Znikną 3 zapisane podróże …”)',r['dlg']==['Wyczyścić historię przejazdów?','Znikną 3 zapisane podróże (cele, godziny, czasy jazdy). Ulubione miejsca i ostatnie cele zostaną.','Wyczyść'],r)
        await pg.click('#dlgNo');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('„Anuluj” – historia zostaje',r['hist']==3 and r['v']=='3',r)
        await pg.click('#mpHist');await pg.wait_for_timeout(300);await pg.click('#dlgOk');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('„Wyczyść” – historia pusta, ulubione zostają, potwierdzenie',r['hist']==0 and r['v']=='brak' and r['favs']==1 and r['toast'] and r['toast'][0]=='Wyczyszczono historię przejazdów',r)
        await pg.click('#mpHist');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('pusta historia – „Historia przejazdów jest pusta”, bez pytania',not r['dlg'] and r['toast'] and r['toast'][0]=='Historia przejazdów jest pusta',r)
        await pg.evaluate("()=>{closeSettings();$('hist').click()}");await pg.wait_for_timeout(300)
        tx=await pg.evaluate("()=>$('histbox').textContent")
        t('lista historii – „Brak zapisanych przejazdów”','Brak zapisanych przejazdów' in tx,tx[:80])
        await pg.evaluate("()=>{$('histbox').style.display='none';localStorage.setItem('hist',JSON.stringify([{t:Date.now(),to:'X',km:1,min:2,est:2}]));openSettings();setCat('data')}");await pg.wait_for_timeout(600)
        r=await pg.evaluate(ST)
        t('jedna podróż – liczba odświeżona po otwarciu ustawień',r['v']=='1',r)
        await pg.click('#mpHist');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('… pytanie w liczbie pojedynczej („Zniknie 1 zapisana podróż”)',r['dlg'] and r['dlg'][1].startswith('Zniknie 1 zapisana podróż'),r)
        await pg.click('#dlgNo')
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
