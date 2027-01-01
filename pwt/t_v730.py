# Wersja 730: jazda z przyczepą – Szwajcaria, Francja, Dania, Holandia: znak – Szwajcaria autostrada 120 → 80, krajowa 80; Francja zestaw do 3,5 t – jak samochód
# (130 pewny, bez szarego), cięższy 130 → 90, 80 → 80; Dania 130 → 80, cięższy – krajowa 80 → 70; Holandia 130 → 90, ekspresowa 100 → 90, krajowa 80; ustawienia –
# opis z nowymi krajami; planer Strasburg → Miluza → Bazylea (Francja – „zestaw do 3,5 t – jak samochód…”, Szwajcaria 80); przypomnienie przed granicą (Francja do 3,5 t – jak
# bez przyczepy, cięższy „80 poza zabudową, 90 na autostradach”; Szwajcaria, Dania, Holandia) nie jest ucięte (320×568)
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v730.html');VER=os.environ.get('VER','wersja 730')
OUT='/tmp/shots/v730';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v728.py').read();i=src.index('\nasync def main(');M={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v728.html');VER=os.environ.get('VER','wersja 728')","APP=None;VER=None"),'t728','exec'),M)
K=M['K'];Q=M['Q'];SIGN=M['SIGN'];TOW=M['TOW']
CHW=[{'highway':'motorway','ref':'A1','maxspeed':'120'},{'highway':'primary','maxspeed':'80'}]
FRW=[{'highway':'motorway','ref':'A6','maxspeed':'130'},{'highway':'primary','maxspeed':'80'}]
DKW=[{'highway':'motorway','ref':'E45','maxspeed':'130'},{'highway':'primary','maxspeed':'80'}]
NLW=[{'highway':'motorway','ref':'A12','maxspeed':'130'},{'highway':'trunk','motorroad':'yes','ref':'N11','maxspeed':'100'},{'highway':'primary','maxspeed':'80'}]
def v3(r):return [x[:3] for x in r]
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,ls={'wxMap':'false','xhint':'true','trlOn':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        if not await pg.evaluate("()=>typeof TRL_C!=='undefined'&&!!TRL_C.CH"):
            t('przyczepa – Szwajcaria, Francja, Dania, Holandia (TRL_C)',False);await b.close();t.end();return
        info=await pg.evaluate("()=>$('trlInfo').textContent")
        N733=str(VER).split()[-1].isdigit() and int(str(VER).split()[-1])>=733   # od 733 – także kraje bałkańskie
        t('ustawienia – opis: „… we Włoszech, w Szwajcarii, Francji, Danii i Holandii”'+(' (od 733 – „w prawie wszystkich obsługiwanych krajach – poza Estonią, …”)' if N733 else ''),
          ('Limity zestawu aplikacja zna w prawie wszystkich obsługiwanych krajach – poza Estonią, Grecją, Albanią i Kosowem, gdzie znak z limitem dla samochodu jest szary.' if N733 else 'we Włoszech, w Szwajcarii, Francji, Danii i Holandii – w innych krajach') in info,info)
        ok=False
        for _ in range(40):
            if await pg.evaluate("()=>!!(vec&&vecData)"):ok=True;break
            await pg.wait_for_timeout(250)
        await pg.evaluate(TOW,[True,False])
        ch=await pg.evaluate(SIGN,[47.05,7.60,CHW,10]);fr=await pg.evaluate(SIGN,[48.80,2.20,FRW,10]);dk=await pg.evaluate(SIGN,[55.70,9.50,DKW,10]);nl=await pg.evaluate(SIGN,[52.10,5.60,NLW,10])
        t('zestaw do 3,5 t: Szwajcaria 120 → 80, 80; Francja – jak samochód (130, 80, znak pewny); Dania 130 → 80, 80; Holandia 130 → 90, ekspresowa 100 → 90, 80; znaczek przyczepy',
          ok and v3(ch)==[[80,False,True],[80,False,True]] and v3(fr)==[[130,False,True],[80,False,True]] and v3(dk)==[[80,False,True],[80,False,True]] and v3(nl)==[[90,False,True],[90,False,True],[80,False,True]],(ch,fr,dk,nl))
        t('zapowiedź (limAt): Francja do 3,5 t – 130 (jak samochód), Holandia – 90',fr[0][3]==130 and nl[0][3]==90,(fr,nl))
        await pg.evaluate(TOW,[True,True])
        fr2=await pg.evaluate(SIGN,[48.80,2.20,FRW,10]);dk2=await pg.evaluate(SIGN,[55.70,9.50,DKW,10])
        t('zestaw cięższy: Francja 130 → 90, 80; Dania 130 → 80, krajowa 80 → 70',[x[0] for x in fr2]==[90,80] and [x[0] for x in dk2]==[80,70] and all(not x[1] for x in fr2+dk2),(fr2,dk2))
        await pg.evaluate(TOW,[True,False])
        nx=datetime.date.today().year+1
        ok=await Q['plan'](pg,[(48.58,7.75),(48.08,7.36),(47.75,7.34),(47.56,7.59)],f'{nx}-07-15T10:00');z=await pg.evaluate(Q['ZC'])   # przez Colmar i Miluzę (bez Niemiec)
        f=[c for c in z['C'] if c and c[0]=='Francja'];c=[c for c in z['C'] if c and c[0]=='Szwajcaria']
        t('planer Strasburg → Miluza → Bazylea: Francja – „zestaw do 3,5 t – jak samochód; cięższy – 80…, 90…”, Szwajcaria – „80 … (100 tylko dla zestawu z takim dopuszczeniem)”',
          ok and bool(f) and bool(c) and f[0][2]=='Z przyczepą: zestaw do 3,5 t – jak samochód; cięższy – 80 poza obszarem zabudowanym, 90 na drogach ekspresowych i autostradach.'
          and c[0][2]=='Z przyczepą: 80 poza obszarem zabudowanym, także na drogach ekspresowych i autostradach (100 tylko dla zestawu z takim dopuszczeniem).',(ok,z))
        await pg.evaluate("()=>{const e=$('zginfo');const d=e.querySelector('details');if(d)d.open=true;e.scrollIntoView({block:'center'})}");await pg.wait_for_timeout(150)
        await pg.screenshot(path=f'{OUT}/planer_fr_ch_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        b,pg,logs=await launch(p,w=320,h=568,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','trlOn':'true'})
        await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=300)
        bad=[];tx={}
        for hv in (False,True):
            await pg.evaluate(TOW,[True,hv])
            for k in ('CH','FR','DK','NL'):
                o=await pg.evaluate("(k)=>{const t=bdTx(k);evToast('🏁 Za 2,9 km: '+CTRY_NM[k],t,null,20000);const e=$('evT2');return {k,t,clip:e.scrollHeight>e.clientHeight+1}}",k)
                tx[k+('+' if hv else '')]=o['t']
                if o['clip']:bad.append(o)
                await pg.wait_for_timeout(40)
        car=await pg.evaluate("()=>'Limity: '+CTRY_LIM_T.FR+'. Fotoradary: bez ostrzeżeń (zakaz).'")
        t('przypomnienie: Francja do 3,5 t – jak bez przyczepy, cięższy – „Limity z przyczepą: 80 poza zabudową, 90 na autostradach.”; Szwajcaria, Dania (cięższy 70/80), Holandia',
          tx.get('FR')==car and tx.get('FR+')=='Limity z przyczepą: 80 poza zabudową, 90 na autostradach. Fotoradary: bez ostrzeżeń (zakaz).'
          and tx.get('CH')=='Limity z przyczepą: 80 poza zabudową i na autostradach. Fotoradary: bez ostrzeżeń (zakaz).' and tx.get('DK+')=='Limity z przyczepą: 70 poza zabudową, 80 na autostradach.'
          and tx.get('NL')=='Limity z przyczepą: 80 poza zabudową, 90 na autostradach.',tx)
        t('320×568: okienko przypomnienia nie jest ucięte (4 kraje, oba zestawy)',not bad,bad)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (320×568)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
