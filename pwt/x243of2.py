import asyncio,sys,os,json,time,re,collections
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v242 as T42
APP=sys.argv[1];T42.APP=APP
FAIL=collections.Counter();ST=collections.Counter();EX=[]
async def main():
    async with async_playwright() as p:
        orig=T42.launch
        async def L(*a,**k):
            b,pg,logs=await orig(*a,**k)
            pg.on('requestfailed',lambda q:FAIL.update([(re.sub(r'TILEROW.*','',q.url.split('?')[1][:60]) if 'geoportal' in q.url else q.url[:60],q.failure)]) if 'geoportal' in q.url else None)
            pg.on('response',lambda r:ST.update([('HR' if 'HighResolution' in r.url else 'std',r.status)]) if 'geoportal' in r.url else None)
            return b,pg,logs
        T42.launch=L
        b,pg,logs,at,dd=await T42.scene(p,True,50)
        r=await pg.evaluate("()=>{const a=[];for(const [k,o] of ORTO)if(o.st===2)a.push(k);return a.slice(0,12)}")
        print('st2',r)
        print('FAIL',FAIL.most_common(6));print('ST',ST.most_common(6))
        await b.close()
asyncio.run(main())
