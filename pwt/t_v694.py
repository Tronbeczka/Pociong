# Wersja 694: limity domyślne według kraju – autostrada bez tagu: PL 140, CZ/SK/AT/HU/SI 130, CH 120, LT 130 (XI–III 110), DE bez ograniczenia (0);
# kraj nieznany – D…/M… 130, inaczej 140; szary znak „poza zabudową”: DE i AT 100, CH 80, reszta 90, w zabudowie i na osiedlowych 50;
# drogi szybkiego ruchu bez tagu: w Polsce (i poza obsługiwanymi krajami) 120, za granicą – bez znaku; buildSP – kraj z położenia drogi
import asyncio,sys,os,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v694.html');VER=os.environ.get('VER','wersja 694')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        q=await pg.evaluate("()=>typeof limMw==='function'?[limMw('PL'),limMw('CZ'),limMw('SK'),limMw('AT'),limMw('HU'),limMw('SI'),limMw('CH'),limMw('DE'),limMw(null,'D1'),limMw(null,'A4'),limMw(null,'M1;E 60')]:null")
        t('autostrada bez tagu: PL 140, CZ/SK/AT/HU/SI 130, CH 120, DE 0 (bez ograniczenia); nieznany kraj: D1 130, A4 140, M1 130',q==[140,130,130,130,130,130,120,0,130,140,130],q)
        if q is None:
            await b.close();t.end();return
        m=datetime.date.today().month
        lt=await pg.evaluate("()=>limMw('LT')")
        t('Litwa: 130 (kwiecień–październik), 110 (listopad–marzec) – dziś '+str(lt),lt==(110 if m>=11 or m<=3 else 130),lt)
        d=await pg.evaluate("()=>[limDefCtry('PL','pr',false),limDefCtry('DE','pr',false),limDefCtry('AT','sc',false),limDefCtry('CH','tr',false),limDefCtry('CZ','pr',false),limDefCtry(null,'pr',false),limDefCtry('DE','pr',true),limDefCtry('DE','rs',false),limDefCtry('PL','mw',false),limDefCtry(null,'mw',false),limDefCtry('DE','mw',false),limDefCtry('CZ','mw',false)]")
        t('szary znak: poza zabudową PL 90, DE 100, AT 100, CH 80, CZ 90, nieznany 90; w zabudowie i na osiedlowych 50; szybkiego ruchu: PL i nieznany 120, DE i CZ – bez znaku',
          d==[90,100,100,80,90,90,50,50,120,120,None,None],d)
        s=await pg.evaluate("""()=>{const g=(la,lo)=>[{lat:la,lon:lo},{lat:la+0.01,lon:lo}];const SP=buildSP({elements:[
            {type:'way',id:1,tags:{highway:'motorway',ref:'A9'},geometry:g(48.30,11.60)},{type:'way',id:2,tags:{highway:'motorway',ref:'D1'},geometry:g(49.60,16.40)},
            {type:'way',id:3,tags:{highway:'motorway',ref:'A4'},geometry:g(50.30,18.90)},{type:'way',id:4,tags:{highway:'motorway',ref:'A1',maxspeed:'110'},geometry:g(48.20,15.00)},
            {type:'way',id:5,tags:{highway:'motorway',ref:'A1'},geometry:g(48.20,15.00)},{type:'way',id:6,tags:{highway:'primary',ref:'B2'},geometry:g(48.30,11.60)}]},50,15);return SP.map(e=>e.v)}""")
        t('dane limitów (buildSP): niemiecka A9 bez tagu – 0, czeska D1 – 130, polska A4 – 140, austriacka A1 z tagiem 110 – 110, bez tagu – 130; droga bez tagu – brak',s==[0,130,140,110,130,None],s)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
