# Wersja 391: Ustawienia → Historia i dane – „Adres domu” / „Adres pracy” (usunięcie z potwierdzeniem, bez adresu – podpowiedź),
# „Wyczyść ostatnie cele” (z potwierdzeniem; ulubione zostają)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v391.html');VER=os.environ.get('VER','wersja 391')
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':None,
    'recent':[{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032},{'label':'Sky Tower, Wrocław','lat':51.0945,'lon':17.019},{'label':'Hala Stulecia','lat':51.107,'lon':17.077}]}
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
ST="""()=>({v:['mpHome','mpWork','mpRec'].map(i=>$(i).querySelector('.val').textContent),vis:['mpHome','mpWork','mpRec'].map(i=>$(i).getBoundingClientRect().height>0),
  last:[...document.querySelector('#settings .sc[data-g="data"]').children].map(x=>x.id).filter(i=>/^mp/.test(i)).slice(0,3),   /* od 439 po nich także „Wyczyść historię przejazdów” */
  dlg:$('dlg').classList.contains('open')?[$('dlgT').textContent,$('dlgP').textContent,$('dlgOk').textContent]:null,
  toast:getComputedStyle($('evToast')).display!=='none'?[$('evT1').textContent,$('evT2').textContent]:null,
  ls:JSON.parse(localStorage.getItem('places')||'{}'),favs:JSON.parse(localStorage.getItem('favs')||'[]').length})"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','places':json.dumps(PL),'favs':json.dumps(FAV)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(600)
        r=await pg.evaluate(ST)
        t('Historia i dane: na końcu „Adres domu”, „Adres pracy”, „Wyczyść ostatnie cele” z wartościami',r['v']==['Kasztanowa 5','nie zapisano','3'] and all(r['vis']) and r['last']==['mpHome','mpWork','mpRec'],r)
        await pg.click('#mpWork');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('„Adres pracy” bez adresu – podpowiedź, gdzie go zapisać',r['toast']==['Adres pracy zapiszesz w planerze trasy','Wybierz cel i dotknij „Zapisz jako Praca”.'] and not r['dlg'],r)
        await pg.click('#mpHome');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('„Adres domu” – pytanie z adresem',r['dlg']==['Usunąć adres domu?','Kasztanowa 5, Wrocław','Usuń'],r)
        await pg.click('#dlgNo');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('… „Anuluj” – adres zostaje',r['ls']['home'] and r['v'][0]=='Kasztanowa 5',r)
        await pg.click('#mpHome');await pg.wait_for_timeout(300);await pg.click('#dlgOk');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('… „Usuń” – adres domu usunięty',r['ls']['home'] is None and r['v'][0]=='nie zapisano' and r['toast'] and r['toast'][0]=='Usunięto adres domu',r)
        await pg.click('#mpRec');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('„Wyczyść ostatnie cele” – pytanie z liczbą („znikną 3 ostatnie cele”)',r['dlg']==['Wyczyścić ostatnie cele?','Z wyszukiwarki i planera znikną 3 ostatnie cele. Ulubione miejsca, dom i praca zostaną.','Wyczyść'],r)
        await pg.click('#dlgOk');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('… wyczyszczone, ulubione zostają',r['ls']['recent']==[] and r['v'][2]=='brak' and r['favs']==1 and r['toast'] and r['toast'][0]=='Wyczyszczono ostatnie cele',r)
        await pg.click('#mpRec');await pg.wait_for_timeout(300);r=await pg.evaluate(ST)
        t('bez ostatnich celów – „Nie ma ostatnich celów”, bez pytania',not r['dlg'] and r['toast'] and r['toast'][0]=='Nie ma ostatnich celów',r)
        await pg.evaluate("()=>{closeSettings();showPlanner()}");await pg.wait_for_timeout(400)
        ch=await pg.evaluate("()=>[...$('chips').children].map(b=>b.textContent+'|'+b.className)")
        t('planer: bez ostatnich celów, „Dom” niezapisany',ch==['Dom|sec unset','Praca|sec unset'],ch)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
