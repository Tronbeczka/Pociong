# Wersja 587: „Sprawdź telefon przed jazdą” (Ustawienia → Jazda i bateria): lista stanów z kolorem i ikoną (✓ / ! / i), podsumowanie „Wszystko
# gotowe do jazdy” albo „Do sprawdzenia: N z M”, przyciski działań; odświeżanie co 2 s, dopóki lista jest otwarta; inne arkusze nie są nadpisywane.
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v587.html');VER=os.environ.get('VER','wersja 587')
ROWS="""()=>{const b=$('histbox');const r={vis:getComputedStyle(b).display!=='none',h:(b.querySelector('h3')||{}).textContent||'',s:(b.querySelector('.chkS')||{}).textContent||'',sw:!!(b.querySelector('.chkS.warn')),rows:{}};
  b.querySelectorAll('.it.chk').forEach(d=>{r.rows[d.dataset.k]={st:d.classList.contains('ok')?'ok':d.classList.contains('warn')?'warn':d.classList.contains('bad')?'bad':'info',t:d.querySelector('b').textContent,d:d.querySelector('small').textContent,a:(d.querySelector('.chkA')||{}).textContent||''}});return r}"""
async def rows(pg,wait=2400):
    if wait:await pg.wait_for_timeout(wait)
    return await pg.evaluate(ROWS)
