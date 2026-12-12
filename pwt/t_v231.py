# Wersja 231: mapa do samej góry ekranu – przezroczysty pasek stanu w aplikacji z ikony (black-translucent), układ z odstępem na pasek stanu (safe-area),
# przyciemnienie pod zegarem, tło strony w kolorze górnej krawędzi mapy (dla Safari). Pasek stanu iPhone'a symulowany przez CDP (Emulation.setSafeAreaInsetsOverride).
# APP=/tmp/app/v231.html VER="wersja 231" python3 t_v231.py
import asyncio,sys,os,math,time
sys.path.insert(0,'/tmp/pwt')
from h import *
t=T()
APP=os.environ.get('APP','/tmp/app/v231.html');VER=os.environ.get('VER','wersja 231')
TOP=59;BOT=34
async def inset(pg,top,bot):
    cdp=await pg.context.new_cdp_session(pg)
    await cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':top,'topMax':top,'left':0,'leftMax':0,'bottom':bot,'bottomMax':bot,'right':0,'rightMax':0}})
    await pg.wait_for_timeout(300);await pg.evaluate("()=>{try{window.fitUI&&window.fitUI()}catch(e){}}");await pg.wait_for_timeout(300)
    return cdp
RECTS="""()=>{const o={};for(const id of ['top','strip','info','compass','setfab','repfab','sndfab','banner','sbScrim','view']){const e=document.getElementById(id);if(!e)continue;const r=e.getBoundingClientRect(),cs=getComputedStyle(e);
  o[id]={t:Math.round(r.top*10)/10,b:Math.round(r.bottom*10)/10,h:Math.round(r.height*10)/10,d:cs.display,v:r.width>0&&r.height>0&&cs.display!=='none'&&cs.visibility!=='hidden'}}
  o.nb=document.body.classList.contains('noBanner');o.pad=getComputedStyle(document.getElementById('strip')).paddingTop;return o}"""
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=APP)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=0,wait=800)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        m=await pg.evaluate("document.querySelector('meta[name=apple-mobile-web-app-status-bar-style]').content")
        t('aplikacja z ikony: przezroczysty pasek stanu (black-translucent) – mapa pod zegarem',m=='black-translucent',m)
        # bez paska stanu (przeglądarka): układ jak dotąd
        r0=await pg.evaluate(RECTS);P('bez paska stanu:',r0)
        t('przeglądarka (bez odstępu na pasek stanu): pasek danych 6 px od góry jak dotąd, przyciemnienia brak',r0['nb'] and r0['pad']=='6px' and not r0['sbScrim']['v'],r0)
        # iPhone, aplikacja z ikony: pasek stanu 59 px
        await pg.evaluate("()=>document.body.classList.add('pwa')")
        CDP=await inset(pg,TOP,BOT)
        r=await pg.evaluate(RECTS);P('pasek stanu 59 px:',r)
        t('mapa od samej góry ekranu (pod paskiem stanu)',r['view']['t']==0,r['view'])
        hi=[k for k in ('compass','setfab','repfab','sndfab') if r.get(k) and r[k]['v'] and r[k]['t']<TOP+4]
        t('bez banera: pasek danych i ikony pod paskiem stanu, nie na nim (≥ 63 px od góry)',r['nb'] and r['pad']==f'{TOP+6}px' and not hi,(r['pad'],{k:r[k] for k in ('compass','setfab','repfab','sndfab') if k in r}))
        d=r['compass']['t']-r0['compass']['t']
        t('ikony przesunięte w dół dokładnie o wysokość paska stanu (59 px)',abs(d-TOP)<=1,d)
        t('przyciemnienie pod zegarem: 1,35 × wysokość paska stanu, nie łapie dotyku',r['sbScrim']['v'] and abs(r['sbScrim']['h']-TOP*1.35)<=1 and await pg.evaluate("getComputedStyle($('sbScrim')).pointerEvents")=='none',r['sbScrim'])
        el=await pg.evaluate("(()=>{const e=document.elementFromPoint(200,30);return e?e.id||e.tagName:null})()")
        t('dotyk pod paskiem stanu trafia w mapę (nie w przyciemnienie)',el!='sbScrim',el)
        await pg.screenshot(path='/tmp/shots/v231_inset_nobanner.png')
        # z trasą: baner pod paskiem stanu, tekst banera poniżej paska
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4000)
        for _ in range(3):await fix(pg,la,lo,hd,10);await pg.wait_for_timeout(400)
        r2=await pg.evaluate(RECTS)
        bt=await pg.evaluate("(()=>{const e=document.querySelector('#big .st')||document.getElementById('big');return e?e.getBoundingClientRect().top:null})()")   # (wersja 245) #big ma display:contents – mierzymy napis
        P('z trasą:',r2['banner'],'tekst banera',bt)
        t('z trasą: baner od góry ekranu, napis poniżej paska stanu',(not r2['nb']) and r2['banner']['t']<=0.5 and bt is not None and bt>=TOP,(r2['banner'],bt))
        await pg.screenshot(path='/tmp/shots/v231_inset_banner.png')
        # przeniesienie ikony do samej góry: zatrzymuje się pod paskiem stanu
        await pg.evaluate("()=>{const e=$('repfab');e.style.display=''}")
        q=await pg.evaluate("(()=>{const r=document.getElementById('compass').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()")
        await pg.mouse.move(q[0],q[1]);await pg.mouse.down();await pg.wait_for_timeout(700)
        for i in range(1,9):await pg.mouse.move(q[0]-20*i,q[1]-(q[1]-2)*i/8);await pg.wait_for_timeout(40)
        await pg.mouse.up();await pg.wait_for_timeout(300)
        ct=await pg.evaluate("(()=>{const e=document.getElementById('compass'),r=e.getBoundingClientRect();return {t:r.top,st:e.style.top,sat:getComputedStyle(document.documentElement).getPropertyValue('--sat'),cls:e.className,moved:e.classList.contains('moved')}})()")
        P('przeniesiony kompas:',ct)
        t('przeniesiona ikona nie wchodzi pod pasek stanu (≥ 63 px; kompas obrócony z mapą – liczy się jego pozycja, nie obrys)',ct['moved'] and float(ct['st'].replace('px',''))>=TOP+4-.01,ct)
        await pg.evaluate("()=>window.resetIcons()");await pg.wait_for_timeout(300)
        # kolor tła strony = górna krawędź mapy (Safari barwi nim pasek stanu)
        bg2=await pg.evaluate("()=>{topTint();return getComputedStyle(document.documentElement).backgroundColor}")
        await cam(pg,1.0,50);await pg.wait_for_timeout(1000)
        bg3=await pg.evaluate("()=>{topTint();return getComputedStyle(document.documentElement).backgroundColor}")
        pb=await pg.evaluate("()=>themePal(PAL.day).bg")
        P('tło strony: 2D',bg2,'3D',bg3,'tło mapy',pb)
        t('tło strony: w 3D kolor nieba u góry ekranu (188, 211, 236)',bg3=='rgb(188, 211, 236)',bg3)
        hx=pb.lstrip('#');exp='rgb(%d, %d, %d)'%(int(hx[0:2],16),int(hx[2:4],16),int(hx[4:6],16))
        t('tło strony: w 2D na rysowanej mapie – kolor tła mapy',bg2==exp,(bg2,exp))
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
