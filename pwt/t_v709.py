# Wersja 709: ramka „Przepisy za granicą” – wiersz „Strefy w miastach:” (ostatni przy kraju): Niemcy (Umweltplakette), Belgia (rejestracja w LEZ), Holandia,
# Francja (Crit’Air), Dania, Włochy (ZTL); bez niego – Czechy, Austria; ramka na wąskim ekranie (320×568) bez przewijania w poziomie; noc – zrzut
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v709.html');VER=os.environ.get('VER','wersja 709')
OUT='/tmp/shots/v709';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
LZ={'DE':'Strefy w miastach: w wielu miastach (m.in. Berlin, Monachium, Stuttgart, Kolonia, Frankfurt nad Menem) strefy ekologiczne (Umweltzone) – wjazd tylko z zieloną naklejką (Umweltplakette), także autem z Polski.',
    'BE':'Strefy w miastach: w Antwerpii, Gandawie i Brukseli strefy LEZ – auto z polską rejestracją trzeba przed wjazdem bezpłatnie zarejestrować przez internet (Antwerpia i Gandawa – wspólnie, Bruksela – osobno), inaczej grozi mandat.',
    'NL':'Strefy w miastach: w Amsterdamie, Arnhem, Hadze i Utrechcie strefy ekologiczne dla aut z silnikiem Diesla – wjazd tylko od normy Euro 4 albo Euro 5 (zależnie od miasta).',
    'FR':'Strefy w miastach: w strefach ZFE (m.in. Paryż, Lyon, Grenoble, Strasburg) potrzebna naklejka Crit’Air, zamawiana wcześniej tylko na certificat-air.gouv.fr; starsze auta mogą mieć zakaz wjazdu.',
    'DK':'Strefy w miastach: w Kopenhadze, Frederiksbergu, Aarhus, Odense i Aalborgu strefy ekologiczne – auto z silnikiem Diesla musi mieć filtr cząstek stałych albo normę Euro 5, a zarejestrowane pierwszy raz przed 2011 r. trzeba wcześniej zgłosić (miljoezoner.dk).',
    'IT':'Strefy w miastach: w centrach wielu miast strefy ZTL (zona traffico limitato) – wjazd bez zezwolenia rejestrują kamery i grozi mandat; trasa może przez nie prowadzić, więc warto patrzeć na znaki.'}
NM={'DE':'Niemcy','BE':'Belgia','NL':'Holandia','FR':'Francja','DK':'Dania','IT':'Włochy','CZ':'Czechy','AT':'Austria','LU':'Luksemburg'}
# (nazwa, punkty trasy, kraje w ramce – z wierszem o strefach / bez)
CASES=[('Szczecin → Berlin',[(53.43,14.55),(52.52,13.40)],['DE'],[]),
       ('Kolonia → Liège → Bruksela → Paryż',[(50.94,6.96),(50.71,6.13),(50.63,5.57),(50.85,4.35),(48.86,2.35)],['DE','BE','FR'],[]),
       ('Amsterdam → Antwerpia',[(52.37,4.90),(51.92,4.48),(51.22,4.40)],['NL','BE'],[]),
       ('Hamburg → Aarhus',[(53.55,9.99),(54.70,9.38),(54.83,9.33),(55.49,9.47),(56.16,10.20)],['DE','DK'],[]),
       ('Wrocław → Wenecja',[(51.10,17.03),(45.44,12.33)],['IT'],['CZ','AT']),
       ('Racibórz → Wiedeń',[(50.09,18.22),(48.21,16.37)],[],['CZ','AT'])]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        r=await pg.evaluate("()=>typeof LEZ_C==='object'?Object.keys(LEZ_C).sort():null")
        if r is None:
            t('LEZ_C: kraje ze strefami w miastach',False,r);await b.close();t.end();return
        t('kraje z wierszem o strefach: Niemcy, Belgia, Dania, Francja, Włochy, Holandia (bez Polski, Czech i Austrii)',r==['BE','DE','DK','FR','IT','NL'],r)
        nx=datetime.date.today().year+1
        for nm,P,yes,no in CASES:
            ok=await Q['plan'](pg,P,f'{nx}-07-15T10:00')
            z=await pg.evaluate(Q['ZC'])
            got={c[0]:c for c in z['C'] if c}
            good=ok and all(k2 in [NM[k] for k in yes+no] for k2 in got) and all(NM[k] in got and got[NM[k]][-1]==LZ[k] for k in yes) and all(NM[k] in got and not any(x.startswith('Strefy w miastach:') for x in got[NM[k]]) for k in no)
            t(f'{nm}: '+(', '.join(NM[k] for k in yes)+' – „Strefy w miastach: …” na końcu' if yes else '')+(('; ' if yes else '')+', '.join(NM[k] for k in no)+' – bez tego wiersza' if no else ''),good,(ok,z))
            if nm.startswith('Kolonia'):
                await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
                await pg.screenshot(path=f'{OUT}/ramka_de_be_fr_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        # wąski ekran i noc
        for night in (False,True):
            b,pg,logs=await launch(p,w=320,h=568,dpr=2,lat=50.94,lon=6.96,app=APP,night=night,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
            ok=await Q['plan'](pg,CASES[1][1],f'{nx}-07-15T10:00')
            await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(250)
            o=await pg.evaluate("()=>{const e=$('zginfo');const L=[...e.querySelectorAll('.zgC .lz')];return {n:L.length,ov:e.scrollWidth>e.clientWidth+1,wide:L.some(x=>x.getBoundingClientRect().right>e.getBoundingClientRect().right+1),h:Math.round(e.getBoundingClientRect().height)}}")
            t(f'320×568{" (noc)" if night else ""}: 3 wiersze o strefach, bez przewijania w poziomie',ok and o['n']==3 and not o['ov'] and not o['wide'],(ok,o))
            await pg.screenshot(path=f'{OUT}/ramka_320{"_noc" if night else ""}_{VER.split()[-1]}.png')
            err=[l for l in logs if 'pageerror' in l];t(f'320×568{" (noc)" if night else ""}: bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
