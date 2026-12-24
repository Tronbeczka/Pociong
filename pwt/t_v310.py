# Wersja 310: polecenia głosowe – „prowadź do auta” (dotąd szukało adresu „auta”), „gdzie jest mój samochód”, w czasie jazdy tylko odległość do auta;
# „gdzie zaparkować” – parking (dotąd zaparkowane auto); „jedź do najbliższej stacji paliw / na parking” – od razu; „pokaż całą trasę”, „wróć do jazdy”;
# „o której dojadę”; tryb nocny / dzienny tylko na wyraźne polecenie („znajdź nocleg”, „dzień dobry” – bez zmiany); odpowiedź bez nazwy miejsca
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v310.html');VER=os.environ.get('VER','wersja 310')
TOAST="()=>$('evToast').style.display==='block'?{t1:$('evT1').textContent,t2:$('evT2').textContent,b:[...$('evB').children].map(x=>x.textContent),ic:$('evToast').dataset.k,pk:(()=>{const d=document.createElement('div');d.innerHTML=icoSvg('park');return $('evIc').innerHTML===d.innerHTML})()}:null"
PH=[]
async def photon(route):
    PH.append(route.request.url)
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[]}))
# (wersja 370: odpowiedź sprawdzana jako pierwsza wypowiedź – na trasie w tym samym czasie może paść wskazówka nawigacji, regresja 370)
async def say(pg,txt,wait=600):
    await pg.evaluate("()=>{window.__sp=[];$('evToast').style.display='none'}")
    await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()"),await pg.evaluate(TOAST)
