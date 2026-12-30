# Wersja 689: lista „Przed nami” – cel zamykany w ciągu godziny od przyjazdu: „przyjazd ok. HH:MM · otwarte do 20:00” (dopisek na pomarańczowo,
# czytelny w dzień i w nocy); przyjazd ponad godzinę przed zamknięciem – bez dopisku; po zamknięciu – „· zamknięte, gdy dojedziemy” jak dotąd
# (godzina „przyjazd ok.” – z zegara telefonu, a godziny otwarcia – z czasu testu, więc godziny nie porównujemy)
import asyncio,sys,os,json,math,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=os.environ.get('APP','/tmp/app/v689.html');VER=os.environ.get('VER','wersja 689')
OUT='/tmp/shots/v689';os.makedirs(OUT,exist_ok=True)
A=(51.1079,17.0385);KX=111195*math.cos(math.radians(51.1079));B=(51.1079,17.0385+20000/KX)
ROW="""()=>{const r=[...document.querySelectorAll('#stepList small')].filter(x=>/^przyjazd ok\\./.test(x.textContent));if(!r.length)return null;const s=r[r.length-1],o=s.querySelector('.oh');
  return {t:s.textContent.replace(/\\u00a0/g,' '),soon:o?o.dataset.soon||null:null,col:o?getComputedStyle(o).color:null}}"""
CON="""()=>{const k=[...document.querySelectorAll('#stepList small .oh[data-soon]')].pop();if(!k)return null;let e=k,bg='rgba(0, 0, 0, 0)';while(e&&/rgba\\(.*, 0\\)$|transparent/.test(bg=getComputedStyle(e).backgroundColor))e=e.parentElement;
  const c=getComputedStyle(k).color,P=s=>s.match(/[\\d.]+/g).map(Number),Lm=v=>{v=v/255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)},Y=a=>.2126*Lm(a[0])+.7152*Lm(a[1])+.0722*Lm(a[2]);
  const a=Y(P(c)),b=Y(P(bg));return Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*100)/100}"""
async def at(pg,iso):await pg.evaluate("(t)=>{clkOff=(new Date(t).getTime()-Date.now())/1000}",iso)
async def start(pg,oh):
    await pg.evaluate("(a)=>{F.to.pt={lat:a[0],lon:a[1],label:'Sklep'};if(a[2])F.to.pt.oh=a[2];F.to.el.value='Sklep';$('pick').style.display='flex';$('go').click()}",[B[0],B[1],oh])
    for _ in range(80):
        if await pg.evaluate("()=>!!(route&&route.len>19000&&!window.planPend&&!window.preview&&$('pick').style.display==='none'&&nav)"):return True
        await pg.wait_for_timeout(250)
    return False
async def row(pg):
    await pg.evaluate("()=>{try{stepListClose()}catch(e){}$('evToast').style.display='none';stepListOpen()}");await pg.wait_for_timeout(500)
    return await pg.evaluate(ROW)
async def main():
    t=T()
    async with async_playwright() as p:
        H.SYNTH_ROUTE=[(A[0],A[1]+(B[1]-A[1])*k/80) for k in range(81)]
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0],lon=A[1],app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=600)
        await at(pg,'2027-01-11T19:20')
        ok=await start(pg,'Mo-Su 08:00-20:00')
        r=await row(pg)
        t('o 19:20 (przyjazd mniej niż godzinę przed 20:00): „przyjazd ok. HH:MM · otwarte do 20:00”, dopisek pomarańczowy',
          ok and r is not None and re.match(r'^przyjazd ok\. \d\d:\d\d · otwarte do 20:00$',r['t']) is not None and r['soon']=='1' and r['col']=='rgb(161, 92, 0)',(ok,r))
        if not (r and r['soon']):
            await b.close();t.end();return
        k1=await pg.evaluate(CON);await pg.screenshot(path=f'{OUT}/lista_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{night=true;applyNight()}");await pg.wait_for_timeout(300);k2=await pg.evaluate(CON)
        await pg.evaluate("()=>{night=false;applyNight()}");await pg.wait_for_timeout(300)
        t('dopisek czytelny (kontrast ≥ 4,5) w dzień i w nocy',k1 and k2 and k1>=4.5 and k2>=4.5,(k1,k2))
        await at(pg,'2027-01-11T18:00');r=await row(pg)
        t('o 18:00 (przyjazd ponad godzinę przed zamknięciem) – bez dopisku',r is not None and re.match(r'^przyjazd ok\. \d\d:\d\d$',r['t']) is not None and r['soon'] is None,r)
        await at(pg,'2027-01-11T19:40');r=await row(pg)
        t('o 19:40 (przyjazd po 20:00) – „· zamknięte, gdy dojedziemy” jak dotąd',r is not None and re.match(r'^przyjazd ok\. \d\d:\d\d · zamknięte, gdy dojedziemy$',r['t']) is not None,r)
        await pg.evaluate("()=>{clkOff=0}")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
