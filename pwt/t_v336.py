# Wersja 336: „Polecenia głosowe” – nazwy grup przykładów (tyle nazw, ile grup), kolejność: nazwa, potem przykłady; reszta jak dotąd;
# długie okienko otwiera się od początku treści, przycisk „OK” przyklejony do dołu
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v336.html');VER=os.environ.get('VER','wersja 336')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        n=await pg.evaluate("()=>({h:VHELP.length,t:VHT.length})")
        t('nazwa dla każdej grupy przykładów',n['h']==n['t'] and n['h']>=10,n)
        await pg.evaluate("()=>{voiceHelp()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>[...$('dlgP').children].map(e=>e.className+':'+e.textContent.slice(0,24))")
        seq=[x.split(':')[0] for x in r]
        t('układ: wstęp, potem na przemian nazwa grupy i przykłady',seq[0]=='vhh' and seq[1:]==['vht','nw']*n['h'],r)
        t('pierwsza grupa: „Dokąd jechać” – „Jedź do domu”…',r[1]=='vht:Dokąd jechać' and r[2].startswith('nw:„Jedź do domu”'),r[:3])
        t('„W nagłej sytuacji” przy szpitalu i wezwaniu pomocy',any(r[i]=='vht:W nagłej sytuacji' and 'szpital' in r[i+1] for i in range(1,len(r)-1)),r)
        st=await pg.evaluate("()=>{const e=$('dlgP').querySelector('.vht'),cs=getComputedStyle(e);return {fw:cs.fontWeight,d:cs.display}}")
        t('nazwa grupy pogrubiona, w osobnym wierszu',st['d']=='block' and int(st['fw'])>=700,st)
        await pg.wait_for_timeout(300)
        sc=await pg.evaluate("()=>{const c=$('dlg').querySelector('.dlgc'),ok=$('dlgOk').getBoundingClientRect(),cr=c.getBoundingClientRect();return {st:c.scrollTop,long:c.scrollHeight>c.clientHeight+20,okIn:ok.top>=cr.top&&ok.bottom<=cr.bottom+1,foc:document.activeElement===$('dlgOk')}}")
        t('długa lista: okienko od początku treści, „OK” widoczne na dole i z fokusem',sc['long'] and sc['st']==0 and sc['okIn'] and sc['foc'],sc)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
