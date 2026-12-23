# Wersja 451: kopia danych – także zapisane przejazdy (ślady GPS) i przejechane ulice (dołączane przy wczytaniu); wczytuje też kopię z „Eksport ustawień”
import asyncio,sys,os,json,time,tempfile
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v451.html');VER=os.environ.get('VER','wersja 451')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'}]
async def reload_ok(pg):
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000);await pg.wait_for_timeout(1200)
async def load(pg,path):
    await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(500)
    await pg.set_input_files('#bkFile',[]);await pg.set_input_files('#bkFile',path);await pg.wait_for_timeout(500)
    async with pg.expect_navigation(timeout=20000):
        await pg.click('#dlgOk')
    await reload_ok(pg)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        t0=int(time.time()*1000)-3600000
        await pg.evaluate("(t0)=>{tracks.length=0;tracks.push({t0,l:t0+600000,pt:0,pts:[[51.1,17.03,Math.round(t0/1000),40],[51.11,17.04,Math.round(t0/1000)+60,50]],km:1.2});vis.add('5678_1234')}",t0)
        await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(500)
        async with pg.expect_download() as dl:
            await pg.click('#bkOut')
        path=await (await dl.value).path();o=json.load(open(path,encoding='utf-8'))
        idb=o.get('idb') or {}
        t('kopia zawiera zapisane przejazdy i przejechane ulice',[x.get('t0') for x in idb.get('tracks',[])]==[t0] and '5678_1234' in idb.get('vis',[]),{k:(len(v) if isinstance(v,list) else v) for k,v in idb.items()})
        await pg.evaluate("async()=>{tracks.length=0;vis.clear();await idbSet('tracks',[]);await idbSet('vis',[]);localStorage.setItem('favs','[]')}")
        await load(pg,path)
        r=await pg.evaluate("async()=>{await new Promise(r=>setTimeout(r,500));return [tracks.map(x=>x.t0),vis.has('5678_1234'),favs.map(f=>f.title)]}")
        t('wczytanie – przejazdy, ulice i ulubione z kopii z powrotem',r==[[t0],True,['Działka']],r)
        # starszy format („Eksport ustawień”)
        fd,old=tempfile.mkstemp(suffix='.json');os.write(fd,json.dumps({'app':'przejazd','v':37,'data':{'favs':json.dumps([{'title':'Mama','lat':51.08,'lon':17.06,'label':'Krucza 3'}]),'ownTok':'obcy'},'idb':{'tracks':[],'vis':['1_2']}}).encode());os.close(fd)
        await pg.evaluate("()=>{localStorage.setItem('ownTok','moj')}")
        await pg.evaluate("()=>{openSettings();setCat('data')}");await pg.wait_for_timeout(500)
        await pg.set_input_files('#bkFile',[]);await pg.set_input_files('#bkFile',old);await pg.wait_for_timeout(500)
        dq=await pg.evaluate("()=>$('dlg').classList.contains('open')?$('dlgP').textContent:null")
        t('kopia z „Eksport ustawień” – rozpoznana (pytanie, data nieznana)',dq is not None and 'nieznanej daty' in dq,dq)
        async with pg.expect_navigation(timeout=20000):
            await pg.click('#dlgOk')
        await reload_ok(pg)
        r=await pg.evaluate("async()=>{await new Promise(r=>setTimeout(r,500));return [favs.map(f=>f.title),localStorage.getItem('ownTok'),vis.has('1_2'),vis.has('5678_1234')]}")
        t('… wczytana: ulubione z kopii, kod właściciela tego telefonu bez zmian, ulice dołączone',r==[['Mama'],'moj',True,True],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
