# Wersja 241: większe bazowe przybliżenie przy aucie (domyślnie ×1,45) i wybór w ustawieniach (małe / średnie / duże / bardzo duże).
# APP=/tmp/app/v241.html VER="wersja 241" python3 t_v241.py
import asyncio,sys,os,math
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v241.html');VER=os.environ.get('VER','wersja 241')
A=(51.1079,17.0385);B=(51.1175,16.9900)
SC="()=>({cur:Math.round(scaleCur*1000)/1000,tgt:Math.round(scaleTgt*1000)/1000,base:Math.round(scaleBase*1000)/1000,mul:zoomMul,pref:zoomPref})"
async def drive(pg,la,lo,hd,v,n=4):
    k=111195*math.cos(math.radians(la))
    for i in range(n):
        la+=v*math.cos(math.radians(hd))/111195;lo+=v*math.sin(math.radians(hd))/k
        await fix(pg,la,lo,hd,v);await pg.wait_for_timeout(350)
    return la,lo
async def main():
    async with async_playwright() as p:
        # 1) domyślnie (bez zapisanego wyboru): ×1,45
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP,ls={'ortoOn':'false'})
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=1200)
        await pg.evaluate("()=>{setZoom(1);updRecenter()}");await fix(pg,A[0],A[1],90,0);await pg.wait_for_timeout(400)
        r=await pg.evaluate(SC);P('postój',r)
        t('domyślnie na postoju: 2,8 px/m × 1,45 = 4,06 (dotąd 2,8)',abs(r['tgt']-4.06)<.01 and r['pref']==1.45,r)
        la,lo=await drive(pg,A[0],A[1],90,11.1)   # 40 km/h, bez trasy (bez zbliżenia przed skrętem)
        r=await pg.evaluate(SC);P('40 km/h',r)
        t('domyślnie przy 40 km/h: 2,05 × 1,45 = 2,97 px/m',abs(r['tgt']-2.9725)<.01,r)
        # ustawienie w „Wygląd i mapa”
        u=await pg.evaluate("""()=>{openSettings();setCat('look');const s=$('zoomSel'),g=s.closest('.sc')||s.parentElement;const vis=s.offsetParent!==null;
          const o=[...s.options].map(x=>[x.value,x.textContent]),lab=(s.closest('label')||{}).textContent||'';closeSettings();return {vis,val:s.value,o,lab,inLook:!!s.closest('[data-cat="look"],#g_look')||vis}}""")
        P('ustawienie',u)
        t('Ustawienia → Wygląd i mapa: „Przybliżenie mapy w czasie jazdy” (małe, średnie, duże, bardzo duże), wybrane „średnie”',u['vis'] and u['val']=='1.45' and [x[0] for x in u['o']]==['1','1.45','2.1','3'] and (all(x[1].startswith('Przybliżenie mapy w czasie jazdy: ') for x in u['o']) or (u['lab'].startswith('Przybliżenie mapy w czasie jazdy') and [x[1] for x in u['o']]==['Małe','Średnie','Duże','Bardzo duże'])),u)   # (wersja 246) opis w wierszu, w opcjach same wartości
        # zmiana działa od razu (bez nowego odczytu GPS) i zostaje zapamiętana
        r=await pg.evaluate("()=>{const s=$('zoomSel');s.value='1';s.onchange();return {tgt:Math.round(scaleTgt*1000)/1000,ls:localStorage.getItem('zoomPref')}}")
        t('„małe”: od razu 2,05 px/m przy 40 km/h (jak dotąd), zapamiętane',abs(r['tgt']-2.05)<.01 and r['ls']=='1',r)
        r=await pg.evaluate("()=>{const s=$('zoomSel');s.value='2.1';s.onchange();return {tgt:Math.round(scaleTgt*1000)/1000}}")
        t('„duże”: od razu 2,05 × 2,1 = 4,305 px/m',abs(r['tgt']-4.305)<.01,r)
        await drive(pg,la,lo,90,11.1,2)
        r=await pg.evaluate(SC)
        t('„duże” zostaje przy kolejnych odczytach GPS',abs(r['tgt']-4.305)<.01,r)
        # ręczne „+” i powrót „do auta” – wraca do wybranego przybliżenia
        await pg.evaluate("()=>{$('zin').click()}");await pg.wait_for_timeout(200)
        r1=await pg.evaluate(SC)
        await pg.evaluate("()=>{$('recenter').click()}");await pg.wait_for_timeout(2500)
        r2=await pg.evaluate(SC);P('+ i do auta',r1,r2)
        t('„+” zbliża dalej (×1,45), „do auta” wraca do wybranego „duże” (nie do dawnego)',abs(r1['tgt']-min(5,4.305*1.45))<.02 and r2['mul']==1 and abs(r2['tgt']-4.305)<.01,(r1,r2))
        await pg.reload();await pg.wait_for_timeout(2500)
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=1000)
        await pg.evaluate("()=>{setZoom(1)}");await fix(pg,A[0],A[1],90,0);await pg.wait_for_timeout(400)
        r=await pg.evaluate("()=>({v:$('zoomSel').value,tgt:Math.round(scaleTgt*1000)/1000})")
        t('po ponownym uruchomieniu: „duże” wybrane, na postoju 2,8 × 2,1 = 5,88 → na rysowanej mapie najwyżej 5 px/m',r['v']=='2.1' and abs(r['tgt']-5)<.01,r)
        t('bez błędów strony i aplikacji',not [l for l in logs if l.startswith('pageerror')] and await pg.evaluate("()=>errLog.length")==0,[l for l in logs][:3])
        await b.close()
        # 2) zdjęcia lotnicze: bez granicy 5 px/m; nieprawidłowa zapisana wartość → domyślne
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP,ls={'ortoOn':'true','zoomPref':'3'})
        await goto(pg,A[0],A[1],hd=90,speed=0,zoom=1,tilt=50,wait=1200)
        await pg.evaluate("()=>{setZoom(1)}");await fix(pg,A[0],A[1],90,0);await pg.wait_for_timeout(400)
        r=await pg.evaluate(SC)
        t('zdjęcia lotnicze, „bardzo duże”: na postoju 2,8 × 3 = 8,4 px/m',abs(r['tgt']-8.4)<.01,r)
        await b.close()
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP,ls={'ortoOn':'false','zoomPref':'7'})
        r=await pg.evaluate("()=>({pref:zoomPref,v:$('zoomSel').value})")
        t('zapisana nieprawidłowa wartość („7”) – przybliżenie domyślne „średnie”',r=={'pref':1.45,'v':'1.45'},r)
        await b.close()
        # 3) widok całej trasy nie zależy od wybranego przybliżenia
        res={}
        for zp in ('1','2.1'):
            b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP,ls={'ortoOn':'false','zoomPref':zp})
            await goto(pg,A[0],A[1],hd=270,speed=0,zoom=1,tilt=50,wait=1200)
            await plan(pg,B[0],B[1]);await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000);await pg.wait_for_timeout(2500)   # (wersja 301) najpierw gotowa trasa – przy zimnym starcie liczy się dłużej niż 2,5 s
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}$('ovBtn').click()}");await pg.wait_for_timeout(3500)
            res[zp]=await pg.evaluate("()=>({tgt:scaleTgt,ovw:!!ovw})")
            await b.close()
        P('widok trasy',res)
        t('widok całej trasy: ta sama skala przy „małe” i „duże”',res['1']['ovw'] and res['2.1']['ovw'] and abs(res['1']['tgt']/res['2.1']['tgt']-1)<.02,res)
    t.end()
asyncio.run(main())
