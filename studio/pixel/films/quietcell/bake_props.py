import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);AD='/home/claude/px/vid/quietcell/a/';O={}
def box(im,x0,y0,x1,y1,c):im[max(0,int(y0)):int(y1),max(0,int(x0)):int(x1)]=c
def bev(im,x0,y0,x1,y1,hi,lo,w=2):box(im,x0,y0,x1,y0+w,hi);box(im,x0,y0,x0+w,y1,hi);box(im,x0,y1-w,x1,y1,lo);box(im,x1-w,y0,x1,y1,lo)
# ---- front of her house, morning light
SAND=hx('5a3420 84522e ac7440 cc9656 e2b474 f2d096 fce6ba fff4da')
v=.66+.05*noise(H,W,2,3)+.07*noise(H,W,16,4)-.10*(X/W)+.05*(1-Y/H);
for i in range(0,H,34):v-=.10*(np.abs(Y-i)<.8)
im=ramp(np.clip(v,0,.99),SAND,.9)
# palm shadow thrown over the wall
sh=np.zeros((H,W),np.uint8)
for a in np.linspace(-2.7,.1,9):
    p=bez([(300,30),(300+80*math.cos(a),30+60*math.sin(a)+10),(300+175*math.cos(a),110+90*math.sin(a))],20)
    for i in range(2,20):
        q=p[i];d=p[i]-p[i-1];d/=np.linalg.norm(d)+1e-9;n=np.array([-d[1],d[0]]);L=26*math.sin(math.pi*i/21)+4
        for s in(-1,1):cv2.line(sh,tuple(int(z) for z in q),tuple(int(z) for z in q+(n*s*.8+d*.8)*L),1,2)
im[(sh>0)&(BM<.72)]=(im[(sh>0)&(BM<.72)]*np.array([.70,.66,.78])).astype(np.uint8)
DX0,DX1,DY0,DY1=34,140,120,436;cx=(DX0+DX1)/2;R=(DX1-DX0)/2
def arch(m):return ((np.abs(X-cx)<R+m)&(Y>DY0+R*0+20)&(Y<DY1))|(((X-cx)/(R+m))**2+((Y-DY0-20)/(R*.92+m))**2<1)&(Y<=DY0+21)
o=arch(17);k=arch(15);im[o]=(44,20,20);n=noise(H,W,1.4,8);
ang=np.arctan2(Y-DY0-20,X-cx);tl=np.where(Y<DY0+20,((ang*9.5/math.pi*2)%1),((Y/14.)%1));tv=np.where((tl>.1),1,0)
bi=np.where(Y<DY0+20,np.floor(ang*9.5/math.pi*2),np.floor(Y/14.)).astype(int)%2
ta=ramp(np.clip(.55+.08*n,0,.99),hx('0a3a5c 14628a 2a92b4 68c4d4 bcecec'),.7);tb=ramp(np.clip(.62+.08*n,0,.99),hx('8a4a1c c07a2c e8ae48 fcd884 fff2c8'),.7);im[k]=np.where((bi==0)[...,None],ta,tb)[k];im[k&(tv==0)]=(60,34,34)
im[arch(3)]=(38,16,20);O['arch']=arch(0)
# step and floor
f=Y>=DY1;q=ramp(np.clip(.52+.06*noise(H,W,1.6,11)-.16*((Y-DY1)/90),0,.99),hx('4a2c30 74484a a0706a c89a86 e6c4a6 fae6cc'),.8);im[f]=q[f];im[int(DY1):int(DY1)+3]=(255,240,210);im[int(DY1)+12:int(DY1)+15]=(90,54,54)
for i in range(-6,14):cv2.line(im,(int(150+(i*34-150)*1.),int(DY1)+15),(int(150+(i*34-150)*2.1),H),(116,74,72),1)
# lantern
lx,ly=186,150;box(im,lx-2,ly-26,lx+2,ly-10,(40,26,26));box(im,lx-13,ly-12,lx+13,ly-8,(40,26,26));box(im,lx-11,ly-8,lx+11,ly+24,(44,30,30));box(im,lx-8,ly-5,lx+8,ly+21,(255,214,130));box(im,lx-8,ly-5,lx-4,ly+21,(255,244,206));box(im,lx-1,ly-8,lx+1,ly+24,(44,30,30));box(im,lx-13,ly+24,lx+13,ly+28,(40,26,26))
# bougainvillea hanging from the upper left, and a pot
r=np.random.default_rng(5)
def bush(cxx,cyy,rx,ry,n,pal,s0=3,s1=6):
    for i in range(n):
        a=r.uniform(0,6.28);q=r.uniform(0,1)**.5;x=cxx+rx*q*math.cos(a);y=cyy+ry*q*math.sin(a);M.blob(im,x,y,r.uniform(s0,s1),r.uniform(s0*.7,s1*.8),pal if r.random()<.72 else hx('0a2a1c 14482c 247040 4a9c56 90cc78'),(40,8,34),rot=r.uniform(-1,1))
