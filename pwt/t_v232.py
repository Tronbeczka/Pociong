# Wersja 232: przyciski i karty nad zdjęciami lotniczymi – ciemne, lekko przejrzyste (klasa body.orto); bez zdjęć i nocą – jak dotąd.
# APP=/tmp/app/v232.html VER="wersja 232" python3 t_v232.py
import asyncio,sys,os,math,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v232.html');VER=os.environ.get('VER','wersja 232')
HUD=['setfab','repfab','sndfab','srchfab','mic','compass','tilt','zoomb','bar','speed','info']
# kolory tła i tekstu (tło złożone z kolorem pod spodem: białe zdjęcie i czarne – najgorsze przypadki), kontrast WCAG
COL="""(ids)=>{const P=s=>{const m=s.match(/rgba?\\(([^)]+)\\)/);if(!m)return null;const a=m[1].split(',').map(Number);return [a[0],a[1],a[2],a.length>3?a[3]:1]};
  const lum=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
  const mix=(c,u)=>[0,1,2].map(i=>c[i]*c[3]+u[i]*(1-c[3]));const cr=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
  const o={};for(const id of ids){const e=document.getElementById(id);if(!e){o[id]=null;continue}const cs=getComputedStyle(e),bg=P(cs.backgroundColor),tx=P(cs.color);
    const tEl=id==='speed'?document.getElementById('spd'):id==='bar'?document.getElementById('bmain'):e,tc=P(getComputedStyle(tEl).color);
    o[id]={bg:cs.backgroundColor,tx:getComputedStyle(tEl).color,lw:bg?lum(mix(bg,[255,255,255])):null,crW:bg&&tc?cr(mix(bg,[255,255,255]),tc):null,crB:bg&&tc?cr(mix(bg,[0,0,0]),tc):null,vis:e.offsetParent!==null||getComputedStyle(e).position==='fixed'}}
  return o}"""
