from PIL import Image; import glob, sys
fs=sorted(glob.glob('still_*.jpg')); ims=[Image.open(f).resize((270,480)) for f in fs]
W=Image.new('RGB',(270*min(len(ims),7),480*((len(ims)+6)//7)))
for i,im in enumerate(ims): W.paste(im,((i%7)*270,(i//7)*480))
W.save(sys.argv[1])
