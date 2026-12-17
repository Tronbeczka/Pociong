# Wersja 269: polecenia głosowe „powtórz” i „co przed nami”; jednorazowa podpowiedź o liście „Przed nami”
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v269.html');VER=os.environ.get('VER','wersja 269')
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def waitroute(pg):
    for _ in range(60):
        if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):return True
        await pg.wait_for_timeout(500)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','hintSL':None,'xhint':'true'})   # xhint (podpowiedź o znaku przejazdu) – już widziana, żeby nie wchodziła w kolejkę przed tą
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        q=await pg.evaluate("()=>new Promise(ok=>{const sp=[];const o=speak;speak=function(t){sp.push(t);return o.apply(this,arguments)};voiceCmd('co dalej');setTimeout(()=>{speak=o;ok({m:$('micTo').textContent,sp})},300)})")
        t('„co dalej” bez trasy: „Nie ma wyznaczonej trasy”',q['m']=='Nie ma wyznaczonej trasy' and 'Nie ma wyznaczonej trasy' in q['sp'],q)
        await plan(pg,*DST);t('trasa',await waitroute(pg))
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        sh=None
        for _ in range(16):
            await pg.wait_for_timeout(1000)
            sh=await pg.evaluate("()=>$('evToast').style.display==='block'?[$('evT1').textContent,$('evT2').textContent]:null")
            if sh:break
        t('pierwsza trasa: podpowiedź „Przed nami – Dotknij górnego paska…”',sh and sh[0]=='Przed nami' and sh[1].startswith('Dotknij górnego paska'),sh)
        t('podpowiedź zapamiętana',await pg.evaluate("()=>LSget('hintSL',0)")==1)
        # druga trasa – bez podpowiedzi
        await pg.evaluate("()=>{$('evToast').style.display='none';clearRoute()}")
        await plan(pg,*DST);await waitroute(pg)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        sh2=None
        for _ in range(8):
            await pg.wait_for_timeout(1000)
            sh2=await pg.evaluate("()=>$('evToast').style.display==='block'?$('evT1').textContent:null")
            if sh2=='Przed nami':break
        t('druga trasa: podpowiedzi już nie ma',sh2!='Przed nami',sh2)
        # „co przed nami” w czasie jazdy
        A=3000
        pts=await pg.evaluate(PTS,{'from':A,'to':A,'step':20});la,lo,hh=pts[0]
        await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=800)
        await pg.evaluate(FEED,{'pts':await pg.evaluate(PTS,{'from':A,'to':A+60,'step':20}),'dt':1500,'v':14})
        await pg.wait_for_timeout(400)
        await pg.evaluate("""()=>{camRebuild=function(){};const al=route.along,P=d=>routeAt(route,al+d);
          const c=P(900);route.xs=[{id:'v269',lat:c[0],lon:c[1],br:'full'}];
          const eta=nowT()+routeT(route,routeCross(route.xs[0]).along)-routeT(route,al);
          xDepartures=function(x){return x.id==='v269'?[{t:eta+30,late:0,name:'IC Test',live:true}]:null};
          const k=P(1100);cams=[{id:1,lat:k[0],lon:k[1],dir:null,ms:'70',avg:false,role:''}];route.slRA=null}""")
        q=await pg.evaluate("()=>new Promise(ok=>{voiceCmd('co przed nami');setTimeout(()=>ok({m:$('micTo').textContent,l:getComputedStyle($('stepList')).display}),300)})")
        it=q['m'].split('. ')
        t('„co przed nami”: lista na ekranie i trzy pozycje słownie',q['l']=='flex' and len(it)==3,q)
        t('… pierwsza: „Za 900 metrów przejazd kolejowy z zaporami, możliwe czekanie na pociąg”',it[0]=='Za 900 metrów przejazd kolejowy z zaporami, możliwe czekanie na pociąg',it)
        t('… druga: „Za kilometr fotoradar” (ok. 1,1 km słownie)',len(it)>1 and it[1]=='Za kilometr fotoradar',it)
        t('… trzecia: najbliższy manewr inny niż „prosto”, z kropką na końcu',len(it)>2 and it[2].startswith('Za ') and 'jechać prosto' not in it[2] and it[2].endswith('.'),it)
        await pg.evaluate("()=>stepListClose()")
        q=await pg.evaluate("()=>new Promise(ok=>{voiceCmd('powtórz');setTimeout(()=>ok({m:$('micTo').textContent,r:navRepeatTxt()}),300)})")
        t('„powtórz”: bieżąca wskazówka',q['m']==q['r'] and q['m'].startswith('Za '),q)
        await b.close()
    t.end()
asyncio.run(main())
