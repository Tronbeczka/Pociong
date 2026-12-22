# Test „małpy” (wersja 379): losowe dotknięcia widocznych przycisków, wpisywanie w pola, komendy głosowe, obroty ekranu, „Wstecz”,
# przesuwanie mapy i jazda – szuka błędów JavaScript (pageerror / console.error) i zawieszeń. Użycie: python3 x379monkey.py APP [ziarno] [kroki]
import asyncio,sys,random,time,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];SEED=int(sys.argv[2]) if len(sys.argv)>2 else 1;N=int(sys.argv[3]) if len(sys.argv)>3 else 300
STUB="""(()=>{window.alert=()=>{};window.confirm=()=>Math.random()<.5;window.prompt=()=>null;window.open=()=>null;
 try{navigator.share=()=>Promise.reject(new Error('anulowano'))}catch(e){}
 try{navigator.vibrate=()=>true}catch(e){}})()"""
CAND="""()=>{const out=[];const vw=innerWidth,vh=innerHeight;
 const sel='button,[role=button],summary,label,select,input[type=checkbox],input[type=radio],input[type=range],.chip,[onclick],#sug>div,.row';
 document.querySelectorAll(sel).forEach((el,i)=>{
   if(el.disabled||el.closest('[inert]'))return;
   const r=el.getBoundingClientRect();if(r.width<4||r.height<4)return;
   const cx=r.left+r.width/2,cy=r.top+r.height/2;if(cx<0||cy<0||cx>vw||cy>vh)return;
   const top=document.elementFromPoint(cx,cy);if(!top||!(el===top||el.contains(top)||top.contains(el)))return;
   if(el.matches('a[href^=http],a[target=_blank]'))return;
   const id=el.id||'',tx=(el.getAttribute('aria-label')||el.textContent||'').trim().slice(0,40);
   out.push({x:cx,y:cy,d:(el.tagName.toLowerCase()+(id?'#'+id:'')+(el.className&&typeof el.className==='string'?'.'+el.className.split(' ')[0]:''))+' „'+tx+'”'})});
 return out}"""
INPUTS="""()=>{const out=[];document.querySelectorAll('input[type=text],input:not([type]),input[type=search],textarea').forEach(el=>{
 const r=el.getBoundingClientRect();if(r.width<4||r.height<4||el.disabled||el.readOnly)return;const cx=r.left+r.width/2,cy=r.top+r.height/2;
 if(cx<0||cy<0||cx>innerWidth||cy>innerHeight)return;const top=document.elementFromPoint(cx,cy);if(!top||!(el===top||el.contains(top)))return;
 out.push({x:cx,y:cy,id:el.id||el.name||'?'})});return out}"""
VOICE=['jedź do domu','gdzie jestem','ile jeszcze','powtórz','tryb nocny','tryb dzienny','wycisz','włącz dźwięk','pokaż trasę','zamknij','wstecz',
 'znajdź stację','najbliższa stacja','widok 2D','widok 3D','tryb HUD','wyłącz HUD','test ostrzeżenia','pomoc','Kraków','tak','nie','anuluj',
 'zgłoś fotoradar','zgłoś korek','jaka prędkość','jaki limit','przybliż','oddal','następny przejazd','zakończ nawigację','dodaj przystanek','ustawienia','co potrafisz',
 'Rynek Wrocław','jedź do Dworca Głównego','znajdź nocleg','coś do jedzenia','gdzie zaparkowałem','omiń korek','unikaj autostrad',
 'jestem zmęczony','ile paliwa zostało','czy starczy paliwa','przystanek na stacji','zatrzymaj się na MOP-ie','przerwa na kawę','stacja po drodze','przystanek w Oławie']
