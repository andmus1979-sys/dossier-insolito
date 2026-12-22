import json,datetime,math
K,P,A='#101214','#E8EBEA','#FF5A26'
H="font-family:'Barlow Condensed',sans-serif;font-weight:700;margin:0;text-transform:uppercase;"
def craft(x,y,w,h,c): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>'
def page(n,title,body,dark,top=True):
    bg,fg=(K,P) if dark else (P,K)
    head=f'<div style="position:relative;display:flex;justify-content:space-between;font-size:30px;font-weight:600"><span>Dossier Insolito</span><span>Caso 008 · {n}/7</span></div>'
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&amp;family=Barlow:wght@400;500;600&amp;display=swap">
<style>body{{margin:0}}</style>
</helmet>
<div style="position:relative;width:1080px;height:1350px;box-sizing:border-box;padding:72px;overflow:hidden;background:{bg};color:{fg};font-family:'Barlow',sans-serif;display:flex;flex-direction:column;gap:56px">
{body.replace('@@HEAD',head) if '@@HEAD' in body else head+body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>'''
h=lambda t,s=124:f'<h1 style="{H}font-size:{s}px;line-height:0.95">{t}</h1>'
def rows(items,line,ls=34,ts=40):
    return '<div style="display:flex;flex-direction:column">'+''.join(f'<div style="display:grid;grid-template-columns:250px minmax(0,1fr);gap:32px;padding:30px 0;border-top:3px solid {line}"><div style="font-size:{ls}px;font-weight:600">{a}</div><div style="font-size:{ts}px;line-height:1.3">{b}</div></div>' for a,b in items)+'</div>'

def wit(a,b): return f'<div style="display:flex;flex-direction:column;gap:10px;border-top:3px solid {P};padding-top:26px"><div style="font-size:46px;font-weight:600;color:{A}">{a}</div><div style="font-size:40px;line-height:1.33">{b}</div></div>'



import random
random.seed(11);g=''
for _ in range(120):
    g+=f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(520,960)}" r="{random.choice([2,2,3,4])}" fill="{P}" opacity=".55"/>'
for q,(x,y,c) in enumerate(((560,840,"#FF6B5A"),(700,800,"#7FB2FF"),(840,860,"#FFD54F"))):
    g+=f'<g opacity=".28"><circle cx="{x}" cy="{y}" r="110" fill="{c}"/></g><circle cx="{x}" cy="{y}" r="30" fill="#FFF3E0"/>'
def tree(x,y,s,c):
    return f'<path d="M{x} {y-300*s} L{x+95*s} {y} H{x-95*s}Z" fill="{c}"/><rect x="{x-10*s}" y="{y}" width="{20*s}" height="{60*s}" fill="#1B140D"/>'
for k in range(10):g+=tree(-40+k*125,1080+(k%2)*30,1.25,"#14301F")
g+='<path d="M0 1120 H1080 V1350 H0Z" fill="#0B1A12"/>'
for k in range(8):g+=tree(-60+k*160,1300+(k%2)*30,1.6,"#0A1F14")
cover=f"""<svg aria-hidden="true" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0">{g}</svg>@@HEAD<div style="position:relative;display:flex;flex-direction:column;gap:24px">{h("Luci nel bosco<br>accanto alla<br>base aerea",122)}<p style="margin:0;font-size:44px;line-height:1.25">Rendlesham, Inghilterra. 26 dicembre 1980, ore 3.</p></div>"""
s2=h("Il fatto")+rows([("Quando","26 dicembre 1980, verso le 3 di notte."),("Dove","Bosco di Rendlesham, Suffolk. Accanto alle basi RAF di Woodbridge e Bentwaters, usate dall’aviazione americana."),("Chi","Una pattuglia di sicurezza americana al cancello est di Woodbridge."),("Cosa vede","Luci che sembrano scendere tra gli alberi."),("Nel bosco","I militari raccontano un oggetto luminoso, dall’aspetto metallico, con luci colorate.")],K,32,38)
s3=h("I testimoni")+wit("Il sergente Jim Penniston","Anni dopo dice di aver toccato un velivolo. All’epoca non ne parlò e nessuno lo conferma.")+wit("L’aviere John Burroughs","Nella sua deposizione disegna quello che ha visto. Il colonnello userà anche quel disegno.")+wit("Il colonnello Charles Halt","Vicecomandante della base. Due notti dopo entra nel bosco con una squadra, un contatore Geiger e un registratore acceso.")
s4=h("Il rapporto",112)+rows([("Il memo","13 gennaio 1981: Halt scrive al Ministero della Difesa britannico. Titolo: “Unexplained Lights”, luci inspiegate."),("Le buche","Tre impronte nel terreno, profonde circa 4 cm e larghe 18, disposte a triangolo."),("Le radiazioni","Il contatore segna 0,1 milliroentgen, con i valori più alti nelle buche e al centro del triangolo."),("Pubblico","Nel 1983 il memo esce negli Stati Uniti grazie alla legge sull’accesso agli atti (FOIA).")],K,32,38)
s5=h("Le ipotesi")+wit("Il faro di Orford Ness","È sulla costa, a circa 8 km, sulla stessa linea di vista. La polizia, arrivata dopo le 4, vide solo la sua luce.")+wit("Stelle e una meteora","Quella notte un bolide molto luminoso attraversò il cielo. Le luci viste da Halt potrebbero essere stelle basse.")+wit("I conigli","Per i forestali, le tre buche potevano essere scavi di conigli.")
s6=h("Cosa non torna")+rows([("Le date","Il memo sposta tutto di un giorno: scrive 27 e 29 dicembre."),("Le radiazioni","Nelle buche valori più alti. Altrove nel bosco, valori vicini al livello naturale."),("Il racconto","Il velivolo toccato da Penniston compare solo anni dopo."),("Gli alieni","Nessuna prova.")],K)
s7=f'<div style="display:flex;flex-direction:column;gap:34px"><div style="font-size:42px;font-weight:600">Esito del dossier</div><h1 style="{H}font-size:190px;line-height:0.92;color:{A}">Ancora<br>aperto.</h1><p style="margin:0;font-size:44px;line-height:1.35">Il faro spiega molte luci. Le buche, le misure e il memo di un colonnello restano discussi da 45 anni.</p><p style="margin:0;font-size:60px;font-weight:600;line-height:1.2">Cosa pensi che fosse?<br>Scrivilo nei commenti.</p></div>'+f'<div style="margin-top:auto;border-top:3px solid {P};padding-top:26px;font-size:30px;line-height:1.4">Fonti: memo di C. Halt “Unexplained Lights”, 13 gennaio 1981 (reso pubblico con il FOIA, 1983); Camera dei Lord, risposte scritte del 14 ottobre 1997; I. Ridpath, indagini sul caso; rapporto della polizia del Suffolk.</div>'
S=[("Main","Copertina",cover,1),("Fatto","Il fatto",s2,0),("Testimoni","I testimoni",s3,1),("Rapporto","Il rapporto",s4,0),("Ipotesi","Le ipotesi",s5,1),("Dubbi","Cosa non torna",s6,0),("Esito","Esito",s7,1)]
b={}
for i,(f,t,c,d) in enumerate(S):
    open(f'project/{f}.dc.html','w').write(page(i+1,t,c,d)); b[f+'.dc.html']=dict(x=i*1160,y=0,w=1080,h=1350,title=f'{i+1}. {t}')
json.dump({"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Carosello Rendlesham 1980","launch":{"view":"canvas"},"pages":[],"boards":b,"order":list(b),"notes":{},"designSystems":[]},open('project/canvas.json','w'))
