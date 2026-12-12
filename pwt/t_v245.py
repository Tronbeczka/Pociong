# Wersja 245: wygląd „Semafor” – ekran jazdy: grafitowy baner z czytelną hierarchią, bursztyn z ciemnym tekstem, jednolite przyciski.
# APP=/tmp/app/v245.html VER="wersja 245" python3 t_v245.py
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v245.html');VER=os.environ.get('VER','wersja 245')
LUM="""(c)=>{const m=c.match(/[\\d.]+/g).map(Number);const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(m[0])+.7152*f(m[1])+.0722*f(m[2])}"""
# kolor tła banera (próbka z obrazu: środek prawej części, nad pasem „Potem”) i kolor tekstu
SAMPLE="""async()=>{const b=$('banner').getBoundingClientRect(),st=document.querySelector('#big .st');return {x:Math.round(b.right-14),y:Math.round(b.top+12),tx:getComputedStyle(st||$('big')).color}}"""
async def px(pg,x,y):
    import io
    from PIL import Image
    im=Image.open(io.BytesIO(await pg.screenshot(clip={'x':x,'y':y,'width':1,'height':1}))).convert('RGB')
    return im.getpixel((0,0))
def lum(c):
    f=lambda v:(v/255)/12.92 if v/255<=.03928 else ((v/255+.055)/1.055)**2.4
    return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])
def contrast(a,b):
    la,lb=lum(a),lum(b);return (max(la,lb)+.05)/(min(la,lb)+.05)
def rgb(s):
    import re;m=[float(v) for v in re.findall(r'[\d.]+',s)][:3];return tuple(int(v) for v in m)
async def nav_scene(p,w,h,night=False):
    b,pg,logs=await launch(p,w=w,h=h,lat=51.1079,lon=17.0385,night=night,app=APP)
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
    await plan(pg,51.0905,17.0680);await pg.wait_for_timeout(2500)
    await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
    await goto(pg,51.1079,17.0385,hd=30,speed=11,zoom=1,tilt=50,wait=1500)
    return b,pg,logs
