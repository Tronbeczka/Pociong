# Wersja 427: ulubione miejsca – własna nazwa (ołówek na liście ulubionych w wyszukiwarce); nowa nazwa na liście, w podpowiedziach planera
# i w poleceniach głosowych; „Anuluj”, pusta nazwa – bez zmian; najwyżej 40 znaków; Enter zapisuje
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v427.html');VER=os.environ.get('VER','wersja 427')
FAV=[{'title':'Kasztanowa 5','sub':'','label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},{'title':'Rynek','sub':'','label':'Rynek, Oława','lat':50.94,'lon':17.29}]
GEO="""()=>{window.__gq=[];geocode=async q=>{window.__gq.push(q);await new Promise(r=>setTimeout(r,200));return []}}"""
ROWS="()=>[...$('srchFavs').querySelectorAll(':scope>div')].map(d=>[d.querySelector('span').textContent,(d.querySelector('button.fe')||{getAttribute:()=>null}).getAttribute('aria-label')])"
async def say(pg,txt,wait=800):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def edit(pg,i,val,how='ok'):
    await pg.evaluate("(i)=>$('srchFavs').querySelectorAll('button.fe')[i].click()",i);await pg.wait_for_timeout(250)
    st=await pg.evaluate("()=>({open:$('dlg').classList.contains('open'),v:$('dlgIn').value,p:$('dlgP').textContent,top:(()=>{const r=$('dlgOk').getBoundingClientRect(),e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return !!e&&(e===$('dlgOk')||$('dlgOk').contains(e))})(),f:document.activeElement===$('dlgIn')})")
    await pg.fill('#dlgIn',val)
    if how=='ok':await pg.click('#dlgOk')
    elif how=='enter':await pg.press('#dlgIn','Enter')
    else:await pg.click('#dlgNo')
    await pg.wait_for_timeout(300)
    return st
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await pg.evaluate(GEO)
        await pg.click('#srchfab');await pg.wait_for_timeout(400)
        r=await pg.evaluate(ROWS)
        t('lista ulubionych: przy każdym miejscu ołówek „Zmień nazwę: …”',r==[['Kasztanowa 5','Zmień nazwę: Kasztanowa 5'],['Rynek','Zmień nazwę: Rynek']],r)
        st=await edit(pg,0,'Siłownia')
        fv=await pg.evaluate("()=>[favs[0].title,JSON.parse(localStorage.getItem('favs'))[0].title,favs[0].label]");r=await pg.evaluate(ROWS)
        ae=await pg.evaluate("()=>document.activeElement&&document.activeElement.getAttribute('aria-label')")
        toast=await pg.evaluate("()=>getComputedStyle($('evToast')).display!=='none'?$('evToast').textContent:''")
        t('ołówek – okno z nazwą i adresem, nad wyszukiwarką; zapis nowej nazwy (lista, pamięć), adres bez zmian',st['open'] and st['v']=='Kasztanowa 5' and st['p']=='Kasztanowa 5, Wrocław' and st['top'] and st['f']
          and fv==['Siłownia','Siłownia','Kasztanowa 5, Wrocław'] and r[0]==['Siłownia','Zmień nazwę: Siłownia'],(st,fv,r))
        t('potwierdzenie i fokus z powrotem na ołówku tego miejsca','Zmieniono nazwę miejsca' in toast and 'Siłownia' in toast and ae=='Zmień nazwę: Siłownia',(toast,ae))
        await edit(pg,1,'Działka','no');r=await pg.evaluate(ROWS)
        t('„Anuluj” – bez zmian',r[1][0]=='Rynek',r)
        await edit(pg,1,'   ');r=await pg.evaluate(ROWS)
        t('pusta nazwa – bez zmian',r[1][0]=='Rynek',r)
        await edit(pg,1,'Bardzo długa nazwa miejsca, która ma ponad czterdzieści znaków','enter');fv=await pg.evaluate("()=>favs[1].title")
        t('Enter zapisuje; najwyżej 40 znaków',fv=='Bardzo długa nazwa miejsca, która ma pon' and len(fv)==40,fv)
        await edit(pg,1,'  Działka   u   mamy ');fv=await pg.evaluate("()=>favs[1].title")
        t('spacje uporządkowane',fv=='Działka u mamy',fv)
        await pg.evaluate("()=>{$('srchX').click()}");await pg.wait_for_timeout(300)
        sp=await say(pg,'jedź do siłowni',1500)
        to=await pg.evaluate("()=>F.to.pt&&[F.to.pt.lat,F.to.pt.lon]")
        t('głos: „jedź do siłowni” – ulubione pod nową nazwą',bool(sp) and sp[0]=='Prowadzę do: Siłownia' and to==[51.12,17.0],(sp,to))
        await pg.evaluate("()=>{try{if(voiceGo.stop)voiceGo.stop()}catch(e){}$('pickx').click()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.click('#to');await pg.keyboard.press('Control+A');await pg.keyboard.press('Backspace');await pg.keyboard.type('dzia',delay=5);await pg.wait_for_timeout(120)
        sg=await pg.evaluate("()=>[...$('sug').children].map(d=>[d.querySelector('b')?d.querySelector('b').textContent:d.textContent,d.className])")
        t('podpowiedzi planera – nowa nazwa („Działka u mamy”)',sg[:1]==[['Działka u mamy','lk-fav']],sg)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