async def boot(p,la,lo,orto=True,night=False):
    L={'ortoOn':'true' if orto else 'false','wxMap':'false'}
    b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls=L,night=night)
    await pg.evaluate("()=>{ortoOn=false}")
    await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
    await pg.reload(wait_until='domcontentloaded')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.evaluate("(n)=>{if(night!==n){night=n;applyNight()}}",night)
    return b,pg,logs
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        G.M['hr']='full'
        # --- dzień, zdjęcia ---
        b,pg,logs=await boot(p,la,lo,True)
        cls0=await pg.evaluate("document.body.classList.contains('orto')")
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800);await G.waitHR(pg,40)
        t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
        t('zdjęcia włączone: klasa orto od pierwszej klatki (bez przeskoku z białych kart)',cls0,cls0)
        st=await pg.evaluate("()=>({o:document.body.classList.contains('orto'),full:ortoFull,show:ortoShow})")
        t('zdjęcia na mapie: klasa orto',st['o'] and st['full'],st)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(4000)
        for _ in range(3):await fix(pg,la,lo,hd,13);await pg.wait_for_timeout(400)
        c=await pg.evaluate(COL,HUD);P('zdjęcia:',{k:(v['bg'],v['tx'],round(v['lw'],3) if v and v['lw'] is not None else None) for k,v in c.items() if v})
        dark=[k for k,v in c.items() if v and v['lw'] is not None and v['lw']>.06]
        t('przyciski i karty ciemne (nawet nad białym zdjęciem jasność tła ≤ 0,06)',not dark,{k:c[k] for k in dark})
        low=[k for k,v in c.items() if v and v['crW'] is not None and (v['crW']<4.5 or v['crB']<4.5)]
        t('tekst i znaki czytelne: kontrast ≥ 4,5 nad białym i nad czarnym zdjęciem',not low,{k:(c[k]['crW'],c[k]['crB'],c[k]['tx']) for k in low})
        lim=await pg.evaluate("getComputedStyle(document.getElementById('lim')).backgroundColor")
        t('znak ograniczenia prędkości bez zmian (biała tarcza)',lim in ('rgb(255, 255, 255)','rgba(255, 255, 255, 1)'),lim)
        bn=await pg.evaluate("getComputedStyle(document.getElementById('banner')).backgroundImage")
        t('baner przejazdu bez zmian (jak na rysowanej mapie: grafitowy od wersji 245)','rgb(38, 45, 56)' in bn,bn[:120])
        # stany: prędkość ponad limit, pasek danych z ostrzeżeniem, kolor czasu dojazdu
        await pg.evaluate("()=>{$('speed').classList.add('over');$('info').classList.add('warn')}")
        s2=await pg.evaluate("""()=>({sp:getComputedStyle($('speed')).backgroundColor,spd:getComputedStyle($('spd')).color,inf:getComputedStyle($('info')).backgroundColor,inft:getComputedStyle($('info')).color,bm:getComputedStyle($('bmain')).color})""")
        P('stany:',s2)
        t('prędkość ponad limit: ciemnoczerwone tło, jasnoczerwone cyfry',s2['sp'].startswith('rgba(94, 27, 22') and s2['spd']=='rgb(255, 138, 128)',s2)
        t('pasek danych z ostrzeżeniem: ciemnobursztynowy z jasnym tekstem',s2['inf'].startswith('rgba(64, 47, 12') and s2['inft']=='rgb(255, 217, 138)',s2)
        t('czas dojazdu: jasna zieleń (jak nocą)',s2['bm']=='rgb(95, 214, 138)',s2)
        await pg.evaluate("()=>{$('speed').classList.remove('over');$('info').classList.remove('warn')}")
        await pg.screenshot(path='/tmp/shots/v232_orto.png')
        # wyłączenie zdjęć: od razu jasne karty; włączenie – znów ciemne
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=false;e.onchange()}");await pg.wait_for_timeout(1500)   # przejście kolorów 0,15–0,3 s (po wyłączeniu zdjęć mapa rysuje się od nowa)
        c2=await pg.evaluate(COL,['setfab','bar']);o2=await pg.evaluate("document.body.classList.contains('orto')")
        t('zdjęcia wyłączone: białe karty (jak dotąd)',not o2 and c2['setfab']['bg']=='rgb(255, 255, 255)' and c2['bar']['bg']=='rgb(255, 255, 255)',(o2,c2))
        await pg.evaluate("()=>{const e=$('ortoCb');e.checked=true;e.onchange()}");await pg.wait_for_timeout(1500)
        o3=await pg.evaluate("document.body.classList.contains('orto')")
        t('zdjęcia znów włączone: ciemne karty',o3,o3)
        t('brak błędów strony',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
        # --- poza Polską (rysowana mapa): na starcie klasa orto z wyprzedzeniem, po ok. 2 s bez zdjęć – jasne karty ---
        b,pg,logs=await boot(p,52.5163,13.3777,True)
        await goto(pg,52.5163,13.3777,hd=0,speed=0,zoom=1.0,tilt=0,wait=200)
        t0=time.time();seq=[]
        for i in range(16):
            seq.append((round(time.time()-t0,1),await pg.evaluate("document.body.classList.contains('orto')"),await pg.evaluate("ortoFull")))
            await pg.wait_for_timeout(300)
        P('Berlin:',seq)
        c=await pg.evaluate(COL,['setfab','bar'])
        t('poza Polską (rysowana mapa): jasne karty',seq[-1][1] is False and seq[-1][2] is False and c['setfab']['bg']=='rgb(255, 255, 255)',(seq,c['setfab']['bg']))
        t('brak błędów strony (poza Polską)',not [l for l in logs if 'pageerror' in l],logs[:5])
        await b.close()
        # --- dzień, bez zdjęć: jak dotąd ---
        b,pg,logs=await boot(p,la,lo,False)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800)
        c=await pg.evaluate(COL,['setfab','compass','zoomb','bar','speed','info'])
        o=await pg.evaluate("document.body.classList.contains('orto')")
        t('rysowana mapa: bez klasy orto, białe karty jak dotąd (pasek danych z ostrzeżeniem – jasnobursztynowy)',not o and all(v['bg']=='rgb(255, 255, 255)' for k,v in c.items() if k!='info') and c['info']['bg'] in ('rgb(255, 255, 255)','rgb(255, 243, 212)'),(o,{k:v['bg'] for k,v in c.items()}))
        await b.close()
        # --- noc, zdjęcia: wygląd nocny bez zmian ---
        b,pg,logs=await boot(p,la,lo,True,night=True)
        await goto(pg,la,lo,hd=0,speed=0,zoom=1.0,tilt=0,wait=800);await G.waitHR(pg,40)
        c=await pg.evaluate(COL,['setfab','bar','speed'])
        o=await pg.evaluate("[document.body.classList.contains('orto'),document.body.classList.contains('night')]")
        P('noc:',o,{k:v['bg'] for k,v in c.items()})
        t('noc ze zdjęciami: wygląd nocny bez zmian (tło #1e222a)',o==[True,True] and all(v['bg']=='rgb(30, 34, 42)' for v in c.values()),(o,{k:v['bg'] for k,v in c.items()}))
        t('brak błędów strony (noc)',not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
        await b.close()
    t.end()
if __name__=='__main__':asyncio.run(main())
