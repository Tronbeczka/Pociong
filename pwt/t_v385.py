# Wersja 385: wyszukiwarka – „Ostatnie cele” (do 5, bez ulubionych), ✕ z „Cofnij”, dotknięcie – podgląd miejsca; ulubione i ostatnie chowają się
# przy wynikach; okno wyszukiwarki przewija się w poziomie; zaparkowane auto z ikoną „P”
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v385.html');VER=os.environ.get('VER','wersja 385')
FAV=[{'title':'Galeria Dominikańska','lat':51.108,'lon':17.04,'label':'Galeria Dominikańska'}]
REC=[{'label':'Rynek 1, Wrocław','lat':51.1100,'lon':17.0320},{'label':'Galeria Dominikańska','lat':51.1081,'lon':17.0401},
     {'label':'Sky Tower, Powstańców Śląskich 95, Wrocław','lat':51.0945,'lon':17.0190},{'label':'Dworzec Główny, Wrocław','lat':51.0980,'lon':17.0360},
     {'label':'Hala Stulecia','lat':51.1070,'lon':17.0770},{'label':'Zoo, Wróblewskiego 1, Wrocław','lat':51.1040,'lon':17.0740},
     {'label':'Port Lotniczy, Wrocław','lat':51.1030,'lon':16.8850}]
REC_UI="""()=>{const b=$('srchRec');return {h:(b.querySelector('b.h')||{}).textContent||'',rows:[...b.querySelectorAll(':scope>div>span')].map(s=>[s.querySelector('b').textContent,(s.querySelector('small')||{}).textContent||'',s.getAttribute('role'),s.tabIndex]),
  ls:JSON.parse(localStorage.getItem('places')||'{}').recent.map(x=>x.label),toast:getComputedStyle($('evToast')).display!=='none'?[$('evT1').textContent,$('evT2').textContent,[...$('evB').children].map(x=>x.textContent)]:null,
  al:[...b.querySelectorAll(':scope>div>button')].map(x=>x.getAttribute('aria-label'))}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps({'home':None,'work':None,'recent':REC})})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.click('#srchfab');await pg.wait_for_timeout(400)
        r=await pg.evaluate(REC_UI)
        t('„Ostatnie cele”: 5 ostatnich bez miejsca z ulubionych, nazwa i miejscowość osobno',r['h']=='Ostatnie cele' and [x[0] for x in r['rows']]==['Rynek 1','Sky Tower','Dworzec Główny','Hala Stulecia','Zoo'] and r['rows'][1][1]=='Powstańców Śląskich 95, Wrocław' and r['rows'][3][1]=='',r)
        t('wiersze z rolą przycisku i Tab, ✕ z opisem',all(x[2]=='button' and x[3]==0 for x in r['rows']) and r['al'][0]=='Usuń z ostatnich: Rynek 1',r)
        await pg.click('#srchRec>div:nth-of-type(2)>button');await pg.wait_for_timeout(300)
        r=await pg.evaluate(REC_UI)
        t('✕ przy „Sky Tower” – znika z listy i z pamięci, okienko z „Cofnij”',[x[0] for x in r['rows']]==['Rynek 1','Dworzec Główny','Hala Stulecia','Zoo','Port Lotniczy'] and 'Sky Tower, Powstańców Śląskich 95, Wrocław' not in r['ls'] and r['toast']==['Usunięto z ostatnich','Sky Tower',['Cofnij']],r)
        await pg.evaluate("()=>{$('evB').querySelector('button').click()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(REC_UI)
        t('„Cofnij” – wraca na to samo miejsce',r['ls']==[x['label'] for x in REC] and [x[0] for x in r['rows']][:2]==['Rynek 1','Sky Tower'],r)
        # wyniki wyszukiwania chowają ulubione i ostatnie
        await pg.evaluate("()=>{geocode=async q=>[{title:q+' 1',sub:'Wrocław',label:q+' 1, Wrocław',lat:51.11,lon:17.03}]}")
        await pg.type('#srchIn','Legnicka',delay=10);await pg.wait_for_timeout(700)
        d=await pg.evaluate("()=>[getComputedStyle($('srchFavs')).display,getComputedStyle($('srchRec')).display,$('srchSug').children.length]")
        t('przy wynikach wyszukiwania ulubione i ostatnie schowane',d==['none','none',1],d)
        await pg.fill('#srchIn','');await pg.evaluate("()=>$('srchIn').dispatchEvent(new Event('input'))");await pg.wait_for_timeout(300)
        d=await pg.evaluate("()=>[getComputedStyle($('srchFavs')).display,getComputedStyle($('srchRec')).display]")
        t('… po wyczyszczeniu pola znów widać',d[0]!='none' and d[1]!='none',d)
        # dotknięcie – podgląd miejsca (bez trasy)
        await pg.click('#srchRec>div:nth-of-type(3)>span');await pg.wait_for_timeout(900)
        r=await pg.evaluate("()=>({box:$('srchBox').style.display,br:!!window.browse,it:window.browseIt&&[window.browseIt.title,window.browseIt.label]})")
        t('dotknięcie „Dworzec Główny” – podgląd miejsca',r['box']=='none' and r['br'] and r['it']==['Dworzec Główny','Dworzec Główny, Wrocław'],r)
        await pg.evaluate("()=>$('brwBack').click()");await pg.wait_for_timeout(600)
        # zaparkowane auto – ikona „P” zamiast znaku
        await pg.evaluate("()=>{localStorage.setItem('park',JSON.stringify({lat:51.1,lon:17.03,t:Date.now()}))}")
        await pg.click('#srchfab');await pg.wait_for_timeout(400)
        pk=await pg.evaluate("()=>{const s=$('srchFavs').querySelector('span');const bg=getComputedStyle(s,'::before').backgroundImage;return [s.className,s.textContent.slice(0,19),bg.includes('svg')]}")
        t('zaparkowane auto: wiersz z ikoną „P”, tekst bez znaku 🅿️',pk==['pkCar','Zaparkowane auto · ',True],pk)
        await pg.evaluate("()=>$('srchX').click()")
        # w poziomie okno przewija się (dużo ulubionych i ostatnich)
        await pg.evaluate("()=>{favs=[];for(let i=0;i<6;i++)favs.push({title:'Ulubione '+i,lat:51+i/100,lon:16.5+i/100,label:'Ulubione '+i})}")
        await pg.set_viewport_size({'width':844,'height':390});await pg.wait_for_timeout(500)
        await pg.click('#srchfab');await pg.wait_for_timeout(500)
        d=await pg.evaluate("()=>{const B=$('srchBox'),r=B.getBoundingClientRect();return {bot:Math.round(r.bottom),vh:innerHeight,sh:B.scrollHeight,ch:B.clientHeight,ov:getComputedStyle(B).overflowY}}")
        t('w poziomie okno wyszukiwarki mieści się w ekranie i przewija',d['bot']<=d['vh'] and d['sh']>d['ch'] and d['ov']=='auto',d)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
