# Wersja 534: nazwy pociągów i kierunków na tablicy przejazdu i tablicy pociągu oraz nazwy głosów – jako tekst (bez wstawiania znaczników
# z danych zewnętrznych): „<b>”, „<img onerror>” i „&” widać dosłownie, nie powstają elementy, kod z danych się nie wykonuje
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v534.html');VER=os.environ.get('VER','wersja 534')
N1='IC <b>1</b> → Kraków & <img src=x onerror="window.__x=1">'
N2='TLK <i>2</i> → Opole & <img src=x onerror="window.__x=2">'
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate("()=>typeof hEsc==='function'?hEsc('a&<>\"'):null")
        t('hEsc – zamiana znaków',r=='a&amp;&lt;&gt;&quot;',r)
        await pg.evaluate("(n)=>{xDepartures=(c,k)=>[{t:nowT()+900,late:0,name:n,live:false,along:null,sp:null}];showBoard({id:'tst1',lat:51.109,lon:17.04,br:'yes'})}",N1)
        await pg.wait_for_timeout(400)
        r=await pg.evaluate("()=>{const B=$('xBoard');const xn=[...B.querySelectorAll('.xn')].map(x=>x.textContent);return {img:B.querySelectorAll('img').length,b:B.querySelectorAll('.xn b').length,xn,vis:B.style.display}}")
        t('tablica przejazdu – nazwa pociągu dosłownie, bez elementów z danych',r['vis']=='block' and r['img']==0 and r['b']==0 and any('IC <b>1</b>' in x and 'Kraków & <img' in x for x in r['xn']),r)
        await pg.evaluate("()=>{$('xBoard').style.display='none'}")
        await pg.evaluate("(n)=>{showTrainBoard({id:n,lat:51.1,lon:17.03,speed:null,late:null})}",N2)
        await pg.wait_for_timeout(400)
        r=await pg.evaluate("()=>{const B=$('xBoard');return {img:B.querySelectorAll('img').length,i:B.querySelectorAll('h3 i:not(.xh)').length,h:(B.querySelector('h3 span')||{}).textContent,xs:(B.querySelector('.xs')||{}).textContent}}")
        t('tablica pociągu – nazwa i kierunek dosłownie',r['img']==0 and r['i']==0 and r['h']=='TLK <i>2</i>' and (r['xs'] or '').startswith('→ Opole & <img'),r)
        await pg.evaluate("()=>{$('xBoard').style.display='none'}")
        await pg.evaluate("()=>{speechSynthesis.getVoices=()=>[{name:'<i>Zosia</i> & \"x\"',lang:'pl-PL'}];fillVoices()}")
        r=await pg.evaluate("()=>{const s=$('vsel');const o=s.options[1];return {n:s.options.length,tx:o&&o.textContent,v:o&&o.value,i:s.querySelectorAll('i').length}}")
        t('lista głosów – nazwa głosu dosłownie',r['n']==2 and r['tx']=='<i>Zosia</i> & "x"' and r['v']=='<i>Zosia</i> & "x"' and r['i']==0,r)
        await pg.wait_for_timeout(300)
        x=await pg.evaluate("()=>window.__x")
        t('kod z danych się nie wykonał',x is None,x)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
