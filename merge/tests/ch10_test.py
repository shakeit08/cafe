# 10장 확인: 9장까지 다 깬 저장(10장은 0) / 10장까지 다 깬 저장으로 마을·가게·이야기 화면을 찍음
import asyncio, json, subprocess, sys
from playwright.async_api import async_playwright
VER=sys.argv[1]; MODE=sys.argv[2] if len(sys.argv)>2 else 'gate'
args=['python3','-I','/home/claude/work/merge/tools/ch10/max10.py',VER]+(['0'] if MODE=='gate' else [])
s=json.loads(subprocess.check_output(args).decode())
s['tut']={'k':1,'t':1}
if MODE=='gate': s['coins']=200000
O='/home/claude/c10/t/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':412,'height':860})
        errs=[]; pg.on('response',lambda r: errs.append('404:'+r.url) if r.status>=400 else None); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.add_init_script("if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);localStorage.setItem('mc_sweet_merge_cafe_save', %s)}" % json.dumps(json.dumps(s)))
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(3500)
        for _ in range(4):
            await pg.evaluate("document.querySelectorAll('.mc-story .st-skip').forEach(b=>b.click()); document.querySelectorAll('.mc-modal [data-x]').forEach(b=>b.click())")
            await pg.wait_for_timeout(400)
        await pg.click('[data-act=cafe]'); await pg.wait_for_timeout(3000)
        await pg.screenshot(path=O+f'{MODE}_town.png')
        st=await pg.evaluate("[...document.querySelectorAll('.mc-story')].length")
        if st:
            await pg.screenshot(path=O+f'{MODE}_story.png')
            for i in range(10):
                await pg.evaluate("document.querySelector('.mc-story')?.click()"); await pg.wait_for_timeout(350)
            await pg.wait_for_timeout(600)
        await pg.evaluate("document.querySelectorAll('.mc-modal [data-x]').forEach(b=>b.click())")
        await pg.wait_for_timeout(500)
        tabs=await pg.evaluate("[...document.querySelectorAll('.tw-chs .mc-tab')].map(b=>b.textContent+(b.classList.contains('on')?'*':''))")
        print('tabs',tabs)
        await pg.screenshot(path=O+f'{MODE}_town2.png', full_page=True)
        lots=await pg.evaluate("[...document.querySelectorAll('.tw-lot')].map(b=>b.getAttribute('aria-label'))"); print('lots',lots)
        print('errs',errs[:6])
        await b.close()
asyncio.run(main())
