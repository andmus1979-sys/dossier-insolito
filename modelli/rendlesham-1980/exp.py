import re,base64,glob
from playwright.sync_api import sync_playwright
import glob;D=glob.glob('/opt/frame-emulator/run/*/emulator-fonts/')[0]
css=''
for fam,k,ws in(('Barlow','barlow',(400,500,600)),('Barlow Condensed','barlow-condensed',(600,700))):
    for w in ws:
        b=base64.b64encode(open(f'{D}{k}-latin-{w}-normal.woff2','rb').read()).decode()
        css+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b})}}"
N=['Main','Fatto','Testimoni','Rapporto','Ipotesi','Dubbi','Esito']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1080,'height':1350})
    for i,n in enumerate(N,1):
        s=open(f'project/{n}.dc.html').read();body=re.search(r'</helmet>(.*?)</x-dc>',s,re.S)[1]
        pg.set_content(f'<meta charset=utf-8><style>{css}body{{margin:0}}</style>{body}');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
        pg.screenshot(path=f'slide/Rendlesham 1980 - {i}.jpg',type='jpeg',quality=93)
    b.close()
