"""Render DrSigma Instagram story cards (1080x1920 PNG) from JSON specs.
Spec: stories/specs/<name>.json -> output: stories/<name>.png (only rendered if the PNG is missing).
Types:
  quiz:   {"type":"quiz","title":"Common mistake of the day","stem":"...","options":["A) ..",...],"note":"Vote below. Answer at 10pm."}
  answer: {"type":"answer","title":"Answer: D) Diltiazem","body":"paragraphs separated by \\n","line":"memory line"}
  update: {"type":"update","title":"New on DrSigma","subtitle":"Gout lesson updated","body":"..."}
"""
import json, os, glob, textwrap
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F=os.path.join(ROOT,'studio','fonts'); B=os.path.join(F,'Inter-Bold.otf'); R=os.path.join(F,'Inter-Medium.otf')
W,H=1080,1920; GOLD=(255,214,102); SOFT=(200,240,235)
def font(p,s): return ImageFont.truetype(p,s)
def base():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(6+8*t),int(60+56*t),int(58+50*t)))
    logo=Image.open(os.path.join(ROOT,'stories','logo.png')).convert('RGBA').resize((200,200))
    im.paste(logo,(W//2-100,150),logo); return im,d
def para(d,text,y,f,fill='white',width=36,gap=14,x=90):
    for line in text.split('\n'):
        for l in (textwrap.wrap(line,width) or ['']):
            d.text((x,y),l,font=f,fill=fill); y+=f.size+gap
    return y
def fit(d,text,y,path,size,width,maxy,fill='white'):
    while True:
        w=max(20,int(width*size0(size)))
        lines=sum(len(textwrap.wrap(l,w) or ['']) for l in text.split('\n'))
        if y+lines*(size+14)<=maxy or size<=28: return para(d,text,y,font(path,size),fill,w)
        size-=2
def size0(s): return 46/s
def render(spec,out):
    im,d=base(); t=spec['type']
    if t=='quiz':
        y=420; d.text((90,y),spec.get('title','Common mistake of the day'),font=font(B,58),fill=GOLD); y+=110
        y=fit(d,spec['stem'],y,B,46,36,1000)+40
        for o in spec['options']: y=para(d,o,y,font(R,46),width=38,gap=10)+18
        d.text((90,y+30),spec.get('note','Vote below. Answer at 10pm.'),font=font(R,42),fill=SOFT)
    elif t=='answer':
        y=para(d,spec['title'],430,font(B,66),GOLD,width=26)+50
        y=fit(d,spec['body'],y,R,44,38,1450)+50
        if spec.get('line'): para(d,spec['line'],y,font(B,56),width=30)
    elif t=='update':
        y=520; d.text((90,y),spec.get('title','New on DrSigma'),font=font(B,72),fill=GOLD); y+=140
        y=para(d,spec['subtitle'],y,font(B,60),width=28)+30
        fit(d,spec['body'],y,R,46,36,1650)
    else: raise SystemExit('unknown type '+t)
    d.text((W//2,1800),spec.get('footer','drsigma.net  |  7 days free'),font=font(R,40),fill=SOFT,anchor='mm')
    im.save(out)
if __name__=='__main__':
    for sp in sorted(glob.glob(os.path.join(ROOT,'stories','specs','*.json'))):
        n=os.path.splitext(os.path.basename(sp))[0]; out=os.path.join(ROOT,'stories',n+'.png')
        if not os.path.exists(out): render(json.load(open(sp,encoding='utf-8')),out); print('rendered',n)
