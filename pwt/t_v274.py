# Wersja 274: wybór miejsca z wyszukiwarki w czasie jazdy – przystanek / nowy cel / anuluj, bez utraty trasy
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v274.html');VER=os.environ.get('VER','wersja 274')
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
GEO="(r)=>{geocode=async q=>r}"
async def pick(pg,res):
    await pg.evaluate(GEO,res)
    await pg.evaluate("()=>{$('srchfab').click();const i=$('srchIn');i.value='Hala';i.dispatchEvent(new Event('input'))}")
    await pg.wait_for_timeout(800)
    await pg.evaluate("()=>{const d=$('srchSug').querySelector('div');if(d)d.click()}")
    await pg.wait_for_timeout(200)
    return await pg.evaluate("()=>({toast:$('evToast').style.display==='block'?[$('evT1').textContent,$('evT2').textContent,[...$('evB').children].map(b=>b.textContent)]:null,r:!!route,sid:route&&route.sid,b:!!window.browse,box:$('srchBox').style.display})")
HALA=[{'lat':51.10694,'lon':17.07733,'title':'Hala Stulecia','sub':'Wrocław','label':'Hala Stulecia, Wrocław'}]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        # bez trasy – podgląd miejsca jak dotąd
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        q=await pick(pg,HALA)
        t('bez trasy: podgląd miejsca',q['b'] and q['toast'] is None,q)
        await pg.evaluate("()=>brwHome(true)");await pg.wait_for_timeout(500)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        pts=await pg.evaluate(PTS,{'from':20,'to':1500,'step':30})
        for k in range(0,len(pts),10):
            await pg.evaluate(FEED,{'pts':pts[k:k+10],'dt':1500,'v':20});await pg.wait_for_timeout(100)
        s0=await pg.evaluate("()=>route.sid")
        q=await pick(pg,HALA)
        t('w czasie jazdy: trasa zostaje, pytanie „Hala Stulecia – Teraz prowadzę do: …” [Dodaj przystanek] [Nowy cel] [Anuluj]',
          q['r'] and q['sid']==s0 and not q['b'] and q['box']=='none' and q['toast'] and q['toast'][0]=='Hala Stulecia' and q['toast'][1].startswith('Teraz prowadzę do: ') and q['toast'][2]==['Dodaj przystanek','Nowy cel','Anuluj'],q)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;window.__spO=o;speak=function(t){if(t!==undefined)window.__sp.push(t);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>[...$('evB').children][0].click()")
        for _ in range(30):
            if await pg.evaluate("()=>route&&route.sid!==%d&&!rerouting"%s0):break
            await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({via:viaList.map(v=>[+v.lat.toFixed(5),+v.lon.toFixed(5)]),end:[+endPt.lat.toFixed(3),+endPt.lon.toFixed(3)],sid:route.sid,sp:window.__sp})")
        t('„Dodaj przystanek”: trasa przez wybrane miejsce, cel bez zmian, „Dodano przystanek: …”',q['via']==[[51.10694,17.07733]] and q['end']==[51.03,16.77] and q['sid']!=s0 and 'Dodano przystanek: Hala Stulecia, Wrocław' in q['sp'],q)
        # „Anuluj” – nic się nie zmienia
        s1=await pg.evaluate("()=>route.sid")
        q=await pick(pg,[{'lat':51.1101,'lon':17.0322,'title':'Rynek','sub':'Wrocław','label':'Rynek, Wrocław'}])
        await pg.evaluate("()=>[...$('evB').children][2].click()");await pg.wait_for_timeout(300)
        q=await pg.evaluate("()=>({sid:route&&route.sid,via:viaList.length,b:!!window.browse})")
        t('„Anuluj”: bez zmian',q=={'sid':s1,'via':1,'b':False},q)
        # cel obecnej trasy
        q=await pick(pg,[{'lat':51.0300,'lon':16.7700,'title':'Cel','sub':'','label':'Cel'}])
        t('wybrany cel obecnej trasy: „To jest cel obecnej trasy.”',q['toast'] and q['toast'][1]=='To jest cel obecnej trasy.' and q['r'],q)
        # „Nowy cel” – planer z nowym celem
        q=await pick(pg,[{'lat':51.1101,'lon':17.0322,'title':'Rynek','sub':'Wrocław','label':'Rynek, Wrocław'}])
        await pg.evaluate("()=>[...$('evB').children][1].click()");await pg.wait_for_timeout(400)
        q=await pg.evaluate("()=>({to:F.to.el.value,pt:F.to.pt&&[F.to.pt.lat,F.to.pt.lon],pick:getComputedStyle($('pick')).display})")
        t('„Nowy cel”: planer z trasą do wybranego miejsca',q['to']=='Rynek, Wrocław' and q['pt']==[51.1101,17.0322] and q['pick']!='none',q)
        # pytanie z przyciskami na ekranie – komunikat z kolejki czeka, nie zasłania go
        q=await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}evToast('📍 Test','Pytanie',[['Tak',()=>{}],['Nie',()=>{}]],20000);const b1=uiBusy();evToastQ('💡 Podpowiedź','Tekst');return {b1,t:$('evT1').textContent}}")
        t('pytanie z przyciskami: uiBusy() i komunikat z kolejki czeka',q=={'b1':True,'t':'Test'},q)
        await b.close()
    t.end()
asyncio.run(main())
