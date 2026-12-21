# Wersja 337: „czy są korki?”, „czy są fotoradary?”, „jak szybko jadę?”, „która godzina?”, „głośniej” / „ciszej”, „co teraz?”,
# „ile kilometrów do celu?”, „jaka to ulica?”, „najbliższa stacja”, „przejazd”, „zabierz mnie do domu”
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v337.html');VER=os.environ.get('VER','wersja 337')
async def ask(pg,txt,n=1,ms=12000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("(n)=>window.__sp.length>=n",n):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(200)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x,v){(window.__sp=window.__sp||[]).push(x);window.__sv=v;return o.apply(this,arguments)};places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05}}")
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=500)
        await fix(pg,51.1079,17.0385,0,14);await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{limV=null;limShow=0;updLimit=()=>{}}")
        sp=await ask(pg,'jak szybko jadę')
        t('„jak szybko jadę”: „Jedziemy 50 kilometrów na godzinę.”',sp==['Jedziemy 50 kilometrów na godzinę.'],sp)
        await pg.evaluate("()=>{limV=50;limShow=Date.now()}")
        sp=await ask(pg,'jaka prędkość')
        t('… z ograniczeniem: „… Ograniczenie: 50.”',sp==['Jedziemy 50 kilometrów na godzinę. Ograniczenie: 50.'],sp)
        sp=await ask(pg,'która godzina')
        t('„która godzina”: „Jest GG:MM.”',len(sp)==1 and re.match(r'^Jest \d\d:\d\d\.$',sp[0]),sp)
        await pg.evaluate("()=>{window.__cams=cams;cams=[{id:'c1',lat:last.lat+600/111195,lon:last.lon,dir:0,ms:'50'},{id:'c2',lat:last.lat-500/111195,lon:last.lon}]}")
        sp=await ask(pg,'czy są fotoradary')
        t('bez trasy, w jeździe: fotoradar przed autem – „Fotoradar za 600 metrów, ograniczenie 50 kilometrów na godzinę.” (ten z tyłu pominięty)',sp==['Fotoradar za 600 metrów, ograniczenie 50 kilometrów na godzinę.'],sp)
        await pg.evaluate("()=>{$('camShow').checked=false}")
        sp=await ask(pg,'fotoradar')
        t('fotoradary wyłączone: „Fotoradary są wyłączone w ustawieniach mapy.”',sp==['Fotoradary są wyłączone w ustawieniach mapy.'],sp)
        await pg.evaluate("()=>{$('camShow').checked=true;cams=window.__cams}")
        # głośność
        await pg.evaluate("()=>{for(const id of ['volTrain','volNav','volRoad']){$(id).value=9}volTrain=volNav=volRoad=.9}")
        sp=await ask(pg,'głośniej');r=await pg.evaluate("()=>({t:volTrain,n:volNav,r:volRoad,ls:localStorage.getItem('volNav'),v:window.__sv})")
        t('„głośniej”: wszystkie głośności 1,0, zapamiętane, odpowiedź już głośniej',sp==['Głośniej.'] and r['t']==1 and r['n']==1 and r['r']==1 and r['ls']=='1' and r['v']==1,(sp,r))
        sp=await ask(pg,'głośniej')
        t('przy największej: „Głośność jest już największa. Możesz zwiększyć głośność multimediów w telefonie.”',sp==['Głośność jest już największa. Możesz zwiększyć głośność multimediów w telefonie.'],sp)
        sp=await ask(pg,'ciszej');r=await pg.evaluate("()=>({t:volTrain,n:volNav,r:volRoad})")
        t('„ciszej”: wskazówki i komunikaty drogowe 0,9, ostrzeżenia o pociągach bez zmian',sp==['Ciszej.'] and r['n']==0.9 and r['r']==0.9 and r['t']==1,(sp,r))
        # z trasą
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        r=await pg.evaluate("""()=>{const R=route,j0=R.jam,d0=R.delay,al=R.along||0,J=new Array(R.pts.length-1).fill(0);
          for(let i=0;i<R.pts.length-1;i++){const a=R.cum[i];if(a>=al+1000&&a<al+1800)J[i]=3;if(a>=al+5000&&a<al+5600)J[i]=4}
          window.__sp=[];R.jam=J;R.delay=360;window.voiceCmd('czy są korki');R.jam=null;window.voiceCmd('korki');R.jam=j0;R.delay=d0;return window.__sp.slice()}""")
        t('„czy są korki”: „Korek za kilometr, na odcinku około … metrów. Dalej na trasie jeszcze jeden korek. Opóźnienie około 6 minut.”',len(r)==2 and re.match(r'^Korek za (kilometr|\d+ metrów), na odcinku około \d+ metrów\. Dalej na trasie jeszcze jeden korek\. Opóźnienie około 6 minut\.$',r[0]) is not None,r)
        t('bez danych o ruchu: „Brak danych o ruchu na tej trasie.”',len(r)==2 and r[1]=='Brak danych o ruchu na tej trasie.',r)
        r=await pg.evaluate("()=>{const o=slCams;slCams=R=>[{al:(R.along||0)+800,avg:false,lim:50,len:null},{al:(R.along||0)+3000,avg:true,lim:70,len:2000}];window.__sp=[];try{window.voiceCmd('gdzie jest fotoradar')}finally{slCams=o}return window.__sp.slice()}")
        t('z trasą: „Fotoradar za 800 metrów, ograniczenie 50 kilometrów na godzinę. Na trasie są 2 fotoradary.”',r==['Fotoradar za 800 metrów, ograniczenie 50 kilometrów na godzinę. Na trasie są 2 fotoradary.'],r)
        r=await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('co teraz');window.voiceCmd('ile kilometrów do celu');return {sp:window.__sp.slice(),n:navRepeatTxt(),e:etaText()}}")
        t('„co teraz” – jak „powtórz”; „ile kilometrów do celu” – jak „ile do celu”',len(r['sp'])==2 and r['sp'][0]==r['n'] and r['sp'][1][:14]==r['e'][:14],r)
        sp=await ask(pg,'gdzie jest najbliższa stacja')
        t('„gdzie jest najbliższa stacja” – stacja paliw („Na trasie przed nami nie ma stacji paliw.”)',sp==['Na trasie przed nami nie ma stacji paliw.'],sp)
        sp=await ask(pg,'przejazd')
        t('samo „przejazd” – najbliższy przejazd',len(sp)==1 and (sp[0].startswith('Najbliższy przejazd kolejowy za ') or sp[0]=='Nie widzę przejazdów kolejowych w pobliżu'),sp)
        await ask(pg,'jaka to ulica',1,7000)
        r=await pg.evaluate("()=>({b:getComputedStyle($('xBoard')).display,h:($('xBoard').querySelector('h3')||{}).textContent})")
        t('„jaka to ulica” – karta „Gdzie jestem”',r['b']!='none' and r['h']=='Gdzie jestem',r)
        await pg.evaluate("()=>{try{$('xBoardX').click()}catch(e){}}")
        sp=await ask(pg,'zabierz mnie do domu',2,20000)
        t('„zabierz mnie do domu” – jak „jedź do domu”',sp[:2]==['Prowadzę do domu','Trasa do domu gotowa'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
