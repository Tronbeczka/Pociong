# Wersja 262: „Po drodze” w wyszukiwarce – stacje, ładowarki, MOP-y przed autem, parkingi przy celu; dodanie przystanku w czasie jazdy
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v262.html');VER=os.environ.get('VER','wersja 262')
OUT='/tmp/shots/v262';os.makedirs(OUT,exist_ok=True)
DST=(51.0300,16.7700)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        # bez trasy – bez sekcji
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({d:getComputedStyle($('srchAlong')).display,h:($('srchAlong').querySelector('b.h')||{}).textContent||''})")
        t('bez trasy: bez „Po drodze” (od wersji 268 bywa tu „W pobliżu”)',q['d']=='none' or q['h']!='Po drodze',q)
        await pg.evaluate("()=>$('srchX').click()")
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        for _ in range(30):
            if await pg.evaluate("()=>window._poiR===route"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}};window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)}")
        # stacja 3 km przed autem (40 m od trasy), druga 6 km; parking 150 m od celu
        await pg.evaluate("""()=>{const R=route,mk=(al,s)=>{const a=routeAt(R,al),b=routeAt(R,al+20),kx=111195*Math.cos(rad(a[0])),ux=(b[1]-a[1])*kx,uy=(b[0]-a[0])*111195,L=Math.hypot(ux,uy);
            return {lat:a[0]+s*(-ux/L)/111195,lon:a[1]+s*(uy/L)/kx}};const A=R.along;
          poi=poi.filter(x=>x.kind!=='fuel'&&x.kind!=='parking'&&x.kind!=='charge');
          poi.push(Object.assign({id:'f1',kind:'fuel',name:'Orlen Test',lat:0,lon:0},mk(A+3000,40)));poi.push(Object.assign({id:'f2',kind:'fuel',name:'',lat:0,lon:0},mk(A+6000,20)));
          poi.push({id:'p1',kind:'parking',name:'',fee:'no',cap:'25',lat:endPt.lat+150/111195,lon:endPt.lon})}""")
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(400)
        q=await pg.evaluate("()=>({d:getComputedStyle($('srchAlong')).display,h:($('srchAlong').querySelector('b.h')||{}).textContent,ch:[...$('srchAlong').querySelectorAll('.ch button')].map(x=>x.textContent)})")
        t('z trasą: „Po drodze” z kategoriami i liczbą miejsc',q['d']=='block' and q['h']=='Po drodze' and 'Stacje paliw 2' in q['ch'] and 'Parkingi przy celu 1' in q['ch'],q)
        await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ch button')].find(x=>x.dataset.k==='fuel').click()");await pg.wait_for_timeout(200)
        q=await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ls>div')].map(r=>[r.querySelector('b').textContent,r.querySelector('small').textContent,r.querySelector('button').textContent])")
        t('stacje: najbliższa pierwsza – „Orlen Test”, „za 3,0 km”; druga bez nazwy – „Stacja paliw”',len(q)==2 and q[0][0]=='Orlen Test' and q[0][1]=='za 3,0 km' and q[1][0]=='Stacja paliw' and q[0][2]=='Przystanek',q)
        await pg.screenshot(path=f'{OUT}/t_along.png')
        # pisanie w polu wyszukiwania chowa „Po drodze”
        q=await pg.evaluate("()=>{const i=$('srchIn');i.value='Kr';i.dispatchEvent(new Event('input'));const a=getComputedStyle($('srchAlong')).display;i.value='';i.dispatchEvent(new Event('input'));return [a,getComputedStyle($('srchAlong')).display]}")
        t('pisanie w polu chowa „Po drodze”, puste pole – wraca',q==['none','block'],q)
        # dodanie przystanku
        L0=await pg.evaluate("()=>Math.round(route.len)")
        await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ls button.add')][0].click()")
        for _ in range(40):
            ok=await pg.evaluate("()=>!rerouting&&viaList.length===1&&route&&route.pts.some(q=>dist(q[0],q[1],viaList[0].lat,viaList[0].lon)<80)")
            if ok:break
            await pg.wait_for_timeout(500)
        q=await pg.evaluate("()=>({box:getComputedStyle($('srchBox')).display,via:viaList.map(v=>v.label),said:window.__said.filter(x=>/przystanek/.test(x)),arr:route.steps.filter((s,i,a)=>s.type==='arrive'&&i<a.length-1).length,end:[endPt.lat,endPt.lon]})")
        t('„Przystanek”: nowa trasa przez stację, cel bez zmian, głos „Dodano przystanek: Orlen Test”',ok and q['box']=='none' and q['via']==['Orlen Test'] and 'Dodano przystanek: Orlen Test' in q['said'] and abs(q['end'][0]-DST[0])<1e-6,q)
        await pg.wait_for_timeout(1200)
        q=await pg.evaluate("()=>{barTrip();return $('bsub').textContent}")
        t('dolny pasek: „przystanek GG:MM · cel GG:MM”',re.match(r'przystanek \d\d:\d\d · cel \d\d:\d\d',q) is not None,q)
        # parking przy celu – „Prowadź”
        await pg.evaluate("()=>$('srchfab').click()");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ch button')].find(x=>x.dataset.k==='parking').click()");await pg.wait_for_timeout(200)
        q=await pg.evaluate("()=>[...$('srchAlong').querySelectorAll('.ls>div')].map(r=>[r.querySelector('b').textContent,r.querySelector('small').textContent,r.querySelector('button').textContent])")
        t('parkingi przy celu: „Parking”, „150 m od celu · bezpłatny · 25 miejsc”, „Prowadź”',q==[['Parking','150 m od celu · bezpłatny · 25 miejsc','Prowadź']],q)
        await pg.evaluate("()=>$('srchX').click()")
        await b.close()
    t.end()
asyncio.run(main())
