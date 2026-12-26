from kit import *
X,Y=X_,Y_
n20=noise(H,W,20,5);n6=noise(H,W,6,6);n2=noise(H,W,2,7);n1=noise(H,W,1,8)
def entrance():
    r=np.random.default_rng(2);im=ramp(np.clip(.30+.12*n20+.02*n2+.45*(Y/330.),0,.99),hx('10081e 221036 3c1c50 643064 a04a68 d87860'),.9).astype(np.uint8);I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(10,8,18)
    d.rectangle((14,96,286,402),fill=(226,214,196),outline=ol);d.rectangle((14,96,286,104),fill=(250,244,230))
    for yy in range(114,186,34):
        for xx in range(26,270,32):f=r.random()<.6;d.rectangle((xx,yy,xx+20,yy+22),fill=(255,214,120) if f else (62,84,122),outline=ol);d.line((xx+10,yy,xx+10,yy+22),fill=ol)
    d.rectangle((44,192,256,240),fill=ol);d.rectangle((47,195,253,237),fill=(24,116,122));d.rectangle((47,195,253,198),fill=(120,220,210));d.rectangle((34,240,266,254),fill=(180,190,204),outline=ol);d.rectangle((78,254,222,402),fill=(255,236,180),outline=ol,width=2)
    im=np.array(I);k=Y>400;im[k]=ramp(np.clip(.34+.05*n6+.03*n1+.55*np.exp(-((X-150)/(46+np.maximum(Y-400,0)*.8))**2)*np.clip(1.1-(Y-400)/150,0,1),0,.99),hx('120e20 241e36 40364e 6a5862 b08c74 f0cc90'),.9)[k];txt(im,(151,217),'HOSPITAL',VT(48),(250,255,250),'mm',(6,40,44));return im
ENT=entrance()
def doors(t,q):
    im=ENT.copy();w=int(lp(70,8,q));
    for s in(0,1):
        x0=80 if s==0 else 220-w;im[256:401,x0:x0+w]=(150,196,206);im[258:399,x0+2:x0+max(3,w-2)]=(196,232,234);im[256:401,(x0+w-2) if s==0 else x0:(x0+w) if s==0 else x0+2]=(40,60,76)
        if w>30:
            for j in range(3):cv2.line(im,(x0+8+j*9,390),(x0+min(w-6,40+j*9),270),(240,252,252),2)
    return im
