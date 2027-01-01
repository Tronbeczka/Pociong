# Wersja 724: karta trasy w planerze – znaczek „Zielona Karta” (podpowiedź z krajami), gdy trasa prowadzi przez Macedonię Północną albo Albanię:
# Podgorica → Tirana – „Zielona Karta: Albania”; Wrocław → Skopje → Saloniki – „Zielona Karta: Macedonia Północna”; Dubrownik → Kotor i Sofia → Saloniki
# – bez znaczka; dwie trasy (jedna przez Albanię) – znaczek tylko przy niej; kolor jak „E-winieta” (dzień i noc)
import asyncio,sys,os,json,math,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v724.html');VER=os.environ.get('VER','wersja 724')
OUT='/tmp/shots/v724';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v697.py').read();i=src.index('CASES=[');K={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v697.html');VER=os.environ.get('VER','wersja 697')","APP=None;VER=None"),'t697','exec'),K)
src=open('/tmp/pwt/t_v703.py').read();i=src.index('\nasync def main(');Q={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v703.html');VER=os.environ.get('VER','wersja 703')","APP=None;VER=None"),'t703','exec'),Q)
Q['K']=K
PT=[(42.44,19.26),(42.37,19.33),(42.32,19.44),(42.07,19.51),(41.33,19.82)]
PT2=[(42.44,19.26),(42.30,19.10),(42.10,19.10)]   # Podgorica → Bar (tylko Czarnogóra)
WG=[(51.10,17.03),(50.26,19.02),(49.50,18.97),(49.22,18.74),(47.50,19.04),(46.25,20.15),(44.79,20.45),(43.32,21.90),(43.00,21.95),(42.55,21.90),(42.31,21.65),(42.21,21.70),(42.13,21.71),(42.00,21.43),(41.72,21.78),(41.14,22.50),(41.11,22.56),(40.64,22.94)]
DK=[(42.65,18.09),(42.56,18.27),(42.47,18.45),(42.45,18.53),(42.51,18.69),(42.42,18.77)]
SG=[(42.70,23.32),(42.02,23.10),(41.42,23.35),(41.39,23.37),(41.08,23.55),(40.64,22.94)]
CH="""()=>[...$('altlist').querySelectorAll('.alt')].map(a=>[...a.querySelectorAll('.tg')].filter(x=>x.textContent==='Zielona Karta').map(x=>{const s=getComputedStyle(x);return {t:x.getAttribute('title'),bg:s.backgroundColor,c:s.color,toll:x.classList.contains('toll')}}))"""
async def plan2(pg,P,P2,dep):   # jak plan z t_v703, ale z drugą trasą od serwera (alternatywa)
    K['SC']['P']=P;K['SC']['P2']=P2;a=P[0];bb=P[-1]
    await goto(pg,a[0],a[1],hd=90,speed=0,zoom=1,tilt=50,wait=300)
    await pg.evaluate("(d)=>{try{clearRoute()}catch(e){}F.to.el.value='';F.to.pt=null;$('dep').value=d||'';showPlanner()}",dep or '');await pg.wait_for_timeout(300)
    await pg.evaluate("(x)=>{showSug([{title:'Cel',sub:'',label:'Cel testowy',lat:x[0],lon:x[1]}],'to');$('sug').firstChild.click()}",list(bb))
    for _ in range(100):
        if await pg.evaluate("(x)=>!!(planRoute.r&&F.to.pt&&Math.abs(F.to.pt.lat-x[0])<1e-6&&$('rinfo').textContent.includes('Trasa'))",list(bb)):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.10,lon=17.03,app=APP,night=night,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',K['osrm'])])
            N=' (noc)' if night else ''
            if not night:t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
            nx=datetime.date.today().year+1
            ok=await Q['plan'](pg,PT,f'{nx}-07-15T10:00');q=await pg.evaluate(CH)
            t(f'Podgorica → Tirana{N}: na karcie „Zielona Karta” (podpowiedź „Zielona Karta: Albania”, kolor ostrzeżenia jak „E-winieta”)',ok and len(q)==1 and len(q[0])==1 and q[0][0]['t']=='Zielona Karta: Albania' and q[0][0]['toll'],(ok,q))
            if not (q and q[0]):
                await b.close();t.end();return
            await pg.screenshot(path=f'{OUT}/karta_al{"_noc" if night else ""}_{VER.split()[-1]}.png')
            if night:
                await b.close();continue
            ok=await Q['plan'](pg,WG,f'{nx}-07-15T10:00');q=await pg.evaluate(CH)
            t('Wrocław → Skopje → Saloniki: „Zielona Karta: Macedonia Północna”',ok and q==[[{'t':'Zielona Karta: Macedonia Północna','bg':q[0][0]['bg'],'c':q[0][0]['c'],'toll':True}]] if q and q[0] else False,(ok,q))
            r=[]
            for P in (DK,SG):
                ok=await Q['plan'](pg,P,f'{nx}-07-15T10:00');r.append((ok,await pg.evaluate(CH)))
            t('Dubrownik → Kotor (Czarnogóra) i Sofia → Saloniki: bez znaczka',all(o and q==[[]] for o,q in r),r)
            ok=await plan2(pg,PT,PT2,f'{nx}-07-15T10:00')
            for _ in range(20):
                q=await pg.evaluate(CH)
                if len(q)==2:break
                await pg.wait_for_timeout(250)
            K['SC']['P2']=None
            t('dwie trasy (do Tirany i do Baru): znaczek tylko przy trasie przez Albanię',ok and len(q)==2 and len(q[0])+len(q[1])==1,(ok,q))
            err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