MG=hx('5a0a3c 8e1258 c4247a ec4c9c ff8cc0 ffd0e6')
bush(18,46,58,40,120,MG);bush(6,110,24,50,46,MG)
for i in range(26):x,y=r.uniform(0,300),r.uniform(DY1+20,H-4);M.blob(im,x,y,2.6,1.6,MG,(60,10,40),rot=r.uniform(-1,1))
px_=268;box(im,px_-22,398,px_+22,440,(40,16,18));z=ramp(np.clip(.7-.012*np.abs(X-px_+8)-.004*(Y-398),0,.99),hx('3a1420 7a2c2c b44c38 e07c54 fcb488'),.8);im[400:438,px_-20:px_+20]=z[400:438,px_-20:px_+20];bush(px_,378,30,26,60,MG)
O['house']=im.copy()
# inside of the hall seen while the door is open
h=ramp(np.clip(.35+.55*np.exp(-(((X-cx)/40)**2+((Y-200)/90)**2)),0,.99),hx('2a1020 5c2430 984a3c d08850 f8c880 fff0c4'),.9);O['hall']=h
# door leaf
w,hh=DX1-DX0,DY1-DY0+34;yy,xx=np.mgrid[0:hh,0:w].astype(float);g=noise(hh,w,1.2,9,.2)*.05+noise(hh,w,5,2,.15)*.06
lf=ramp(np.clip(.52+g-.12*xx/w,0,.99),hx('04221e 083c34 0e5a4c 167a66 2a9e82 62c8a4 b4eccc'),.8)
for x0 in(9,57):
    for y0,y1 in((66,150),(162,226),(238,hh-14)):bev(lf,x0,y0,x0+40,y1,(6,40,36),(110,214,176),2);bev(lf,x0+5,y0+5,x0+35,y1-5,(98,204,168),(6,42,38),2);cv2.circle(lf,(x0+20,(y0+y1)//2),8,(8,60,52),2);cv2.circle(lf,(x0+20,(y0+y1)//2),5,(230,180,80),-1);cv2.circle(lf,(x0+19,(y0+y1)//2-1),2,(255,240,180),-1)
box(lf,51,0,54,hh,(4,34,30));box(lf,54,0,55,hh,(100,206,170));cv2.circle(lf,(62,184),7,(70,40,10),-1);cv2.circle(lf,(62,184),5,(236,184,74),-1);cv2.circle(lf,(60,182),2,(255,246,200),-1);O['leaf']=lf;O['dbox']=(DX0,DX1,DY0-34,DY1)
# ---- HPV shell: knobbly ball with 72 capsomers
n=72;i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=math.pi*(1+5**.5)*i;CP=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)
def vir(R,a,pal):
    S_=int(R*2+7)|1;c=S_//2;y,x=np.mgrid[0:S_,0:S_]-c;d=np.hypot(x,y)/R;z=np.sqrt(np.clip(1-d*d,0,1));N=np.stack([x/R,-y/R,z],-1);ca,sa=math.cos(a),math.sin(a);Q=CP@np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])@np.array([[1,0,0],[0,.92,-.39],[0,.39,.92]])
    D=N.reshape(-1,3)@Q.T;j=D.argmax(1);m=np.arccos(np.clip(D.max(1),-1,1)).reshape(S_,S_)/.235;off=(N.reshape(-1,3)-Q[j]).reshape(S_,S_,3);
    nn=N*.62+off*3.4*(m<1)[...,None];nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-9;L=np.array([-.5,.62,.6]);v=.20+.62*np.clip(nn@L,0,1)+.10*N[...,2]-.34*np.clip((m-.80)/.3,0,1)-.20*(m<.22)
    im=np.zeros((S_,S_,4),np.uint8);im[...,:3]=ramp(np.clip(v,0,.99),pal,.6);k=d<1;im[...,3]=k*255;e=(d>=1)&(d<1+1.6/R);im[e]=(6,24,10,255);return im
VP=hx('0a2a14 14501e 2a8228 5cb838 a4e45c e0fca0 ffffe4')
O['v44']=[vir(46,q*math.pi*2/20,VP) for q in range(20)];O['v14']=[vir(15,q*math.pi*2/12,VP) for q in range(12)];O['v7']=[vir(7.5,q*math.pi*2/8,VP) for q in range(8)]
def ball(R,pal,line,nuc=None):
    S_=int(R*2+5)|1;im=np.zeros((S_,S_,3),np.uint8);im[:]=(1,2,3);M.blob(im,S_//2,S_//2,R,R,pal,line)
    if nuc is not None:M.blob(im,S_//2+R*.12,S_//2+R*.1,R*.66,R*.62,nuc,(30,20,80))
    return np.dstack([im,((im!=(1,2,3)).any(-1)*255).astype(np.uint8)])
O['imm']=ball(15,hx('5a88b0 86b4d4 b4dcee dcf4fc ffffff'),(20,34,66),hx('2a2478 4438a8 6c5cd0 a090ec'))
for nme,pal in(('A',hx('0e2a5c 1e4e96 3a80cc 74b4ee c4e6ff')),('B',hx('5c1a4a 96306e cc5890 f090b0 ffd4dc')),('V',hx('1a4a14 38861e 74c434 bcf070 f6ffd0')),('K',hx('160a2c 2c1450 482478 6c40a0 9c70cc'))):
    O['b'+nme]=[ball(r_,pal if r_>5 else (pal*.62).astype(np.uint8),(8,6,20)) for r_ in(4.5,5.6,6.8,8.2)]
# ---- the small sampling brush
def brush(ph,bend_):
    s=np.zeros((190,70,4),np.uint8);cx_=35;s[0:96,cx_-4:cx_+4]=(20,34,50,255);s[0:96,cx_-3:cx_+3]=(214,232,242,255);s[0:96,cx_-3:cx_-1]=(255,255,255,255);s[0:96,cx_+1:cx_+3]=(140,170,192,255);s[86:100,cx_-7:cx_+7]=(20,34,50,255);s[87:99,cx_-6:cx_+6]=(60,206,190,255);s[87:99,cx_-6:cx_-3]=(180,250,236,255)
    s[98:176,cx_-2:cx_+2]=(120,134,150,255);a=s.copy()
    for j in range(26):
        y=101+j*2.9;L=21-9*j/25
        for sd in(-1,1):
            q=math.sin(j*1.1+ph)*.5+.5;x1=cx_+sd*L*(.72+.28*q);b=bend_*(j/25)**2*9
            c=np.zeros((190,70),np.uint8);cv2.line(c,(cx_,int(y)),(int(x1),int(y+3-b)),1,1);k=c>0;a[k]=(250,250,255,255) if (j%2==0)==(sd<0) else (150,206,226,255)
    m=a[...,3]>0;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;e=o&~m;e[:98]=False;a[e]=(18,40,60,255);return a
O['brush']=[[brush(p,b) for p in np.linspace(0,2*math.pi,8,endpoint=False)] for b in(0,1)]
# ---- Abu Dhabi, morning, from the water
s=np.zeros((H,W,3),np.uint8);hz=318;g=np.clip(Y/hz,0,1);s[:]=ramp(np.clip(g*.93+.05*noise(H,W,22,3,3)*(Y<hz),0,.99),hx('1a7c9c 3ca4b8 74c6c8 a8dccc d8ecc8 f8ecc0 ffdc9c ffc47c'),1.);d=np.hypot(X-214,Y-262);s[(d<56)&(BM<1.1-d/56)]=(255,238,178);s[d<24]=(255,252,226)
def tow(pts,pal,wx=6,wy=7,off=0):
    P=np.array(pts,np.int32);k=np.zeros((H,W),np.uint8);cv2.fillPoly(k,[P],1);k=k>0;x0,x1=P[:,0].min(),P[:,0].max();u=(X-x0)/(x1-x0+1);im_=ramp(np.clip(.72-.5*u+.03*noise(H,W,2,7),0,.99),hx(pal),.8);s[k]=im_[k];wn=k&((X+off)%wx<wx-2)&(Y%wy<wy-3)&(u>.1)&(u<.92);s[wn]=np.clip(s[wn].astype(int)+(26,34,36),0,255);cv2.polylines(s,[P],True,(24,50,74),1)
FAR='4a8a9c 6aa4b0 8cbcc0 aed2cc';r=np.random.default_rng(8)
for i in range(18):x=r.uniform(-10,300);w_=r.uniform(10,22);h_=r.uniform(24,82);tow([(x,hz),(x,hz-h_),(x+w_,hz-h_),(x+w_,hz)],FAR,5,6)
NR='123c5c 1e5a7c 34809c 60aabc a4d8dc'
for x,w_,h_ in((22,22,170),(48,20,142),(72,24,196),(100,19,126),(-4,20,120)):       # five leaning glass towers
    L=[(x+3*math.sin(q*2.2),hz-h_*q) for q in np.linspace(0,1,9)];R_=[(x+w_*(1-.30*q)+3*math.sin(q*2.2),hz-(h_-12)*q) for q in np.linspace(1,0,9)];tow(L+R_,NR,5,6)
tow([(146,hz),(146,hz-176),(164,hz-176),(164,hz)],'5a6a74 8a9aa0 b8c4c4 e2e8e0',6,8)
# white mosque in front
WHp=hx('8a90a8 b2b8c8 d6dae0 f0f0ea fffcf2')
def dome(cx_,cy_,r_):
    e=((X-cx_)/r_)**2+((Y-cy_)/(r_*1.12))**2;k=(e<1)&(Y<=cy_+r_*.35);v=.72-.34*(X-cx_)/r_-.2*(Y-cy_)/r_;s[(e<(1+1.2/r_)**2)&(Y<=cy_+r_*.35)]=(70,80,110);s[k]=ramp(np.clip(v,0,.99),WHp,.7)[k];cv2.line(s,(int(cx_),int(cy_-r_*1.12)),(int(cx_),int(cy_-r_*1.12-7)),(226,176,74),1)
def wal(x0,y0,x1,y1,a=True):
    q=ramp(np.clip(.78-.2*(X-x0)/(x1-x0)+.03*noise(H,W,2,4),0,.99),WHp,.7);s[y0:y1,x0:x1]=q[y0:y1,x0:x1];s[y0:y0+1,x0:x1]=(255,255,250);s[y0-1:y0,x0:x1]=(90,98,124)
    if a:
        for x in range(x0+4,x1-6,10):s[y1-15:y1,x:x+5]=(96,118,150);s[y1-17:y1-15,x+1:x+4]=(96,118,150)
for x in(184,288):wal(x-4,hz-84,x+4,hz,False);wal(x-6,hz-60,x+6,hz-56,False);dome(x,hz-88,4.5)
wal(190,hz-28,284,hz);wal(216,hz-42,258,hz-27,False);dome(237,hz-46,19);dome(205,hz-30,9.5);dome(269,hz-30,9.5)
k=(Y>=hz)&(Y<hz+7);s[k]=(214,190,140);
for x in range(2,300,17):cv2.line(s,(x,hz+4),(x+1,hz-13),(74,54,44),2);[cv2.line(s,(x+1,hz-13),(x+1+int(8*math.cos(a)),hz-13+int(6*math.sin(a)-2)),(26,110,76),2) for a in np.linspace(-3.0,.0,6)]
w_=Y>=hz+7;rf=s[np.clip((2*hz+7-Y*1.).astype(int),0,H-1),np.clip((X+2.4*np.sin(Y*.9)).astype(int),0,W-1)];wv=ramp(np.clip(.52-.0024*(Y-hz)+.13*np.sin(Y*1.1+3*noise(H,W,6,5,4)),0,.99),hx('0a4a66 14708a 2a9aa8 5cc0c0 a4e4d4'),.9);s[w_]=(wv*.68+rf*.32).astype(np.uint8)[w_];O['city']=s
pickle.dump(O,open(AD+'props.pkl','wb'))
im=O['house'];pad=lambda a:np.pad(a,((0,H-a.shape[0]),(0,W-a.shape[1]),(0,0)))
z=np.zeros((H,W,3),np.uint8);z[:]=(70,70,90)
for a,x,y in((O['v44'][0],50,50),(O['v44'][5],160,50),(O['v14'][0],240,30),(O['v7'][0],280,30),(O['imm'],240,80),(O['brush'][0][0],60,250),(O['brush'][1][3],140,250),(O['bA'][3],200,160),(O['bV'][2],220,160)):put(z,a[...,:3],a[...,3]>0,x,y)
cv2.imwrite('/home/claude/px/vid/quietcell/t/p.png',cv2.resize(np.concatenate([im,pad(O['leaf']),z,O['city']],1),None,fx=1.6,fy=1.6,interpolation=0)[...,::-1])
