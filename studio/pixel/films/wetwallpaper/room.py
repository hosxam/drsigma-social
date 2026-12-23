"""His living room. The papered wall lines up with the inside of the eye: the clock hangs where the optic disc is, the family photo where the macula is, the damp starts in the top left corner."""
from sec import *
from PIL import Image,ImageDraw,ImageFont
PAP=hx('4a1016 6a1c1c 8c2c22 a83c2a c05034 d46a44 e4885c f0a87c')
VINE=((104,22,28),(236,176,92),(255,222,150));PLA=hx('2a2226 443638 604e4a 7e6a60 9c8874 b8a68c d2c4a8');BKP=hx('5a4a44 847064 a89684 c6b69e ded0b6 efe6d0 faf4e4')
WD=hx('1a0a08 32140c 4e2412 6e381a 8e4e26 b06a36 ce8a4c')
CLK=(212,236,25);PHO=(128,252)
def paper():
    n1=noise(H,W,1.,23);n12=noise(H,W,14,24);l=np.exp(-(((Xp-236)/150)**2+((Yp-330)/190)**2));v=.40+.30*l+.035*n12+.02*n1
    v+=.05*(((Xp//20).astype(int))%2)                                         # woven stripe
    im=ramp(np.clip(v,0,.99),PAP,.8).copy();I=Image.fromarray(im);d=ImageDraw.Draw(I)
    for cx in range(-10,W+40,40):                                              # climbing vine with leaves and flowers
        P=[(cx+9*math.sin(y/22.+cx),y) for y in range(-10,H+10,4)]
        d.line([(x+1,y+1) for x,y in P],fill=VINE[0],width=2);d.line(P,fill=VINE[1],width=1)
        for j,y in enumerate(range(-6,H,22)):
            x=cx+9*math.sin(y/22.+cx);s=1 if j%2 else -1
            d.polygon([(x,y),(x+s*7,y-7),(x+s*13,y-5),(x+s*8,y+1)],fill=VINE[0]);d.polygon([(x,y-1),(x+s*6,y-7),(x+s*12,y-6),(x+s*7,y-1)],fill=VINE[1]);d.line((x+s*2,y-2,x+s*9,y-5),fill=VINE[2])
            if j%4==1:
                a,b=x-s*7,y+4
                for q in range(5):t=q*1.2566;d.ellipse((a+4*math.cos(t)-2.4,b+4*math.sin(t)-2.4,a+4*math.cos(t)+2.4,b+4*math.sin(t)+2.4),fill=(252,206,150),outline=VINE[0])
                d.ellipse((a-1.6,b-1.6,a+1.6,b+1.6),fill=(150,40,40))
    im=np.array(I);im=np.clip(im*(.62+.55*l+.05*n12)[...,None],0,255).astype(np.uint8)
    return im
def plaster():
    n1=noise(H,W,1.1,33);n5=noise(H,W,6,34);n18=noise(H,W,20,35);l=np.exp(-(((Xp-236)/150)**2+((Yp-330)/190)**2));im=ramp(np.clip(.44+.10*n5+.05*n1+.16*l,0,.99),PLA,.85).copy()
    d=.62-.0034*np.hypot(Xp*.9,Yp*.8)+.13*n18+.05*n5;k=d>0;im[k]=(im[k]*np.array([.52,.62,.70])).astype(np.uint8);k=(np.abs(d)<.018);im[k]=(im[k]*np.array([.62,.52,.42])).astype(np.uint8);k=(np.abs(d-.16)<.014);im[k]=(im[k]*.72).astype(np.uint8)
    for s in range(9):                                                        # glue left behind
        k=np.abs(Yp-(s*31+8*np.sin(Xp/17+s)))<1.1;k&=noise(H,W,5,40+s)>.2;im[k]=np.clip(im[k].astype(int)+30,0,255)
    return im
def furniture(im):
    n1=noise(H,W,1.,43);I=Image.fromarray(im);d=ImageDraw.Draw(I)
    # floor, skirting
    d.rectangle((0,418,W,426),fill=(230,206,170));d.line((0,417,W,417),fill=OL);d.line((0,427,W,427),fill=OL);im[:]=np.array(I)
    m=Yp>427;v=.42+.12*np.sin(noise(H,W,2,44,14)*2)+.02*n1-.25*(((Yp-427)*.9%17)<1.2)+.0008*(Xp-100);im[m]=ramp(np.clip(v,0,.99),WD,.8)[m]
    # rug
    e=((Xp-140)/150)**2+((Yp-490)/36)**2;m=e<1;im[m]=ramp(np.clip(.45+.18*np.sin(np.sqrt(e)*22)+.04*n1,0,.99),hx('0c2030 14384a 1e566a 2e7a8c 58a8b0 9cd2cc'),.8)[m]
    # sofa
    SO=hx('04181c 08282e 0e3e46 165a62 22787e 369698 58b2b0 86ccc6')
    def pad(x0,y0,x1,y1,r,b=.0):
        X=np.maximum(np.maximum(x0+r-Xp,Xp-x1+r),0);Y=np.maximum(np.maximum(y0+r-Yp,Yp-y1+r),0);D=np.hypot(X,Y);m=D<r+1.5;im[m]=OL;m=D<r;cx,cy=(x0+x1)/2,(y0+y1)/2;ex=np.minimum(np.minimum(Xp-x0,x1-Xp)/9,1);ey=np.minimum(np.minimum(Yp-y0,y1-Yp)/9,1);v=.34+b+.16*np.clip(ex*ey,0,1)-.16*(Yp-cy)/(y1-y0)+.10*(Xp-cx)/(x1-x0)+.03*n1+.10*((Yp-y0)<4);im[m]=ramp(np.clip(v,0,.99),SO,.85)[m]
    pad(18,336,206,430,16);pad(26,344,111,408,10,.06);pad(113,344,198,408,10,.08);pad(26,400,111,430,8,.14);pad(113,400,198,430,8,.16);pad(26,426,198,456,6,-.05);pad(6,376,34,456,13,.08);pad(190,376,218,456,13,.12)
    # cushion
    c,s=.94,.34;u=(Xp-60)*c+(Yp-378)*s;w=-(Xp-60)*s+(Yp-378)*c;D=(np.abs(u)/19)**3.2+(np.abs(w)/18)**3.2;m=D<1.25;im[m]=OL;m=D<1;im[m]=ramp(np.clip(.55-.012*w-.004*u+.20*((np.floor((u+40)/6)+np.floor((w+40)/6))%2)+.03*n1,0,.99),hx('5a2c08 8a4a0c b8701a de9a30 f4c45c fff0b0'),.7)[m]
    # side table and lamp
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.rectangle((226,400,292,407),fill=(150,86,44),outline=OL);d.rectangle((226,400,292,402),fill=(214,146,84));[d.rectangle((x,407,x+5,462),fill=(96,48,24),outline=OL) for x in(232,282)]
    d.rectangle((255,356,261,392),fill=(214,170,80),outline=OL);d.ellipse((243,388,273,401),fill=(178,130,54),outline=OL);d.ellipse((248,372,268,392),fill=(222,180,92),outline=OL);d.ellipse((252,375,258,382),fill=(255,240,190));d.polygon([(238,304),(278,304),(292,356),(224,356)],fill=(250,214,132),outline=OL);im[:]=np.array(I)
    m=(Yp>305)&(Yp<356)&(np.abs(Xp-258)<20+(Yp-304)*.27);im[m]=ramp(np.clip(.92-.022*np.abs(Xp-256)-.003*np.abs(Yp-338)+.02*n1-.12*(np.abs((Xp-258)/(20+(Yp-304)*.27)*6%1-.5)<.10),0,.99),hx('a85a1c d08a30 eeb450 fcd880 fff2be fffdf0'),.8)[m]
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.rectangle((228,392,246,400),fill=(230,224,206),outline=OL);d.line((230,396,244,396),fill=(150,140,130));im[:]=np.array(I)
def deco(im,t=0.,photo=True,py=0,rot=0.,cal='MON',face=None):
    """things hanging on the wall"""
    x,y,r=CLK;I=Image.fromarray(im);d=ImageDraw.Draw(I);d.ellipse((x-r+3,y-r+5,x+r+4,y+r+6),fill=(70,20,20));d.ellipse((x-r-1,y-r-1,x+r+1,y+r+1),fill=OL);d.ellipse((x-r,y-r,x+r,y+r),fill=(206,150,66));d.arc((x-r+1,y-r+1,x+r-1,y+r-1),150,300,fill=(255,232,160),width=2);d.ellipse((x-r+5,y-r+5,x+r-5,y+r-5),fill=(252,244,220),outline=(90,50,20))
    for i in range(12):a=i*math.pi/6;d.line((x+17*math.cos(a),y+17*math.sin(a),x+(14 if i%3 else 12)*math.cos(a),y+(14 if i%3 else 12)*math.sin(a)),fill=(40,24,30),width=1 if i%3 else 2)
    a=-math.pi/2+t*1.05;d.line((x,y,x+9*math.cos(.5),y+9*math.sin(.5)),fill=(40,24,30),width=2);d.line((x,y,x+13*math.cos(-1.9),y+13*math.sin(-1.9)),fill=(40,24,30),width=2);q=math.floor(t*2)/2*math.pi/15*6;d.line((x,y,x+14*math.cos(q),y+14*math.sin(q)),fill=(210,40,50));im[:]=np.array(I)
FR_W,FR_H=52,64
def frame_img(fa):
    """family photo in a frame, fa = small rgb portrait"""
    a=np.zeros((FR_H,FR_W,3),np.uint8);I=Image.fromarray(a);d=ImageDraw.Draw(I);d.rectangle((0,0,FR_W-1,FR_H-1),fill=(196,140,58),outline=OL);d.rectangle((2,2,FR_W-3,FR_H-3),outline=(255,226,146));d.rectangle((5,5,FR_W-6,FR_H-6),fill=(24,12,20));a=np.array(I);h,w=FR_H-14,FR_W-14;a[7:7+h,7:7+w]=cv2.resize(fa,(w,h),interpolation=cv2.INTER_AREA);a[7:7+h//2,7:12]=np.clip(a[7:7+h//2,7:12].astype(int)+30,0,255);return a
