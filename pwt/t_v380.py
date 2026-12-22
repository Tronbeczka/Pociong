# Wersja 380: wyszukiwanie z klawiatury – Enter w planerze i wyszukiwarce (także zanim przyszły podpowiedzi), strzałki po podpowiedziach,
# wiersze list z rolą przycisku i Tab, enterkeyhint="search"
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v380.html');VER=os.environ.get('VER','wersja 380')
FAV=[{'title':'Galeria Dominikańska','lat':51.108,'lon':17.04,'label':'Galeria Dominikańska'}]
GEO="""()=>{window.__gq=[];geocode=async q=>{window.__gq.push(q);await new Promise(r=>setTimeout(r,120));
  return [{title:q+' 1',sub:'Wrocław',label:q+' 1, Wrocław',lat:51.11,lon:17.03},{title:q+' 2',sub:'Wrocław',label:q+' 2, Wrocław',lat:51.10,lon:17.05}]}}"""
S="()=>({foc:document.activeElement&&(document.activeElement.id||document.activeElement.textContent.slice(0,30)),sug:[...$('sug').children].map(d=>(d.getAttribute('role')||'-')+'|'+d.tabIndex+'|'+d.textContent.slice(0,20)),to:F.to.pt&&F.to.pt.label,via:F.via.pt&&F.via.pt.label,gq:window.__gq.slice()})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','favs':json.dumps(FAV)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate(GEO)
        ek=await pg.evaluate("()=>['from','via','via2','via3','to','srchIn'].map(i=>$(i).getAttribute('enterkeyhint'))")
        t('pola wyszukiwania: klawisz „Szukaj” na klawiaturze telefonu',ek==['search']*6,ek)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.click('#to');await pg.keyboard.type('Rynek',delay=20);await pg.wait_for_timeout(800)
        r=await pg.evaluate(S)
        t('podpowiedzi z rolą przycisku i w kolejności Tab',r['sug']==['button|0|Rynek 1Wrocław','button|0|Rynek 2Wrocław'],r)
        await pg.keyboard.press('ArrowDown');r1=await pg.evaluate(S)
        await pg.keyboard.press('ArrowDown');r2=await pg.evaluate(S)
        await pg.keyboard.press('ArrowDown');r3=await pg.evaluate(S)
        await pg.keyboard.press('ArrowUp');r4=await pg.evaluate(S)
        await pg.keyboard.press('ArrowUp');r5=await pg.evaluate(S)
        t('strzałki: pole → 1. → 2. (dalej zostaje) → 1. → z powrotem do pola',[r1['foc'],r2['foc'],r3['foc'],r4['foc'],r5['foc']]==['Rynek 1Wrocław','Rynek 2Wrocław','Rynek 2Wrocław','Rynek 1Wrocław','to'],[r1['foc'],r2['foc'],r3['foc'],r4['foc'],r5['foc']])
        await pg.keyboard.press('Enter');await pg.wait_for_timeout(200)
        r=await pg.evaluate(S)
        t('Enter w polu celu – pierwsza podpowiedź wybrana, lista znika',r['to']=='Rynek 1, Wrocław' and r['sug']==[] and await pg.evaluate("()=>$('to').value")=='Rynek 1, Wrocław',r)
        t('na ekranie dotykowym klawiatura się chowa (pole bez fokusu)',r['foc']!='to',r['foc'])
        # Enter zanim przyszły podpowiedzi (krócej niż 350 ms od wpisania)
        await pg.evaluate("()=>{window.__gq.length=0}")
        await pg.click('#via');await pg.keyboard.type('Sky',delay=10);await pg.keyboard.press('Enter')
        for _ in range(20):
            r=await pg.evaluate(S)
            if r['via']:break
            await pg.wait_for_timeout(100)
        await pg.wait_for_timeout(600);r=await pg.evaluate(S)
        t('Enter od razu po wpisaniu – szuka od razu (raz) i bierze pierwszy wynik',r['via']=='Sky 1, Wrocław' and r['gq']==['Sky'] and r['sug']==[],r)
        # Enter w polu z już wybranym miejscem – nic nie zmienia
        await pg.click('#via');await pg.keyboard.press('Enter');await pg.wait_for_timeout(500)
        r=await pg.evaluate(S)
        t('Enter przy już wybranym miejscu – bez nowego szukania',r['via']=='Sky 1, Wrocław' and r['gq']==['Sky'],r)
        # podpowiedź wybrana spacją z klawiatury
        await pg.click('#from');await pg.keyboard.type('Legnicka',delay=10);await pg.wait_for_timeout(800)
        await pg.keyboard.press('ArrowDown');await pg.keyboard.press('ArrowDown');await pg.keyboard.press(' ');await pg.wait_for_timeout(300)
        fr=await pg.evaluate("()=>F.from.pt&&F.from.pt.label")
        t('spacja na podpowiedzi – wybrana (druga)',fr=='Legnicka 2, Wrocław',fr)
        await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(300)
        # wyszukiwarka miejsc: Enter od razu po wpisaniu
        await pg.evaluate("()=>{window.__pp=[];const o=placePick;placePick=function(it){window.__pp.push(it.label);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        fv=await pg.evaluate("()=>[...$('srchFavs').querySelectorAll('span')].map(x=>(x.getAttribute('role')||'-')+'|'+x.tabIndex)")
        t('ulubione w wyszukiwarce – rola przycisku i Tab',fv==['button|0'],fv)
        await pg.keyboard.type('Oława',delay=10);await pg.keyboard.press('Enter');await pg.wait_for_timeout(700)
        pp=await pg.evaluate("()=>({pp:window.__pp,box:$('srchBox').style.display})")
        t('wyszukiwarka: Enter od razu – pierwszy wynik, okno zamknięte',pp['pp']==['Oława 1, Wrocław'] and pp['box']=='none',pp)
        # ulubione z klawiatury (Enter na wierszu)
        await pg.evaluate("()=>{try{$('brwBack').click()}catch(e){}}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{$('srchfab').click()}");await pg.wait_for_timeout(300)
        await pg.focus('#srchFavs span[role=button]');await pg.keyboard.press('Enter');await pg.wait_for_timeout(500)
        pp=await pg.evaluate("()=>window.__pp")
        t('ulubione: Enter na wierszu – wybrane',pp[-1:]==['Galeria Dominikańska'],pp)
        # „Po drodze”: wiersz listy dostaje rolę przycisku
        ar=await pg.evaluate("""async()=>{const L=document.createElement('div');L.className='ls';const r=document.createElement('div'),x=document.createElement('div');x.className='t';x.textContent='Stacja';x.onclick=()=>{window.__al=1};r.append(x);L.append(r);$('srchAlong').append(L);
          await new Promise(q=>setTimeout(q,50));const v=x.getAttribute('role')+'|'+x.tabIndex;x.focus();x.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}));L.remove();return v+'|'+window.__al}""")
        t('„Po drodze”: wiersz z rolą przycisku, Enter go wybiera',ar=='button|0|1',ar)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
