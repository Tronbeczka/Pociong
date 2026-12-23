# Wersja 443: kopia danych w pliku – zapis (ulubione, dom i praca, historia, ustawienia; bez kodu właściciela, dziennika błędów i „seenVer”),
# wczytanie z pytaniem (data kopii) i ponownym uruchomieniem; „Anuluj” – bez zmian; obcy plik – podpowiedź
import asyncio,sys,os,json,time,tempfile
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v443.html');VER=os.environ.get('VER','wersja 443')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':None,'recent':[]}
H=[{'t':int(time.time()*1000),'to':'Rynek','km':2.1,'min':8,'est':7}]
TOAST="()=>getComputedStyle($('evToast')).display!=='none'?[$('evT1').textContent,$('evT2').textContent]:null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL),'hist':json.dumps(H),'ownTok':'tajne','errlog':'[{"m":"x"}]','plate':'"DW 1234"'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(600)
        vis=await pg.evaluate("()=>['bkOut','bkIn'].map(i=>!!$(i)&&$(i).getBoundingClientRect().height>0)")
        t('Historia i dane: „Zapisz kopię danych (plik)”, „Wczytaj kopię danych”',vis==[True,True],vis)
        async with pg.expect_download() as dl:
            await pg.click('#bkOut')
        d=await dl.value;path=await d.path();name=d.suggested_filename
        o=json.load(open(path,encoding='utf-8'))
        ls=o.get('ls',{})
        t('plik kopii: nazwa z datą, dane aplikacji',name.startswith('przejazdy-kopia-') and name.endswith('.json') and o.get('app')=='przejazd-alert' and o.get('v')==int(VER.split()[1]),(name,{k:o.get(k) for k in ('app','v','t')}))
        t('w kopii: ulubione, dom i praca, historia, ustawienia; bez kodu właściciela, dziennika błędów i „seenVer”',
          json.loads(ls.get('favs','[]'))[0]['title']=='Działka' and 'Kasztanowa' in ls.get('places','') and 'Rynek' in ls.get('hist','') and ls.get('plate')=='"DW 1234"' and 'ownTok' not in ls and 'errlog' not in ls and 'seenVer' not in ls,sorted(ls.keys())[:30])
        toast=await pg.evaluate(TOAST)
        t('potwierdzenie z nazwą pliku',toast and toast[0]=='Zapisano kopię danych' and name in toast[1],toast)
        # zmiana danych, potem wczytanie kopii
        await pg.evaluate("()=>{localStorage.setItem('favs','[]');localStorage.setItem('plate','\"XX 0000\"');localStorage.setItem('ownTok','inny');localStorage.setItem('seenVer','"+VER.split()[1]+"')}")
        await pg.set_input_files('#bkFile',path);await pg.wait_for_timeout(500)
        dq=await pg.evaluate("()=>$('dlg').classList.contains('open')?[$('dlgT').textContent,$('dlgP').textContent,$('dlgOk').textContent]:null")
        t('wczytanie – pytanie z datą kopii',dq is not None and dq[0]=='Wczytać kopię danych?' and dq[1].startswith('Kopia z ') and 'nieznanej daty' not in dq[1] and dq[2]=='Wczytaj',dq)
        await pg.click('#dlgNo');await pg.wait_for_timeout(300)
        st=await pg.evaluate("()=>[localStorage.getItem('favs'),localStorage.getItem('plate')]")
        t('„Anuluj” – dane bez zmian',st==['[]','"XX 0000"'],st)
        await pg.set_input_files('#bkFile',[]);await pg.set_input_files('#bkFile',path);await pg.wait_for_timeout(500)
        async with pg.expect_navigation(timeout=20000):
            await pg.click('#dlgOk')
        await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.wait_for_timeout(800)
        st=await pg.evaluate("()=>[favs.map(f=>f.title),localStorage.getItem('plate'),localStorage.getItem('ownTok'),places.home&&places.home.label,document.getElementById('ver').textContent]")
        t('„Wczytaj” – aplikacja uruchomiona ponownie z danymi z kopii; kod właściciela tego telefonu bez zmian',st[0]==['Działka'] and st[1]=='"DW 1234"' and st[2]=='inny' and st[3]=='Kasztanowa 5, Wrocław' and st[4]==VER,st)
        nw=await pg.evaluate("()=>$('dlg').classList.contains('open')?$('dlgT').textContent:''")
        t('po wczytaniu bez okna „Co nowego”',not nw.startswith('Co nowego'),nw)
        # obcy plik
        fd,bad=tempfile.mkstemp(suffix='.json');os.write(fd,json.dumps({'a':1}).encode());os.close(fd)
        await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(500)
        await pg.set_input_files('#bkFile',bad);await pg.wait_for_timeout(500)
        toast=await pg.evaluate(TOAST);dq=await pg.evaluate("()=>$('dlg').classList.contains('open')")
        t('obcy plik – podpowiedź, bez pytania',toast and toast[0]=='To nie jest kopia danych tej aplikacji' and not dq,(toast,dq))
        await pg.evaluate("()=>{$('dlg').classList.remove('open');setCat('')}");await pg.wait_for_timeout(300)   # szukanie – na liście działów
        for q in ('kopia zapasowa','przenieś dane'):
            await pg.fill('#sFind',q);await pg.wait_for_timeout(400)
            res=await pg.evaluate("()=>[...$('sFindRes').querySelectorAll('button,div')].map(x=>x.textContent).join(' | ')")
            t(f'szukanie w ustawieniach „{q}” – kopia danych','kopię danych' in res,res[:160])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
