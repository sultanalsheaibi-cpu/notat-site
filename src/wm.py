import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT=os.environ.get('NOTAT_FONT','/home/claude/notat-site/assets/fonts/fr700.ttf')
def wm(im,S=0.032,M=0.035):
    im=im.convert('RGB'); W,H=im.size
    fs=max(18,int(W*S)); f=ImageFont.truetype(FONT,fs)
    t='notat.sa'; d=ImageDraw.Draw(im); bb=d.textbbox((0,0),t,font=f)
    m=int(W*M); x=m; y=H-m-(bb[3]-bb[1])-bb[1]
    sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).text((x,y),t,font=f,fill=150)
    sh=sh.filter(ImageFilter.GaussianBlur(fs*0.18))
    im.paste((30,25,20),(0,0),sh)
    ImageDraw.Draw(im).text((x,y),t,font=f,fill=(248,242,232))
    return im
def crop(im,ratio,fy=0.5):
    W,H=im.size
    if W/H>ratio: nw=int(H*ratio); x=(W-nw)//2; return im.crop((x,0,x+nw,H))
    nh=int(W/ratio); y=int(min(max(fy*H-nh/2,0),H-nh)); return im.crop((0,y,W,y+nh))
