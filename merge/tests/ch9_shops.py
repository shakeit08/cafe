import asyncio, json, subprocess, sys
from playwright.async_api import async_playwright
s=json.loads(subprocess.check_output(['python3','-I','/home/claude/work/merge/tools/ch9/max9.py','2.21.80']).decode()); s['tut']={'k':1,'t':1}
O='/tmp/c9/t/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':412,'height':860})
        await pg.add_init_script("if(!sessionStorage.getItem('x')){sessionStorage.setItem('x',1);localStorage.setItem('mc_sweet_merge_cafe_save', %s)}" % json.dumps(json.dumps(s)))
        await pg.goto('http://localhost:8765/'); await pg.wait_for_timeout(3500)
        await pg.evaluate("document.querySelectorAll('.mc-story .st-skip').forEach(b=>b.click()); document.querySelectorAll('.mc-modal [data-x]').forEach(b=>b.click())")
        await pg.click('[data-act=cafe]'); await pg.wait_for_timeout(2500)
        await pg.evaluate("[...document.querySelectorAll('.tw-lot')][0].click()"); await pg.wait_for_timeout(1500)
        for i in range(6):
            await pg.evaluate(f"[...document.querySelectorAll('.cf-tab')][{i}]?.click()"); await pg.wait_for_timeout(1300)
            await pg.screenshot(path=O+f'shop{i}.png', clip={'x':0,'y':168,'width':412,'height':290})
        await b.close()
asyncio.run(main())
