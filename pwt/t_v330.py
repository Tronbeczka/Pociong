# Wersja 330: planer – krótsza podpowiedź w polu, gdy długa się nie mieści (320 px: „Start: Twoja lokalizacja”, „Przystanek (opcjonalnie)”),
# na szerszym ekranie (390 px) – pełne podpowiedzi jak dotąd
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v330.html');VER=os.environ.get('VER','wersja 330')
M="""()=>{const cv=document.createElement('canvas').getContext('2d'),L={from:'Start: Twoja lokalizacja (GPS)',via:'Przystanek po drodze (opcjonalnie)',to:'Cel: wpisz ulicę lub adres'},o={};
  for(const id of ['from','via','to']){const e=$(id),cs=getComputedStyle(e);cv.font=cs.fontStyle+' '+cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;
    const room=e.clientWidth-(parseFloat(cs.paddingLeft)||0)-(parseFloat(cs.paddingRight)||0);o[id]={ph:e.placeholder,fits:cv.measureText(e.placeholder).width<=room,longFits:cv.measureText(L[id]).width<=room-2,w:e.clientWidth}}
  return o}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for W,H in ((320,568),(390,844)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            if W==320:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await pg.evaluate("()=>showPlanner()");await pg.wait_for_timeout(600)
            r=await pg.evaluate(M)
            t(f'{W} px: każda podpowiedź mieści się w polu',all(v['fits'] for v in r.values()),r)
            t(f'{W} px: pełna podpowiedź tam, gdzie się mieści, krótsza – gdzie nie',all((v['ph'] in ('Start: Twoja lokalizacja (GPS)','Przystanek po drodze (opcjonalnie)','Cel: wpisz ulicę lub adres'))==v['longFits'] for v in r.values()),r)
            if W==320:t('320 px: „Start: Twoja lokalizacja” i „Przystanek (opcjonalnie)”',r['from']['ph']=='Start: Twoja lokalizacja' and r['via']['ph']=='Przystanek (opcjonalnie)',r)
            else:t('390 px: pełne podpowiedzi',r['from']['ph']=='Start: Twoja lokalizacja (GPS)' and r['via']['ph']=='Przystanek po drodze (opcjonalnie)' and r['to']['ph']=='Cel: wpisz ulicę lub adres',r)
            err=[l for l in logs if 'pageerror' in l]
            t(f'{W} px: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
