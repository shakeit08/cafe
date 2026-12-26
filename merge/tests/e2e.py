import asyncio, json, sys, re
from playwright.async_api import async_playwright
K='mc_sweet_merge_cafe_save'; VER='x'
R=[]
def ck(n,ok,info=''): R.append((n,bool(ok))); print('OK ' if ok else 'NG ',n,info,flush=True)
def dt(d): return "(()=>{const R=Date,T=new R('%s').getTime(),off=T-R.now();class D extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+off)} static now(){return R.now()+off}}globalThis.Date=D;})();"%d
async def sess(b,date,s):
    pg=await b.new_page(viewport={'width':412,'height':860}); pg.errs=[]
    pg.on('pageerror',lambda e:pg.errs.append(str(e)[:200]))
    s['tut']={'k':1,'t':1}; s['seenVer']=VERS; s.setdefault('settings',{}); s['settings']['story']=pg_story; s['settings']['bgm']=False; s['savedAt']=0
    await pg.add_init_script(dt(date)+"if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);localStorage.setItem('%s',%s)}"%(K,json.dumps(json.dumps(s))))
    await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(3000)
    await pg.evaluate("document.querySelector('button.b.go')?.click()"); await pg.wait_for_timeout(5000)
    return pg
async def save(pg): 
    await pg.wait_for_timeout(9000); return json.loads(await pg.evaluate("localStorage.getItem('%s')"%K))
async def clear(pg,shot=None):
    T=[]
    for _ in range(40):
        t=await pg.evaluate("""(()=>{const s=document.querySelector('.mc-story');if(s){const t='이야기:'+s.innerText.replace(/\\s+/g,' ').slice(0,60);(s.querySelector('[data-skip],.st-skip')||[...s.querySelectorAll('button')].find(b=>/건너/.test(b.textContent))||s).click();return t}
        const m=[...document.querySelectorAll('.mc-modal')].pop();if(m){const t='창:'+m.innerText.replace(/\\s+/g,' ').slice(0,90);const b=m.querySelector('[data-x]')||[...m.querySelectorAll('button')].pop();b?b.click():m.remove();return t}return null})()""")
        if not t: break
        if not T or T[-1]!=t: T.append(t)
        await pg.wait_for_timeout(500)
    return T
pg_story=False
