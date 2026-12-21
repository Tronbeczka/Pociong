# Wersja 294: fotoradar i odcinkowy pomiar – ograniczenie prędkości w zapowiedzi, gdy jest w danych
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v294.html');VER=os.environ.get('VER','wersja 294')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("""()=>{oppRels.set('r294',{id:'r294',ms:100,from:[{lat:51.2,lon:17.2}],to:[{lat:51.25,lon:17.25}]});
          const o=[camLim({ms:'50'}),camLim({ms:'PL:urban'}),camLim({ms:''}),camLim({ms:'200'}),camLim({avg:true,ms:'',lat:51.2001,lon:17.2001}),camLim({avg:true,ms:'',lat:51.3,lon:17.3})];
          oppRels.delete('r294');return o}""")
        t('ograniczenie: „50”, „PL:urban” → 50; brak / 200 → brak; odcinek – z relacji (100)',r==[50,50,None,None,100,None],r)
        r=await pg.evaluate("()=>[camSay(false,300,50),camSay(true,500,100),camSay(false,300,null)]")
        t('zapowiedź: „Za 300 metrów fotoradar. Ograniczenie do 50 kilometrów na godzinę.” / odcinek / bez danych jak dotąd',
          r==[['Za 300 metrów fotoradar. Ograniczenie do 50 kilometrów na godzinę.','Fotoradar, limit 50'],
              ['Za 500 metrów odcinkowy pomiar prędkości. Ograniczenie do 100 kilometrów na godzinę na całym odcinku.','Odcinkowy pomiar, limit 100'],
              ['Za 300 metrów fotoradar. Proszę zachować dozwoloną prędkość.','Fotoradar']],r)
        sp=await pg.evaluate("()=>plSpeech('Za 300 metrów fotoradar. Ograniczenie do 70 kilometrów na godzinę.')")
        t('syntezator: „…Ograniczenie do siedemdziesięciu kilometrów na godzinę.”',sp=='Za 300 metrów fotoradar. Ograniczenie do siedemdziesięciu kilometrów na godzinę.',sp)
        # jazda w stronę fotoradaru (bez trasy)
        await goto(pg,51.1079,17.0385,hd=0,speed=15,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        r=await pg.evaluate("""()=>{$('camShow').checked=true;const la=51.1079+300/111195;cams=[{id:'c294',lat:la,lon:17.0385,dir:null,ms:'70',avg:false,role:''}];
          camTick({lat:51.1079,lon:17.0385,speed:15,heading:0});return window.__sp.slice()}""")
        t('w drodze: „Za 300 metrów fotoradar. Ograniczenie do 70 kilometrów na godzinę.”',r==['Za 300 metrów fotoradar. Ograniczenie do 70 kilometrów na godzinę.'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
