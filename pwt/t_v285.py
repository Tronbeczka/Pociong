# Wersja 285: wjazd łącznikiem – „Skręć lekko w prawo na wjazd” (baner, lista) i „proszę wjechać lekko w prawo na autostradę A4” (głos),
# numer drogi z drogowskazu w bierniku, bez powtórzenia numeru w „kierunek …”, bez numeru – „proszę skręcić … na wjazd”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v285.html');VER=os.environ.get('VER','wersja 285')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("""()=>{const S=(mod,dest,ref)=>({type:'on ramp',mod,name:'',ref:ref||'',dest:dest||''}),o={};
          const C={a4:S('slight right','A4, 5: Jędrzychowice, Lubawka'),s8:S('right','S8'),dw:S('slight left','347: Oława'),dk:S('','5'),none:S('slight left',''),e40:S('right','E40: Berlin'),ref:S('right','','A8')};
          for(const k in C){const st=C[k],n=navStep(st,true);o[k]={say:navSay(st),dir:navDir(st),txt:n.txt,vb:n.vb}}
          return o}""")
        t('A4 z drogowskazem: „Proszę wjechać lekko w prawo na autostradę A4” + „, kierunek Jędrzychowice”',r['a4']['say']=='Proszę wjechać lekko w prawo na autostradę A4' and r['a4']['dir']==', kierunek Jędrzychowice',r['a4'])
        t('baner: „Skręć lekko w prawo na wjazd · A4 DK5 Jędrzychowice, Lubawka”',r['a4']['vb']=='Skręć lekko w prawo na wjazd' and r['a4']['txt'].startswith('Skręć lekko w prawo na wjazd · A4'),r['a4'])
        t('sam numer S8: „na drogę ekspresową S8” bez „kierunek S8”',r['s8']['say']=='Proszę wjechać w prawo na drogę ekspresową S8' and r['s8']['dir']=='',r['s8'])
        t('wojewódzka: „na drogę wojewódzką numer 347”, kierunek Oława',r['dw']['say']=='Proszę wjechać lekko w lewo na drogę wojewódzką numer 347' and r['dw']['dir']==', kierunek Oława',r['dw'])
        t('krajowa bez strony: „Proszę wjechać na drogę krajową numer 5”',r['dk']['say']=='Proszę wjechać na drogę krajową numer 5' and r['dk']['vb']=='Skręć na wjazd',r['dk'])
        t('bez numeru: „Proszę skręcić lekko w lewo na wjazd”, baner „Skręć lekko w lewo na wjazd”',r['none']['say']=='Proszę skręcić lekko w lewo na wjazd' and r['none']['txt']=='Skręć lekko w lewo na wjazd' and r['none']['dir']=='',r['none'])
        t('trasa europejska (E40) – bez nazwy drogi w zdaniu, kierunek Berlin',r['e40']['say']=='Proszę skręcić w prawo na wjazd' and r['e40']['dir']==', kierunek Berlin',r['e40'])
        t('numer łącznika (ref A8): „na autostradę A8”',r['ref']['say']=='Proszę wjechać w prawo na autostradę A8' and r['ref']['dir']=='',r['ref'])
        t('nigdzie „na zjazd” przy wjeździe',not any('zjazd' in (v['say']+v['txt']) for v in r.values()),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
