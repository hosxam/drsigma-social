"""headlast: wooden toy, womb set in this film's colours, hands. python3 bake.py q|toy|womb|ring|hands"""
import sys;sys.path[:0]=['/home/claude/px/vid/headlast','/home/claude/px/vid/somersault'];ME='/home/claude/px/vid/headlast/'
from r3 import *
import fet,fet2
import bk_womb as BW,womb as WM
from womb import womb,X,Y,W,H,lay,lp
from art import hx
fetus=fet2.fetus;A=sys.argv[1:]
BW.CL_=hx('0c3834 1c5a52 34806e 58a48c 84c4a6 b0dcc0 d4eed8 ecf8ea ffffff');BW.CR_=hx('3a2c74 5a4aa8 7c6cd0 a498e6 ccc4f6')
WM.WATR=hx('0c0820 160e34 24164e 36226c 4c348a 684aa8 8a68c4 b294de dcc8f4')
dump=lambda n,o:pickle.dump(o,open(ME+'a/'+n+'.pkl','wb'))
WD=hx('3a1a0c 663414 94541e bc7a34 d89c50 ecbc76 f8d8a0 fdecc8 fffaea');BL=hx('0a1c46 143a7a 1e5cac 3480d0 5ea4e6 94c8f4 c8e6fc ffffff');RE=hx('48081a 80142a b42a36 d84c48 ee7a64 f8a88a fdd4bc fff4ea');YE=hx('4a2804 86500a c0800e e8ac20 f8cc48 fce484 fff6c8 ffffff');GR=hx('06302a 0e564a 1c806a 36a688 62c6a4 9ae2c4 d0f6e4 ffffff')
def toy(rz,SC,w,h,oy=0.,yaw=-14,pitch=10):
    """stacking-toy baby: painted wooden head, three rings, two knob feet. origin = middle"""
    R=rotm(pitch,0,0)@rotm(0,0,rz)@rotm(0,yaw,0);s=S();s.at(R)
    s.ell((0,1.02,0),(1.,.96,.96),1,0,0);s.cone((0,-1.45,0),(0,.25,0),.30,.30,1,1,0)
    for i,(y,r) in enumerate(((.02,.56),(-.50,.64),(-1.02,.60))):s.box((0,y,0),(r-.16,.24,r-.16),.16,2+i,2+i,0);s.ell((0,y,0),(r,.25,r),2+i,2+i,.06)
    for x in(-.27,.27):s.ell((x,-1.46,.10),(.235,.22,.27),1,6,0)
    s.ell((0,2.0,0),(.12,.10,.12),4,7,.03)
    o=s.render(w,h,0,oy,SC,6,.45);P=o['P']@R;x,y,z=P[...,0],P[...,1],P[...,2];m=o['m']
    gr=.05*np.sin((y*2.2+.5*np.sin(x*2.2)+z)*9)*(m==1)+.02*noise(h,w,2,3)
    im,M=shade(o,{1:(WD,.35,1.06),2:(BL,.4,1.05),3:(YE,.4,1.0),4:(RE,.4,1.05)},dz=.75,edge=.12,ol=(34,12,18),tint=gr)
    f=(m==1)&(z>.25)&(y>.2)
    for ex in(-.38,.38):
        u=(x-ex)/.17;k=f&(np.abs(u)<1)&(np.abs(y-(1.02-.10*(1-u*u)))<.036);im[k]=(58,24,26)
        c=(((x-ex*1.45)/.17)**2+((y-.78)/.12)**2);k=f&(c<1)&(np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]<.75);im[k]=(236,126,106)
    u=x/.17;k=f&(np.abs(u)<1)&(np.abs(y-(.62+.07*u*u))<.032);im[k]=(150,44,48)
    k=(m==1)&(y>1.42+.10*np.cos(x*5)+.04*np.sin(x*11))&(y>.3);im[k]=im[k]*np.array([.52,.36,.30])
    return rgba(im.astype(np.uint8),M)
def canal():
    """soft passage below the neck of the womb, cut open"""
    o=np.zeros((H,W,4),np.uint8);d=np.abs(X-150)-(43+3*np.sin(Y/13));n=noise(H,W,3,8);k=(Y>366)&(d<22+3*np.sin(Y/21));v=np.where(d<0,.16+.12*np.clip(-d/40,0,1)+.05*np.sin(Y/3.6),.60+.12*np.sin(Y/3.2+n)-.018*d+.05*n)
    top=np.clip((Y-366)/14,0,1);k&=(d<22*np.sqrt(top)+3);a=ramp_(v,hx('1c0410 3c0a1c 68182e 9c3c4c c4686c e0948c f4c0b0 fde4d6'));o[k,:3]=a[k];o[k,3]=255;e=k&(cv2.erode(k.astype(np.uint8),np.ones((3,3)))==0);o[e]=(24,4,12,255);e=k&(np.abs(d)<1);o[e]=(60,12,28,255);return o
