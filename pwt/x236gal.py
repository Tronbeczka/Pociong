# Przegląd grafiki mapy: kilka miejsc × tryby (rysowana dzień/noc 3D, 2D z bliska i z daleka, zdjęcia dzień 2D/3D, zdjęcia noc 3D)
# python3 x236gal.py APP TAG [tryby po przecinku]
import asyncio,sys,os,math,io,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import aer
from x236soak import geo
APP=sys.argv[1];TAG=sys.argv[2];ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
PTS=[('A_rynek',51.1079,17.0385,None),('B_legnicka',51.1175,16.9900,('primary',)),('D_dwujezdniowa',51.0830,17.0700,('trunk','primary')),
     ('E_rondo',51.1123,17.0590,('primary','secondary')),('F_most',51.1092,17.0520,('primary','secondary')),('X_przejazd',51.1360,17.0702,('tertiary',))]
MODES=[('vd3',False,False,2.4,50),('vn3',False,True,2.4,50),('vd2',False,False,1.0,0),('vdfar',False,False,.12,0),('od2',True,False,1.2,0),('od3',True,False,2.0,50),('on3',True,True,2.0,50)]
OUT='/tmp/shots/gal236';os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for mn,orto,night,zoom,tilt in MODES:
            if ONLY and mn not in ONLY:continue
            b,pg,logs=await launch(p,lat=PTS[0][1],lon=PTS[0][2],night=night,app=APP,ls={'ortoOn':'true' if orto else 'false','wxMap':'false'})
            if orto:await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            for nm,la,lo,cl in PTS:
                a,o,hd,tg=roadpos(la,lo,cl)
                await goto(pg,a,o,hd=hd,speed=2,zoom=zoom,tilt=tilt,wait=2500)
                await pg.evaluate("()=>{for(const id of ['evToast','jp'])try{$(id).style.display='none'}catch(e){}}")
                await pg.screenshot(path=f'{OUT}/{TAG}_{mn}_{nm}.png')
            el=await pg.evaluate("()=>errLog.map(e=>[e.s,e.m,e.w,e.n])")
            print(mn,'errLog',el[:5],'logs',logs[:3],flush=True)
            await b.close()
if __name__=='__main__':asyncio.run(main())
