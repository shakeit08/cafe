exec(open('/home/claude/tt/e2e.py').read())
VERS=open('/home/claude/work/merge/build.sh').read().split('VER=')[1].split()[0]
async def cell(pg,i): 
    b=await pg.locator('.mc-board .c').nth(i).bounding_box(); return b['x']+b['width']/2,b['y']+b['height']/2
async def tap(pg,i): x,y=await cell(pg,i); await pg.mouse.click(x,y); await pg.wait_for_timeout(260)
async def drag(pg,i,j):
    x,y=await cell(pg,i);a,c=await cell(pg,j); await pg.mouse.move(x,y);await pg.mouse.down();await pg.mouse.move((x+a)/2,(y+c)/2,steps=4);await pg.mouse.move(a,c,steps=4);await pg.mouse.up();await pg.wait_for_timeout(450)
vis="(k=>{const e=document.querySelector('[data-act='+k+']');return !!e&&getComputedStyle(e).display!=='none'})"
async def click(pg,sel): 
    r=await pg.evaluate("(s=>{const e=document.querySelector(s);if(!e)return false;e.click();return true})",sel); await pg.wait_for_timeout(900); return r
async def main():
    global pg_story
    async with async_playwright() as p:
        b=await p.chromium.launch()
        s=json.load(open('/home/claude/tt/sv_dec.json')); s['snow']=65; s['skin']=None; s['bok']=0
        for k in('hbase','hgate','hplum','hjang','hkite','htteok','hyut'): s['decor'].pop(k,None)
        s['areaDone'].pop('garden',None); s['story']['seen']={k:v for k,v in s['story']['seen'].items() if not k.startswith('seol') and k!='garden'}
        pg_story=True
        for k in('seolTteok','seolHangwa','seolSikhye'): s['disc'][k]=[1]
        for k in('seol_tteok','seol_hangwa','seol_sikhye'): s['mail']['got'].pop(k,None)
        pg=await sess(b,'2027-01-25T09:00:00',s); await clear(pg); await pg.wait_for_timeout(4500); await clear(pg); d=await save(pg); await pg.close()
        e=d['ev']; B=[None]*len(e['board']); B[0]=B[1]={'c':'seolTteok','l':6};B[2]=B[3]={'c':'seolHangwa','l':5};B[4]=B[5]={'c':'seolSikhye','l':4};B[7]={'g':'seolTteok'};B[8]={'g':'seolHangwa'};B[9]={'g':'seolSikhye'}; e['board']=B; d['evTab']=True; d['bok']=110
        pg=await sess(b,'2027-01-26T09:00:00',d); await clear(pg); await pg.wait_for_timeout(4500); await clear(pg)
        for i,n in((0,'떡국'),(2,'한과'),(4,'식혜')):
            await drag(pg,i,i+1); await pg.wait_for_timeout(1500); im=await pg.evaluate("[...document.querySelectorAll('.mc-story img')].map(i=>[i.src.split('/').pop().slice(0,30),i.naturalWidth])"); T=await clear(pg); ck(n+' 최고 단계 → 이야기와 그림',any('이야기' in t for t in T) and any('seol_' in x[0] and x[1]>1000 for x in im),(T,im))
        d=await save(pg); ck('이야기 선물 우편 3통',sum('설날 선물' in m['ti'] for m in d['mail']['list'])==3)
        await click(pg,'[data-act=cafe]'); await pg.wait_for_timeout(7000); await clear(pg); await click(pg,'.tw-lot[aria-label="마을 광장"]'); await pg.wait_for_timeout(1500)
        await pg.evaluate("[...document.querySelectorAll('.cf-tab')].find(b=>/2027/.test(b.textContent))?.click()"); await pg.wait_for_timeout(1200); A=[]
        for k in ORDER:
            await pg.evaluate("(k=>document.querySelector('[data-cf=up][data-k='+k+']').click())",k); await pg.wait_for_timeout(1600); T=[]
            for _ in range(6): T+=await clear(pg); await pg.wait_for_timeout(700)
            A.append((k,T))
            if k in('hbase','hyut') and T: print('  ',k,T)
        d=await save(pg); ck('110개로 전부 꾸며짐',d['bok']==0 or d['bok']<20,d['bok']); al=' '.join(t for _,T in A for t in T)
        ck('마당 이야기(치즈)','마당이 환하네' in al or d['story']['seen'].get('seol_clean')); ck('완성 이야기·완성 창','초롱에 불' in al and '완성!' in al); ck('오류 없음',not pg.errs,pg.errs); await pg.close(); await b.close(); print('결과',sum(o for _,o in R),'/',len(R))
ORDER=['hgate','hplum','hjang','hkite','htteok','hyut','hgate','hplum','hjang','hkite','htteok','hyut','hbase']
asyncio.run(main())
