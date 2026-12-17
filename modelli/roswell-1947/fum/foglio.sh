python3 -c "
from PIL import Image
import glob
f=sorted(glob.glob('t_*.png'),key=lambda s:float(s[2:-4]))
s=Image.new('RGB',(5*390,((len(f)+4)//5)*690),'#777')
for i,x in enumerate(f): s.paste(Image.open(x).convert('RGB').resize((380,676)),((i%5)*390,(i//5)*690))
s.save('foglio.png')"
