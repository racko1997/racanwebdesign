"""Slike za dijeljenje linka: og.jpg, og-en.jpg"""
import asyncio,re
from playwright.async_api import async_playwright
A='/home/claude/app/'
z=open(A+'src/komponente/Znak.tsx').read()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        g0=await b.new_page(); await g0.goto('http://localhost:3111/privatnost'); znak=await g0.evaluate("document.querySelector('.papir header svg').outerHTML"); await g0.close()
        c=await b.new_context(viewport={'width':1200,'height':630},device_scale_factor=1); g=await c.new_page()
        for h1,f in(('Sajt je ulaz<br>u vašu firmu.','og'),('Your website<br>is your front door.','og-en')):
            k=''.join(f'<div class=k style="left:{-60+i*236}px"><img src="file://{A}public/ulica/{n}-on.webp"><span><img src="file://{A}public/radovi/{n}-k.webp"></span></div>' for i,n in enumerate(('jove','rokovnik','jelkici','hrast','useljivo')))
            html=f"""<meta charset=utf-8><style>@font-face{{font-family:M;src:url(file://{A}node_modules/@fontsource-variable/mona-sans/files/mona-sans-latin-wdth-normal.woff2);font-weight:200 900;font-stretch:75% 125%}}@font-face{{font-family:M;src:url(file://{A}node_modules/@fontsource-variable/mona-sans/files/mona-sans-latin-ext-wdth-normal.woff2);font-weight:200 900;font-stretch:75% 125%;unicode-range:U+0100-02BA}}
            *{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;overflow:hidden;position:relative;color:#fff;font-family:M;background:linear-gradient(#0c131b,#1a222b 55%,#161d25 80%,#262e37 92%,#1d252e)}}
            h1{{position:absolute;left:56px;top:46px;font-weight:660;font-stretch:112%;font-size:76px;line-height:.96;letter-spacing:-.04em}}
            .z{{position:absolute;right:56px;top:56px}}.z svg{{width:236px;height:auto}}
            .k{{position:absolute;bottom:-46px;width:296px;aspect-ratio:960/1629}}.k>img{{position:absolute;inset:0;width:100%;height:100%}}.k span{{position:absolute;left:21.15%;top:46.4%;width:57.7%;height:39.75%;overflow:hidden}}.k span img{{width:100%}}
            </style><h1>{h1}</h1><div class=z>{znak}</div>{k}"""
            open('/tmp/og.html','w').write(html); await g.goto('file:///tmp/og.html'); await g.evaluate('document.fonts.ready'); await g.wait_for_timeout(500); await g.screenshot(path=A+f'public/{f}.jpg',type='jpeg',quality=88)
        await b.close()
asyncio.run(main())
