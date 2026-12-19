# Wersja 289: „Gdzie jestem” – karta z adresem, drogą i kierunkiem, współrzędnymi i dokładnością, „Zadzwoń 112”, udostępnianie; polecenie głosowe „gdzie jestem”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v289.html');VER=os.environ.get('VER','wersja 289')
AXE=open('/tmp/axe/node_modules/axe-core/axe.min.js').read()
REV={'n':0}
async def photon(route):
    REV['n']+=1
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'properties':{'street':'Świętej Katarzyny','housenumber':'5','city':'Wrocław'}}]}))
CARD="()=>{const B=$('xBoard');return B.style.display!=='block'?null:{h:B.querySelector('h3').textContent,addr:($('whAddr')||{}).textContent,road:($('whRoad')||{}).textContent,ll:($('whLL')||{}).textContent,tel:($('xTel')||{}).getAttribute&&$('xTel').getAttribute('href'),tips:(B.querySelector('.xfn')||{}).textContent}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/reverse**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=10,zoom=1,tilt=50,wait=600)
        await fix(pg,51.1079,17.0385,30,10,acc=7)
        await pg.evaluate("()=>$('repfab').click()");await pg.wait_for_timeout(400)
        r=await pg.evaluate("()=>{const b=$('repSos');return b&&getComputedStyle(b).display!=='none'?b.textContent:null}")
        t('panel zgłoszeń: „Wypadek lub awaria – gdzie jestem, 112”',r=='Wypadek lub awaria – gdzie jestem, 112',r)
        await pg.evaluate("()=>$('repSos').click()");await pg.wait_for_timeout(200)
        c0=await pg.evaluate(CARD)
        t('karta „Gdzie jestem”: panel zgłoszeń schowany, 112',c0 and c0['h']=='Gdzie jestem' and c0['tel']=='tel:112' and await pg.evaluate("()=>$('repSheet').style.display")=='none',c0)
        for _ in range(20):
            c=await pg.evaluate(CARD)
            if c and c['addr']!='Ustalam adres…':break
            await pg.wait_for_timeout(250)
        t('adres z serwera (Photon): „Świętej Katarzyny 5, Wrocław”',c and c['addr']=='Świętej Katarzyny 5, Wrocław' and REV['n']>=1,(c,REV))
        t('współrzędne i dokładność: „51.10790, 17.03850 ±7 m”',c and c['ll']=='51.10790, 17.03850±7 m',c and c['ll'])
        lab=await pg.evaluate("()=>{const e=$('whRoad');return e?e.previousElementSibling.textContent:null}")
        exp=('Droga',c['road']) if c and c['road'] and ' · kierunek jazdy: ' in c['road'] else ('Kierunek jazdy','północny wschód')
        t('droga i kierunek jazdy (bez znanej drogi – sam „Kierunek jazdy: północny wschód”, bez „—”)',c and lab==exp[0] and c['road']==exp[1] and c['road'].endswith('północny wschód') and '—' not in c['road'],(lab,c and c['road']))
        await pg.evaluate("()=>{window.__cr=crInfo;crInfo=()=>({k:'A4|Autostrada Wolności',g:{rs:['A4'],nm:'Autostrada Wolności'}})}")
        await pg.evaluate("()=>{showWhere()}");await pg.wait_for_timeout(300)
        r=await pg.evaluate("()=>[$('whRoad').previousElementSibling.textContent,$('whRoad').textContent]")
        await pg.evaluate("()=>{crInfo=window.__cr}")
        t('znana droga: „Droga: A4 · Autostrada Wolności · kierunek jazdy: północny wschód”',r==['Droga','A4 · Autostrada Wolności · kierunek jazdy: północny wschód'],r)
        for _ in range(20):
            if await pg.evaluate("()=>$('whAddr').textContent!=='Ustalam adres…'"):break
            await pg.wait_for_timeout(250)
        t('wskazówki: światła awaryjne, kamizelka, trójkąt (100 m na autostradzie)',c and 'światła awaryjne' in c['tips'] and '100 m' in c['tips'],c and c['tips'])
        await pg.evaluate("()=>{window.__sh=null;Object.defineProperty(navigator,'share',{value:async o=>{window.__sh=o.text},configurable:true})}")
        await pg.evaluate("()=>$('whShr').click()");await pg.wait_for_timeout(300)
        sh=await pg.evaluate("()=>window.__sh")
        t('udostępnij: adres, droga z kierunkiem, współrzędne, link do mapy',sh and sh.startswith('Potrzebuję pomocy. Adres: Świętej Katarzyny 5, Wrocław. Droga: A4 · Autostrada Wolności, kierunek jazdy: północny wschód. ') and 'Współrzędne: 51.10790, 17.03850.' in sh and 'https://www.google.com/maps?q=51.10790,17.03850' in sh,sh)
        await pg.add_script_tag(content=AXE)
        v=await pg.evaluate("async()=>{const r=await axe.run('#xBoard',{rules:{region:{enabled:false}}});return r.violations.map(v=>v.id+':'+v.nodes.length+' '+v.nodes[0].target.join(' '))}")
        t('karta: bez naruszeń dostępności (axe)',v==[],v)
        await pg.evaluate("()=>$('xBoardX').click()")
        t('„Zamknij”',await pg.evaluate("()=>$('xBoard').style.display")=='none')
        # polecenie głosowe
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>window.voiceCmd('gdzie jestem')");await pg.wait_for_timeout(1500)
        sp=await pg.evaluate("()=>window.__sp")
        t('„gdzie jestem”: karta i odpowiedź z adresem i drogą',await pg.evaluate("()=>$('xBoard').style.display")=='block' and any(x.startswith('Jesteś przy: Świętej Katarzyny 5, Wrocław.') and x.endswith('Współrzędne są na ekranie.') for x in sp),sp)
        await pg.evaluate("()=>$('xBoardX').click()")
        # bez GPS
        await pg.evaluate("()=>{gpsOk=null;last=null;$('evToast').style.display='none'}")
        r=await pg.evaluate("()=>{const q=showWhere();return {q:q===null,b:$('xBoard').style.display,t:$('evT1').textContent}}")
        t('bez pozycji GPS: komunikat zamiast karty',r['q'] and r['b']=='none' and r['t']=='Brak pozycji GPS',r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
