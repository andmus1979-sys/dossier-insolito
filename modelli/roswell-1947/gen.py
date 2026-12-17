import json,datetime,math
K,P,A='#101214','#E8EBEA','#FF5A26'
H="font-family:'Barlow Condensed',sans-serif;font-weight:700;margin:0;text-transform:uppercase;"
def craft(x,y,w,h,c): return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>'
def page(n,title,body,dark,top=True):
    bg,fg=(K,P) if dark else (P,K)
    head=f'<div style="position:relative;display:flex;justify-content:space-between;font-size:30px;font-weight:600"><span>Dossier Insolito</span><span>Caso 006 · {n}/7</span></div>'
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
for _ in range(90):
    g+=f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(590,940)}" r="{random.choice([2,2,3,4])}" fill="{P}" opacity=".55"/>'
g+='<circle cx="850" cy="690" r="78" fill="#E8EBEA"/><path d="M0 1010 H90 L130 900 H330 L372 1010 H560 L600 945 H760 L800 1010 H1080 V1350 H0Z" fill="#2A2F35"/><path d="M0 1010 H1080 V1350 H0Z" fill="#3A332D"/>'
g+='<g stroke="#E8EBEA" stroke-width="8" fill="none"><path d="M150 1090 L196 840 L242 1090 M163 1020 H229 M174 960 H218"/></g>'
for i in range(8):
    an=i*math.pi/4; g+=f'<path d="M196 836 L{196+72*math.cos(an-.16):.0f} {836+72*math.sin(an-.16):.0f} L{196+72*math.cos(an+.16):.0f} {836+72*math.sin(an+.16):.0f}Z" fill="#E8EBEA"/>'
for _ in range(34):
    x,y=random.gauss(640,190),random.uniform(1095,1290);k=random.uniform(12,40)*(y/1200);q=[(x+k*random.uniform(.5,1.2)*math.cos(v+random.uniform(-.4,.4)),y+k*.5*math.sin(v)) for v in(0,1.5,3,4.6)]
    g+='<path d="M'+' L'.join(f'{u:.0f} {v:.0f}' for u,v in q)+f'Z" fill="{random.choice([A,A,P])}"/>'
cover=f"""<svg aria-hidden="true" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0">{g}</svg>@@HEAD<div style="position:relative;display:flex;flex-direction:column;gap:24px">{h("Il disco volante<br>che durò un giorno",122)}<p style="margin:0;font-size:44px;line-height:1.25">Roswell, Stati Uniti. 8 luglio 1947.</p></div>"""
s2=h("Il fatto")+rows([("Quando","Estate 1947, nel pieno della febbre dei dischi volanti."),("Dove","Un ranch vicino a Corona, in New Mexico. Il caso prende il nome dalla base di Roswell."),("Chi","L’allevatore Mac Brazel. Avvisa lo sceriffo, che chiama la base."),("Cosa trova","Stagnola, gomma, nastro adesivo e listelli di legno sottili, sparsi su un’area ampia."),("Chi indaga","Il maggiore Jesse Marcel, dell’intelligence, va a raccogliere i pezzi.")],K)
s3=h("Tre versioni ufficiali",108)+wit("8 luglio 1947: è un disco","L’ufficio stampa della base annuncia di aver recuperato un “disco volante”. La notizia fa il giro del mondo.")+wit("Entro un giorno: è un pallone","Il generale Ramey mostra i resti ai giornalisti: un comune pallone meteorologico.")+wit("1994: era un pallone segreto","L’Aeronautica ammette che la storia del meteo era una copertura. Probabilmente era Mogul, un progetto per ascoltare i test nucleari sovietici.")
s4=h("Cosa c’è nero su bianco",100)+rows([("FBI, 8 luglio 1947","Un telex parla di un disco esagonale appeso con un cavo a un grande pallone."),("La base, luglio 1947","Il diario del reparto cita il “disco”, poi riconosciuto come pallone per radar."),("Il Congresso, 1995","I revisori cercano altri documenti del 1947 sul caso. Trovano solo questi due."),("Il buco","I messaggi inviati dalla base dal 1946 al 1949 sono stati distrutti. Non si sa da chi.")],K,32,38)
s5=h("E gli alieni?")+wit("1978","Per trent’anni quasi nessuno ne parla. Poi Marcel dice in un’intervista che quei pezzi non erano terrestri.")+wit("1980","Un libro rilancia la storia e aggiunge i corpi alieni.")+wit("1995","Esce il filmato di un’autopsia aliena: oltre 20 milioni di spettatori. Nel 2006 l’autore ammette che era girato in un salotto di Londra.")
s6=h("Cosa non torna")+rows([("Il pallone","Il segnale del volo Mogul numero 4 si perse a circa 27 km dal ranch. È l’origine più probabile, non una prova."),("I manichini","Per l’Aeronautica i “corpi” erano manichini da paracadute. Ma quei lanci sono degli anni ’50."),("I messaggi","Chi li ha distrutti, quando e con quale permesso? Il modulo non lo dice."),("Gli alieni","Nessuna prova.")],K)
s7=f'<div style="display:flex;flex-direction:column;gap:34px"><div style="font-size:42px;font-weight:600">Esito del dossier</div><h1 style="{H}font-size:190px;line-height:0.92;color:{A}">Spiegato.<br>Quasi.</h1><p style="margin:0;font-size:44px;line-height:1.35">L’esercito mentì davvero. Ma, secondo i documenti, per nascondere un pallone spia e non un’astronave.</p><p style="margin:0;font-size:60px;font-weight:600;line-height:1.2">Ti convince?<br>Scrivilo nei commenti.</p></div>'+f'<div style="margin-top:auto;border-top:3px solid {P};padding-top:26px;font-size:30px;line-height:1.4">Fonti: GAO, rapporto NSIAD-95-187 (1995); U.S. Air Force, rapporti 1994 e 1997; telex FBI 8 luglio 1947; Wikipedia.</div>'
S=[("Main","Copertina",cover,1),("Fatto","Il fatto",s2,0),("Versioni","Tre versioni ufficiali",s3,1),("Documenti","Cosa c’è nero su bianco",s4,0),("Alieni","E gli alieni?",s5,1),("Dubbi","Cosa non torna",s6,0),("Esito","Esito",s7,1)]
b={}
for i,(f,t,c,d) in enumerate(S):
    open(f'project/{f}.dc.html','w').write(page(i+1,t,c,d)); b[f+'.dc.html']=dict(x=i*1160,y=0,w=1080,h=1350,title=f'{i+1}. {t}')
json.dump({"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')},"title":"Carosello Roswell 1947","launch":{"view":"canvas"},"pages":[],"boards":b,"order":list(b),"notes":{},"designSystems":[]},open('project/canvas.json','w'))
