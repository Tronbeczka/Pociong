# Wersja 537: uszkodzone zapisane dane – historia z błędnymi wpisami albo zapisana nie jako lista, miejsce parkowania bez współrzędnych
# (ulubione z błędnymi wpisami – jak od wersji 396): aplikacja wczytuje tylko poprawne wpisy, wyszukiwarka, okno historii i „gdzie jest
# moje auto” działają, bez błędów strony
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v537.html');VER=os.environ.get('VER','wersja 537')
FAVS=json.dumps([None,5,{'title':'Apteka','label':'Apteka, Wrocław','lat':51.1,'lon':17.03},{'title':'Bez miejsca'},{'lat':1,'lon':2},[1,2]])
HIST=json.dumps([None,7,'x',{'t':int(time.time()*1000)-3600e3,'to':'Kąty Wrocławskie','km':21.5,'min':24,'est':22,'x':1}])
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':FAVS,'hist':HIST,'park':json.dumps({'t':int(time.time()*1000)})})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        n=await pg.evaluate("()=>favs.map(f=>f.title)")
        t('ulubione – poprawne wpisy (jak od wersji 396: bez tytułu – „Miejsce”)',n==['Apteka','Miejsce'],n)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>[...document.querySelectorAll('#srchFavs>div>span')].map(x=>x.textContent)")
        t('wyszukiwarka – lista ulubionych działa (bez „Zaparkowane auto” bez współrzędnych)',r==['Apteka','Miejsce'],r)
        await pg.evaluate("()=>{$('srchBox').style.display='none';$('hist').click()}");await pg.wait_for_timeout(400)
        r=await pg.evaluate("()=>({vis:getComputedStyle($('histbox')).display!=='none',it:[...$('histbox').querySelectorAll('.it b')].map(x=>x.textContent)})")
        t('okno historii – jeden poprawny przejazd',r['vis'] and r['it']==['Kąty Wrocławskie'],r)
        await pg.evaluate("()=>{$('histbox').style.display='none';localStorage.setItem('hist',JSON.stringify({a:1}))}")
        r=await pg.evaluate("()=>{try{$('hist').click()}catch(e){}return {h:typeof histGet==='function'?histGet().length:-1,txt:$('histbox').textContent}}")
        t('historia zapisana nie jako lista – pusta lista, okno działa',r['h']==0 and 'Brak zapisanych' in r['txt'],r)
        await pg.evaluate("()=>{$('histbox').style.display='none';window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{window.voiceCmd('gdzie jest moje auto')}");await pg.wait_for_timeout(700)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('parkowanie bez współrzędnych – „Brak zapisanego miejsca parkowania…”',len(sp)==1 and sp[0].startswith('Brak zapisanego miejsca parkowania'),sp)
        await pg.wait_for_timeout(300)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
