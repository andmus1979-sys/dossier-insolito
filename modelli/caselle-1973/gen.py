import json,datetime,math
K,P,A='#101214','#E8EBEA','#FF5A26'
H="font-family:'Barlow Condensed',sans-serif;font-weight:700;margin:0;text-transform:uppercase;"
def craft(x,y,w,h,c): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>'
def page(n,title,body,dark,top=True):
    bg,fg=(K,P) if dark else (P,K)
    head=f'<div style="position:relative;display:flex;justify-content:space-between;font-size:30px;font-weight:600"><span>Dossier Insolito</span><span>Caso 007 · {n}/7</span></div>'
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
random.seed(7);g=''
for _ in range(110):
    g+=f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(560,1000)}" r="{random.choice([2,2,3,4])}" fill="{P}" opacity=".55"/>'
g+='<g opacity=".22"><ellipse cx="640" cy="760" rx="260" ry="200" fill="#B388FF"/></g><g opacity=".35"><ellipse cx="640" cy="760" rx="150" ry="120" fill="#7FB2FF"/></g>'
g+='<circle cx="640" cy="760" r="74" fill="#FFF3E0"/><circle cx="640" cy="760" r="92" fill="none" stroke="#FF5A26" stroke-width="6" opacity=".7"/>'
g+='<path d="M0 1080 H1080 V1350 H0Z" fill="#23282B"/><path d="M430 1350 L520 1080 H580 L690 1350Z" fill="#3A3F44"/>'
for k in range(5):g+=f'<rect x="{546-k*2}" y="{1100+k*k*14}" width="{8+k*4}" height="{14+k*6}" fill="{P}" opacity=".85"/>'
g+='<g><path d="M140 1080 L156 790 H204 L220 1080Z" fill="#4A5260"/><path d="M96 790 H264 L246 700 H114Z" fill="#3B4250"/><rect x="128" y="716" width="30" height="50" fill="#FFD54F"/><rect x="165" y="716" width="30" height="50" fill="#FFD54F"/><rect x="202" y="716" width="30" height="50" fill="#FFD54F"/><rect x="88" y="680" width="184" height="22" fill="#2E343F"/></g>'
g+='<g transform="translate(900,960)"><path d="M-110 0 C-110 -12 70 -14 110 -4 C100 12 -110 14 -110 0Z" fill="#D9DDE2"/><path d="M-10 0 L-60 52 H-32 L34 0Z" fill="#B9BEC5"/><path d="M-86 -4 L-114 -46 H-94 L-64 -6Z" fill="#B9BEC5"/></g>'
cover=f"""<svg aria-hidden="true" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0">{g}</svg>@@HEAD<div style="position:relative;display:flex;flex-direction:column;gap:24px">{h("L’UFO sopra<br>l’aeroporto<br>di Torino",122)}<p style="margin:0;font-size:44px;line-height:1.25">Caselle, 30 novembre 1973. Ore 19.</p></div>"""
s2=h("Il fatto")+rows([("Quando","Venerdì 30 novembre 1973, verso le 19."),("Dove","Aeroporto di Torino-Caselle, civile e militare insieme."),("Chi","Riccardo Marano, 28 anni, pilota di un Piper che sta per atterrare."),("L’allarme","La torre lo avvisa: c’è un oggetto non identificato a circa 400 metri da terra."),("Cosa vede","Un globo luminoso che cambia colore: viola, blu, rosso.")],K)
s3=h("I testimoni")+wit("Il pilota del Piper","Lo vede a circa 3,5 km. Prova ad avvicinarsi e lo segue verso Voghera. L’oggetto si sposta a scatti.")+wit("Due voli Alitalia","I piloti di due DC-9 in arrivo da Parigi e da Roma descrivono un globo luminoso che pulsa.")+wit("La torre di controllo","Il personale osserva a lungo una luce ferma, o quasi ferma, nel cielo.")
s4=h("Cosa dice il radar",108)+rows([("Caselle","Sullo schermo compare un’eco grande come quella di un aereo di linea. All’inizio è ferma."),("Mortara","Secondo documenti declassificati, anche questo radar militare registrò tracce non identificate."),("Il colonnello","Rustichelli, comandante dell’aeroporto militare, confermò ai giornali. Ma quella sera non era in servizio."),("Le carte","I tracciati radar e i rapporti ufficiali non sono mai stati ritrovati.")],K,32,38)
s5=h("Le ipotesi")+wit("Venere","In quel periodo il pianeta brillava molto nel cielo della sera. Spiega alcune luci viste da terra, non le manovre descritte dai piloti.")+wit("Una sfera di plasma","Un fenomeno elettrico raro, come il fulmine globulare, potrebbe spiegare luce ed eco radar. Ma lo conosciamo poco.")+wit("La suggestione","In quei giorni in Piemonte si parlava molto di UFO. La paura può ingigantire una luce.")
s6=h("Cosa non torna")+rows([("I numeri","I giornali scrissero 900 km/h e velocità supersoniche. In TV Marano non diede cifre."),("Il radar","Due radar e tre piloti, ma nessun tracciato conservato."),("Il rapporto","Un rapporto riservato dell’Aeronautica del 1973 non è mai stato ritrovato negli archivi."),("Gli alieni","Nessuna prova.")],K)
s7=f'<div style="display:flex;flex-direction:column;gap:34px"><div style="font-size:42px;font-weight:600">Esito del dossier</div><h1 style="{H}font-size:190px;line-height:0.92;color:{A}">Ancora<br>aperto.</h1><p style="margin:0;font-size:44px;line-height:1.35">Venere spiega una parte delle luci. Le manovre viste dai piloti, no. E le prove del radar sono sparite.</p><p style="margin:0;font-size:60px;font-weight:600;line-height:1.2">Cosa pensi che fosse?<br>Scrivilo nei commenti.</p></div>'+f'<div style="margin-top:auto;border-top:3px solid {P};padding-top:26px;font-size:30px;line-height:1.4">Fonti: CISU, “Caselle, 1973” e E. Russo, “Radar e aerei a caccia di UFO sopra l’aeroporto di Caselle” (2023); La Stampa, 1° dicembre 1973; France Soir, 2 dicembre 1973.</div>'
S=[("Main","Copertina",cover,1),("Fatto","Il fatto",s2,0),("Testimoni","I testimoni",s3,1),("Radar","Cosa dice il radar",s4,0),("Ipotesi","Le ipotesi",s5,1),("Dubbi","Cosa non torna",s6,0),("Esito","Esito",s7,1)]
b={}
for i,(f,t,c,d) in enumerate(S):
    open(f'project/{f}.dc.html','w').write(page(i+1,t,c,d)); b[f+'.dc.html']=dict(x=i*1160,y=0,w=1080,h=1350,title=f'{i+1}. {t}')
json.dump({"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Carosello Caselle 1973","launch":{"view":"canvas"},"pages":[],"boards":b,"order":list(b),"notes":{},"designSystems":[]},open('project/canvas.json','w'))
