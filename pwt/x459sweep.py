# przegląd wyglądu: wiele ekranów naraz (jazda, planer, wyszukiwarka, ustawienia i ich kategorie, historia, pomoc głosowa, tablica przejazdu,
# zgłoszenia, „Przed nami”, HUD) – zrzuty do /tmp/shots/sweep/{tag}_{w}_{d|n}_{nr}_{nazwa}.png i arkusze zbiorcze (po 8) do oglądania.
# Użycie: python3 x459sweep.py APP TAG [w...|WxH...]   (domyślnie 390 i 320; WxH – np. 844x390 – poziomo)
import asyncio,sys,json,os
sys.path.insert(0,'/tmp/pwt')
from h import *
from PIL import Image,ImageDraw
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'sw';WS=[(int(x.split('x')[0]),int(x.split('x')[1])) if 'x' in x else (int(x),760) for x in sys.argv[3:]] or [(390,760),(320,760)]
OUT='/tmp/shots/sweep';os.makedirs(OUT,exist_ok=True)
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))],a=at(.7),b=at(.2),c=at(.45);
  return {elements:[{type:'node',id:9101,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}},
    {type:'node',id:9102,lat:b[0],lon:b[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}},
    {type:'node',id:9103,lat:c[0],lon:c[1],tags:{railway:'level_crossing','crossing:light':'yes'}}],full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    return [{t:eta+(c.id===9103?25:700),late:c.id===9103?4:0,name:'IC 6101 → Kraków Główny',live:true,along:null,sp:null},{t:eta+1900,late:0,name:'KD 66100 → Legnica',live:false,along:null,sp:null}]}}"""
HIST="()=>{const t=Date.now();localStorage.setItem('hist',JSON.stringify([{t,to:'Kąty Wrocławskie',km:25.9,min:23,est:21,x:3,xw:240,lat:51.03,lon:16.77},{t:t-864e5,to:'Rynek, Oława',km:31.2,min:34,est:30,x:1,xw:0,lat:50.94,lon:17.29}]))}"
CATS=['look','legend','snd','car','drive','comm','data','about']
def sheet(files,name):
    ims=[Image.open(f) for f in files];w,h=ims[0].size;sc=.5;tw,th=int(w*sc),int(h*sc)
    S=Image.new('RGB',(tw*min(4,len(ims)),(th+18)*((len(ims)+3)//4)),'white');d=ImageDraw.Draw(S)
    for i,(f,im) in enumerate(zip(files,ims)):
        x,y=(i%4)*tw,(i//4)*(th+18);S.paste(im.resize((tw,th)).convert('RGB'),(x,y+18));d.text((x+4,y+3),os.path.basename(f)[:60],fill='black')
    S.save(name)
async def main():
    async with async_playwright() as p:
        for night in ((False,True) if not os.environ.get("ONLYDAY") else (False,)):
            for w,hh in WS:
                b,pg,logs=await launch(p,w=w,h=hh,dpr=int(os.environ.get('DPR','1')),lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','xoff84':'1','hint104':'1','hintSL':'1'})
                k=f'{TAG}_{w}x{hh}_{"n" if night else "d"}';n=[0];files=[]
                async def shot(nm,wait=500):
                    await pg.wait_for_timeout(wait);n[0]+=1;f=f'{OUT}/{k}_{n[0]:02d}_{nm}.png';await pg.screenshot(path=f);files.append(f)
                async def ev(js,wait=0):
                    try:await asyncio.wait_for(pg.evaluate(js),15)
                    except Exception as e:print(k,'!',js[:60],str(e)[:120])
                    if wait:await pg.wait_for_timeout(wait)
                await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=1500)
                await ev(STUB);await ev(HIST)
                await shot('mapa')
                await ev("()=>$('srchfab').click()",800);await shot('szukaj');await ev("()=>$('srchX').click()",300)
                await ev("()=>{openSettings()}",600);await shot('ustawienia')
                for c in CATS:
                    await ev(f"()=>{{setCat('{c}')}}",500);await shot('ust_'+c,200)
                    await ev("()=>{const s=$('settings');const sc=s.querySelector('.sc[data-g=\"%s\"]')||s;sc.scrollIntoView({block:'end'})}"%c,300);await shot('ust_'+c+'_dol',200)
                await ev("()=>{closeSettings()}",400)
                await ev("()=>$('hist').click()",500);await shot('historia');await ev("()=>{$('histbox').style.display='none'}",200)
                await ev("()=>{voiceHelp()}",600);await shot('pomoc_glos');await ev("()=>$('dlgOk').click()",300)
                await ev("()=>$('repfab').click()",600);await shot('zgloszenia');await ev("()=>$('repCancel').click()",300)
                await ev("()=>{showPlanner()}",500);await shot('planer_pusty')
                await ev("()=>{showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
                for _ in range(80):
                    if await pg.evaluate("()=>!!route&&!rerouting&&!!$('rxDet')&&!!document.querySelector('#altlist .alt')"):break
                    await pg.wait_for_timeout(250)
                await shot('planer_trasa',1500)
                await ev("()=>{$('rxDet').open=true;$('rxDet').scrollIntoView({block:'center'})}",400);await shot('planer_lista')
                await ev("()=>{const m=$('more');if(m){m.open=true;m.scrollIntoView({block:'center'})}}",400);await shot('planer_opcje')
                await ev("()=>{$('rxList').querySelectorAll('.rxr')[1].click()}",600);await shot('tablica_z_listy');await ev("()=>{const x=$('xBoardX');if(x)x.click()}",300)
                await ev("()=>{if(getComputedStyle($('pkMap')).display!=='none')$('pkMap').click()}",1800);await shot('trasa_na_mapie');await ev("()=>{if(window.planMap)$('pkMapBack').click()}",500)
                await fix(pg,51.1079,17.0385,30,0);await ev("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}",800)
                for _ in range(4):await pg.wait_for_timeout(600);await fix(pg,51.1079,17.0385,30,0)
                await shot('jazda',1200)
                await ev("()=>{stepListOpen()}",600);await shot('przed_nami');await ev("()=>{stepListClose()}",300)
                await ev("()=>$('ovBtn').click()",1800);await shot('przeglad_trasy');await ev("()=>{recenter()}",800)
                await ev("()=>{const c=xAll.get(9103);if(c)showBoard(c,xCtx(c))}",600);await shot('tablica_w_jezdzie');await ev("()=>{const x=$('xBoardX');if(x)x.click()}",300)
                await ev("()=>$('hudBtn').click()",900);await shot('hud');await ev("()=>$('hudX').click()",400)
                err=[l for l in logs if 'pageerror' in l]
                print(k,'zrzutów',len(files),'błędy:',err[:3],flush=True)
                for i in range(0,len(files),8):sheet(files[i:i+8],f'{OUT}/{k}_arkusz{i//8+1}.png')
                await b.close()
asyncio.run(main())