ramp_=lambda v,p:BW.ramp(np.clip(v,0,.99),p,.85)
def sc(op,st,f,Z=1.15,AT=(150,330)):
    w=womb(Z,AT,st=st,low=False,op=op);o=np.zeros((H,W,4),np.uint8);C=canal()
    cut=(np.abs(X-150)<op*Z)&(Y>AT[1]-34)&(Y<AT[1]+50*Z)&~w['ins']
    lay4(o,C);[lay4(o,a) for a in(w['back'],w['wall'])];q=cut&w['solid'];o[q,:3]=(52,12,26);so=w['solid']&~cut
    k=f['m']&~so&(w['ins']|w['can']|cut|((Y>AT[1]-4)&(np.abs(X-150)<41)));k&=~((Y>AT[1]+50*Z)&(np.abs(X-150)>42));o[k,:3]=f['im'][k];o[k,3]=255;o[so,:3]=w['wall'][so][:,:3];return o
def lay4(o,a):k=a[...,3]>0;o[k]=a[k]
if 'toy' in A or 'q' in A:
    T=[toy(r,46.,240,240) for r in((0,90,180) if 'q' in A else range(0,360,15))]
    if 'toy' in A:dump('toy',dict(big=T,small=[toy(r,17.,96,96) for r in range(0,360,15)]))
    show(T[:13:2] if 'toy' in A else T,ME+'t/toy.png',k=1,bg=(120,170,190))
if 'ring' in A or 'q' in A:
    WM.TILT=0.;n=2 if 'q' in A else 9;O=dict(head=[],bot=[],stuck=[]);SC=58.
    for i in range(n):
        q=i/(n-1);O['head'].append(sc(lp(2,40,q),1.,fetus(0,0,SC,154,lp(214,254,q),rz=352)));O['bot'].append(sc(lp(2,25,q),1.,fetus(0,0,SC,140,lp(222,256,q),rz=186)))
    for i in range(2 if 'q' in A else 5):q=i/4;O['stuck'].append(sc(25+1.5*q,1.,fetus(0,0,SC,146,lp(364,374,q),rz=180,pose='hang',neck=6)))
    if 'ring' in A:dump('ring',O)
    show([O['head'][0],O['head'][-1],O['bot'][0],O['bot'][-1],O['stuck'][0],O['stuck'][-1]],ME+'t/ring.png',k=1,bg=(24,40,80))
if 'womb' in A or 'q' in A:
    WM.TILT=math.radians(-9);w=womb(.96,(150,392),low=False);ly=BW.layers(0.,w,.96);O={}
    for key,rz,cx,cy,kw in(('cep',360,150,262,{}),('bre',174,150,268,{}),('foot',176,152,238,dict(pose='foot')),('ext',178,146,262,dict(neck=-46))):
        L=[]
        for j,(k_,b_) in enumerate(((0,0),(.3,.8),(.6,1.5),(.25,.6))[:1 if 'q' in A else 4]):f=fetus(k_,b_,54.,cx,cy-j%2,rz=rz,**kw);o,k=BW.comp(w,ly,f);L.append(dict(im=o,b=k,head=f['head'],bot=f['bot']))
        O[key]=L
    if 'womb' in A:
        dump('big',O);w=womb(.76,(150,356),low=False);ly=BW.layers(0.,w,.76);R=[]
        for i in range(31):
            q=i/30;t=math.sin(math.pi*q);cx=lp(152,146,q)+2*math.sin(2*math.pi*q);cy=lp(lp(268,240,min(1,q*5)),246,q)-6*t;f=fetus(.25*t,0,42.,cx,cy,rz=180+180*q);o,k=BW.comp(w,ly,f,1+.17*t**1.5,1-.05*t);R.append(dict(im=o,head=f['head'],bot=f['bot']))
        dump('roll',R)
    show([O[k][0]['im'] for k in O],ME+'t/womb.png',k=1,bg=(120,170,200))
if 'hands' in A:
    from bk_h2 import one,SOFT
    O={}
    for nm,mir,a0,a1 in(('head',1,56,176),('bot',-1,-64,32)):
        for a in range(a0,a1+1,12):O[nm,a]=one(SOFT,mir,a+90,59)
    for r in(-40,-20,0):O['L',r]=one(SOFT,1,r,66,34)
    for r in(0,20,40):O['R',r]=one(SOFT,-1,r,66,34)
    dump('hands',O);show([O['L',-20]['im'],O['R',20]['im']],ME+'t/hands.png',k=1)