async def act(pg,k):
    await pg.evaluate("(k)=>$('histbox').querySelector('.it.chk[data-k=\"'+k+'\"] .chkA').click()",k)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        for _ in range(40):
            if await pg.evaluate("()=>xReady(last)"):break
            await pg.wait_for_timeout(500)
        for _ in range(60):
            if await pg.evaluate("()=>!ttBusy"):break
            await pg.wait_for_timeout(500)
        # wiersz w ustawieniach
        r=await pg.evaluate("()=>{openSettings();setCat('drive');const e=$('chkPhone');const s=e&&e.closest('section');return {ok:!!e&&getComputedStyle(e).display!=='none'&&e.getBoundingClientRect().height>0,cat:s&&s.dataset.cat,tx:e&&e.textContent.trim()}}")
        t('Ustawienia → Jazda i bateria: wiersz „Sprawdź telefon przed jazdą”',r['ok'] and r['cat']=='drive' and r['tx'].startswith('Sprawdź telefon przed jazdą'),r)
        d=await pg.evaluate("()=>{const r=[...document.querySelectorAll('#setHome .setRow')].find(x=>x.dataset.cat==='drive');return r&&r.querySelector('small').textContent}")
        t('opis działu „Jazda i bateria” wspomina sprawdzenie telefonu',d=='Sprawdzenie telefonu, tryb HUD, oszczędzanie baterii',d)
        await pg.evaluate("()=>{const e=$('chkPhone');if(e)e.click()}")
        r=await rows(pg,900)
        t('lista otwarta w arkuszu, ustawienia zamknięte',r['vis'] and r['h']=='Sprawdź telefon przed jazdą' and not await pg.evaluate("()=>$('settings').classList.contains('open')"),r['h'])
        if not r['rows']:   # (poprzednia wersja – bez listy: dalsze kroki nie mają sensu)
            await b.close();t.end();return
        ks=list(r['rows'].keys())
        t('kolejność: lokalizacja, ekran, rozkład, internet, przejazdy, zapis, alarm, (dźwięk – od 606), (bateria), ekran główny, (wersja – od 595)',[k for k in ks if k not in('bat','ver','snd')]==['gps','scr','tt','net','xs','ls','al','pwa'] and ks[-1] in('pwa','ver'),ks)
        R=r['rows']
        t('GPS działa: „Działa – dokładność ±5 m.” (✓)',R['gps']['st']=='ok' and R['gps']['d']=='Działa – dokładność ±5 m.',R['gps'])
        t('ekran: blokada wygaszania dostępna (✓)',R['scr']['st']=='ok' and R['scr']['d'].startswith('Nie zgaśnie w czasie jazdy'),R['scr'])
        t('rozkład niedostępny: błąd z przyciskiem „Spróbuj ponownie”',R['tt']['st']=='bad' and R['tt']['d'].startswith('Niedostępny – aplikacja nie ostrzeże o pociągach') and R['tt']['a']=='Spróbuj ponownie',R['tt'])
        t('internet: jest (✓)',R['net']['st']=='ok' and R['net']['d']=='Jest połączenie.',R['net'])
        t('przejazdy: wczytane, liczba w promieniu 5 km',R['xs']['st']=='ok' and re.match(r'^Wczytane – (\d+ przejazd(y|ów)?|w promieniu 5 km nie ma przejazdów\.)',R['xs']['d']) is not None,R['xs'])
        t('zapisywanie ustawień: działa (✓)',R['ls']['st']=='ok' and R['ls']['d']=='Działa.',R['ls'])
        n=sum(1 for x in R.values() if x['st'] in('warn','bad'))
        t('podsumowanie: „Do sprawdzenia: N z M.” (żółte) – N = ostrzeżenia i błędy',r['sw'] and r['s']=='Do sprawdzenia: %d z %d. Szczegóły poniżej.'%(n,len(R)),(r['s'],n,len(R)))
        ic=await pg.evaluate("()=>[...$('histbox').querySelectorAll('.it.chk')].map(d=>[d.classList[2],!!d.querySelector('i svg path')])")
        t('każdy wiersz z ikoną stanu',all(x[1] for x in ic),ic)
        await pg.screenshot(path=f'/tmp/shots/t587_dzien_{VER.split()[-1]}.png')
        cw=await pg.evaluate("()=>{const b=$('histbox'),c=[...b.querySelectorAll('button')].pop(),r=c.getBoundingClientRect(),cs=getComputedStyle(b);return {w:Math.round(r.width),cw:Math.round(b.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)),pos:getComputedStyle(c).position,tx:c.textContent}}")
        t('„Zamknij” na całą szerokość, przyklejony na dole (lista przewija się pod nim)',cw['tx']=='Zamknij' and abs(cw['w']-cw['cw'])<=2 and cw['pos']=='sticky',cw)
        # GPS: stary odczyt – ostrzeżenie i „Uruchom GPS od nowa”
        await pg.evaluate("()=>{const g=navigator.geolocation;window.__gw=0;const w0=g.watchPosition.bind(g);g.watchPosition=function(a,b,o){window.__gw++;return w0(a,b,o)};gpsAt=Date.now()-40000}")
        r=await rows(pg);G=r['rows']['gps']
        t('GPS bez odczytu od 40 s – ostrzeżenie (odświeżenie samo, co 2 s) i przycisk „Uruchom GPS od nowa”',G['st']=='warn' and G['d'].startswith('Brak nowego odczytu od 4') and G['a']=='Uruchom GPS od nowa',G)
        await act(pg,'gps');await pg.wait_for_timeout(900)
        t('„Uruchom GPS od nowa” – nowe śledzenie pozycji',await pg.evaluate("()=>window.__gw===1"))
        r=await rows(pg,600)
        t('po nowym odczycie – znowu ✓',r['rows']['gps']['st']=='ok',r['rows']['gps'])
        # GPS niedokładny
        await pg.evaluate("()=>{gpsOk.acc=83;gpsAt=Date.now()}")
        r=await rows(pg);G=r['rows']['gps']
        t('GPS ±83 m – „Działa, ale niedokładnie (±85 m)…”',G['st']=='warn' and G['d'].startswith('Działa, ale niedokładnie (±85 m)'),G)
        # brak zgody na lokalizację – „Jak włączyć?”
        await pg.evaluate("()=>{gpsOk.acc=5;const q0=navigator.permissions.query.bind(navigator.permissions);navigator.permissions.query=o=>o&&o.name==='geolocation'?Promise.resolve({state:'denied'}):q0(o)}")
        r=await rows(pg);G=r['rows']['gps']
        t('brak zgody na lokalizację – błąd i „Jak włączyć?”',G['st']=='bad' and G['d'].startswith('Brak zgody na lokalizację') and G['a']=='Jak włączyć?',G)
        await act(pg,'gps');await pg.wait_for_timeout(400)
        dd=await pg.evaluate("()=>({o:$('dlg').classList.contains('open'),t:$('dlgT').textContent,p:$('dlgP').textContent})")
        t('„Jak włączyć?” – okno z instrukcją',dd['o'] and dd['t']=='Jak włączyć lokalizację' and dd['p'].startswith('Brak zgody na lokalizację'),dd)
        await pg.evaluate("()=>$('dlgOk').click()")
        # brak internetu, brak blokady wygaszania, zapis zablokowany, bateria
        await pg.evaluate("()=>{Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>false});window.__wl=Object.getOwnPropertyDescriptor(Navigator.prototype,'wakeLock');delete Navigator.prototype.wakeLock;window.lsBlocked=true;batSt.b={level:.15,charging:false}}")
        r=await rows(pg);R=r['rows']
        t('brak internetu – błąd',R['net']['st']=='bad' and R['net']['d'].startswith('Brak połączenia'),R['net'])
        t('przeglądarka bez blokady wygaszania – wskazówka (Android: Wyświetlacz → Wygaszanie ekranu)',R['scr']['st']=='warn' and 'Wyświetlacz → Wygaszanie ekranu' in R['scr']['d'],R['scr'])
        t('zapis zablokowany – ostrzeżenie z radą (pliki cookie)',R['ls']['st']=='warn' and 'Zezwól na pliki cookie' in R['ls']['d'],R['ls'])
        t('bateria 15% bez ładowania – ostrzeżenie',R.get('bat',{}).get('st')=='warn' and R['bat']['d'].startswith('15% – na dłuższą jazdę podłącz ładowarkę'),R.get('bat'))
        await pg.evaluate("()=>{Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>true});Object.defineProperty(Navigator.prototype,'wakeLock',window.__wl);window.lsBlocked=false;batSt.b={level:.64,charging:true};navigator.permissions.query=o=>Promise.resolve({state:'granted'})}")
        # rozkład wczytany, opóźnienia świeże / stare
        await pg.evaluate("()=>{gtfs=[];ttStale=0;liveN=12;liveTs=nowT()*1000-60000}")
        r=await rows(pg);R=r['rows']
        t('rozkład wczytany (✓) i opóźnienia sprzed 1 min (✓); bateria ładuje się (✓)',R['tt']['st']=='ok' and R['tt']['d'].startswith('Wczytany') and R.get('live',{}).get('d')=='Działają – dane sprzed 1 min.' and R['live']['st']=='ok' and R['bat']['d']=='64% – ładuje się.',(R['tt'],R.get('live'),R['bat']))
        t('kolejność z opóźnieniami: … rozkład, opóźnienia, internet …',list(R.keys())[:5]==['gps','scr','tt','live','net'],list(R.keys()))
        await pg.evaluate("()=>{liveTs=nowT()*1000-20*60000}")
        r=await rows(pg);L=r['rows']['live']
        t('opóźnienia sprzed 20 min – ostrzeżenie i „Spróbuj ponownie”',L['st']=='warn' and L['d'].startswith('Dane sprzed 20 min') and L['a']=='Spróbuj ponownie',L)
        await pg.evaluate("()=>{liveTs=nowT()*1000-60000}")
        # alarm wyłączony – „Włącz alarm”
        await pg.evaluate("()=>{$('alarmOn').checked=false;LSput('alarmOn',false)}")
        r=await rows(pg);A=r['rows']['al']
        t('alarm wyłączony – ostrzeżenie i „Włącz alarm”',A['st']=='warn' and A['a']=='Włącz alarm',A)
        await act(pg,'al');await pg.wait_for_timeout(800)
        r=await rows(pg,0)
        t('„Włącz alarm” – alarm włączony (pole i zapis)',await pg.evaluate("()=>$('alarmOn').checked&&LSget('alarmOn',false)===true") and r['rows']['al']['st'] in('ok','warn') and r['rows']['al']['a']!='Włącz alarm',r['rows']['al'])
        # wszystko w porządku – podsumowanie zielone
        await pg.evaluate("()=>{sndMode=()=>'all';Object.defineProperty(navigator,'standalone',{configurable:true,get:()=>true})}")
        await fix(pg,51.1079,17.0385,30,0)
        r=await rows(pg)
        bad=[k for k,x in r['rows'].items() if x['st'] in('warn','bad')]
        t('wszystko w porządku: „Wszystko gotowe do jazdy.” (zielone), bez ostrzeżeń',r['s']=='Wszystko gotowe do jazdy.' and not r['sw'] and not bad and r['rows']['pwa']['st']=='ok',(r['s'],bad))
        # noc
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(400)
        cs=await pg.evaluate("()=>{const i=$('histbox').querySelector('.it.chk.ok>i');return getComputedStyle(i).backgroundColor}")
        t('noc: ikona ✓ na ciemnozielonym tle',cs=='rgb(23, 53, 36)',cs)
        await pg.screenshot(path=f'/tmp/shots/t587_noc_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=false;applyNight()}")
        # zamknięcie – lista przestaje się odświeżać
        await pg.evaluate("()=>{[...$('histbox').querySelectorAll('button')].pop().click()}")
        await pg.wait_for_timeout(2600)
        t('„Zamknij” – arkusz ukryty i nie wraca przy odświeżaniu',await pg.evaluate("()=>getComputedStyle($('histbox')).display==='none'"))
        # inny arkusz po liście – nie jest nadpisywany
        await pg.evaluate("()=>$('chkPhone').click()");await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{$('hist').click()}");await pg.wait_for_timeout(2700)
        h=await pg.evaluate("()=>({h:($('histbox').querySelector('h3')||{}).textContent,c:!!$('histbox').querySelector('.chkS')})")
        t('historia otwarta po liście – zostaje (lista jej nie nadpisuje)',h['h']!='Sprawdź telefon przed jazdą' and not h['c'],h)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