FS="""()=>{const q=s=>document.querySelector(s),fs=e=>e?parseFloat(getComputedStyle(e).fontSize):0,r=e=>{if(!e)return null;const x=e.getBoundingClientRect();return [x.left,x.top,x.width,x.height].map(Math.round)};
 return {big:$('big').textContent,vb:(q('#big .vb')||{}).textContent||null,st:(q('#big .st')||{}).textContent||null,dist:$('dist').textContent,sub:$('sub').textContent,
  fsDist:fs($('dist')),fsVb:fs(q('#big .vb')),fsSt:fs(q('#big .st')),fsSub:fs($('sub')),inl:$('big').style.fontSize,ban:r($('banner')),subR:r($('sub')),
  vis:id=>0}}"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await nav_scene(p,390,844)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        r=await pg.evaluate(FS);P('nav',json.dumps(r,ensure_ascii=False))
        t('wskazówka: tekst całości bez zmian, czasownik i ulica osobno („Skręć w lewo” · „Oławska”)',' · ' in r['big'] and r['vb'] and r['st'] and r['big']==r['vb']+' · '+r['st'],r)
        t('czytelność: odległość ≥ 32 px, ulica ≥ 24 px, czasownik ≥ 15 px, „Potem” ≥ 14 px (dotąd 19 / 13 / 13 px)',r['fsDist']>=32 and r['fsSt']>=24 and r['fsVb']>=15 and r['fsSub']>=14,r)
        # długi tytuł stanu nie zmniejsza już wskazówek (dotąd .84em zostawało na #big)
        await pg.evaluate("()=>{setBanner('ok','0 przejazdów kolejowych','W najbliższych 1,2 km wg danych, które mamy','Brak przejazdów kolejowych w najbliższych 1,2 km')}")
        r=await pg.evaluate(FS)
        t('po długim tytule stanu wskazówka nadal duża (bez zmniejszenia do 84%)',r['inl']=='' and r['fsSt']>=24,r)
        # ten sam tekst – bez przebudowy (te same węzły)
        same=await pg.evaluate("()=>{const a=document.querySelector('#big .st');setBanner('ok','0 przejazdów kolejowych','W najbliższych 1,2 km wg danych, które mamy','Brak przejazdów kolejowych w najbliższych 1,2 km');return a===document.querySelector('#big .st')}")
        t('ten sam tekst wskazówki – bez przebudowy elementów (co sekundę ten sam baner)',same)
        # kolory: grafit (ok), bursztyn z ciemnym tekstem (warn), czerwień z białym (bad)
        res={}
        for lv,tt,sb in (('ok',None,None),('warn','Przejazd kolejowy','Za 350 m'),('bad','Nadjeżdża pociąg','Pociąg za 40 s')):
            # stan banera zamrożony na czas pomiaru (bez tego bieżąca wskazówka nawigacji wraca po chwili)
            if tt:await pg.evaluate("([l,a,s])=>{window.__sb=window.__sb||setBanner;__sb(l,a,s);setDist('350 m');setBanner=()=>{}}",[lv,tt,sb])
            else:await pg.evaluate("()=>{window.__sb=window.__sb||setBanner;__sb('ok','0 przejazdów kolejowych','x','y');setBanner=()=>{}}")
            await pg.wait_for_timeout(450)
            sm=await pg.evaluate(SAMPLE);bg=await px(pg,sm['x'],sm['y']);tx=rgb(sm['tx'])
            await pg.evaluate("()=>{setBanner=window.__sb}")
            res[lv]=(bg,tx,round(contrast(bg,tx),1))
        P('kolory',res)
        t('baner nawigacji grafitowy (ciemny), biały tekst – kontrast ≥ 12',lum(res['ok'][0])<.04 and res['ok'][2]>=12,res['ok'])
        t('przejazd: bursztyn z ciemnym tekstem – kontrast ≥ 8 (dotąd biały na pomarańczowym ok. 3:1)',res['warn'][0][0]>200 and res['warn'][0][1]>130 and res['warn'][0][2]<90 and res['warn'][2]>=8,res['warn'])
        t('pociąg: czerwień z białym tekstem – kontrast ≥ 4',res['bad'][0][0]>170 and res['bad'][0][1]<90 and res['bad'][2]>=4,res['bad'])
        # pas „Potem” znika, gdy pusty
        r=await pg.evaluate("()=>{$('sub').textContent='';return getComputedStyle($('sub')).display}")
        t('pusty pas pod banerem jest ukryty',r=='none',r)
        # przyciski po prawej: 50 px, zaokrąglone kwadraty (kompas okrągły), bez nachodzenia
        r=await pg.evaluate("()=>['compass','setfab','repfab','sndfab'].map(id=>{const e=$(id),c=getComputedStyle(e);return [id,e.offsetTop,e.offsetTop+e.offsetHeight,e.offsetWidth,c.borderTopLeftRadius]})")   # offset – kompas się obraca, prostokąt obróconego elementu jest większy
        P('prawa kolumna',r)
        ok=all(abs(x[3]-50)<=1 for x in r) and r[0][4]=='50%' and all(x[4]=='16px' for x in r[1:]) and all(r[i+1][1]-r[i][2]>=6 for i in range(3))
        t('prawa kolumna: 50 px, kompas okrągły, reszta zaokrąglone kwadraty, odstępy ≥ 6 px',ok,r)
        t('bez błędów (390×844)',(await pg.evaluate("errLog.filter(e=>!/Photon/.test(e.s)).length"))==0 and not logs,(await pg.evaluate("errLog.map(e=>[e.s,e.m])"),logs[:3]))
        await b.close()
        # bez trasy: zegar w pasku dolnym bez zielonego koloru
        b,pg,logs=await launch(p,lat=51.1079,lon=17.0385,app=APP)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1200)
        r=await pg.evaluate("()=>({c:getComputedStyle($('bmain')).color,ink:getComputedStyle(document.body).getPropertyValue('--u-ink').trim(),t:$('bmain').textContent})")
        t('bez trasy: duży napis paska (godzina) w kolorze tekstu, nie zielony',rgb(r['c'])[1]-rgb(r['c'])[0]<40,r)
        await b.close()
        # poziomo: podgląd skrzyżowania nie nachodzi na znak ograniczenia, baner niski
        b,pg,logs=await nav_scene(p,844,390)
        r=await pg.evaluate("()=>{const a=$('jp').getBoundingClientRect(),l=$('lim').getBoundingClientRect(),bn=$('banner').getBoundingClientRect(),sh=e=>getComputedStyle(e).display!=='none';return {jp:[a.left,a.top,a.right,a.bottom].map(Math.round),lim:[l.left,l.top,l.right,l.bottom].map(Math.round),jpOn:sh($('jp')),limOn:sh($('lim')),ban:Math.round(bn.height)}}")
        ov=r['jpOn'] and r['limOn'] and not(r['jp'][2]<=r['lim'][0] or r['lim'][2]<=r['jp'][0] or r['jp'][3]<=r['lim'][1] or r['lim'][3]<=r['jp'][1])
        P('poziomo',r)
        t('poziomo 844×390: podgląd skrzyżowania nie nachodzi na znak ograniczenia, baner ≤ 100 px',not ov and r['ban']<=100,r)
        t('bez błędów (poziomo)',(await pg.evaluate("errLog.filter(e=>!/Photon/.test(e.s)).length"))==0 and not logs)
        await b.close()
        # niski ekran 375×667: wyszukiwanie i mikrofon zostają na ekranie przy podglądzie skrzyżowania
        b,pg,logs=await nav_scene(p,375,667)
        r=await pg.evaluate("()=>{const v=id=>{const e=$(id);if(!e)return false;const c=getComputedStyle(e),x=e.getBoundingClientRect();return c.display!=='none'&&c.visibility!=='hidden'&&x.height>20&&x.bottom<=vpH()};return {srch:v('srchfab'),mic:v('mic'),jp:getComputedStyle($('jp')).display,ban:Math.round($('banner').getBoundingClientRect().height)}}")
        P('375×667',r)
        t('375×667 z podglądem skrzyżowania: wyszukiwanie i mikrofon widoczne, baner ≤ 105 px',r['srch'] and r['mic'] and r['ban']<=105,r)
        await b.close()
        # noc: grafit, bursztyn ciemniejszy
        b,pg,logs=await nav_scene(p,390,844,night=True)
        r=await pg.evaluate("()=>{setDist('350 m');setBanner('warn','Przejazd kolejowy','Za 350 m');const c=getComputedStyle($('banner'));return {bg:c.backgroundImage,w1:getComputedStyle(document.body).getPropertyValue('--z-w1').trim()}}")
        t('noc: bursztyn ciemniejszy niż w dzień (nie oślepia)',r['w1']=='#f2b02c' and 'rgb(242, 176, 44)' in r['bg'],r)
        await b.close()
    t.end()
if __name__=="__main__":asyncio.run(main())
