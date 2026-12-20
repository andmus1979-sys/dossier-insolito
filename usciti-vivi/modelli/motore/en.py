import base, os, re, json
W=1080
BRAND=os.environ.get("EN_BRAND","Out Alive")
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"en_tr.json")))
T.update({"Usciti Vivi":BRAND,"Seguici e mandalo a un amico.":"Follow us and send it to a friend.","Scorri":"Swipe","Vivi.":"Alive.","Tu avresti":"Would you have"})
_o=base.text
def text(c,s,*a,**k):
    if s.startswith("Giorno "): s="Day "+s[7:]
    elif s.startswith("ossigeno "): s="oxygen "+s[9:]
    else: s=T.get(s,s)
    x=a[0] if a else 0; size=a[2] if len(a)>2 else 40; bold=a[5] if len(a)>5 else k.get('bold',True)
    if len(a)>2 and size>34:
        while size>34:
            base.font(c,size,bold)
            if c.text_extents(s)[4]<=W-x-40: break
            size-=2
        a=list(a); a[2]=size
    return _o(c,s,*a,**k)
base.text=text
