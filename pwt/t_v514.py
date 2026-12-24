# Wersja 514: pomoc głosowa – grupa „Godzina wyjazdu i przyjazdu” (7 przykładów), bez powtórzeń w innych grupach; tytuł w oknie pomocy;
# każda grupa ma tytuł; pierwsza grupa krótsza
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v514.html');VER=os.environ.get('VER','wersja 514')
G=['Chcę być na 8:00','O której wyjechać, żeby być na 8:00?','Wyjazd o 7:30','Wyjazd teraz','Kiedy najlepiej wyjechać?','Czy zdążymy?','Ile mamy zapasu?']
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        r=await pg.evaluate("()=>({i:VHT.indexOf('Godzina wyjazdu i przyjazdu'),g:VHELP[VHT.indexOf('Godzina wyjazdu i przyjazdu')]||null,n:VHELP.length,m:VHT.length,all:VHELP.flat(),g0:VHELP[0].length})")
        t('grupa „Godzina wyjazdu i przyjazdu” – druga, 7 przykładów',r['i']==1 and r['g']==G,r)
        t('przykłady bez powtórzeń (także „Czy zdążymy na 8:00?” – tylko krótsze „Czy zdążymy?”)',len(r['all'])==len(set(r['all'])) and all(r['all'].count(x)==1 for x in G) and 'Czy zdążymy na 8:00?' not in r['all'],r['all'])
        t('każda grupa ma tytuł; „Dokąd jechać” – 8 przykładów',r['n']==r['m'] and r['g0']==8,(r['n'],r['m'],r['g0']))
        await pg.evaluate("()=>{voiceHelp()}");await pg.wait_for_timeout(500)
        h=await pg.evaluate("()=>[...document.querySelectorAll('#dlgP .vht')].map(x=>x.textContent)")
        t('okno pomocy – tytuł „Godzina wyjazdu i przyjazdu” po „Dokąd jechać”',len(h)>=3 and h[0]=='Dokąd jechać' and h[1]=='Godzina wyjazdu i przyjazdu' and h[2]=='W czasie jazdy',h)
        await pg.screenshot(path='/tmp/pwt/out/v514_help.png')
        await pg.evaluate("()=>$('dlgOk').click()")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
