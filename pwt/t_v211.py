# Wersja 211: licznik klatek pokazuje czas warstw rysowania; „Kopiuj pomiar szybkości” kopiuje podsumowanie ostatnich 30 s.
# APP=/tmp/app/v211.html VER="wersja 211" python3 t_v211.py
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v211.html');VER=os.environ.get('VER','wersja 211')
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=51.1095,lon=17.03,app=APP)
        await goto(pg,51.1095,17.03,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        # bez danych: komunikat zamiast pustego pomiaru
        await pg.evaluate("()=>{OWNER=true;ownApply();window.__clip=[];navigator.clipboard.writeText=async x=>{window.__clip.push(x)};window.__notes=[];const n=note;note=function(a,b){window.__notes.push([a,b]);return n.apply(this,arguments)}}")
        vis=await pg.evaluate("()=>{const s=$('fpsCopy');return {copy:!!s&&getComputedStyle(s).display!=='none'&&document.body.classList.contains('owner')&&s.closest('section').hasAttribute('data-own'),inDiag:!!(s&&s.closest('.sc[data-g=\"diag\"]')),fpsDiag:!!$('fpsOn').closest('.sc[data-g=\"diag\"]')}}")   # sekcja Diagnostyka: tylko dla właściciela (otwierana z listy kategorii)
        t('przycisk „Kopiuj pomiar szybkości” w Diagnostyce (tryb właściciela)',vis['copy'] and vis['inDiag'] and vis['fpsDiag'],vis)
        await pg.evaluate("()=>$('fpsCopy').click()");await pg.wait_for_timeout(300)
        n=await pg.evaluate("window.__notes.slice(-1)[0]")
        t('bez pomiaru: komunikat, co zrobić',n and n[0]=='Brak pomiaru',n)
        # włączenie licznika: funkcje rysujące owinięte stoperem
        orig=await pg.evaluate("()=>{window.__o={dm:drawMarkers,dv:drawVec,pv:paintVec,ll:llDraw,sa:drawSignsAll};return true}")
        await pg.evaluate("()=>{const e=$('fpsOn');e.checked=true;e.onchange()}")
        w=await pg.evaluate("()=>({n:PF.orig.size,dm:drawMarkers!==window.__o.dm,dv:drawVec!==window.__o.dv,on:PF.on})")
        t('po włączeniu licznika warstwy mierzone (co najmniej 25 funkcji)',w['on'] and w['n']>=25 and w['dm'] and w['dv'],w)
        # trasa i obracanie mapy z przemalowywaniem (żeby pracowały różne warstwy)
        await fix(pg,51.1095,17.03,90,0);await pg.wait_for_timeout(300)
        await plan(pg,51.1117,17.0596);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{window.__rot=setInterval(()=>{tgtRot+=.4;if(Math.random()<.08)vd=null},16)}")
        await pg.wait_for_timeout(5000)
        ft=await pg.evaluate("$('fps').textContent")
        lines=ft.split('\n')
        P('licznik:',ft)
        i=lines.index('najwięcej czasu:') if 'najwięcej czasu:' in lines else -1
        t('licznik pokazuje 4 warstwy, które zabierają najwięcej czasu (z %)',i>=0 and len(lines)>=i+5 and all(l.startswith(' ') and l.endswith('%') for l in lines[i+1:i+5]),lines)
        wd=await pg.evaluate("()=>({w:$('fps').getBoundingClientRect().right,W:innerWidth})")
        t('licznik mieści się na ekranie telefonu',wd['w']<=wd['W']-8,wd)
        st=await pg.evaluate("""()=>{const H=PF.hist.filter(h=>h.sec.size);let bad=0,tot=0,pv=0;for(const h of H){let s=0;for(const [l,ms] of h.sec){s+=ms;if(ms<-.01)bad++;if(l.startsWith('mapa: tło'))pv++}if(s>h.dt*1.02)bad++;tot+=s/h.dt}return {n:H.length,bad,avg:tot/Math.max(1,H.length),pv,labels:[...new Set([].concat(...H.map(h=>[...h.sec.keys()])))]}}""")
        t('czasy warstw sensowne: nieujemne, razem nie więcej niż czas działania',st['n']>=3 and st['bad']==0 and 0<st['avg']<=1.02,st)
        t('mierzone malowanie mapy, trasa, ikonki i przejazdy',all(any(l.startswith(x) for l in st['labels']) for x in ('mapa: tło','trasa','ikonki','przejazdy','przesuwanie mapy')),st['labels'])
        # narzut stopera: rysowanie nakładki z pomiarem i bez
        await pg.evaluate("()=>clearInterval(window.__rot)");await pg.wait_for_timeout(300)
        oh=await pg.evaluate("""()=>{const run=n=>{drawMarkers();const t0=performance.now();for(let i=0;i<n;i++)drawMarkers();return (performance.now()-t0)/n};
          const a=run(60);pfOn(false);const b=run(60);pfOn(true);const c=run(60);return {on:+a.toFixed(3),off:+b.toFixed(3),on2:+c.toFixed(3)}}""")
        t('narzut pomiaru mały (rysowanie nakładki z pomiarem najwyżej o 25% + 0,2 ms dłuższe)',min(oh['on'],oh['on2'])<=oh['off']*1.25+.2,oh)
        await pg.evaluate("()=>{window.__rot=setInterval(()=>{tgtRot+=.4},16)}");await pg.wait_for_timeout(2500);await pg.evaluate("()=>clearInterval(window.__rot)")
        # kopiowanie pomiaru
        await pg.evaluate("()=>$('fpsCopy').click()");await pg.wait_for_timeout(400)
        c=await pg.evaluate("window.__clip.slice(-1)[0]||''")
        P('pomiar:\n'+c)
        t('skopiowany pomiar: wersja, urządzenie, ekran, ustawienia, klatki, czas warstw',all(x in c for x in ('Pomiar szybkości – '+VER,'Urządzenie:','Ekran:','Ustawienia:','klatek na sekundę','Czas warstw','trasa:')),c[:300])
        n=await pg.evaluate("window.__notes.slice(-1)[0]")
        t('po skopiowaniu komunikat',n and n[0].startswith('Skopiowano pomiar'),n)
        # wyłączenie: oryginalne funkcje wracają, stan na funkcjach zachowany
        await pg.evaluate("()=>{const e=$('fpsOn');e.checked=false;e.onchange()}")
        r=await pg.evaluate("()=>({dm:drawMarkers===window.__o.dm,dv:drawVec===window.__o.dv,pv:paintVec===window.__o.pv,ll:llDraw===window.__o.ll,sa:drawSignsAll===window.__o.sa,sp:typeof drawVec.sp,n:PF.orig.size,fps:$('fps').style.display})")
        t('po wyłączeniu licznika wracają oryginalne funkcje (bez narzutu), licznik schowany',r['dm'] and r['dv'] and r['pv'] and r['ll'] and r['sa'] and r['sp']=='number' and r['n']==0 and r['fps']=='none',r)
        await pg.evaluate("()=>{window.__rot=setInterval(()=>{tgtRot+=.4},16)}");await pg.wait_for_timeout(1500);await pg.evaluate("()=>clearInterval(window.__rot)")
        # tryb zwykłego użytkownika: pomiar wyłączony
        await pg.evaluate("()=>{const e=$('fpsOn');e.checked=true;e.onchange();OWNER=false;ownApply()}")
        r=await pg.evaluate("()=>({on:PF.on,dm:drawMarkers===window.__o.dm,chk:$('fpsOn').checked})")
        t('bez trybu właściciela pomiar wyłączony i funkcje oryginalne',not r['on'] and r['dm'] and not r['chk'],r)
        t('bez błędów strony',not logs,logs[:5])
        await b.close()
    t.end()
asyncio.run(main())
