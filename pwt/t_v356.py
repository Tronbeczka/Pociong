# Wersja 356: odpowiedź głosem na pytanie w okienku z przyciskami („tak”, „nie”, napis z przycisku); bez okienka – jak dotąd;
# po dotknięciu mikrofonu okienko z pytaniem czeka dłużej
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v356.html');VER=os.environ.get('VER','wersja 356')
async def ask(pg,txt,ms=5000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(250)
    return await pg.evaluate("()=>window.__sp.slice()")
TOAST="""(a)=>{window.__clk=[];evToast(a.t1,a.t2,a.b.map(l=>[l,()=>window.__clk.push(l)]),15000)}"""
VIS="()=>getComputedStyle($('evToast')).display!=='none'"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        Q={'t1':'🚓 Policja za 300 m','t2':'Zgłoszone przez kierowców. Czy nadal tu jest?','b':['Nadal jest','Już nie ma']}
        P={'t1':'🅿️ Jesteś na parkingu','t2':'Zapisać miejsce parkowania?','b':['Zapisz','Nie']}
        S={'t1':'⛽ Stacja paliw po drodze','t2':'Orlen · za 2 km','b':['Dodaj przystanek','Więcej']}
        for box,said,exp,rep in ((Q,'tak','Nadal jest','Dziękuję.'),(Q,'Już nie ma.','Już nie ma','Dziękuję.'),(Q,'nie','Już nie ma','Dziękuję.'),(Q,'nadal jest','Nadal jest','Dziękuję.'),
                                 (P,'zapisz','Zapisz','Dobrze.'),(P,'tak','Zapisz','Dobrze.'),(P,'nie','Nie','Dobrze.'),
                                 (S,'tak','Dodaj przystanek','Dobrze.'),(S,'więcej','Więcej','Dobrze.')):
            await pg.evaluate(TOAST,box);await pg.wait_for_timeout(150)
            sp=await ask(pg,said);clk=await pg.evaluate("()=>window.__clk");v=await pg.evaluate(VIS)
            t(f'„{box["t2"][:28]}…” + „{said}” → „{exp}”, odpowiedź „{rep}”, okienko znika',clk==[exp] and sp==[rep] and not v,(clk,sp,v))
        await pg.evaluate(TOAST,S);await pg.wait_for_timeout(150)
        sp=await ask(pg,'nie');clk=await pg.evaluate("()=>window.__clk");v=await pg.evaluate(VIS)
        t('propozycja bez przycisku „Nie” + „nie” → okienko znika bez działania, „Dobrze.”',clk==[] and sp==['Dobrze.'] and not v,(clk,sp,v))
        await pg.evaluate(TOAST,Q);await pg.wait_for_timeout(150)
        sp=await ask(pg,'gdzie jestem');clk=await pg.evaluate("()=>window.__clk")
        t('przy okienku inne polecenie działa jak dotąd (bez klikania przycisku)',clk==[] and len(sp)>=1 and 'Dziękuję' not in sp[0],(clk,sp))
        await pg.evaluate("()=>{$('evToast').style.display='none'}")
        sp=await ask(pg,'tak')
        t('„tak” bez okienka – jak dotąd („Nie rozumiem…”)',len(sp)==1 and sp[0].startswith('Nie rozumiem'),sp)
        # mikrofon przedłuża czas okienka z pytaniem
        await pg.evaluate("()=>{window.__clk=[];evToast('🅿️ Jesteś na parkingu','Zapisać miejsce parkowania?',[['Zapisz',()=>{}],['Nie',()=>{}]],2000)}")
        await pg.evaluate("()=>{window.SpeechRecognition=window.webkitSpeechRecognition=function(){this.start=()=>{};this.stop=()=>{};this.abort=()=>{}}}")
        await pg.evaluate("()=>{try{$('mic').click()}catch(e){}}");await pg.wait_for_timeout(3000)
        v=await pg.evaluate(VIS)
        t('dotknięcie mikrofonu przy okienku z pytaniem – okienko czeka na odpowiedź (dłużej niż jego 2 s)',v,v)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
