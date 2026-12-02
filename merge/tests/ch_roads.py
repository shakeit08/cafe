import asyncio, json, subprocess, sys
from playwright.async_api import async_playwright
s=json.loads(subprocess.check_output(['python3','-I','/home/claude/work/merge/tools/ch9/max9.py',sys.argv[1]]).decode()); s['tut']={'k':1,'t':1}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':412,'height':860})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script("if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);localStorage.setItem('mc_sweet_merge_cafe_save', %s)}" % json.dumps(json.dumps(s)))
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(3500)
        await pg.evaluate("document.querySelectorAll('.mc-story .st-skip').forEach(b=>b.click()); document.querySelectorAll('.mc-modal [data-x]').forEach(b=>b.click())")
        await pg.click('[data-act=cafe]'); await pg.wait_for_timeout(2500)
        for c in (5,6,7,8,9):
            await pg.evaluate(f"document.querySelector('[data-tw=ch{c}]').click()"); await pg.wait_for_timeout(2200)
            await pg.screenshot(path=f'/tmp/c9/t/road{c}.png')
        print(errs[:3]); await b.close()
asyncio.run(main())
