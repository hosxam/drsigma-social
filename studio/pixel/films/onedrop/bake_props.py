import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller');sys.path.insert(0,'/home/claude/px')
from kit import *
from pr3 import *
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);AD='/home/claude/px/vid/onedrop/a/';O={}
T_='/home/claude/px/vid/onedrop/t/'
r=np.random.default_rng(3)
def box(im,x0,y0,x1,y1,c):im[max(0,int(y0)):int(y1),max(0,int(x0)):int(x1)]=c
# ---------------- cloth, seen from above: soft folds + weave
LIN=hx('54607c 7484a0 98a8be b8c6d4 d2dce4 e6ecee f4f6f2 fffefa ffffff')
h=noise(H,W,34,7)*9
for (x0,y0,x1,y1,a,w) in((-40,150,150,-20,9,16),(330,190,170,560,11,18),(-30,420,120,560,8,14),(200,-20,330,120,8,13),(-20,300,70,340,5,11)):
    p=bez([(x0,y0),((x0+x1)/2+r.uniform(-30,30),(y0+y1)/2+r.uniform(-30,30)),(x1,y1)],16);d,_=polyd(X,Y,p);h+=a*np.exp(-(d/w)**2)
gy,gx=np.gradient(h);lt=.60-.62*(-gx*-.55-gy*-.75)
wv=.030*np.sin(X*np.pi)*0+.035*(((X.astype(int)//2+Y.astype(int)//2)%2)-.5)+.02*noise(H,W,.8,2);v=lt+wv-.05*np.hypot(X-120,Y-200)/300
O['cloth']=ramp(np.clip(v,0,.99),LIN,.5);O['clv']=v.astype(np.float32)
# embroidered hem along the lower edge, moss thread
hm=O['cloth']
for x in range(0,W,16):
    for dx,dy in((0,0),(1,-1),(-1,-1),(2,-2),(-2,-2),(0,-4),(1,-3),(-1,-3),(0,-5)):hm[470+dy*2:472+dy*2,(x+dx*2)%W:(x+dx*2)%W+2]=(58,120,88)
hm[480:482]=(58,120,88);hm[482]=(150,166,176)
# the back of the cloth, used for the fold
O['back']=ramp(np.clip(v*.92-.02+.03*np.sin(Y/9.),0,.99),hx('4a5a72 6a7e96 90a4b6 b0c2ce cad8de e0eaea f0f6f2 fcfffc'),.5)
# ---------------- stain threshold map (value = moment the pixel turns red)
d=np.hypot(X-150,(Y-235)*1.05);a=np.arctan2(Y-235,X-150);O['stain']=(d+3.4*np.sin(a*3+1)+2.2*np.sin(a*7+2)+1.2*noise(H,W,1.6,4)+2.2*(np.abs(np.sin(X*np.pi/4))*np.abs(np.sin(Y*np.pi/4)))).astype(np.float32)
# ---------------- drops, ray traced
BL=hx('1e0208 40040e 6c0a16 9c121e c8202a e63c3a fa6a5c ffaa98 ffe8e0')
def dropS(sc,L,w,hh,neck=.16):
    s=S();s.ell((0,0,0),(1,1.02,1),1,0);s.cone((0,.35,0),(0,L,0),.80,neck,1,0,.35);o=s.render(w,hh,0,(L-1)/2*.95,sc,3,.6);P=o['P'];im,m=shade(o,{1:(BL,1.3,.92)},dz=.7,edge=9)
    k=m&(((P[...,0]-.45)/.33)**2+((P[...,1]+.55)/.22)**2<1)&(np.tile(B8+.5,(hh//8+1,w//8+1))[:hh,:w]<.6);im[k]=np.clip(im[k]*.6+np.array([255,110,80])*.4,0,255)
    k=m&(((P[...,0]+.40)/.17)**2+((P[...,1]-.30)/.26)**2<1);im[k]=(255,240,236);k=m&(((P[...,0]+.55)/.07)**2+((P[...,1]+.12)/.09)**2<1);im[k]=(255,210,200);return rgba(im,m)
O['dropB']=dropS(44,2.5,110,180);O['dropM']=dropS(24,2.4,62,100);O['dropS']=dropS(11,2.3,30,48);O['dropR']=dropS(11,1.25,30,32,.6)
O['hang']=[dropS(40,lp(1.2,2.3,q),110,180,lp(.75,.16,q)) for q in np.linspace(0,1,6)]
# ---------------- balance
BR=hx('2a1404 54300a 865412 b8801e e0aa36 f8d060 ffec9c fffbdc ffffff')
def bal(a):
    s=S();s.cone((0,-3.2,0),(0,1.9,0),.13,.10,1,0);s.ell((0,-3.25,0),(1.25,.20,.9),1,0,.15);s.ell((0,-2.9,0),(.42,.30,.42),1,0,.2);s.ell((0,1.95,0),(.26,.26,.26),1,0,.05);s.ell((0,.2,0),(.2,.13,.2),1,0,.05)
    ra=math.radians(a);e=[(sg*1.62*math.cos(ra),1.65+sg*1.62*math.sin(ra),.12) for sg in(-1,1)];s.cone(e[0],e[1],.085,.085,1,1);pn=[]
    for x,y,z in e:
        s.ell((x,y,z),(.14,.14,.14),1,1);py=y-2.35
        for dx in(-.70,.70):s.cone((x,y-.05,z),(x+dx,py+.05,z+.05),.022,.022,2,2)
        s.ell((x,py,z),(.84,.32,.62),1,3);s.ell((x,py+.36,z),(.81,.32,.60),1,3,.02,1);pn.append((x,py))
    o=s.render(300,360,0,-.75,46,6,.6);im,m=shade(o,{1:(BR,.9,1.02),2:(hx('4a3410 8a6420 c89c40 f0d080'),.3,1.1)},dz=.7,edge=.16,ol=(24,10,6));return rgba(im,m),[(x*46+150,180-(y+.75)*46) for x,y in pn]
O['bal']=[bal(a) for a in np.linspace(0,15,10)]
# ---------------- gold beads
GP=hx('4a2404 8a5008 cc8a14 f4be30 ffe474 fffbd0')
def ball(R,pal,line):
    S_=int(R*2+5)|1;im=np.zeros((S_,S_,3),np.uint8);im[:]=(1,2,3);M.blob(im,S_//2,S_//2,R,R,pal,line);im[int(S_/2-R*.45):int(S_/2-R*.45)+max(1,int(R*.35)),int(S_/2-R*.45):int(S_/2-R*.45)+max(1,int(R*.35))]=(255,255,240);return np.dstack([im,((im!=(1,2,3)).any(-1)*255).astype(np.uint8)])
O['bead']=[ball(q,GP,(44,18,4)) for q in(3.2,4.5,6,9)]
# ---------------- fat
fa,i,gap=cells(H,W,66,60,hx('8a4a10 b87420 dc9e34 f4c454 fede80 ffefac fffad8'),(96,44,30),seed=21,jit=.36,lw=2.4)
v=np.clip(.50+.05*noise(H,W,3,3)+.16*np.clip(gap/40,0,1)-.30*np.clip(1-gap/9,0,1),0,.99);rr=np.random.default_rng(2);cen={}
for j in np.unique(i):
    k=i==j;cy,cx=np.nonzero(k);cen[j]=(cx.mean(),cy.mean(),math.sqrt(k.sum()/3.14))
    v[k]+=(-.0062*((X[k]-cx.mean())*.6+(Y[k]-cy.mean())))
fa=ramp(np.clip(v,0,.99),hx('6a340c 9c5c18 c88828 eab040 fad068 ffe89c fff8d4 fffff4'),.8);fa[gap<5]=(178,84,60);fa[(gap<3.2)]=(120,40,40);fa[gap<1.2]=(70,16,30)
for j,(cx,cy,R) in cen.items():
    if R<14:continue
    cv2.ellipse(fa,(int(cx-R*.42),int(cy-R*.45)),(int(R*.22),int(R*.12)),-35,0,360,(255,255,246),-1)
    a=rr.uniform(0,6.28);x,y=cx+R*.78*math.cos(a),cy+R*.70*math.sin(a);cv2.ellipse(fa,(int(x),int(y)),(7,3),math.degrees(a)+90,0,360,(50,14,60),-1);cv2.ellipse(fa,(int(x),int(y)),(5,2),math.degrees(a)+90,0,360,(112,50,130),-1)
# a small vessel crosses the fat
P=bez([(-20,330),(80,250),(190,420),(330,300)],40);d,_=polyd(X,Y,P);k=d<21;fa[k]=(60,8,24);k=d<19;fa[k]=(244,160,130);k=d<16;fa[k]=(150,40,50);k=d<14.5;fa[k]=ramp(np.clip(.65-.045*d+.04*noise(H,W,2,3),0,.99),hx('4a0814 74101e a01e2a c23238'),.8)[k];O['fat']=fa;O['fatP']=P;O['fatC']=[c for c in cen.values() if c[2]>18]
# ---------------- soft sampling tube and the small brush, both pointing up
def tubeS():
    s=np.zeros((330,24,4),np.uint8);c=12
    for y in range(4,330):
        w=4 if y>10 else 2+(y-4)//3;s[y,c-w-1:c+w+1]=(18,46,60,255);s[y,c-w:c+w]=(150,214,222,255);s[y,c-w:c-w+2]=(236,255,255,255);s[y,c+w-2:c+w]=(84,150,170,255)
        if y>14:s[y,c-1:c+2]=(196,236,238,255)
        if y%22==0 and y>40:s[y,c-w:c+w]=(40,96,116,255)
    s[4:7,c-3:c+3]=(20,60,74,255);s[14:19,c-2:c+2]=(16,44,58,255);return s
O['tube']=tubeS()
def brush(ph):
    s=np.zeros((300,60,4),np.uint8);c=30;s[52:,c-4:c+4]=(30,24,60,255);s[52:,c-3:c+3]=(196,170,236,255);s[52:,c-3:c-1]=(244,232,255,255);s[52:,c+1:c+3]=(130,100,186,255);s[44:58,c-8:c+8]=(30,24,60,255);s[45:57,c-7:c+7]=(150,110,220,255);s[45:57,c-7:c-4]=(222,200,255,255)
    for j in range(-6,7):
        L=40-abs(j)*3.0;x1=c+j*3.3+2.2*math.sin(ph+j*.5);cv2.line(s,(int(c+j*1.1),46),(int(x1),int(46-L)),(30,24,60,255),3)
    for j in range(-6,7):
        L=40-abs(j)*3.0;x1=c+j*3.3+2.2*math.sin(ph+j*.5);cv2.line(s,(int(c+j*1.1),46),(int(x1),int(46-L)),(250,246,255,255) if j%2 else (190,166,232,255),1)
    return s
O['brush']=[brush(p) for p in np.linspace(0,2*math.pi,8,endpoint=False)]
# ---------------- calendar sheets
def page(kind):
    w,h=150,170;s=np.zeros((h,w,4),np.uint8);s[5:,4:]=(10,16,18,130);s[0:h-5,0:w-5]=(28,24,34,255);yy,xx=np.mgrid[0:h,0:w].astype(float);p=ramp(np.clip(.80+.05*noise(h,w,2,3)-.14*yy/h-.05*xx/w,0,.99),hx('b4a488 d4c4a4 ece0c4 f8f2e0 fffdf6'),.7);s[2:h-7,2:w-7,:3]=p[2:h-7,2:w-7]
    c=(28,112,84);s[2:38,2:w-7,:3]=c;s[2:5,2:w-7,:3]=(120,214,168);s[35:38,2:w-7,:3]=(8,60,46)
    for x in(34,110):s[0:12,x-3:x+4]=(28,24,34,255);s[0:10,x-2:x+3]=(210,216,226,255);s[0:10,x-1:x]=(255,255,255,255)
    I=Image.fromarray(s[...,:3].copy());D=ImageDraw.Draw(I);D.fontmode='1'
    if kind=='today':
        D.text((72,21),'TODAY',font=VT(32),fill=(255,250,232),anchor='mm')
    for a in range(5):
        for b in range(6):
            x,y=9+b*22,48+a*22;c_=(196,184,160);D.rectangle((x,y,x+17,y+16),outline=c_);D.line((x+5,y+6,x+11,y+6),fill=(150,138,124));D.line((x+5,y+9,x+9,y+9),fill=(150,138,124))
    s[...,:3]=np.array(I);return s
O['pgT']=page('today');O['pg']=page('x')
# ---------------- room: her table by the window
v=.40+.05*noise(H,W,2,3)+.08*noise(H,W,22,4);im=ramp(np.clip(v+.25*np.exp(-(((X-60)/120)**2+((Y-150)/150)**2)),0,.99),hx('061c1a 0c2e2a 14443c 206054 34806c 58a488 94c8a4'),.9)
wx0,wx1,wy0,wy1=18,118,52,250;box(im,wx0-9,wy0-9,wx1+9,wy1+12,(26,12,10));w_=ramp(np.clip(.55+.10*noise(H,W,1.2,8,6),0,.99),hx('3a1c10 64341c 8e5028 b87840 dca060'),.8);k=(X>wx0-7)&(X<wx1+7)&(Y>wy0-7)&(Y<wy1+9);im[k]=w_[k]
k=(X>wx0)&(X<wx1)&(Y>wy0)&(Y<wy1);sky=ramp(np.clip(.95-.55*(Y-wy0)/(wy1-wy0)+.10*noise(H,W,9,9,3),0,.99),hx('f8b070 fcc88a fee0a8 fff0cc e8f4e4 c8ecec a4dcec'),.9);im[k]=sky[k]
lat=(((X+Y)%20<2.6)|((X-Y)%20<2.6))&k;im[lat]=(92,48,28);l2=(((X+Y)%20<1.1)|((X-Y)%20<1.1))&k;im[l2]=(176,112,62);im[k&(np.abs(X-(wx0+wx1)/2)<3)]=(110,60,34)
for a in(0,1):
    for b in range(9):x,y=wx0+a*0+0,wy0
# lattice light thrown on the wall
k2=(X>150)&(X<292)&(Y>70+.35*(X-150))&(Y<250+.35*(X-150));z=(((X+Y*.8)%27<17)&((X-Y*.8)%27<17))&k2&(BM[:H,:W]<.45);im[z]=np.clip(im[z].astype(int)+(74,60,24),0,255)
O['wall']=im.copy()
# table
ty=356;tb=ramp(np.clip(.52+.13*noise(H,W,1.0,8,14)+.07*noise(H,W,5,2,9)-.10*(X/W),0,.99),hx('2a1210 4a2218 703824 9a5432 c07a48 e0a468'),.8);k=Y>ty;im[k]=tb[k];box(im,0,ty,W,ty+2,(250,206,140));box(im,0,ty+74,W,ty+78,(26,10,10));k=Y>ty+78;im[k]=(im[k]*.55).astype(np.uint8);O['table']=im;O['ty']=ty
# ---------------- ultrasound picture of a womb, side on: a pale stripe is the lining
def uss(th):
    ax,ay=150,20;R=np.hypot(X-ax,Y-ay);A_=np.degrees(np.arctan2(X-ax,Y-ay));sec=(np.abs(A_)<44)&(R>38)&(R<430)
    sp=noise(H,W,1.0,31,1.9);sp2=noise(H,W,2.6,32,2.);sp3=noise(H,W,12,33)
    c,s_=math.cos(-.16),math.sin(-.16);U=(X-150)*c+(Y-240)*s_;V=-(X-150)*s_+(Y-240)*c
    wall=((U+8)/104)**2+(V/62)**2+.03*sp3;ck=((U-104)/52)**2+(V/30)**2+.03*sp3;ut=(wall<1)|(ck<1)
    v=.30+.10*sp3+.12*sp+.07*sp2;v=np.where(ut,.25+.055*sp+.05*sp2+.03*sp3,v);ed=np.minimum(np.abs(wall-1.03),np.abs(ck-1.05)+9*(wall<1));ed=np.where((ck<1)&(wall>.98),np.abs(ck-1.05),ed);v+=.34*np.clip(1-ed/.10,0,1)*np.where(wall<.9,0,1)
    t_=th*np.sqrt(np.clip(1-((U+14)/72)**2,0,1))+1.2*sp2*(th>8);li=np.abs(V)<t_;v=np.where(li,.70+.10*sp+.05*sp2,v);v+=.18*((np.abs(np.abs(V)-t_)<1.6)&(np.abs(U+14)<72));v-=.16*((np.abs(V)<.9)&(np.abs(U+14)<62))
    v+=.10*((U>50)&(U<140)&(np.abs(V)<2.2));v-=.10*np.clip((R-250)/180,0,1);v*=.92
    im=np.zeros((H,W,3),np.uint8);im[:]=(3,6,9);q=ramp(np.clip(v,0,.99),hx('05080c 0e141a 1a242c 2c3a42 44555c 627478 869696 adb9b4 d2d8ce f4f4e6'),.8);im[sec]=q[sec];e=(np.abs(np.abs(A_)-44)<.4)&(R>38)&(R<430);im[e]=(40,58,64);return im,(-14,t_[0].size and th)
O['usT'],_=uss(4.5);O['usK'],_=uss(24)
# caliper ends on the thick stripe
c,s_=math.cos(-.16),math.sin(-.16);O['cal']=[(150+(-14)*c-v_*s_,240+(-14)*s_+v_*c) for v_ in(-24,24)]
pickle.dump(O,open(AD+'props.pkl','wb'))
P_=lambda a:np.pad(a,((0,max(0,H-a.shape[0])),(0,max(0,W-a.shape[1])),(0,0)))
z=np.zeros((H,W,3),np.uint8);z[:]=(40,70,66)
for a,x,y in((O['dropB'],55,90),(O['dropM'],130,60),(O['dropS'],180,40),(O['dropR'],210,40),(O['hang'][0],240,140),(O['hang'][3],150,160),(O['tube'],20,350),(O['brush'][0],60,350),(O['pgT'],160,330),(O['pg'],250,440),(O['bead'][3],220,80)):put(z,a[...,:3],a[...,3]>0,x,y)
cv2.imwrite(T_+'us.png',cv2.resize(np.concatenate([O['usT'],O['usK']],1),None,fx=1.8,fy=1.8,interpolation=0)[...,::-1])
y2=z*0;y2[:]=(30,20,46);put(y2,O['bal'][0][0][...,:3],O['bal'][0][0][...,3]>0,150,170);put(y2,O['bal'][9][0][...,:3],O['bal'][9][0][...,3]>0,150,390,.7)
cv2.imwrite(T_+'p.png',cv2.resize(np.concatenate([O['cloth'],fa,O['table'],z,y2],1),None,fx=1.35,fy=1.35,interpolation=0)[...,::-1])
