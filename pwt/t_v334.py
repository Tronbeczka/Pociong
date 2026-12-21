# Wersja 334: „najbliższy szpital”, „gdzie jest apteka” (OpenStreetMap na żądanie), „jedź do najbliższego szpitala”, „wezwij pomoc” – karta „Gdzie jestem” z 112
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v334.html');VER=os.environ.get('VER','wersja 334')
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent),ic:(()=>{const d=document.createElement('div');for(const k of ['hosp','pill']){d.innerHTML=icoSvg(k);if($('evIc').innerHTML===d.innerHTML)return k}return '?'})()}:null"
async def ask(pg,txt,n=1,ms=20000):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("(n)=>window.__sp.length>=n",n):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate(TOAST)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("""()=>{window.__q=[];fetchOverpass=async q=>{window.__q.push(q);const la=last.lat,lo=last.lon;
          if(!window.__H)window.__H={lat:la+0.02,lon:lo};
          return {elements:/hospital/.test(q)?[{type:'node',id:1,lat:la+0.02,lon:lo,tags:{amenity:'hospital',name:'Szpital Wojewódzki'}},{type:'way',id:2,center:{lat:la+0.05,lon:lo},tags:{amenity:'hospital',name:'Szpital Daleki'}}]
            :/pharmacy/.test(q)?[{type:'node',id:3,lat:la+300/111195,lon:lo,tags:{amenity:'pharmacy',name:'Apteka Pod Lwem'}},{type:'node',id:4,lat:la-900/111195,lon:lo,tags:{amenity:'pharmacy'}}]:[]}}}""")
        sp,q=await ask(pg,'najbliższy szpital')
        t('„najbliższy szpital”: „Najbliższy szpital: Szpital Wojewódzki, 2 kilometry stąd.”',sp==['Najbliższy szpital: Szpital Wojewódzki, 2 kilometry stąd.'],sp)
        t('… podpowiedź „Szpital w pobliżu” z „Prowadź”, ikona szpitala',q and q['t1']=='Szpital w pobliżu' and q['t2']=='Szpital Wojewódzki · 2,2 km stąd' and q['b']==['Prowadź'] and q['ic']=='hosp',q)
        qs=await pg.evaluate("()=>window.__q.slice()")
        t('… zapytanie: szpitale z izbą przyjęć w promieniu 30 km',len(qs)==1 and 'around:30000' in qs[0] and 'amenity=hospital' in qs[0] and 'emergency!=no' in qs[0],qs)
        sp,q=await ask(pg,'gdzie jest szpital')
        t('drugie pytanie – z pamięci (bez nowego zapytania)',sp==['Najbliższy szpital: Szpital Wojewódzki, 2 kilometry stąd.'] and await pg.evaluate("()=>window.__q.length")==1,sp)
        sp,q=await ask(pg,'gdzie jest apteka')
        t('„gdzie jest apteka”: „Najbliższa apteka: Apteka Pod Lwem, 300 metrów stąd.”, ikona apteki',sp==['Najbliższa apteka: Apteka Pod Lwem, 300 metrów stąd.'] and q and q['ic']=='pill' and q['t1']=='Apteka w pobliżu',(sp,q))
        sp,q=await ask(pg,'wezwij pomoc')
        r=await pg.evaluate("()=>({b:getComputedStyle($('xBoard')).display,h:$('xBoard').querySelector('h3')&&$('xBoard').querySelector('h3').textContent,tel:!!$('xTel')})")
        t('„wezwij pomoc”: karta „Gdzie jestem” z „Zadzwoń 112” i podpowiedź',sp==['Pokazuję, gdzie jesteś. Dotknij „Zadzwoń 112”, aby połączyć się z numerem alarmowym.'] and r['b']!='none' and r['h']=='Gdzie jestem' and r['tel'],(sp,r))
        await pg.evaluate("()=>{try{$('xBoardX').click()}catch(e){}}")
        sp,q=await ask(pg,'jedź do najbliższego szpitala')
        ok=False
        for _ in range(80):
            ok=await pg.evaluate("()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,window.__H.lat,window.__H.lon)<100")
            if ok:break
            await pg.wait_for_timeout(250)
        t('„jedź do najbliższego szpitala”: „Wyznaczam trasę: Szpital Wojewódzki, 2 kilometry stąd.” i trasa do szpitala (bez szukania adresu)',sp[:1]==['Wyznaczam trasę: Szpital Wojewódzki, 2 kilometry stąd.'] and ok,(sp,ok))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
