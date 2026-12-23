# Wersja 271: skróty ikony aplikacji (./?go=dom|praca|szukaj|auto) i wpisy w manifest.webmanifest
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v271.html');VER=os.environ.get('VER','wersja 271')
MAN=os.environ.get('MAN','/tmp/app/m/manifest271.webmanifest');ICD=os.environ.get('ICD','/tmp/ic271')
async def ready(pg):
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
async def main():
    t=T()
    # manifest: poprawny JSON, 4 skróty, każda ikona istnieje i ma 192×192
    j=json.load(open(MAN));sk=j.get('shortcuts',[])
    from PIL import Image
    miss=[i['src'] for s in sk for i in s['icons'] if not os.path.exists(os.path.join(ICD,os.path.basename(i['src']))) or Image.open(os.path.join(ICD,os.path.basename(i['src']))).size!=(192,192)]
    t('manifest: skróty Do domu, Do pracy, Szukaj, Auto (./?go=…), ikony 192×192 „any” i „maskable”',[s['short_name'] for s in sk]==['Do domu','Do pracy','Szukaj','Auto'] and [s['url'] for s in sk]==['./?go=dom','./?go=praca','./?go=szukaj','./?go=auto'] and not miss and j.get('share_target',{}).get('action')=='./',miss)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})   # bez jednorazowej podpowiedzi o znaku przejazdu (zasłaniała sprawdzany komunikat)
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        async def go(g,w=2200):
            await pg.goto(ORIGIN+'?go='+g,wait_until='load');await ready(pg);await pg.wait_for_timeout(w)
        await go('szukaj')
        q=await pg.evaluate("()=>({box:$('srchBox').style.display,s:location.search})")
        t('„Szukaj”: otwarta wyszukiwarka, adres strony bez parametru',q=={'box':'block','s':''},q)
        await go('dom')
        q=await pg.evaluate("()=>({pick:getComputedStyle($('pick')).display,i:$('rinfo').textContent})")
        t('„Do domu” bez zapisanego domu: planer i podpowiedź, jak zapisać',q['pick']!='none' and q['i'].startswith('Adres domu nie jest zapisany'),q)
        await pg.evaluate("()=>{const p=JSON.parse(localStorage.getItem('places')||'{}');p.home={label:'Dom testowy',lat:51.03,lon:16.77};localStorage.setItem('places',JSON.stringify(p));localStorage.setItem('resume',JSON.stringify({t:Date.now(),to:{lat:51.2,lon:17.2,label:'Inny cel'},via:[]}))}")
        await go('dom',1500)
        ok=False
        for _ in range(40):
            q=await pg.evaluate("()=>({to:F.to.el.value,pt:F.to.pt&&[F.to.pt.lat,F.to.pt.lon],r:!!(planRoute.r||route),pick:getComputedStyle($('pick')).display})")
            if q['r']:ok=True;break
            await pg.wait_for_timeout(500)
        t('„Do domu”: planer z trasą do zapisanego domu',ok and q['to']=='Dom testowy' and q['pt']==[51.03,16.77] and q['pick']!='none',q)
        seen=set()
        for _ in range(9):
            await pg.wait_for_timeout(1000)
            x=await pg.evaluate("()=>$('evToast').style.display==='block'?$('evT1').textContent:null")
            if x:seen.add(x)
        t('ze skrótu: bez pytania „Wznowić trasę?”','Wznowić trasę?' not in seen,seen)
        await pg.evaluate("()=>{localStorage.removeItem('park');localStorage.removeItem('resume')}")
        await go('auto',1300)
        seen=set()
        for _ in range(8):
            x=await pg.evaluate("()=>$('evToast').style.display==='block'?$('evT1').textContent:null")
            if x:seen.add(x)
            if x=='Brak zapisanego parkowania':break
            await pg.wait_for_timeout(250)
        t('„Auto” bez zapisanego parkowania: komunikat','Brak zapisanego parkowania' in seen,seen)   # (bywa też jednorazowa podpowiedź o znaku przejazdu)
        await pg.evaluate("()=>localStorage.setItem('park',JSON.stringify({lat:51.1001,lon:17.0301,t:Date.now()}))")
        await go('auto')
        q=await pg.evaluate("()=>({b:!!window.browse,it:window.browseIt&&[window.browseIt.title,window.browseIt.lat,window.browseIt.lon]})")
        t('„Auto”: podgląd zaparkowanego auta',q=={'b':True,'it':['Zaparkowane auto',51.1001,17.0301]},q)
        await b.close()
    t.end()
asyncio.run(main())
