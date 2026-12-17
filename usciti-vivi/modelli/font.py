# Crea i caratteri "BitterX Black" e "BitterX SemiBold" usati dai modelli
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as iv
import os
os.makedirs(os.path.expanduser("~/.fonts"),exist_ok=True)
for n,w in(("BitterX Black",850),("BitterX SemiBold",600)):
    f=iv(TTFont("/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf"),{"wght":w})
    for r in list(f["name"].names):
        if r.nameID in(16,17,21,22,25): f["name"].removeNames(r.nameID)
    for i,s in((1,n),(2,"Regular"),(4,n),(6,n.replace(" ",""))): f["name"].setName(s,i,3,1,0x409); f["name"].setName(s,i,1,0,0)
    f["OS/2"].usWeightClass=400; f.save(os.path.expanduser(f"~/.fonts/{n}.ttf"))
