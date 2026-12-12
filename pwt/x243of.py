# diagnoza: t_v242 scena 1 (zdjęcia, 3D, 78 km/h) – czy ortoFull spada i dlaczego (stan kafelków zdjęć)
import asyncio,sys,os,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v242 as T42
APP=sys.argv[1];T42.APP=APP
Q="""()=>{let n0=0,n1=0,n2=0,old=0;const now=Date.now();for(const o of ORTO.values()){if(o.st===0){n0++;old=Math.max(old,now-o.t)}else if(o.st===1)n1++;else n2++}
 return {full:ortoFull,show:ortoShow,far:vdFar?{orto:vdFar.orto,z:vdFar.z,F:vdFar.F}:null,st:[n0,n1,n2],oldPend:old,warned:ortoWarned,err:ortoErrN,ok:ortoOkN,s:Math.round(scaleCur*100)/100,tilt:Math.round(tiltE())}}"""
async def main():
    async with async_playwright() as p:
        t0=time.time()
        b,pg,logs,at,dd=await T42.scene(p,True,50)
        for i in range(8):
            r=await pg.evaluate(Q);print(round(time.time()-t0,1),json.dumps(r),flush=True)
            await pg.wait_for_timeout(700)
        await b.close()
asyncio.run(main())
