# Wersja 729: jazda z przyczepą – czas przejazdu: emulator OSRM z dwiema trasami (A – dłuższa, autostradą 120 km/h; B – krótsza, 75 km/h); bez przyczepy
# najszybsza A; po włączeniu przy otwartym planerze – trasa od nowa: A wolniej (80 km/h w Polsce), najszybsza B (karty po kolei, „Najszybsza”), B bez zmian;
# jazda trasą A – czas trasy i czas do celu z poprawką; Austria 130 → 100 km/h; Francja (bez danych) – bez zmian; po wyłączeniu – czasy jak dotąd
import asyncio,sys,os,json,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v729.html');VER=os.environ.get('VER','wersja 729')
OUT='/tmp/shots/v729';os.makedirs(OUT,exist_ok=True)
src=open('/tmp/pwt/t_v718.py').read();i=src.index('\nasync def main(');F={};exec(compile(src[:i].replace("APP=os.environ.get('APP','/tmp/app/v718.html');VER=os.environ.get('VER','wersja 718')","APP=None;VER=None"),'t718','exec'),F)
SC={'R':[]}
def rt(P,v):
    R=F['seg'](P,30);co=[[y,x] for x,y in R];L=F['L'](R);I=lambda p:[{'location':[p[1],p[0]],'classes':[]}]
    st=[{'maneuver':{'type':'depart','location':co[0]},'mode':'driving','name':'Droga','ref':'','distance':L,'duration':L/v,'intersections':I(R[0])},
        {'maneuver':{'type':'arrive','location':co[-1]},'mode':'driving','name':'','ref':'','distance':0,'duration':0,'intersections':I(R[-1])}]
    return {'geometry':{'type':'LineString','coordinates':co},'distance':L,'duration':L/v,'legs':[{'steps':st}]}
async def osrm(r,req):
    alt='alternatives=true' in req.url
    R=[rt(P,v) for P,v in (SC['R'] if alt else SC['R'][:1])]
    await r.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'Ok','routes':R}))
A=[(51.10,17.03),(50.95,17.80),(50.67,17.93)];B=[(51.10,17.03),(50.67,17.93)]
LA=F['L'](F['seg'](A,30));LB=F['L'](F['seg'](B,30))
CARDS="()=>[...$('altlist').querySelectorAll('.alt')].map(a=>[(a.querySelector('.rct b')||{}).textContent,[...a.querySelectorAll('.tg')].map(x=>x.textContent).join('|'),+((a.querySelector('.arr')||{dataset:{}}).dataset.dur||0)])"
TOW="(a)=>{const [on,hv]=a;const e=$('trlOn'),h=$('trlHv');if(e.checked!==on)e.click();if(h.checked!==hv)h.click();return [e.checked,h.checked]}"
def fm(s):
    m=round(s/60);return f'{m} min' if m<60 else f'{m//60} h'+(f' {m%60} min' if m%60 else '')
