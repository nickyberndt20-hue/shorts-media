import sys,glob
from PIL import Image, ImageDraw
fs=sorted(glob.glob('still_*.jpg')); n=len(fs); cols=8; w,h=270,480
rows=(n+cols-1)//cols; S=Image.new('RGB',(cols*w,rows*h),'black'); d=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    im=Image.open(f).resize((w,h)); S.paste(im,((i%cols)*w,(i//cols)*h)); d.text(((i%cols)*w+5,(i//cols)*h+5),f[6:11],fill='yellow')
S.save(sys.argv[1])
