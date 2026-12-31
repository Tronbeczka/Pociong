# Wersja 716: ramka „Przepisy za granicą” – wiersz „Opłaty drogowe:” przy Szwecji (opłata kongestyjna w Sztokholmie i Göteborgu, mosty w Motali, Sundsvall,
# Skurubron – rachunek z EPASS24) i Norwegii (AutoPASS, rejestracja na epass24.com) – ostatni wiersz kraju, także latem; „epass24.com” – link (nowa karta,
# rel=noopener), kontrast na tle ramki (dzień i noc) co najmniej 4,5:1; Łotwa i Estonia – bez tego wiersza
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v716.html');VER=os.environ.get('VER','wersja 716')
OUT='/tmp/shots/v716';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
MO=[(55.60,13.00),(55.70,13.19),(56.05,12.69),(56.24,12.86),(56.40,12.98),(56.51,13.04),(56.67,12.86),(56.90,12.50),(57.11,12.25),(57.49,12.08),(57.71,11.97),(58.35,11.94),(58.94,11.20),(59.096,11.27),(59.28,11.11),(59.38,10.75),(59.60,10.75),(59.91,10.75)]
VB=[(54.10,22.93),(54.38,23.35),(54.56,23.35),(54.90,23.90),(55.73,24.36),(56.41,24.19),(56.95,24.11),(57.26,24.41),(57.75,24.36),(57.86,24.36),(58.07,24.49),(58.39,24.50),(58.90,24.43),(59.44,24.75)]
SE='Opłaty drogowe: w Sztokholmie i Göteborgu opłata kongestyjna, a w Motali, Sundsvall i na moście Skurubron – za przejazd mostem; naliczane automatycznie z kamer – rachunek dla auta z zagraniczną rejestracją przysyła EPASS24 (epass24.com).'
NO='Opłaty drogowe: na drogach płatnych i części promów opłata naliczana automatycznie z kamer (AutoPASS); auto z zagraniczną rejestracją warto przed wyjazdem zarejestrować na epass24.com – bez dodatkowej opłaty za ustalenie właściciela.'
LNK="""(nm)=>{const C=[...$('zginfo').querySelectorAll('.zgC')].find(c=>c.firstChild&&c.firstChild.textContent===nm);if(!C)return null;const s=C.querySelector('.tl');if(!s)return {none:1};
  const lum=c=>{const m=c.match(/[\\d.]+/g).map(Number);const f=v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)};return 0.2126*f(m[0])+0.7152*f(m[1])+0.0722*f(m[2])};
  const bgOf=e=>{for(;e;e=e.parentElement){const b=getComputedStyle(e).backgroundColor;if(b&&!/rgba\\(\\d+, \\d+, \\d+, 0\\)|transparent/.test(b))return b}return 'rgb(255,255,255)'};
  return {txt:s.textContent,last:C.lastElementChild===s,a:[...s.querySelectorAll('a')].map(a=>{const L1=lum(getComputedStyle(a).color),L2=lum(bgOf(a)),cr=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);return {h:a.getAttribute('href'),t:a.textContent,tg:a.target,rel:a.rel,cr:Math.round(cr*10)/10}})}}"""
def lk(x,txt):
    return bool(x) and x.get('txt')==txt and x.get('last') and len(x['a'])==1 and x['a'][0]['h']=='https://www.epass24.com/' and x['a'][0]['t']=='epass24.com' and x['a'][0]['tg']=='_blank' and x['a'][0]['rel']=='noopener' and x['a'][0]['cr']>=4.5
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,night=night,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
            if not night:
                t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
                if not await pg.evaluate("()=>typeof TOLL_C==='object'"):
                    t('TOLL_C: opłaty drogowe naliczane z kamer',False);await b.close();t.end();return
            nx=datetime.date.today().year+1;N=' (noc)' if night else ''
            ok=await Q['plan'](pg,MO,f'{nx}-07-15T10:00')
            await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true}");await pg.wait_for_timeout(200)
            s=await pg.evaluate(LNK,'Szwecja');n=await pg.evaluate(LNK,'Norwegia')
            t(f'Malmö → Oslo (lipiec){N}: Szwecja – „Opłaty drogowe: … EPASS24 (epass24.com).” (ostatni wiersz), link do https://www.epass24.com/ w nowej karcie, kontrast ≥ 4,5',ok and lk(s,SE),(ok,s))
            t(f'Norwegia{N}: „Opłaty drogowe: … AutoPASS … epass24.com – bez dodatkowej opłaty za ustalenie właściciela.”, link, kontrast ≥ 4,5',lk(n,NO),n)
            await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;const a=e.querySelector('.tl a');if(a)a.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
            await pg.screenshot(path=f'{OUT}/oplaty{"_noc" if night else ""}_{VER.split()[-1]}.png')
            if not night:
                ok=await Q['plan'](pg,VB,f'{nx}-07-15T10:00')
                await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true}");await pg.wait_for_timeout(200)
                q=[await pg.evaluate(LNK,k) for k in ('Litwa','Łotwa','Estonia')]
                t('Suwałki → Tallin: Litwa, Łotwa, Estonia – bez wiersza o opłatach',ok and q==[{'none':1}]*3,(ok,q))
            err=[l for l in logs if 'pageerror' in l];t(f'bez błędów strony{N}',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