async def waitR(pg,cond,n=80):
    for _ in range(n):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(150)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=A[0][0],lon=A[0][1],app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        if not await pg.evaluate("()=>typeof trlDurAll==='function'"):
            t('czas przejazdu z przyczepą (trlDurAll)',False);await b.close();t.end();return
        SC['R']=[(A,120/3.6),(B,75/3.6)]
        ok=await F['plan'](pg,A[0],A[-1]);ok=ok and await waitR(pg,"()=>$('altlist').querySelectorAll('.alt').length===2")
        c0=await pg.evaluate(CARDS)
        t(f'bez przyczepy: najszybsza A ({fm(LA/(120/3.6))}, autostrada), druga B ({fm(LB/(75/3.6))})',ok and len(c0)==2 and c0[0][0]==fm(LA/(120/3.6)) and 'Najszybsza' in c0[0][1] and c0[1][0]==fm(LB/(75/3.6)),c0)
        q=await pg.evaluate(TOW,[True,False])
        ok=await waitR(pg,"()=>!!(planRoute.r&&planRoute.r.d0!=null&&$('altlist').querySelectorAll('.alt').length===2)")
        await pg.wait_for_timeout(300)
        c1=await pg.evaluate(CARDS);r=await pg.evaluate("()=>({d:Math.round(planRoute.r.distance),t:planRoute.r.duration,d0:planRoute.r.d0,al:(planRoute.alts||[]).map(x=>[Math.round(x.distance),Math.round(x.duration)])})")
        tA=LA/(80/3.6);tB=LB/(75/3.6)
        t(f'z przyczepą (włączona przy otwartym planerze – trasa od nowa): najszybsza B ({fm(tB)}, bez zmian), A wolniej – {fm(tA)} (80 km/h zamiast 120)',
          ok and len(c1)==2 and c1[0][0]==fm(tB) and 'Najszybsza' in c1[0][1] and c1[1][0]==fm(tA) and abs(r['t']-tB)<2 and abs(r['d']-LB)<30 and abs(c1[1][2]-tA)<2,(ok,c1,r,round(tA),round(tB)))
        await pg.screenshot(path=f'{OUT}/karty_przyczepa_{VER.split()[-1]}.png')
        await pg.evaluate("()=>{const a=$('altlist').querySelectorAll('.alt');a[1].click()}");await pg.wait_for_timeout(500)
        sel=await pg.evaluate("()=>({d:Math.round(planRoute.r.distance),t:Math.round(planRoute.r.duration)})")
        await pg.evaluate("(p)=>{$('pick').style.display='flex';$('go').click()}",list(A[-1]))
        st=await waitR(pg,"()=>!!(route&&route.len>500&&!window.planPend&&!window.preview&&$('pick').style.display==='none')")
        q=await pg.evaluate("()=>({dur:route.dur,len:route.len,rem:routeRem(route)})")
        t(f'jazda trasą A: czas trasy i czas do celu z poprawką ({fm(tA)})',st and abs(sel['d']-LA)<30 and abs(q['dur']-tA)<3 and abs(q['rem']-tA)<60,(st,sel,q,round(tA)))
        await pg.screenshot(path=f'{OUT}/jazda_przyczepa_{VER.split()[-1]}.png')
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
        AT=[(48.20,16.00),(47.90,14.50)];FR=[(48.80,2.20),(48.50,3.00)]
        LT=F['L'](F['seg'](AT,30));LF=F['L'](F['seg'](FR,30))
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=AT[0][0],lon=AT[0][1],app=APP,ls={'wxMap':'false','xhint':'true','trlOn':'true'},routes=[('https://router.project-osrm.org/route/**',osrm)])
        SC['R']=[(AT,130/3.6)];ok=await F['plan'](pg,AT[0],AT[-1]);r1=await pg.evaluate("()=>planRoute.r&&[planRoute.r.duration,planRoute.r.d0]")
        t(f'Austria: autostrada 130 → 100 km/h ({fm(LT/(130/3.6))} → {fm(LT/(100/3.6))})',ok and r1 and abs(r1[0]-LT/(100/3.6))<2 and abs(r1[1]-LT/(130/3.6))<2,(ok,r1))
        await pg.evaluate(TOW,[True,True]);ok=await waitR(pg,"()=>!!(planRoute.r&&Math.abs(planRoute.r.duration-%.3f)<2)"%(LT/(80/3.6)));r4=await pg.evaluate("()=>planRoute.r&&planRoute.r.duration")
        t(f'Austria, zestaw cięższy (przełączony przy otwartym planerze – trasa od nowa): 80 km/h ({fm(LT/(80/3.6))})',ok,(r4,round(LT/(80/3.6))))
        await pg.evaluate(TOW,[True,False])   # zestaw do 3,5 t (we Francji od 730 cięższy ma dane)
        SC['R']=[(FR,130/3.6)];ok=await F['plan'](pg,FR[0],FR[-1]);r2=await pg.evaluate("()=>planRoute.r&&[planRoute.r.duration,planRoute.r.d0]")
        t('Francja (bez danych o przyczepie) – czas bez zmian',ok and r2 and abs(r2[0]-LF/(130/3.6))<2 and abs(r2[1]-LF/(130/3.6))<2,(ok,r2))
        await pg.evaluate(TOW,[False,False])
        SC['R']=[(AT,130/3.6)];ok=await F['plan'](pg,AT[0],AT[-1]);r3=await pg.evaluate("()=>planRoute.r&&[planRoute.r.duration,planRoute.r.d0==null]")
        t('po wyłączeniu przyczepy – czas jak dotąd (Austria 130 km/h)',ok and r3 and abs(r3[0]-LT/(130/3.6))<2 and r3[1],(ok,r3))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (Austria, Francja)',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
