"""Svijetli natpisi za zgrade: svaki naziv u slovima svog sajta, bijelo na providnom."""
import asyncio,json
from playwright.async_api import async_playwright
F='/home/claude/app/node_modules/@fontsource'
def ff(n,p,w='100 900',ex=''): return f"@font-face{{font-family:'{n}';src:url('file://{p}') format('woff2');font-weight:{w};{ex}}}"
import glob
def g(p): r=sorted(glob.glob(p)); return r
css=''
for n,pat,ex in(('Mona',F+'-variable/mona-sans/files/mona-sans-latin-wdth-normal.woff2','font-stretch:75% 125%'),('Mona',F+'-variable/mona-sans/files/mona-sans-latin-ext-wdth-normal.woff2','font-stretch:75% 125%;unicode-range:U+0100-02BA'),('Young',F+'/young-serif/files/young-serif-latin-400-normal.woff2',''),('Young',F+'/young-serif/files/young-serif-latin-ext-400-normal.woff2','unicode-range:U+0100-02BA'),('Ital',F+'/italiana/files/italiana-latin-400-normal.woff2',''),('Big',F+'-variable/big-shoulders/files/big-shoulders-latin-wght-normal.woff2',''),('Unb',F+'-variable/unbounded/files/unbounded-latin-wght-normal.woff2','')):
    css+=ff(n,pat,ex=ex)
N={'rokovnik':('Rokovnik','Young',400,''),'jove':('Tri jove','Mona',650,'font-stretch:100%'),'useljivo':('Useljivo','Young',400,''),'hrast':('Stari Hrast','Ital',400,'-webkit-text-stroke:1.5px #fff'),'jelkici':('Jelkići','Young',400,''),'fizio':('M Fizio','Mona',420,'font-stretch:112%')}
Z={}
src=open('/home/claude/app/src/komponente/Kucica.tsx').read()
import re
blok=src[src.index('const ZNAK'):]
for k,d in re.findall(r'(\w+): "([^"]+)"',blok[:blok.index('};')]): Z[k]=d
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        c=await b.new_context(viewport={'width':1200,'height':500}); pg=await c.new_page(); mj={}
        open('/tmp/n.html','w').write('<meta charset=utf-8><style>'+css+'body{margin:0;background:transparent}div{color:#fff;font-size:200px;line-height:1.3;white-space:nowrap;display:inline-block;padding:0 14px}</style><div id=d></div>')
        await pg.goto('file:///tmp/n.html')
        for k,(t,f,w,ex) in N.items():
            await pg.evaluate("([t,f,w,ex])=>{d.textContent=t;d.style.cssText=`font-family:'${f}';font-weight:${w};${ex}`}",[t,f,w,ex]); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            await pg.locator('#d').screenshot(path=f'/home/claude/tri/natpisi/{k}.png',omit_background=True)
        for k,d in Z.items():
            lin=k not in('restoran','servis')
            await pg.set_content(f'<style>body{{margin:0;background:transparent}}</style><svg id=s width=480 height=480 viewBox="-24 -24 48 48"><path d="{d}" fill="{"none" if lin else "#fff"}" stroke="{"#fff" if lin else "none"}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
            await pg.locator('#s').screenshot(path=f'/home/claude/tri/natpisi/z-{k}.png',omit_background=True)
        await b.close()
asyncio.run(main())
