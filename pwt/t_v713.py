# Wersja 713: ramka „Przepisy za granicą” – w wierszu „Strefy w miastach:” adresy oficjalnych stron są linkami: Francja – certificat-air.gouv.fr,
# Dania – miljoezoner.dk (nowa karta, rel=noopener); tekst wiersza bez zmian; kontrast linku na tle ramki (dzień i noc) co najmniej 4,5:1
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v713.html');VER=os.environ.get('VER','wersja 713')
OUT='/tmp/shots/v713';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
FR='Strefy w miastach: w strefach ZFE (m.in. Paryż, Lyon, Grenoble, Strasburg) potrzebna naklejka Crit’Air, zamawiana wcześniej tylko na certificat-air.gouv.fr; starsze auta mogą mieć zakaz wjazdu.'
DK='Strefy w miastach: w Kopenhadze, Frederiksbergu, Aarhus, Odense i Aalborgu strefy ekologiczne – auto z silnikiem Diesla musi mieć filtr cząstek stałych albo normę Euro 5, a zarejestrowane pierwszy raz przed 2011 r. trzeba wcześniej zgłosić (miljoezoner.dk).'
LNK="""(nm)=>{const C=[...$('zginfo').querySelectorAll('.zgC')].find(c=>c.firstChild&&c.firstChild.textContent===nm);if(!C)return null;const s=C.querySelector('.lz');if(!s)return null;
  const lum=c=>{const m=c.match(/[\\d.]+/g).map(Number);const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(m[0])+0.7152*f(m[1])+0.0722*f(m[2])};
  const bgOf=e=>{for(;e;e=e.parentElement){const b=getComputedStyle(e).backgroundColor;if(b&&!/rgba\\(\\d+, \\d+, \\d+, 0\\)|transparent/.test(b))return b}return 'rgb(255,255,255)'};
  return {txt:s.textContent,a:[...s.querySelectorAll('a')].map(a=>{const L1=lum(getComputedStyle(a).color),L2=lum(bgOf(a)),cr=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);return {h:a.getAttribute('href'),t:a.textContent,tg:a.target,rel:a.rel,cr:Math.round(cr*10)/10}})}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,night=night,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
            if not night:
                t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
                if not await pg.evaluate("()=>typeof LEZ_URL==='object'"):
                    t('LEZ_URL: adresy oficjalnych stron',False);await b.close();t.end();return
            nx=datetime.date.today().year+1;N=' (noc)' if night else ''
            ok=await Q['plan'](pg,[(50.94,6.96),(50.71,6.13),(50.63,5.57),(50.85,4.35),(48.86,2.35)],f'{nx}-07-15T10:00')
            await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true}");await pg.wait_for_timeout(200)
            f=await pg.evaluate(LNK,'Francja')
            t(f'Francja{N}: „certificat-air.gouv.fr” – link do https://www.certificat-air.gouv.fr/ (nowa karta), tekst wiersza bez zmian, kontrast ≥ 4,5',
              ok and bool(f) and f['txt']==FR and len(f['a'])==1 and f['a'][0]['h']=='https://www.certificat-air.gouv.fr/' and f['a'][0]['t']=='certificat-air.gouv.fr' and f['a'][0]['tg']=='_blank' and f['a'][0]['rel']=='noopener' and f['a'][0]['cr']>=4.5,(ok,f))
            de=await pg.evaluate(LNK,'Niemcy')
            t(f'Niemcy{N}: wiersz o strefach bez linków',bool(de) and de['a']==[],de)
            await pg.evaluate("()=>{const e=$('zginfo');const a=e.querySelector('.lz a');if(a)a.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(200)
            await pg.screenshot(path=f'{OUT}/francja{"_noc" if night else ""}_{VER.split()[-1]}.png')
            ok=await Q['plan'](pg,[(53.55,9.99),(54.70,9.38),(54.83,9.33),(55.49,9.47),(56.16,10.20)],f'{nx}-07-15T10:00')
            await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true}");await pg.wait_for_timeout(200)
            d=await pg.evaluate(LNK,'Dania')
            t(f'Dania{N}: „miljoezoner.dk” – link do https://miljoezoner.dk/en, tekst bez zmian, kontrast ≥ 4,5',
              ok and bool(d) and d['txt']==DK and len(d['a'])==1 and d['a'][0]['h']=='https://miljoezoner.dk/en' and d['a'][0]['t']=='miljoezoner.dk' and d['a'][0]['cr']>=4.5,(ok,d))
            err=[l for l in logs if 'pageerror' in l];t(f'bez błędów strony{N}',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
