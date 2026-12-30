# cream die-cut edge so each bird reads as a patch on any hat colour, then trim
from PIL import Image,ImageFilter
import numpy as np
for n in ('goose','flamingo','duck'):
    im=Image.open(f'/tmp/{n}_raw.png').convert('RGBA');im=im.crop(im.getbbox())
    c=Image.new('RGBA',(im.width+80,im.height+80));c.paste(im,(40,40));a=c.getchannel('A')
    A=np.array(a.resize((c.width//2,c.height//2)))>128;D=np.zeros_like(A);r=14
    for dy in range(-r,r+1):
        for dx in range(-r,r+1):
            if dx*dx+dy*dy<=r*r: D|=np.roll(A,(dy,dx),(0,1))
    s=Image.fromarray((D*255).astype('uint8')).resize(c.size).filter(ImageFilter.GaussianBlur(4)).point(lambda v:max(0,min(255,(v-118)*23)))
    e=Image.new('RGBA',c.size,(255,253,247,0));e.putalpha(s);e.alpha_composite(c);e=e.crop(e.getbbox());e.save(f'/tmp/{n}.png');print(n,e.size)
sh=Image.new('RGB',(2100,760),(30,45,80));x=40
for n in ('goose','flamingo','duck'):
    e=Image.open(f'/tmp/{n}.png');t=e.resize((int(e.width*680/e.height),680));sh.paste(t,(x,40),t);x+=t.width+60
sh.save('/tmp/sheet.png')
