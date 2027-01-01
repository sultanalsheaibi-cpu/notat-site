"""© NOTAT on every picture, sketch and design of the lexicon (Sultan, 1 Jan 2027). Safe to run again: a marked file carries a note in its metadata.
python3 src/cmark.py [site root]"""
import sys,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=sys.argv[1] if len(sys.argv)>1 else '.'; T='© NOTAT'; NOTE='notat-c'
F=os.path.join(R,'assets/fonts/fr700.ttf')
def done(im): return NOTE in str(im.info.get('comment',''))+str((im.getexif() or {}).get(0x8298,''))
def mark(p):
    im=Image.open(p)
    if done(im): return 0
    k=im.format; a='/sketch/' in p; im=im.convert('RGBA' if im.mode in('RGBA','LA','P') and k!='JPEG' else 'RGB'); W,H=im.size
    fs=max(13,round(min(W,H)*(.036 if a or '/og/' in p else .046))); f=ImageFont.truetype(F,fs); d=ImageDraw.Draw(im); b=d.textbbox((0,0),T,font=f); w=b[2]-b[0]
    m=round(min(W,H)*(.035 if a or '/og/' in p else .11)); x=W-m-w-b[0]; y=H-m-b[3]
    if a or '/og/' in p: y=H-round(H*.03)-b[3]
    if a: d.text((x,y),T,font=f,fill=(95,91,82) if im.mode=='RGB' else (95,91,82,255))
    else:
        s=Image.new('L',im.size,0); ImageDraw.Draw(s).text((x,y),T,font=f,fill=215); s=s.filter(ImageFilter.GaussianBlur(fs*.25)); im.paste((30,25,20) if im.mode=='RGB' else (30,25,20,255),(0,0),s)
        ImageDraw.Draw(im).text((x,y),T,font=f,fill=(248,242,232) if im.mode=='RGB' else (248,242,232,255))
    e=Image.Exif(); e[0x8298]='notat-c © NOTAT'
    if k=='JPEG': im.convert('RGB').save(p,quality=88,exif=e,optimize=True)
    else: im.save(p,'WEBP',quality=86,exif=e,method=6)
    return 1
if __name__=='__main__':
    n=0
    for g in('assets/lex/*.jpg','assets/lex/blend/*.webp','assets/sketch/*.webp','assets/og/lexicon*.jpg'):
        for p in sorted(glob.glob(os.path.join(R,g))): n+=mark(p)
    print('© NOTAT added to',n,'pictures')
