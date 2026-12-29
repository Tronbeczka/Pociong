# Wersja 652: podgląd miejsca – pigułka z godzinami otwarcia jest przyciskiem (ze strzałką); dotknięcie pokazuje okno z godzinami na cały tydzień od dziś:
# lista dni (dziś/jutro, święta z datą i dopiskiem, „całą dobę”, kilka przedziałów, „niepewne”), czytelna w dzień i w nocy, bez wychodzenia poza okno;
# „Zamknij”, Escape, Enter z klawiatury; następne okno bez listy
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
from ohdlg import DLG,rows,LAY,CON
APP=os.environ.get('APP','/tmp/app/v652.html');VER=os.environ.get('VER','wersja 652')
OUT='/tmp/shots/v652';os.makedirs(OUT,exist_ok=True)
PILL="()=>{const e=$('brwOh');return e&&e.style.display!=='none'?{t:e.textContent.replace(/\\u00a0/g,' '),c:e.className,tag:e.tagName,ch:!!e.querySelector('svg.ch'),pe:getComputedStyle(e).pointerEvents}:null}"
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def tap(pg):
    r=await pg.evaluate("()=>{const e=$('brwOh').getBoundingClientRect();return [e.left+e.width/2,e.top+e.height/2]}")
    await pg.mouse.click(r[0],r[1]);await pg.wait_for_timeout(300)
