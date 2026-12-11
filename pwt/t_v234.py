# Wersja 234: napisy i ikonki na mapie dopasowane do zdjęć lotniczych – na zdjęciach (i nocą) jasne litery z ciemną obwódką, ikonki z miękkim cieniem,
# pociągi z cieniem zamiast białej poświaty; rysowana mapa w dzień bez zmian.
# APP=/tmp/app/v234.html VER="wersja 234" python3 t_v234.py
import asyncio,sys,os,math,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
t=T()
APP=os.environ.get('APP','/tmp/app/v234.html');VER=os.environ.get('VER','wersja 234')
XL,XO=51.1378168,17.0679643   # przejazd na ul. Czajkowskiego, droga ok. 320°
SCENE="""(a)=>{const [XL,XO,C2]=a;trains.length=0;
  trains.push({id:'IC 3504 Wrocław Gł. → Poznań',lat:XL+.00045,lon:XO+.0009,rt:true,heading:50},{id:'KD 66512 Jelenia Góra → Wrocław',lat:XL-.0006,lon:XO-.0011,rt:false,heading:230});
  nearTrainId='IC 3504 Wrocław Gł. → Poznań';cams.length=0;cams.push({id:9002,lat:C2[0],lon:C2[1],avg:true,role:'from'});const cb=$('camShow');if(cb)cb.checked=true}"""
# zapis stylu napisów z jednej klatki nakładki (mx) i mapy (płótno vmap)
REC="""()=>{const out={m:[],v:[]};
  const hook=(ctx,arr)=>{const st=ctx.strokeText,ft=ctx.fillText;ctx.strokeText=function(t,x,y){arr.push(['s',String(t),String(this.strokeStyle)]);return st.call(this,t,x,y)};
    ctx.fillText=function(t,x,y){arr.push(['f',String(t),String(this.fillStyle)]);return ft.call(this,t,x,y)};return ()=>{ctx.strokeText=st;ctx.fillText=ft}};
  const vc=$('vmap').getContext('2d'),u1=hook(mx,out.m),u2=hook(vc,out.v);try{vd=null;lastVt=0;drawMarkers()}finally{u1();u2()}   // drawMarkers maluje też mapę (drawVec → paintVec)
  return out}"""
def styl(rec,pref):
    s=[r[2] for r in rec if r[0]=='s' and r[1].startswith(pref)];f=[r[2] for r in rec if r[0]=='f' and r[1].startswith(pref)]
    return (s[0] if s else None,f[0] if f else None)
SPR="""()=>{const o={};for(const sh of [false,true]){const keep=ortoUIon;ortoUIon=sh;try{const sp=icSprite('lights',8,sgGfx,'lights'),r=sp.r,c=sp.cv.getContext('2d');
    const y=Math.round((sp.half+8+2.2)*r),x=Math.round(sp.half*r),d=c.getImageData(x,y,1,1).data;o[sh?'o':'v']={a:d[3],half:sp.half,keys:[...SG_SPR.keys()].filter(k=>k.startsWith('lights|8|')).length}}finally{ortoUIon=keep}}
  o.oKeys=[...SG_SPR.keys()].filter(k=>k.endsWith('|o')).length;return o}"""
TRN="""()=>{   // pociąg „InterCity” w znanym miejscu nakładki: kolor pikseli tuż za obrysem (poświata/cień)
  const keep=trainSkin;trainSkin='ic';const W=innerWidth,H=innerHeight;mx.clearRect(0,0,W,H);
  try{drawTrainSkin(100,100,14,{hd:-curRot,rt:true})}finally{trainSkin=keep}
  const r=Math.min(2,window.devicePixelRatio||1),k=mk.width/W,Wh=14*.82;let L=0,A=0,n=0;
  for(const dx of [Wh+2.5,-(Wh+2.5)]){const d=mx.getImageData(Math.round((100+dx)*k),Math.round(100*k),1,1).data;L+=(.2126*d[0]+.7152*d[1]+.0722*d[2]);A+=d[3];n++}
  mx.clearRect(0,0,W,H);return {lum:L/n,a:A/n}}"""
async def boot(p,la,lo,orto,night=False):
    b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false','zoomPref':'1'},night=night)   # scena ułożona przy dawnym przybliżeniu (od wersji 241 domyślnie ×1,45) – przejazd 200 m przed autem w połowie ekranu
    await pg.evaluate("()=>{ortoOn=false}")
    await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
    await pg.reload(wait_until='domcontentloaded')
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.evaluate("(n)=>{if(night!==n){night=n;applyNight()}}",night)
    return b,pg,logs
async def scene(pg,la,lo,hd,C2,DST,zoom=1.3,tilt=50):
    await goto(pg,la,lo,hd=hd,speed=0,zoom=1.6,tilt=0,wait=1000)
    await plan(pg,DST[0],DST[1]);await pg.wait_for_timeout(4000)
    for _ in range(3):await fix(pg,la,lo,hd,8);await pg.wait_for_timeout(400)
    await pg.evaluate(SCENE,[XL,XO,C2])
    await cam(pg,zoom,tilt);await pg.wait_for_timeout(2500)
