# Wersja 387: własne miejsca w podpowiedziach – od razu (przed wynikami z internetu) dom, praca, ulubione, ostatnie cele; potem wyniki bez
# powtórzeń; bez internetu własne miejsca zostają; w wyszukiwarce to samo
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v387.html');VER=os.environ.get('VER','wersja 387')
FAV=[{'title':'Działka','lat':51.05,'lon':16.95,'label':'Działka'},{'title':'Dom babci','lat':51.08,'lon':17.1,'label':'Dom babci'}]
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':{'label':'Legnicka 10, Wrocław','lat':51.115,'lon':17.0},
    'recent':[{'label':'Sky Tower, Powstańców Śląskich 95, Wrocław','lat':51.0945,'lon':17.019},{'label':'Rynek 1, Wrocław','lat':51.11,'lon':17.032}]}
GEO="""()=>{window.__gq=[];window.__off=false;geocode=async q=>{window.__gq.push(q);await new Promise(r=>setTimeout(r,300));if(window.__off)throw new Error('Failed to fetch');
  return [{title:q+' 1',sub:'Wrocław',label:q+' 1, Wrocław',lat:51.2,lon:17.2},{title:'Sky Tower',sub:'Wrocław',label:'Sky Tower, Wrocław',lat:51.0946,lon:17.0191}]}}"""
SUG="()=>[...$('sug').children].map(d=>[d.querySelector('b')?d.querySelector('b').textContent:d.textContent,(d.querySelector('small')||{}).textContent||'',d.className])"
SSUG="()=>[...$('srchSug').children].map(d=>[d.querySelector('b')?d.querySelector('b').textContent:d.textContent,(d.querySelector('small')||{}).textContent||'',d.className])"
async def typ(pg,sel,txt):
    await pg.click(sel);await pg.keyboard.press('Control+A');await pg.keyboard.press('Backspace');await pg.keyboard.type(txt,delay=5)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps(PL)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate(GEO)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await typ(pg,'#to','dzia');await pg.wait_for_timeout(60)
        r=await pg.evaluate(SUG)
        t('„dzia” – od razu (przed internetem) ulubione „Działka”',r==[['Działka','Ulubione','lk-fav']],r)
        await pg.wait_for_timeout(800);r=await pg.evaluate(SUG)
        t('… potem pod nim wyniki wyszukiwania',r[:1]==[['Działka','Ulubione','lk-fav']] and r[1][0]=='dzia 1' and len(r)==3,r)
        await typ(pg,'#to','sky');await pg.wait_for_timeout(900);r=await pg.evaluate(SUG)
        t('„sky” – ostatni cel pierwszy, ten sam punkt z wyszukiwania bez powtórzenia',r==[['Sky Tower','Ostatni cel · Powstańców Śląskich 95, Wrocław','lk-rec'],['sky 1','Wrocław','']],r)
        await typ(pg,'#to','dom');await pg.wait_for_timeout(60);r=await pg.evaluate(SUG)
        t('„dom” – Dom (adres) i ulubione „Dom babci”',r==[['Dom','Kasztanowa 5, Wrocław','lk-home'],['Dom babci','Ulubione','lk-fav']],r)
        ic=await pg.evaluate("()=>{const d=$('sug').children;return [getComputedStyle(d[0],'::before').webkitMaskImage.includes('svg'),getComputedStyle(d[1],'::before').backgroundColor]}")
        t('ikony: dom (maska), gwiazdka w kolorze',ic[0] and ic[1]=='rgb(242, 166, 0)',ic)
        await pg.keyboard.press('Enter');await pg.wait_for_timeout(200)
        to=await pg.evaluate("()=>F.to.pt&&[F.to.pt.label,F.to.pt.lat]")
        t('Enter – pierwsze własne miejsce (Dom)',to==['Kasztanowa 5, Wrocław',51.12],to)
        await pg.evaluate("()=>{window.__off=true}")
        await typ(pg,'#via','prac');await pg.wait_for_timeout(900)
        r=await pg.evaluate(SUG);inf=await pg.evaluate("()=>$('rinfo').textContent")
        t('bez internetu – własne miejsca zostają („Praca”), informacja o braku podpowiedzi',r==[['Praca','Legnicka 10, Wrocław','lk-work']] and inf.startswith('Podpowiedzi niedostępne'),(r,inf))
        await pg.evaluate("()=>{window.__off=false;$('pickx').click()}");await pg.wait_for_timeout(300)
        # wyszukiwarka
        await pg.evaluate("()=>{window.__pp=[];const o=placePick;placePick=function(it){window.__pp.push(it.label);return o.apply(this,arguments)}}")
        await pg.click('#srchfab');await pg.wait_for_timeout(300)
        await pg.keyboard.type('ryn',delay=5);await pg.wait_for_timeout(60);r0=await pg.evaluate(SSUG)
        await pg.wait_for_timeout(800);r=await pg.evaluate(SSUG)
        t('wyszukiwarka: „ryn” – od razu ostatni cel „Rynek 1”, potem wyniki',r0==[['Rynek 1','Ostatni cel · Wrocław','lk-rec']] and r[0]==['Rynek 1','Ostatni cel · Wrocław','lk-rec'] and r[1][0]=='ryn 1',(r0,r))
        bg=await pg.evaluate("()=>getComputedStyle($('srchSug').children[0],'::before').backgroundImage.includes('svg')")
        t('… z ikoną zegara',bg)
        await pg.click('#srchSug>div:first-child');await pg.wait_for_timeout(600)
        pp=await pg.evaluate("()=>window.__pp")
        t('dotknięcie – wybrany ostatni cel',pp==['Rynek 1, Wrocław'],pp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
