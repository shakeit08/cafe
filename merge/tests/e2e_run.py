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
        s['story']['seen']={k:v for k,v in s['story']['seen'].items() if not k.startswith('seol') and k!='garden'}
        # 1) 1월 24일 밤: 크리스마스 정산, 설맞이는 아직
        pg_story=True
        pg=await sess(b,'2027-01-24T23:58:00',s); T=await clear(pg)
        ck('1/24 설맞이 버튼이 아직 없음',not await pg.evaluate(vis+"('evsw')")); ck('1/24 세배 창이 안 뜸',not any('세배' in t for t in T),T)
        d=await save(pg); ck('크리스마스 정산 우편, 눈송이 0',d['snow']==0 and any('크리스마스 시즌 정산' in m['ti'] for m in d['mail']['list']))
        await pg.wait_for_timeout(115000)   # 켜 둔 채 자정 넘기기
        T=await clear(pg); ev=await pg.evaluate(vis+"('evsw')"); print('자정 넘긴 뒤 버튼:',ev,T)
        await click(pg,'[data-act=evsw]'); await click(pg,'[data-act=pass]'); await clear(pg); await click(pg,'[data-act=cafe]'); await pg.wait_for_timeout(5000)
        ck('1/25 켜 둔 채 자정을 넘겨도 오류 없음',not pg.errs,pg.errs); d=await save(pg); await pg.close()
        # 2) 1월 25일 시작
        pg=await sess(b,'2027-01-25T09:00:00',d); T=await clear(pg); await pg.wait_for_timeout(4500); T+=await clear(pg)
        ck('시작 이야기',any('이야기' in t for t in T),T); ck('첫날 세배',any('세배 1일째' in t for t in T))
        ck('설맞이·패스 버튼',await pg.evaluate(vis+"('evsw')") and await pg.evaluate(vis+"('pass')")); 
        d=await save(pg); e=d['ev']; ck('설맞이 판·생산기 3개·주문 3개·마당 1단계',e and e['sid']=='seol' and sum(1 for c in e['board'] if c and c.get('g'))==3 and len(e['orders'])==3 and d['decor'].get('hbase')==1)
        # 3) 판에서 놀기
        await click(pg,'[data-act=evsw]'); g=[i for i,c in enumerate(e['board']) if c and c.get('g')]
        for _ in range(5): await tap(pg,g[0])
        await clear(pg); d=await save(pg); 
        bd=(d['ev']['board'] if not d.get('onEv') else d['board']); it=[(i,c) for i,c in enumerate(bd) if c and c.get('c')]
        ck('Lv.1 생산기에서 재료가 나옴',len(it)>=3,len(it)); ck('나온 재료가 설맞이 계열',all(c['c'].startswith('seol') for _,c in it))
        L={}
        for i,c in it: L.setdefault((c['c'],c['l']),[]).append(i)
        pr=next((v for v in L.values() if len(v)>1),None)
        if pr:
            lv=bd[pr[0]]['l']; await drag(pg,pr[0],pr[1]); d=await save(pg); bd=d['ev']['board']; ck('재료 합치기',bd[pr[1]] and bd[pr[1]].get('l')==lv+1 and not (bd[pr[0]] or {}).get('c'),bd[pr[1]])
        ck('판에서 노는 동안 오류 없음',not pg.errs,pg.errs); await pg.close()
        # 4) 생산기 합치기 1→2→3, 주문 3계열 최고 단계 전달 → 이야기
        e=d['ev']; B=[None]*len(e['board'])
        B[0]=B[1]=B[2]=B[3]={'g':'seolTteok'}; B[4]={'g':'seolHangwa'};B[5]={'g':'seolSikhye'}; B[7]={'c':'seolTteok','l':7};B[8]={'c':'seolHangwa','l':6};B[9]={'c':'seolSikhye','l':5}
        e['board']=B; e['orders']=[{'id':9000+k,'a':1+k,'req':[{'c':c,'l':l}],'coins':50,'xp':30,'en':0} for k,(c,l) in enumerate((('seolTteok',7),('seolHangwa',6),('seolSikhye',5)))]; d['evTab']=True; d['onEv']=False
        pg=await sess(b,'2027-01-26T09:00:00',d); T=await clear(pg); await pg.wait_for_timeout(4500); T+=await clear(pg)
        ck('둘째 날 세배 2일째',any('세배 2일째' in t for t in T),T); ck('어제 보던 설맞이 판으로 열림',await pg.evaluate("document.querySelector('.mc-orders')?.innerText.includes('')&&!!document.querySelector('[data-act=yut]')&&getComputedStyle(document.querySelector('[data-act=yut]')).display!=='none'"))
        await drag(pg,0,1); await drag(pg,2,3); await drag(pg,1,3); d=await save(pg); b2=d['ev']['board']; ck('생산기 Lv.1 네 개 → Lv.3',b2[3]=={'g':'seolTteok','gl':3} or (b2[3] or {}).get('gl')==3,b2[3])
        bok0=d['bok']
        for k in range(3): 
            await pg.evaluate("[...document.querySelectorAll('.mc-orders .mc-ord')].find(e=>e.querySelector('.stamp'))?.click()"); await pg.wait_for_timeout(2500); T=await clear(pg); print('  전달',T)
        d=await save(pg); print('  복주머니',bok0,'→',d['bok'],'본 이야기',[k for k in d['story']['seen'] if k.startswith('seol')],'편지',[m['ti'] for m in d['mail']['list'] if '설' in m['ti'] or '떡국' in m['ti'] or '한과' in m['ti'] or '식혜' in m['ti']][:6])
        ck('주문 전달로 복주머니가 늘어남',d['bok']>bok0); ck('주문 3개로 윷 3번 생김',d['yut']['n']>=3 if d.get('yut') else False,d.get('yut'))
        ck('주문·생산기 합치기 오류 없음',not pg.errs,pg.errs); await pg.close()
        # 5) 한옥 정원 꾸미기
        d['bok']=500; pg=await sess(b,'2027-01-27T09:00:00',d); await clear(pg); await pg.wait_for_timeout(4500); await clear(pg)
        await click(pg,'[data-act=cafe]'); await pg.wait_for_timeout(7000); await clear(pg); await click(pg,'.tw-lot[aria-label="마을 광장"]'); await pg.wait_for_timeout(1500)
        await pg.evaluate("[...document.querySelectorAll('.cf-tab')].find(b=>/2027/.test(b.textContent))?.click()"); await pg.wait_for_timeout(1200); T=[]
        for _ in range(20):
            if not await pg.evaluate("(()=>{const b=[...document.querySelectorAll('[data-cf=up]')].find(b=>!b.disabled&&/^h/.test(b.dataset.k));if(!b)return false;b.click();return true})()"): break
            await pg.wait_for_timeout(1600); await pg.evaluate("[...document.querySelectorAll('.mc-modal [data-cf=up]')].pop()?.click()"); await pg.wait_for_timeout(1200); T+=await clear(pg)
        d=await save(pg); D={k:d['decor'].get(k) for k in('hbase','hgate','hplum','hjang','hkite','htteok','hyut')}; ck('한옥 정원 모두 2단계',all(v==2 for v in D.values()),D); print('  쓴 복주머니',500-d['bok'],T)
        ck('완성 이야기를 봄',d['story']['seen'].get('garden')); await pg.screenshot(path='/home/claude/tt/e_garden.png'); ck('꾸미기 오류 없음',not pg.errs,pg.errs); await pg.close()
        # 6) 패스 끝까지: 황금 줄 열고 모두 받기
        d['pass']['pts']=3000; d['coins']=5000; pg=await sess(b,'2027-01-28T09:00:00',d); await clear(pg); await pg.wait_for_timeout(4500); await clear(pg)
        await click(pg,'[data-act=pass]'); await pg.evaluate("[...document.querySelectorAll('.mc-modal button')].find(b=>/열기/.test(b.textContent))?.click()"); await pg.wait_for_timeout(700)
        await pg.evaluate("[...document.querySelectorAll('.mc-modal')].length>1&&[...document.querySelectorAll('.mc-modal')].pop().querySelector('.pk')?.click()"); await pg.wait_for_timeout(700)
        for _ in range(50):
            ok=await pg.evaluate("(()=>{const e=document.querySelector('.ps-body [data-cl]:not([disabled]),.ps-body .can,.ps-body [data-f],.ps-body [data-g]');if(!e)return document.querySelector('.ps-body').innerHTML.slice(0,900);e.click();return true})()")
            if ok is not True: print('  패스 단추 끝',ok[:300] if _==0 else ''); break
            await pg.wait_for_timeout(250)
        await pg.screenshot(path='/home/claude/tt/e_pass.png'); d=await save(pg); print('  받은 칸',len(d['pass']['cf']),len(d['pass']['cg']),d.get('skin')); ck('패스 40칸 모두 받음',len(d['pass']['cf'])==20 and len(d['pass']['cg'])==20); ck('한복 두 벌 받음',(d.get('skin') or {}).get('own',{}).keys()>={'rabbit_hanbok','bear_hanbok'}); ck('패스 오류 없음',not pg.errs,pg.errs); await pg.close()
        json.dump(d,open('/home/claude/tt/e_mid.json','w'))
        # 7) 7일째 큰 봉투
        d['sebae']['n']=6; pg=await sess(b,'2027-02-07T09:00:00',d); await pg.wait_for_timeout(1500); await pg.screenshot(path='/home/claude/tt/e_big.png'); T=await clear(pg); await pg.wait_for_timeout(4500); T+=await clear(pg); ck('7일째 큰 세뱃봉투',any('큰 세뱃봉투' in t for t in T),T); d=await save(pg); await pg.close()
        # 8) 마지막 날 밤 켜 둔 채 끝나기 + 다음 날 정산
        d['bok']=95; pg=await sess(b,'2027-02-21T23:58:30',d); await clear(pg); await pg.wait_for_timeout(4500); await clear(pg); ck('2/21 밤까지 열려 있음',await pg.evaluate(vis+"('evsw')")); d=await save(pg); await pg.wait_for_timeout(80000)
        await clear(pg)
        for q in('[data-act=evsw]','[data-act=yut]'): await click(pg,q); print('  끝난 뒤',q,await clear(pg))
        await click(pg,'[data-act=cafe]'); await pg.wait_for_timeout(5000); ck('켜 둔 채 끝나도 오류 없음',not pg.errs,pg.errs); d2=await save(pg); await pg.close()
        pg=await sess(b,'2027-02-22T09:00:00',d2); T=await clear(pg); await pg.wait_for_timeout(3000); T+=await clear(pg); d=await save(pg)
        ck('끝 이야기',any('이야기' in t for t in T),T); ck('버튼 사라짐',not await pg.evaluate(vis+"('evsw')") and not await pg.evaluate(vis+"('pass')")); m=[m for m in d['mail']['list'] if '설맞이 시즌 정산' in m['ti']]; ck('설맞이 정산 우편, 복주머니 0',len(m)==1 and d['bok']==0,m and (m[0]['t'],m[0]['rw'])); ck('시즌 컬렉션·한옥 정원·한복 남음',d['coll'].get('seol') and d['decor']['hgate']==2 and d['skin']['own'].get('bear_hanbok'),d['coll']); ck('일반 판 그대로',not d.get('onEv') and all(not((c or {}).get('c','') or (c or {}).get('g','')).startswith('seol') for c in d['board'] if c))
        await click(pg,'[data-act=cafe]'); await pg.wait_for_timeout(6500); await clear(pg); await pg.screenshot(path='/home/claude/tt/e_after.png'); ck('끝난 뒤 오류 없음',not pg.errs,pg.errs); await pg.close()
        # 9) 새로 시작한 사람 · 2028년
        s0=json.loads(json.dumps(d)); pg=await sess(b,'2028-01-26T09:00:00',s0); T=await clear(pg); ck('2028년에는 (날짜를 적기 전까지) 안 열림',not await pg.evaluate(vis+"('evsw')") and not pg.errs); await pg.close()
        n={'v':d['v']}; pg=await sess(b,'2027-02-01T09:00:00',n); T=await clear(pg); await pg.wait_for_timeout(4500); T+=await clear(pg); x=await save(pg); ck('새 사용자도 오류 없이 시작',not pg.errs,(pg.errs,T[:4],x['level'],bool(x['ev']))); await pg.close()
        await b.close(); print('\n결과',sum(o for _,o in R),'/',len(R),[n for n,o in R if not o])
asyncio.run(main())