async def main():
    async with async_playwright() as p:
        k=111195*math.cos(math.radians(XL));A=math.radians(320)
        at=lambda D:(XL+D*math.cos(A)/111195,XO+D*math.sin(A)/k)
        la,lo,hd,tg=roadpos(*at(-210),['tertiary']);hd=(math.degrees(math.atan2((XO-lo)*k,(XL-la)*111195))+360)%360
        C2=list(roadpos(*at(-60),['tertiary'])[:2]);DST=at(700)
        G.M['hr']='full'
        res={}
        for mode in ('orto','vec','night'):
            b,pg,logs=await boot(p,la,lo,mode!='vec',night=mode=='night')
            if mode=='vec':
                pass
            else:
                await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=0,wait=600);await G.waitHR(pg,40)
            await scene(pg,la,lo,hd,C2,DST)
            if mode=='orto':t(VER,await pg.evaluate("document.getElementById('ver').textContent")==VER)
            st=await pg.evaluate("()=>({o:ortoUIon,dk:mapDark(),n:night,full:ortoFull})")
            r=await pg.evaluate(REC)
            lab={'x':styl(r['m'],'Przejazd'),'tr':styl(r['m'],'IC 3504'),'cam':styl(r['m'],'początek odcinka')}
            streets=[x for x in r['v'] if x[0]=='s'];sf=[x for x in r['v'] if x[0]=='f']
            lab['ulice']=(streets[0][2] if streets else None,sf[0][2] if sf else None,len(streets))
            res[mode]=(st,lab)
            P(mode,st,lab)
            if mode=='orto':
                sp=await pg.evaluate(SPR);P('ikonka:',sp)
                t('ikonki na zdjęciach: miękki cień pod ikonką (piksel 2 px pod nią nieprzezroczysty), bez zdjęć – bez cienia',sp['o']['a']>=25 and sp['v']['a']==0 and sp['o']['half']==sp['v']['half']+3,sp)
                await pg.wait_for_timeout(300)
                ok_=await pg.evaluate("()=>[...SG_SPR.keys()].filter(k=>k.endsWith('|o')).length")
                t('na zdjęciach ikonki na mapie rysowane w wersji z cieniem',ok_>0,ok_)
                tr=await pg.evaluate(TRN);P('pociąg (zdjęcia):',tr)
                res['tr_o']=tr
                await pg.screenshot(path='/tmp/shots/v234_orto3d.png')
            if mode=='vec':
                tr=await pg.evaluate(TRN);P('pociąg (rysowana):',tr);res['tr_v']=tr
                ov=await pg.evaluate("()=>[...SG_SPR.keys()].filter(k=>k.endsWith('|o')).length")
                t('rysowana mapa: ikonki bez cienia (jak dotąd)',ov==0,ov)
            t('brak błędów strony (%s)'%mode,not [l for l in logs if 'pageerror' in l or 'console' in l],logs[:5])
            await b.close()
        o=res['orto'][1];v=res['vec'][1];n=res['night'][1]
        t('zdjęcia: etykieta przejazdu – jasne litery z ciemną obwódką',o['x']==('rgba(10, 13, 18, 0.92)','#ff9d94'),o['x'])
        t('rysowana mapa w dzień: etykieta przejazdu jak dotąd (biała obwódka, ciemnoczerwone litery)',v['x']==('rgba(255, 255, 255, 0.96)','#8f1d1d'),v['x'])
        t('zdjęcia: nazwa najbliższego pociągu jasnoniebieska z ciemną obwódką',o['tr']==('rgba(10, 13, 18, 0.9)','#a8c8ff'),o['tr'])
        t('rysowana mapa w dzień: nazwa pociągu jak dotąd',v['tr']==('rgba(255, 255, 255, 0.95)','#1a56b8'),v['tr'])
        t('zdjęcia: podpis odcinkowego pomiaru jasny z ciemną obwódką',o['cam']==('rgba(10, 13, 18, 0.9)','#ffb199'),o['cam'])
        t('rysowana mapa w dzień: podpis pomiaru jak dotąd',v['cam']==('rgba(255, 255, 255, 0.95)','#bf360c'),v['cam'])
        t('noc: podpis pomiaru i nazwa pociągu też z ciemną obwódką (dotąd biała)',n['cam'][0]=='rgba(10, 13, 18, 0.9)' and n['tr'][0]=='rgba(10, 13, 18, 0.9)',n)
        t('zdjęcia: nazwy ulic jasne z ciemną obwódką',o['ulice'][0]=='rgba(12, 16, 22, 0.8)' and o['ulice'][1] in ('#f3f5f8','#ffe1b3') and o['ulice'][2]>0,o['ulice'])
        t('rysowana mapa w dzień: nazwy ulic jak dotąd (biała obwódka)',v['ulice'][0] in ('rgba(255, 255, 255, 0.94)','#ffffff') and v['ulice'][2]>0,v['ulice'])
        to,tv=res['tr_o'],res['tr_v']
        t('pociąg: na zdjęciach ciemny cień przy obrysie, na rysowanej mapie biała poświata (jak dotąd)',to['a']>20 and to['lum']<60 and tv['a']>20 and tv['lum']>200,(to,tv))
    t.end()
if __name__=='__main__':asyncio.run(main())