TEXTS=['Wrocław','Dworcowa','Rynek','asdf','Kraków','ul. Legnicka 5','a','  ','Świdnicka 12','Oława','🚗','<b>x</b>','"\'\\','1234567890'*3]
async def main():
    rnd=random.Random(SEED)
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await pg.context.add_init_script(STUB);await pg.evaluate(STUB)
        navs=[0];pg.on('load',lambda _:navs.__setitem__(0,navs[0]+1))
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=600)
        exits=[0];trace=[];seen=0;land=False;drive=None;t0=time.time();stuck=0
        async def gps_step():
            nonlocal drive
            try:
                r=await pg.evaluate("()=>{try{if(!route||!route.len)return null;return 1}catch(e){return null}}")
                if r is None:
                    la=51.1079+rnd.uniform(-.01,.01);lo=17.0385+rnd.uniform(-.015,.015)
                    await fix(pg,la,lo,rnd.uniform(0,360),rnd.choice([0,3,10,14]))
                    return 'gps losowo'
                if drive is None:drive=float(await pg.evaluate("()=>route.along||0"))
                drive+=rnd.choice([0,10,30,80,150])
                q=await pg.evaluate("(d)=>{d=Math.min(d,route.len-1);const a=routeAt(route,d),b=routeAt(route,Math.min(route.len,d+12));return [a[0],a[1],bear(a[0],a[1],b[0],b[1])]}",drive)
                await fix(pg,q[0],q[1],q[2],rnd.choice([8,12,16]))
                return f'gps trasa {int(drive)} m'
            except Exception as e:return 'gps błąd testu '+str(e)[:60]
        for i in range(N):
            if len(logs)>seen:
                for L in logs[seen:]:
                    P('BŁĄD po krokach:',' | '.join(trace[-6:]));P('   ',L)
                seen=len(logs)
            k=rnd.random();act=''
            try:
                if k<.52:
                    c=await pg.evaluate(CAND)
                    if c:
                        e=rnd.choice(c);act='klik '+e['d'];await pg.mouse.click(e['x'],e['y'])
                elif k<.62:
                    c=await pg.evaluate(INPUTS)
                    if c:
                        e=rnd.choice(c);tx=rnd.choice(TEXTS);act=f'pisz {e["id"]} „{tx}”'
                        await pg.mouse.click(e['x'],e['y']);await pg.keyboard.press('Control+A');await pg.keyboard.type(tx,delay=5)
                        if rnd.random()<.5:await pg.wait_for_timeout(500);await pg.keyboard.press(rnd.choice(['Enter','Escape','Tab','ArrowDown']))
                elif k<.70:
                    v=rnd.choice(VOICE);act=f'głos „{v}”';await pg.evaluate("(v)=>{try{voiceCmd(v)}catch(e){console.error('voiceCmd: '+e)}}",v)
                elif k<.74:
                    land=not land;act='obrót '+('poziomo' if land else 'pionowo');await pg.set_viewport_size({'width':844,'height':390} if land else {'width':390,'height':844})
                elif k<.79:
                    tw=await pg.evaluate("()=>{try{return getComputedStyle($('evToast')).display!=='none'&&/Wstecz jeszcze raz/.test($('evT1').textContent)}catch(e){return false}}")
                    act='Wstecz'+(' (po komunikacie „jeszcze raz”)' if tw else '');await pg.evaluate("()=>history.back()")
                elif k<.83:
                    act='Escape';await pg.keyboard.press('Escape')
                elif k<.89:
                    W,H=(844,390) if land else (390,844);x=rnd.uniform(.2,.8)*W;y=rnd.uniform(.3,.7)*H;dx=rnd.uniform(-150,150);dy=rnd.uniform(-150,150)
                    act=f'przesuń mapę {int(dx)},{int(dy)}';await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move(x+dx/2,y+dy/2,steps=3);await pg.mouse.move(x+dx,y+dy,steps=3);await pg.mouse.up()
                elif k<.97:
                    act=await gps_step()
                else:
                    act='plan trasy';await plan(pg,51.1079+rnd.uniform(-.03,.03),17.0385+rnd.uniform(-.04,.04));drive=None
            except Exception as e:
                act+=' [wyjątek testu: '+str(e)[:80]+']'
            trace.append(f'{i}:{act}')
            await pg.wait_for_timeout(rnd.choice([60,150,300,700]))
            if not pg.url.startswith(ORIGIN):
                P(f'  wyjście z aplikacji ({pg.url[:40]}) po:',' | '.join(trace[-8:]));exits[0]+=1
                await pg.goto(ORIGIN,wait_until='load')
                await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
                await pg.evaluate(STUB);await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=300);drive=None
            if i%25==24:
                try:
                    ok=await asyncio.wait_for(pg.evaluate("()=>{const t=performance.now();return typeof onPos==='function'?1:0}"),10)
                except Exception as e:
                    P('ZAWIESZENIE? strona nie odpowiada po',' | '.join(trace[-6:]));stuck+=1
                    if stuck>2:break
        await pg.wait_for_timeout(1500)
        if len(logs)>seen:
            for L in logs[seen:]:P('BŁĄD po krokach:',' | '.join(trace[-6:]));P('   ',L)
        P(f'ziarno {SEED}: kroków {len(trace)}, przeładowań strony {navs[0]}, wyjść {exits[0]}, czas {int(time.time()-t0)} s, błędów {len(logs)}')
        await b.close()
asyncio.run(main())
