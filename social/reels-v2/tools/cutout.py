import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
# flood fill white background from the edges, soft 1px edge, crop
def cut(src,dst,size=None,th=10):
    im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(int)
    from collections import deque
    import scipy.ndimage as nd
    near=((a.max(axis=2)-a.min(axis=2))<9)&(a.min(axis=2)>190)
    lab,n=nd.label(near); edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    bg=np.isin(lab,list(edges:=edge)); fg=~bg
    l2,n2=nd.label(fg); s=nd.sum(fg,l2,range(1,n2+1)); fg=l2==(np.argmax(s)+1); fg=nd.binary_fill_holes(fg); fg=nd.binary_opening(fg,iterations=3); fg=nd.binary_erosion(fg,iterations=2)
    al=Image.fromarray((fg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    o=im.convert('RGBA'); o.putalpha(al); b=al.getbbox(); o=o.crop(b)
    if size: o=o.resize((size,round(o.height*size/o.width)),Image.LANCZOS)
    o.save(dst); print(dst,o.size)
for x in sys.argv[1:]:
    s,d,w=x.split(':'); cut(s,d,int(w))
