# Wersja 314: odmiana liczebników w listach – zgłoszone problemy „1 próbka · 2 zdarzenia”, „przejechane ulice na mapie (2 pola)”,
# kopia ustawień „3 wpisy”; w kodzie nie ma już „…length+' próbek/zdarzeń/wpisów/pól'”
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v314.html');VER=os.environ.get('VER','wersja 314')
async def main():
    t=T()
    code=open(APP).read()
    old=[p for p in ("length+' próbek","length+' zdarzeń","length+' wpisów","size+' pól","length+' polskich","size+' obszarów","length+' razy'","length+' wcześniejszych") if p in code]
    t('bez stałych form po liczbie (próbek, zdarzeń, wpisów, pól, …)',not old,old)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.wait_for_timeout(800)
        r=await pg.evaluate("""async()=>{await idbSet('bbrep',[{t:Date.now(),samples:[1],events:[1,2],banner:'x'},{t:Date.now()-6e4,samples:[1,2,3,4,5],events:[1],banner:'y'}]);await bbOpenList();
          const s=[...$('histbox').querySelectorAll('.it small')].map(x=>x.textContent);$('histbox').style.display='none';await idbSet('bbrep',[]);return s}""")
        t('zgłoszone problemy: „1 próbka · 2 zdarzenia”, „5 próbek · 1 zdarzenie”',len(r)==2 and r[0].startswith('1 próbka · 2 zdarzenia') and r[1].startswith('5 próbek · 1 zdarzenie'),r)
        r=await pg.evaluate("()=>{vis.add('__a');vis.add('__b');const L=document.createElement('div');try{achStatsTab(L)}finally{vis.delete('__a');vis.delete('__b')}const x=[...L.querySelectorAll('button')].find(b=>/przejechane ulice/.test(b.textContent));return x?x.textContent:null}")
        t('statystyki: „… przejechane ulice na mapie (2 pola)”',r is not None and r.endswith('(2 pola)'),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