async def settle(pg,cond,ms=12000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};localStorage.removeItem('park')}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        # --- zaparkowane auto (bez trasy)
        sp,q=await say(pg,'prowadź do auta')
        t('„prowadź do auta” bez zapisanego miejsca: podpowiedź „zapamiętaj parking”, bez szukania adresu',sp==['Brak zapisanego miejsca parkowania. Po zaparkowaniu powiedz „zapamiętaj parking”.'] and not PH,(sp,PH))
        sp,q=await say(pg,'zapamiętaj parking')
        t('„zapamiętaj parking”: „Zapisano miejsce parkowania”',sp==['Zapisano miejsce parkowania'],sp)
        sp,q=await say(pg,'gdzie jest mój samochód',900)
        br=await pg.evaluate("()=>({b:!!window.browse,t:(window.browseIt||{}).title})")
        t('„gdzie jest mój samochód”: podgląd zaparkowanego auta (dotąd: wyśrodkowanie mapy)',sp==['Pokazuję zaparkowane auto'] and br['b'] and br['t']=='Zaparkowane auto',(sp,br))
        await pg.evaluate("()=>$('brwBack').click()");await pg.wait_for_timeout(700)
        t('… powrót z podglądu',not await pg.evaluate("()=>!!window.browse"))
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        # --- miejsca w pobliżu (bez trasy)
        await pg.evaluate("()=>{nbC={lat:last.lat,lon:last.lon,at:Date.now(),L:[{id:5,kind:'parking',lat:last.lat+300/111195,lon:last.lon,name:'P+R Grabiszyńska'},{id:6,kind:'fuel',lat:last.lat-900/111195,lon:last.lon,name:''}]}}")
        sp,q=await say(pg,'gdzie zaparkować')
        t('„gdzie zaparkować” bez trasy: „Najbliższy parking: P+R Grabiszyńska, 300 metrów stąd.”',sp==['Najbliższy parking: P+R Grabiszyńska, 300 metrów stąd.'],sp)
        t('… podpowiedź „Parking w pobliżu” z „Prowadź” i „Więcej” (ikona parkingu)',q and q['t1']=='Parking w pobliżu' and q['t2']=='P+R Grabiszyńska · 300 m stąd' and q['b']==['Prowadź','Więcej'] and q['pk'],q)
        sp,q=await say(pg,'stacja paliw')
        t('stacja bez nazwy: „Najbliższa stacja paliw jest 900 metrów stąd.” (bez „Stacja paliw: Stacja paliw”)',sp==['Najbliższa stacja paliw jest 900 metrów stąd.'],sp)
        sp,q=await say(pg,'jedź do najbliższej stacji paliw',900)
        t('„jedź do najbliższej stacji paliw” bez trasy: „Wyznaczam trasę: Stacja paliw, 900 metrów stąd.”, bez szukania adresu',sp[:1]==['Wyznaczam trasę: Stacja paliw, 900 metrów stąd.'] and not PH,(sp,PH))
        ok=await settle(pg,"()=>!!route&&!!endPt&&!rerouting",40000)
        e=await pg.evaluate("()=>endPt&&dist(endPt.lat,endPt.lon,last.lat-900/111195,last.lon)")
        t('… trasa do stacji (cel przy stacji)',ok and e is not None and e<60,(ok,e))
        # --- z trasą
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav&&dist(endPt.lat,endPt.lon,51.03,16.77)<300",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        sp,q=await say(pg,'gdzie jest moje auto')
        r=await pg.evaluate("()=>({r:!!route,b:!!window.browse})")
        t('„gdzie jest moje auto” w czasie jazdy: tylko odległość, trasa zostaje',len(sp)==1 and sp[0].startswith('Zaparkowane auto jest ') and sp[0].endswith(' stąd.') and r['r'] and not r['b'],(sp,r))
        await pg.evaluate("()=>{const al=route.along||0,q=routeAt(route,al+2000);poi=[{id:7,kind:'fuel',lat:q[0],lon:q[1],name:'Orlen'}]}")
        sp,q=await say(pg,'jedź do najbliższej stacji paliw')
        t('„jedź do najbliższej stacji paliw” z trasą: „Dodaję przystanek: Orlen, za 2 kilometry.”',sp[:1]==['Dodaję przystanek: Orlen, za 2 kilometry.'],sp)
        ok=await settle(pg,"()=>viaList.some(v=>v.label==='Orlen')&&!rerouting",30000)
        t('… Orlen jako przystanek na trasie (cel bez zmian)',ok and await pg.evaluate("()=>dist(endPt.lat,endPt.lon,51.03,16.77)<300"))
        await pg.evaluate("()=>{poi=[{id:9,kind:'parking',lat:endPt.lat+100/111195,lon:endPt.lon,name:'Parking Rynek',fee:'yes'}]}")
        sp,q=await say(pg,'gdzie zaparkować')
        t('„gdzie zaparkować” z trasą: „Najbliższy parking przy celu: Parking Rynek, 100 metrów od celu, płatny.”',sp==['Najbliższy parking przy celu: Parking Rynek, 100 metrów od celu, płatny.'],sp)
        t('… podpowiedź „Parking przy celu” z „Prowadź” i „Więcej”',q and q['t1']=='Parking przy celu' and q['t2']=='Parking Rynek · 100 m od celu · płatny' and q['b']==['Prowadź','Więcej'],q)
        sp,q=await say(pg,'jedź na parking')
        t('„jedź na parking”: „Prowadzę na parking: Parking Rynek, 100 metrów od celu.”',sp[:1]==['Prowadzę na parking: Parking Rynek, 100 metrów od celu.'],sp)
        ok=await settle(pg,"()=>!!pkGoal&&!rerouting&&dist(endPt.lat,endPt.lon,51.03+100/111195,16.77)<400",30000)
        t('… prowadzenie na parking (prawdziwy cel zapamiętany)',ok,await pg.evaluate("()=>({pk:pkGoal,e:endPt,rr:rerouting})"))
        await pg.evaluate("()=>{poi=[{id:9,kind:'parking',lat:pkGoal.lat+100/111195,lon:pkGoal.lon,name:'Parking Rynek',fee:'yes'}]}")
        sp,q=await say(pg,'gdzie zaparkować')
        t('… potem „gdzie zaparkować”: „Prowadzę już do parkingu przy celu.”',sp==['Prowadzę już do parkingu przy celu.'],sp)
        # widok całej trasy
        sp,q=await say(pg,'pokaż całą trasę',2500)
        o=await pg.evaluate("()=>({ov:!!ovw,fc:!!freeCam})")
        t('„pokaż całą trasę”: widok całej trasy',sp[:1]==['Pokazuję całą trasę'] and o['ov'] and o['fc'],(sp,o))   # w czasie oczekiwania może się odezwać inny komunikat (np. ograniczenie prędkości)
        sp,q=await say(pg,'wróć do jazdy',2500)
        o=await pg.evaluate("()=>({ov:!!ovw,fc:!!freeCam})")
        t('„wróć do jazdy”: widok za autem',not o['ov'] and not o['fc'],o)
        # czas dojazdu
        sp,q=await say(pg,'o której dojadę')
        et=await pg.evaluate("()=>etaText()")
        t('„o której dojadę”: czas dojazdu (dotąd „Nie rozumiem”)',len(sp)==1 and et and sp[0][:14]==et[:14],(sp,et))
        sp,q=await say(pg,'kiedy będzie pociąg')
        t('„kiedy będzie pociąg” – nadal o pociągu, nie czas dojazdu',len(sp)==1 and sp[0][:14]!=et[:14],(sp,et))
        # tryb nocny / dzienny
        n0=await pg.evaluate("()=>!!night")
        sp,q=await say(pg,'znajdź nocleg')
        t('„znajdź nocleg” nie przełącza trybu nocnego',await pg.evaluate("()=>!!night")==n0 and sp and not sp[0].startswith('Tryb'),sp)   # (od wersji 363 „znajdź nocleg” szuka hotelu – dotąd „Nie rozumiem”)
        sp,q=await say(pg,'dzień dobry')
        t('„dzień dobry” nie przełącza trybu',await pg.evaluate("()=>!!night")==n0 and sp and (sp[0].startswith('Nie rozumiem') or sp[0].startswith('Dzień dobry!')),sp)   # od wersji 526 powitanie: „Dzień dobry! Powiedz na przykład…”
        sp,q=await say(pg,'włącz tryb nocny')
        t('„włącz tryb nocny”: noc',await pg.evaluate("()=>!!night") and sp[:1]==['Tryb nocny'],sp)
        sp,q=await say(pg,'tryb dzienny')
        t('„tryb dzienny”: dzień',not await pg.evaluate("()=>!!night") and sp[:1]==['Tryb dzienny'],sp)
        # przykłady poleceń
        await say(pg,'pomoc')
        L=await pg.evaluate("()=>[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent).join(' ')")
        t('przykłady: „Pokaż całą trasę”, „Jedź do najbliższej stacji”, „Gdzie zaparkować?”, „Gdzie jest moje auto?”',all(x in L for x in ('„Pokaż całą trasę”','„Jedź do najbliższej stacji”','„Gdzie zaparkować?”','„Gdzie jest moje auto?”')),L)
        await pg.evaluate("()=>{if($('dlg').classList.contains('open'))$('dlgOk').click()}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
