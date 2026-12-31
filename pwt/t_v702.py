# Wersja 702: ramka „Przepisy za granicą” – alkohol (Czechy, Słowacja, Węgry 0,0 ‰; Austria, Niemcy 0,5 ‰; Litwa 0,4 ‰) i różnica czasu (tylko Litwa:
# „Czas: o godzinę później niż w Polsce.”), latem (ramka zwinięta – po dotknięciu widać) i zimą; kolejność wierszy: limity, fotoradary, alkohol, opony, czas
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v702.html');VER=os.environ.get('VER','wersja 702')
OUT='/tmp/shots/v702';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v698.py').read();i=src.index('async def main');P={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v698.html');VER=os.environ.get('VER','wersja 698')","APP=None;VER=os.environ.get('VER','wersja 702')"),'t698','exec'),P)
M=P['M'];Y=P['Y']
CASES=[('Racibórz → Wiedeń, 15 lipca',(50.09,18.22),(48.21,16.37),f'{Y}-07-15T10:00',['CZ','AT'],[]),
       ('Szczecin → Berlin, 15 lipca',(53.43,14.55),(52.52,13.40),f'{Y}-07-15T10:00',['DE'],[]),
       ('Kraków → Budapeszt, 15 lipca',(50.06,19.94),(47.50,19.04),f'{Y}-07-15T10:00',['SK','HU'],[]),
       ('Suwałki → Kowno, 15 lipca',(54.10,22.93),(54.90,23.90),f'{Y}-07-15T10:00',['LT'],[]),
       ('Suwałki → Kowno, 15 stycznia',(54.10,22.93),(54.90,23.90),f'{Y}-01-15T10:00',['LT'],['LT'])]
ZC="()=>[...$('zginfo').querySelectorAll('.zgC')].map(c=>[...c.children].map(x=>x.textContent))"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=50.09,lon=18.22,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',M['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        first=True
        for nm,a,bb,dep,ks,ws in CASES:
            M['SC'].update(a=a,b=bb,st=[('',False)])
            ok=await P['plan'](pg,a,bb,dep)
            await pg.wait_for_timeout(300)
            C=await pg.evaluate(ZC);want=P['want'](ks,ws)
            if first and C!=want:
                t(f'{nm}: alkohol w ramce',False,(ok,C));await b.close();t.end();return
            first=False
            al=[x for c in C for x in c if x.startswith('Alkohol:')];tz=[x for c in C for x in c if x.startswith('Czas:')]
            t(f'{nm}: '+', '.join(P['NM'][k]+' – „'+P['ALC'][k].split(' –')[0].split(' (')[0]+'”' for k in ks)+(' · „Czas: o godzinę później niż w Polsce.”' if 'LT' in ks else ''),ok and C==want and len(al)==len(ks) and len(tz)==(1 if 'LT' in ks else 0),(ok,C))
            if nm.startswith('Suwałki') and ws:
                await pg.evaluate("()=>{const e=$('zginfo');e&&e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{OUT}/litwa_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
