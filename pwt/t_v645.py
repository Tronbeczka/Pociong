# Wersja 645: ekran startowy – od 27 grudnia do 6 stycznia „Szczęśliwego Nowego Roku! 🥂” (konfetti wśród płatków), wcześniej w grudniu
# „Wesołych Świąt! 🎄”, po 6 stycznia – bez życzeń; data z zegara przeglądarki (ustawiona w teście)
import asyncio,sys,os,json,datetime
from zoneinfo import ZoneInfo
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v645.html');VER=os.environ.get('VER','wersja 645')
CAP="addEventListener('DOMContentLoaded',()=>{const g=document.querySelector('#splash .sg');window.__sg=g?g.textContent:null;window.__sx=[...new Set([...document.querySelectorAll('#splash .sx span')].map(x=>x.textContent))]})"
async def splash(p,y,m,d):
    H.APP=APP
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='pl-PL',timezone_id='Europe/Warsaw',service_workers='block',geolocation={'latitude':51.1079,'longitude':17.0385},permissions=['geolocation'])
    await ctx.route('**/*',H.handler)
    await ctx.add_init_script("(()=>{try{localStorage.setItem('intro1','1');localStorage.setItem('seenVer','9999')}catch(e){}})()")
    await ctx.add_init_script(CAP)
    await ctx.clock.set_fixed_time(datetime.datetime(y,m,d,12,0,tzinfo=ZoneInfo('Europe/Warsaw')))
    pg=await ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    await pg.goto(ORIGIN,wait_until='domcontentloaded');await pg.wait_for_timeout(600)
    r=await pg.evaluate("()=>({sg:window.__sg,sx:window.__sx,v:(document.getElementById('ver')||{}).textContent,ny:typeof seasonNY==='function'?[[2026,11,26],[2026,11,27],[2027,0,1],[2027,0,6],[2027,0,7]].map(a=>seasonNY(new Date(a[0],a[1],a[2],12))):null})")
    await b.close()
    return r,errs
async def main():
    t=T()
    async with async_playwright() as p:
        r,e=await splash(p,2026,12,28)
        t('wersja',r['v']==VER,r['v'])
        t('okres noworoczny: 27.12–6.01 (26.12 i 7.01 – nie)',r['ny']==[False,True,True,True,False],r['ny'])
        t('28 grudnia: „Szczęśliwego Nowego Roku! 🥂”, konfetti wśród płatków',r['sg']=='Szczęśliwego Nowego Roku! 🥂' and '🎉' in r['sx'] and '🎄' not in r['sx'],r)
        r2,e2=await splash(p,2027,1,6)
        t('6 stycznia: nadal „Szczęśliwego Nowego Roku! 🥂”',r2['sg']=='Szczęśliwego Nowego Roku! 🥂',r2)
        r3,e3=await splash(p,2026,12,20)
        t('20 grudnia: „Wesołych Świąt! 🎄” z choinką',r3['sg']=='Wesołych Świąt! 🎄' and '🎄' in r3['sx'] and '🎉' not in r3['sx'],r3)
        r4,e4=await splash(p,2027,1,10)
        t('10 stycznia: bez życzeń',r4['sg'] is None,r4)
        t('bez błędów strony',not (e+e2+e3+e4),(e+e2+e3+e4)[:3])
    t.end()
asyncio.run(main())
