import sys,glob
from PIL import Image,ImageDraw
out,h,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); im=im.resize((int(im.width*h/im.height),h)); ImageDraw.Draw(im).text((6,6),f.split('/')[-1],fill=(255,0,0)); ims.append(im)
w=max(i.width for i in ims); rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out,quality=88)
