# Skan tekstów widocznych w wielu stanach aplikacji: „undefined”, „NaN”, „null”, angielskie komunikaty przeglądarki, kropka dziesiętna przy jednostkach
# python3 x237txt.py APP
import asyncio,sys,os,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
A=(51.1079,17.0385);B=(51.1175,16.9900)
BAD=re.compile(r"\bundefined\b|\bNaN\b|\bnull\b|Failed to fetch|Load failed|NetworkError|TypeError|\[object|Infinity|\d\.\d+ ?(km|min|m|s|%|kB|MB)\b")
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP)
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=50,wait=1500)
        await pg.evaluate("()=>{OWNER=true;try{ownApply()}catch(e){}}")
        found={}
        async def scan(nm):
            await pg.wait_for_timeout(400)
            txt=await pg.evaluate("()=>document.body.innerText")
            for ln in txt.split('\n'):
                for m in BAD.finditer(ln):
                    k=(m.group(0),ln.strip()[:140])
                    if k not in found:found[k]=nm
        await scan('start')
        await plan(pg,B[0],B[1]);await pg.wait_for_timeout(3000);await scan('trasa')
        await pg.evaluate("()=>{try{showPlanner()}catch(e){}}");await scan('planer z trasą')
        await pg.evaluate("()=>{const d=document.querySelector('#pick details');if(d)d.open=true}");await scan('planer opcje')
        await pg.evaluate("()=>{try{$('cmpdep').click()}catch(e){}}");await pg.wait_for_timeout(4000);await scan('porównanie godzin')
        await pg.evaluate("()=>{try{hidePlanner()}catch(e){}}")
        for c in ['','look','snd','car','drive','comm','data','about','adv','clips','diag','own']:
            await pg.evaluate("(c)=>{openSettings();setCat(c)}",c);await scan('ustawienia '+c)
        await pg.evaluate("()=>{setCat('diag');try{$('d3Chk').click()}catch(e){}try{$('liveChk').click()}catch(e){}}");await pg.wait_for_timeout(9000);await scan('diagnostyka sprawdzona')
        await pg.evaluate("()=>{setCat('comm');try{$('evChk2')&&$('evChk2').click()}catch(e){}}")
        await pg.evaluate("()=>{setCat('');$('achOpen').click()}");await scan('osiągnięcia')
        n=await pg.evaluate("()=>document.querySelectorAll('.achTab').length")
        for i in range(n):
            await pg.evaluate("(i)=>document.querySelectorAll('.achTab')[i].click()",i);await pg.wait_for_timeout(500);await scan('osiągnięcia karta %d'%i)
        await pg.evaluate("()=>{$('achBack').click();closeSettings()}")
        for i in ['hist','xstat','xwatch','bbList']:
            await pg.evaluate("(i)=>{$('histbox').style.display='none';$(i).click()}",i);await scan(i)
        await pg.evaluate("()=>{$('histbox').style.display='none';$('repfab').click()}");await scan('zgłoszenie')
        await pg.evaluate("()=>{$('repSheet').style.display='none'}")
        await pg.evaluate("()=>{let b=null,bd=1e9;for(const c of xAll.values()){const d=dist(last.lat,last.lon,c.lat,c.lon);if(d<bd){bd=d;b=c}}if(b)showBoard(b)}");await scan('tablica przejazdu')
        await pg.evaluate("()=>{$('xBoard').style.display='none';$('srchfab').click()}");await scan('wyszukiwarka')
        await pg.fill('#srchIn','Legnicka');await pg.wait_for_timeout(2500);await scan('wyszukiwarka wyniki')
        for k,v in found.items():print(repr(k[0]),'|',v,'|',k[1])
        print('znalezionych:',len(found),'errLog',await pg.evaluate("()=>errLog.map(e=>[e.s,e.m,e.w])"))
        await b.close()
asyncio.run(main())
