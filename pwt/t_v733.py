# Wersja 733: jazda z przyczepą – Bośnia i Hercegowina, Serbia, Czarnogóra, Macedonia Północna (80), Bułgaria (70 / 100; ekspresowe ostrożnie 70), Rumunia
# (80 / 90 / 120), Litwa (90), Łotwa (80 / 90), Luksemburg (75 / 90), Szwecja, Norwegia, Finlandia (80), Belgia (do 3,5 t – jak samochód, cięższy 90 na autostradach): znak – Serbia autostrada 130 → 80, Bułgaria 140 → 100, ekspresowa 120 → 70, krajowa 90 → 70, Rumunia 130 → 120, ekspresowa 100 → 90, krajowa 90 → 80;
# Kosowo – nadal bez danych (szary); ustawienia – opis z nowymi krajami; planer Nisz → Sofia – „Z przyczepą:” Serbia i Bułgaria; przypomnienia przed granicą
# (6 krajów, także Kosowo → Serbia) nie są ucięte (320×568)
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v733.html');VER=os.environ.get('VER','wersja 733')
OUT='/tmp/shots/v733';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v728.py').read();i=src.index('\nasync def main(');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v728.html');VER=os.environ.get('VER','wersja 728')","APP=None;VER=None"),'t728','exec'),M)
K=M['K'];Q=M['Q'];SIGN=M['SIGN'];TOW=M['TOW']
RSW=[{'highway':'motorway','ref':'A1','maxspeed':'130'},{'highway':'primary','maxspeed':'80'}]
BGW=[{'highway':'motorway','ref':'A1','maxspeed':'140'},{'highway':'trunk','motorroad':'yes','ref':'I-1','maxspeed':'120'},{'highway':'primary','maxspeed':'90'}]
ROW=[{'highway':'motorway','ref':'A1','maxspeed':'130'},{'highway':'trunk','motorroad':'yes','ref':'DEx12','maxspeed':'100'},{'highway':'primary','maxspeed':'90'}]
XKW=[{'highway':'motorway','ref':'R7','maxspeed':'130'}]
LTW=[{'highway':'motorway','ref':'A1','maxspeed':'130'},{'highway':'primary','maxspeed':'90'}];SEW=[{'highway':'motorway','ref':'E4','maxspeed':'120'},{'highway':'primary','maxspeed':'100'}]
BEW=[{'highway':'motorway','ref':'E40','maxspeed':'120'},{'highway':'primary','maxspeed':'70'}]
def v3(r):return [x[:3] for x in r]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true','trlOn':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        if not await pg.evaluate("()=>typeof TRL_C!=='undefined'&&!!TRL_C.RO"):
            t('przyczepa – kraje bałkańskie (TRL_C)',False);await b.close();t.end();return
        info=await pg.evaluate("()=>$('trlInfo').textContent")
        t('ustawienia – opis: „Limity zestawu aplikacja zna w prawie wszystkich obsługiwanych krajach – poza Estonią, Grecją, Albanią i Kosowem, gdzie znak z limitem dla samochodu jest szary.”','Limity zestawu aplikacja zna w prawie wszystkich obsługiwanych krajach – poza Estonią, Grecją, Albanią i Kosowem, gdzie znak z limitem dla samochodu jest szary.' in info,info)
        ok=False
        for _ in range(40):
            if await pg.evaluate("()=>!!(vec&&vecData)"):ok=True;break
            await pg.wait_for_timeout(250)
        await pg.evaluate(TOW,[True,False])
        rs=await pg.evaluate(SIGN,[44.50,20.60,RSW,10]);bg=await pg.evaluate(SIGN,[42.60,24.50,BGW,10]);ro=await pg.evaluate(SIGN,[44.60,25.80,ROW,10]);xk=await pg.evaluate(SIGN,[42.55,21.05,XKW,10])
        t('znak: Serbia 130 → 80, 80; Bułgaria 140 → 100, ekspresowa 120 → 70, 90 → 70; Rumunia 130 → 120, ekspresowa 100 → 90, 90 → 80; Kosowo – 130 na szaro (bez danych)',
          ok and v3(rs)==[[80,False,True],[80,False,True]] and v3(bg)==[[100,False,True],[70,False,True],[70,False,True]] and v3(ro)==[[120,False,True],[90,False,True],[80,False,True]] and v3(xk)==[[130,True,True]],(rs,bg,ro,xk))
        lt=await pg.evaluate(SIGN,[54.70,25.00,LTW,10]);se=await pg.evaluate(SIGN,[59.30,17.50,SEW,10]);be=await pg.evaluate(SIGN,[50.90,4.00,BEW,10])
        await pg.evaluate(TOW,[True,True]);be2=await pg.evaluate(SIGN,[50.90,4.00,BEW,10]);await pg.evaluate(TOW,[True,False])
        t('znak: Litwa 130 → 90, 90; Szwecja 120 → 80, 100 → 80; Belgia zestaw do 3,5 t – jak samochód (120, 70), cięższy – 120 → 90, 70',
          [x[0] for x in lt]==[90,90] and [x[0] for x in se]==[80,80] and v3(be)==[[120,False,True],[70,False,True]] and [x[0] for x in be2]==[90,70] and not any(x[1] for x in lt+se+be2),(lt,se,be,be2))
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,[(43.32,21.90),(43.15,22.59),(42.93,23.00),(42.70,23.32)],f'{nx}-07-15T10:00');z=await pg.evaluate(Q['ZC'])
        s=[c for c in z['C'] if c and c[0]=='Serbia'];g=[c for c in z['C'] if c and c[0]=='Bułgaria']
        t('planer Nisz → Sofia: Serbia – „Z przyczepą: 80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach.”, Bułgaria – „70 …, 100 na autostradach.”',
          ok and bool(s) and bool(g) and s[0][2]=='Z przyczepą: 80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach.' and g[0][2]=='Z przyczepą: 70 poza obszarem zabudowanym, 100 na autostradach.',(ok,z))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        b,pg,logs=await launch(p,w=320,h=568,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','trlOn':'true'})
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
        bad=[];tx={}
        for k,f in (('BA',None),('RS',None),('RS','XK'),('ME',None),('MK',None),('BG',None),('RO',None),('LT',None),('LV',None),('SE',None),('NO',None),('FI',None),('BE',None),('LU',None)):
            o=await pg.evaluate("([k,f])=>{const t=bdTx(k,f);evToast('🏁 Za 2,9 km: '+CTRY_NM[k],t,null,20000);const e=$('evT2');return {k,t,clip:e.scrollHeight>e.clientHeight+1}}",[k,f])
            tx[k+('<'+f if f else '')]=o['t']
            if o['clip']:bad.append(o)
            await pg.wait_for_timeout(40)
        t('przypomnienia: Bułgaria „Limity z przyczepą: 70 poza zabudową, 100 na autostradach. Potrzebna e‑winieta.”, Rumunia „… 120 na autostradach. Potrzebna e‑winieta (rovinieta).”, Kosowo → Serbia',
          tx.get('BG')=='Limity z przyczepą: 70 poza zabudową, 100 na autostradach. Potrzebna e‑winieta.' and tx.get('RO')=='Limity z przyczepą: 80 poza zabudową, 120 na autostradach. Potrzebna e‑winieta (rovinieta).'
          and tx.get('RS<XK')=='Limity z przyczepą: 80 poza zabudową i na autostradach. Serbia może nie wpuścić z Kosowa.' and tx.get('MK')=='Limity z przyczepą: 80 poza zabudową i na autostradach. Potrzebna Zielona Karta.'
          and tx.get('LT')=='Limity z przyczepą: 90 poza zabudową i na autostradach.' and tx.get('SE')=='Limity z przyczepą: 80 poza zabudową i na autostradach.' and tx.get('NO')=='Limity z przyczepą: 80 poza zabudową i na autostradach.' and tx.get('LV')=='Limity z przyczepą: 80 poza zabudową, 90 na autostradach.' and tx.get('LU')=='Limity z przyczepą: 75 poza zabudową, 90 na autostradach.' and tx.get('FI')=='Limity z przyczepą: 80 poza zabudową i na autostradach.' and tx.get('BE','').startswith('Limity: '),tx)
        await pg.evaluate(TOW,[True,True]);o=await pg.evaluate("()=>{const t=bdTx('BE');evToast('🏁 Za 2,9 km: Belgia',t,null,20000);const e=$('evT2');return {t,clip:e.scrollHeight>e.clientHeight+1}}")
        t('Belgia, zestaw cięższy: „Limity z przyczepą: 90 na autostradach i drogach ekspresowych.” (nie jest ucięte)',o['t'].startswith('Limity z przyczepą: 90 na autostradach i drogach ekspresowych.') and not o['clip'],o)
        t('320×568: okienka przypomnień z przyczepą nie są ucięte (13 krajów i Kosowo → Serbia)',not bad,bad)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (320×568)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
