# Wersja 309: komunikaty bez czasowników w rodzaju męskim – „Zapisano miejsce parkowania”, „Brak zapisanego miejsca parkowania”,
# „Adres domu nie jest zapisany…”, „Nie znaleziono takiego miejsca”; w tekstach aplikacji brak form „…łem/…łam” (poza słowami kierowcy w poleceniach)
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v309.html');VER=os.environ.get('VER','wersja 309')
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[]}))
async def ask(pg,txt,wait=500):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    code=open(APP).read();js=code[code.index('<script>'):]
    forms=sorted(set(m.group(0) for m in re.finditer(r"\b\w*(?:łem|łam)\b",js))-{'zaparkowałem','zaparkowałam','czołem','źródłem'})
    t('w tekstach aplikacji brak „…łem / …łam” (poza słowami kierowcy w poleceniach)',not forms,forms)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};localStorage.removeItem('park')}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await ask(pg,'gdzie zaparkowałem')
        t('„gdzie zaparkowałem” bez zapisanego miejsca: „Brak zapisanego miejsca parkowania”',len(sp)==1 and sp[0].startswith('Brak zapisanego miejsca parkowania'),sp)   # (wersja 310) z podpowiedzią „zapamiętaj parking”
        sp=await ask(pg,'zaparkowałem')
        t('„zaparkowałem”: „Zapisano miejsce parkowania”',sp==['Zapisano miejsce parkowania'],sp)
        sp=await ask(pg,'jedź do domu')
        t('„jedź do domu” bez adresu: „Adres domu nie jest zapisany. Zapisz go w planerze trasy.”',sp==['Adres domu nie jest zapisany. Zapisz go w planerze trasy.'],sp)
        sp=await ask(pg,'jedź do pracy')
        t('„jedź do pracy” bez adresu: „Adres pracy nie jest zapisany…”',sp==['Adres pracy nie jest zapisany. Zapisz go w planerze trasy.'],sp)
        sp=await ask(pg,'jedź do Xyzzyqwerty',1500)
        t('nieznane miejsce: „Nie znaleziono takiego miejsca”',sp[-1:]==['Nie znaleziono takiego miejsca'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
