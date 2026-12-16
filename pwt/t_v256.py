# Wersja 256: „Potem:” z ikoną następnego manewru i tablicami; „Zaraz potem:”; godzina przyjazdu na przystanek po drodze
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v256.html');VER=os.environ.get('VER','wersja 256')
OUT='/tmp/shots/v256';os.makedirs(OUT,exist_ok=True)
SUB="()=>{const e=$('sub');return {tx:e.textContent,lbl:(e.querySelector('.thL')||{}).textContent,ic:!!e.querySelector('svg.thI path,svg.thI circle'),sh:[...e.querySelectorAll('.rsh')].map(x=>x.textContent),soon:e.classList.contains('soon'),then:nav&&nav.then,col:e.querySelector('.thL')?getComputedStyle(e.querySelector('.thL')).color:null}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        st=await pg.evaluate("()=>route.steps.map(s=>({type:s.type,name:s.name,off:s.off}))")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        k=next(i for i,s in enumerate(st) if s['type']=='on ramp')
        la,lo,hh=at(st[k]['off']-250)
        await goto(pg,la,lo,hd=hh,speed=14,zoom=1,tilt=50,wait=900)
        await fix(pg,la,lo,hh,14);await pg.wait_for_timeout(600)
        q=await pg.evaluate(SUB)
        t('„Potem:” z ikoną następnego manewru i tablicami A4, 5',q['lbl']=='Potem:' and q['ic'] and q['sh']==['A4','5'] and not q['soon'],q)
        t('tekst linii bez podwójnych spacji: „Potem: Jedź prosto · A4 5”',q['tx']=='Potem: Jedź prosto · A4 5' and q['then']=='Potem: Jedź prosto · A4 DK5',q)
        await pg.screenshot(path=f'{OUT}/t_then.png')
        # „Zaraz potem:” – następny manewr 100 m za obecnym
        q=await pg.evaluate("(k)=>{const s=route.steps;window.__o=s[k+1].off;s[k+1].off=s[k].off+100;navUpdate();setBanner('ok','x','y');return 1}",k)
        q=await pg.evaluate(SUB)
        t('„Zaraz potem:” (bursztynowe), gdy następny manewr jest do 150 m za obecnym',q['lbl']=='Zaraz potem:' and q['soon'] and q['col'] and q['col']!='rgba(0, 0, 0, 0)',q)
        await pg.screenshot(path=f'{OUT}/t_soon.png')
        await pg.evaluate("(k)=>{route.steps[k+1].off=window.__o;navUpdate();setBanner('ok','x','y')}",k)
        q=await pg.evaluate(SUB)
        t('po powrocie – znów „Potem:”',q['lbl']=='Potem:' and not q['soon'],q)
        # podmieniony nav.then (inny kod / testy) – zwykły tekst
        q=await pg.evaluate("()=>{const th=nav.then;nav.then='Potem: Skręć w prawo';setBanner('ok','a','b');const r=$('sub').textContent;nav.then=th;setBanner('ok','a','b');return r}")
        t('podmieniony tekst „Potem” – pokazany dosłownie',q=='Potem: Skręć w prawo',q)
        # przystanek po drodze: godzina przyjazdu na przystanek i do celu
        q=await pg.evaluate("""()=>{const s=route.steps,al=route.along,j=s.findIndex(x=>x.off>al+2000);const v={type:'arrive',mod:'',name:'',dist:0,dur:0,off:al+1800};s.splice(j,0,v);barTrip();
          const a=$('bsub').textContent;s.splice(j,1);barTrip();return {a,b:$('bsub').textContent}}""")
        t('z przystankiem: „przystanek GG:MM · cel GG:MM”; bez – jak dotąd',re.fullmatch(r'przystanek \d\d:\d\d · cel \d\d:\d\d.*',q['a'] or '') is not None and re.match(r'[\d,]+ km · przyjazd \d\d:\d\d',q['b'] or '') is not None,q)
        # „Potem: przystanek po drodze” z ikoną celu
        q=await pg.evaluate("""()=>{const s=route.steps,i=nav.i;const v={type:'arrive',mod:'',name:'',dist:0,dur:0,off:s[i].off+400};s.splice(i+1,0,v);navUpdate();setBanner('ok','a','b');
          const e=$('sub'),r={tx:e.textContent,ic:!!e.querySelector('svg.thI')};s.splice(i+1,1);navUpdate();setBanner('ok','a','b');return r}""")
        t('„Potem: przystanek po drodze” z ikoną',q['tx']=='Potem: przystanek po drodze' and q['ic'],q)
        await b.close()
    t.end()
asyncio.run(main())
