# Wersja 460: ustawienia – „Tryb HUD”, „Zapamiętaj miejsce parkowania”, „Pokaż zaparkowane auto” bez pojedynczych ikon (jak pozostałe wiersze list);
# ikony nagłówków i „Osiągnięcia” zostają
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v460.html');VER=os.environ.get('VER','wersja 460')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate("()=>['hudBtn','parkSave','parkShow'].map(id=>{const e=$(id);return [id,!!e.querySelector(':scope>svg.ic'),e.textContent.trim()]})")
        t('trzy wiersze bez ikon, z tym samym napisem',[x[1] for x in r]==[False,False,False] and [x[2] for x in r]==['Tryb HUD (odbicie na szybie)','Zapamiętaj miejsce parkowania','Pokaż zaparkowane auto'],r)
        for g in ('drive','data'):
            await pg.evaluate(f"()=>{{openSettings();setCat('{g}')}}");await pg.wait_for_timeout(400)
            n=await pg.evaluate(f"()=>[...document.querySelectorAll('#settings .sc[data-g=\"{g}\"] button.sec')].filter(b=>b.offsetParent&&b.querySelector(':scope>svg.ic')).map(b=>b.id)")
            t(f'„{g}”: żaden wiersz listy bez reszty z ikoną – lista równa',n==[],n)
        k=await pg.evaluate("()=>[!!$('achOpen').querySelector('svg.ic'),document.querySelectorAll('#settings h3>i svg.ic').length]")
        t('ikony „Osiągnięcia” i nagłówków – bez zmian',k[0] and k[1]>=1,k)
        await pg.evaluate("()=>{closeSettings()}");await pg.evaluate("()=>$('parkSave').click()");await pg.wait_for_timeout(400)
        t('„Zapamiętaj miejsce parkowania” działa jak dotąd',await pg.evaluate("()=>!!localStorage.getItem('park')"))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