async def browse(pg,nm,oh):
    await pg.evaluate("()=>{if(window.browse)$('brwBack').click()}");await pg.wait_for_timeout(300)
    await pg.evaluate("(a)=>{enterBrowse({title:a[0],sub:'',label:a[0]+', Wrocław',lat:51.11,lon:17.03,oh:a[1]})}",[nm,oh]);await pg.wait_for_timeout(600)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T10:00')
        await browse(pg,'Apteka Pod Lwem','Mo-Fr 08:00-20:00; Sa 09:00-14:00; Su off')
        r=await pg.evaluate(PILL)
        t('pigułka: „Otwarte do 20:00”, przycisk ze strzałką, dotykalna',r is not None and r['t']=='Otwarte do 20:00' and r['c']=='on' and r['tag']=='BUTTON' and r['ch'] and r['pe']=='auto',r)
        await tap(pg)
        d=await pg.evaluate(DLG)
        if not d:
            t('dotknięcie pigułki otwiera okno z godzinami',False,d)
            await b.close();t.end();return
        exp=['Poniedziałek [dziś]: 08:00–20:00','Wtorek [jutro]: 08:00–20:00','Środa: 08:00–20:00','Czwartek: 08:00–20:00','Piątek: 08:00–20:00','Sobota: 09:00–14:00','Niedziela: zamknięte']
        t('okno „Godziny otwarcia” z nazwą miejsca i źródłem',d['t']=='Godziny otwarcia' and d['p']=='Apteka Pod Lwem' and d['src']=='Godziny z OpenStreetMap – mogą być nieaktualne.',d)
        t('7 dni od dziś',rows(d)==exp,rows(d))
        cl=[x['c'] for x in d['L']]
        t('dziś wyróżniony, niedziela – zamknięte (czerwone)',cl[0]=='t' and cl[6]=='off' and all(c=='' for c in cl[1:6]),cl)
        t('jeden przycisk „Zamknij”',d['ok']=='Zamknij' and d['no']=='none',d)
        lay=await pg.evaluate(LAY);t('układ: wiersze w oknie, godziny przy prawej, kolumny nie nachodzą',lay==[],lay)
        c=await pg.evaluate(CON,'#dlgX .ohwk b, #dlgX .ohwk .tg, #dlgX .ohwk .h span, #dlgX p.src')
        t('kontrast ≥ 4,5 (dzień)',all(x[1]>=4.5 for x in c),[x for x in c if x[1]<4.5])
        await pg.screenshot(path=f'{OUT}/tydzien_{VER.split()[-1]}.png')
        await pg.click('#dlgOk');await pg.wait_for_timeout(250)
        d=await pg.evaluate(DLG);r=await pg.evaluate(PILL)
        t('„Zamknij” zamyka okno, pigułka zostaje',d is None and r is not None and r['t']=='Otwarte do 20:00',(d,r))
        # tydzień ze świętem (1 stycznia – piątek), PH off
        await at(pg,'2026-12-28T21:00')
        await browse(pg,'Sklep Pod Mostem','Mo-Sa 08:00-20:00; PH off')
        r=await pg.evaluate(PILL)
        t('pigułka: „Zamknięte – otwarcie jutro o 08:00”',r is not None and r['t']=='Zamknięte – otwarcie jutro o 08:00' and r['c']=='off',r)
        await tap(pg);d=await pg.evaluate(DLG);L=rows(d)
        t('święto z datą: „Piątek, 1 stycznia [święto]: zamknięte” (reguła PH off)','Piątek, 1 stycznia [święto]: zamknięte' in L,L)
        t('poniedziałek (dziś), niedziela zamknięte',L[:1]==['Poniedziałek [dziś]: 08:00–20:00'] and 'Niedziela: zamknięte' in L,L)
        await pg.keyboard.press('Escape');await pg.wait_for_timeout(250)
        t('Escape zamyka okno',await pg.evaluate(DLG) is None)
        # święto bez reguły PH – zwykłe godziny z dopiskiem; komentarz – „niepewne”; kilka przedziałów; noc
        await browse(pg,'Market','Mo-Fr 08:00-12:00,13:00-17:00; Sa 06:30-22:00; Su 09:00-19:00 "tylko niedziele handlowe"')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(200)
        await tap(pg);d=await pg.evaluate(DLG);L=rows(d)
        t('święto bez PH: „Piątek, 1 stycznia [święto]: 08:00–12:00 / 13:00–17:00 {w święto może być inaczej}”','Piątek, 1 stycznia [święto]: 08:00–12:00 / 13:00–17:00 {w święto może być inaczej}' in L,L)
        t('niedziela z komentarzem: „Niedziela: 09:00–19:00 {niepewne}”','Niedziela: 09:00–19:00 {niepewne}' in L,L)
        lay=await pg.evaluate(LAY);t('układ (dwa przedziały w dwóch wierszach, dopisek): bez wychodzenia i nachodzenia',lay==[],lay)
        c=await pg.evaluate(CON,'#dlgX .ohwk b, #dlgX .ohwk .tg, #dlgX .ohwk .h span, #dlgX .ohwk .nt, #dlgX p.src')
        t('kontrast ≥ 4,5 (noc)',all(x[1]>=4.5 for x in c),[x for x in c if x[1]<4.5])
        await pg.screenshot(path=f'{OUT}/tydzien_noc_{VER.split()[-1]}.png')
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(200)
        # całą dobę – z klawiatury
        await browse(pg,'Stacja','24/7')
        r=await pg.evaluate(PILL)
        await pg.focus('#brwOh');await pg.keyboard.press('Enter');await pg.wait_for_timeout(300)
        d=await pg.evaluate(DLG)
        t('24/7: z klawiatury (Enter) okno „Otwarte całą dobę, 7 dni w tygodniu.” bez listy dni',r is not None and r['t']=='Otwarte całą dobę' and d is not None and d['all']=='Otwarte całą dobę, 7 dni w tygodniu.' and d['L']==[] and d['p']=='Stacja',(r,d))
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        # zwykłe okno po oknie z godzinami – bez listy
        await pg.evaluate("()=>{dlg({title:'Test',text:'abc',no:false})}");await pg.wait_for_timeout(200)
        z=await pg.evaluate("()=>({x:$('dlgX').children.length,d:getComputedStyle($('dlgX')).display,p:$('dlgP').textContent})")
        t('następne zwykłe okno – bez listy dni (pusty, schowany dodatek)',z=={'x':0,'d':'none','p':'abc'},z)
        await pg.click('#dlgOk');await pg.wait_for_timeout(200)
        # po wyjściu z podglądu – pigułka bez obsługi dotknięcia
        await pg.evaluate("()=>{$('brwBack').click()}");await pg.wait_for_timeout(300)
        z=await pg.evaluate("()=>{const e=$('brwOh');return {d:e.style.display,c:e.onclick}}")
        t('po wyjściu z podglądu: pigułka schowana, bez obsługi',z['d']=='none' and z['c'] is None,z)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
