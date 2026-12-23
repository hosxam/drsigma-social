"""inside pictures: the node as a filter, its mesh close up, the lymph channel, cells, letter, tray, scan, pot, virus"""
import sys;sys.path.insert(0,'/home/claude/px/vid/filter')
from person import *
import cor as CO
from cor import PAL,ROUTE,SIDE,NODE,TUM,crv,edt
from scipy.spatial import cKDTree
TL=np.tile(B8+.5,(66,38))[:H,:W];INK=(20,3,10);X,Y=X_,Y_
n1,n2,n3=noise(H,W,1.1,21),noise(H,W,3,22),noise(H,W,9,23)
LYM=hx('5a3a08 8c6210 bc8c1c e2b63a f8d868 fff0a4 fffbe0');TUP=hx('2a0e30 481a46 6a2c5c 8e4470 ae6284 cc8898 e6b4b2 f8dcd2')
def bevel(m,bev,sm=1.1):d=edt(np.pad(m,1,mode='edge'))[1:-1,1:-1];h=gf(np.minimum(d,bev)**.8,sm);gy,gx=np.gradient(h);return gx*.55+gy*.83,d
def shade(im,k,f=.5):im[k]=(im[k]*f).astype(np.uint8)
def ballspr(r,pal,seed=0,rough=0.,nuc=None,line=INK,sq=1.):
    """cell sprite: lit sphere, uneven rim, optional nucleus (rx,palette)"""
    n=int(r*1.5+4);y,x=np.mgrid[-n:n+1,-n:n+1].astype(float);a=np.arctan2(y,x);g=np.random.default_rng(seed);R=r*(1+sum(rough*g.uniform(.4,1)/q**.5*np.sin(a*q+g.uniform(0,6.28)) for q in(2,3,5,7)));d=np.hypot(x/sq,y*sq)/R;m=d<1;z=np.sqrt(np.clip(1-d**2,0,1));v=.16+.62*np.clip(-.48*x/r-.60*y/r+.64*z,0,1)+.20*(np.hypot(x/r+.36,y/r+.42)<.17);t=g.standard_normal(x.shape);v=v+.05*gf(t,.8)*3
    b=np.tile(B8,(n//4+2,n//4+2))[:2*n+1,:2*n+1];q=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.7),0,len(p)-1).astype(int)].astype(np.uint8);o=q(v,pal)
    if nuc:
        rx,np_=nuc;cx,cy=r*g.uniform(-.14,.14),r*g.uniform(-.1,.18);dn=np.hypot((x-cx)/(rx*r*(1+.16*np.sin(a*3+1))),(y-cy)/(rx*r));k=dn<1;w=.16+.55*np.clip(-.48*(x-cx)/r-.6*(y-cy)/r+.6,0,1)+.10*gf(t,1.)*3;o[k]=q(w,np_)[k];o[k&(dn>.86)]=np_[0]
        for i in range(2 if rough else 0):ux,uy=cx+r*g.uniform(-.2,.2),cy+r*g.uniform(-.2,.2);o[np.hypot(x-ux,y-uy)<r*.10]=np_[-1]
    e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;o[e]=line;return o,m|e
def spr(im,s,x,y,al=1.):
    o,m=s;n=m.shape[0]//2;x,y=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,x-n),max(0,y-n),min(im.shape[1],x+n+1),min(im.shape[0],y+n+1)
    if x1<=x0 or y1<=y0:return
    k=m[y0-y+n:y1-y+n,x0-x+n:x1-x+n]
    if al<1:k=k&(np.tile(B8+.5,(66,38))[y0:y1,x0:x1]<al)
    im[y0:y1,x0:x1][k]=o[y0-y+n:y1-y+n,x0-x+n:x1-x+n][k]
NUT=hx('12041c 260a34 40164e 5c266a 7c3e86');LYP=hx('1a2450 2e3e7c 4a62a8 7090cc a4c0e8 dcecfa');NUL=hx('0c0c2c 181c4c 2a326c 40508c')
TC={r:[ballspr(r,TUP,i,.10,(.58,NUT)) for i in range(6)] for r in(3,4,5,7,9,12,15)}
LY={r:[ballspr(r,LYP,i,.02,(.66,NUL)) for i in range(4)] for r in(3,4,5,7,9)}
DR={r:ballspr(r,LYM,i,0,None,(70,40,4)) for i,r in enumerate((2,3,4,5,7))}
def near(r,D):return D[min(D,key=lambda k:abs(k-r))]
# ------------------------------------------------ the node, cut open
def _net(cs,seed,lw,w=W,h=H,sx=1.):
    r=np.random.default_rng(seed);gx,gy=np.meshgrid(np.arange(-2,int(w/cs)+3),np.arange(-2,int(h/cs)+3));P=np.stack([(gx+.5*(gy%2)+r.uniform(-.36,.36,gx.shape))*cs,(gy+r.uniform(-.34,.34,gx.shape))*cs*.9],-1).reshape(-1,2);d,i=cKDTree(P).query(np.stack([X.ravel(),Y.ravel()],-1),k=2);g=(d[:,1]-d[:,0]).reshape(H,W);return g,P
def fibres(im,g,lw,m,pal=hx('6a3a30 a4644a d49a72 f4cc9c fff0cc')):
    k=m&(g<lw);sh=np.roll(np.roll(k,2,0),1,1)&m&~k;im[sh]=(im[sh]*.55).astype(np.uint8);gy,gx=np.gradient(gf(np.clip(lw-g,0,lw),.6));v=.58+.9*(gx*.55+gy*.83)+.05*n1;im[k]=ramp(np.clip(v,0,.99),pal,.7)[k]
BEAN=[(60,176),(84,120),(138,92),(196,104),(240,150),(254,214),(244,264),(216,286),(206,306),(222,336),(214,378),(176,408),(124,410),(78,376),(50,316),(44,240)]
AFF=[bez([(-20,70),(24,110),(60,128),(92,150)],16),bez([(70,-20),(92,30),(120,60),(140,112)],16),bez([(-24,196),(10,214),(34,226),(66,236)],16)]
EFF=bez([(196,304),(240,310),(270,350),(330,372)],18)
FOL=[(100,162,26),(150,140,25),(203,160,27),(226,214,23),(78,216,25),(72,276,25),(88,334,25),(134,368,25),(186,362,22)]
def _tubec(im,P,r,valves=()):
    d,u=polyd(X,Y,[tuple(p) for p in P]);im[d<r+5.5]=INK;k=d<r+4.2;im[k]=ramp(np.clip(.62-.09*(d-r)+.05*n2,0,.99),hx('4a1020 82283a b85058 e08a7c f8c4ac'),.7)[k];k=d<r;im[k]=ramp(np.clip(.34+.05*n2+.10*np.clip(1-d/r,0,1),0,.99),LYM,.8)[k]
    for a in valves:
        i=int(a*(len(P)-2));T=P[i+1]-P[i];T=T/np.linalg.norm(T);N=np.array([-T[1],T[0]])
        for s in(-1,1):q=bez([P[i]+N*s*(r+1),P[i]+N*s*r*.7+T*7,P[i]+N*s*1.8+T*13],8);cv2.polylines(im,[np.round(q).astype(np.int32)],False,INK,4);cv2.polylines(im,[np.round(q).astype(np.int32)],False,(255,214,186),2)
def _node():
    im,_,_=cells(H,W,26,23,hx('4a2c0a 7c5414 a87c24 cca440 e8c868 fae6a0'),(60,30,10),4,None,0,None,.42,1.6);im=(im*np.array([.50,.46,.62])).astype(np.uint8)
    b=np.zeros((H,W),np.uint8);cv2.fillPoly(b,[np.round(crv(BEAN,8)).astype(np.int32)],1);b=b>0;shade(im,np.roll(np.roll(b,9,0),6,1)&~b,.5)
    for p in AFF:_tubec(im,p,8,(.35,.62))
    _tubec(im,EFF,9,(.45,.75));o=cv2.dilate(b.astype(np.uint8),np.ones((3,3)),iterations=2)>0;im[o&~b]=INK
    g_,d=bevel(b,9);im[b]=ramp(np.clip(.55+.33*g_+.10*np.sin(d*1.7+n2*.8)+.04*n1,0,.99),hx('4a1428 7a2a40 aa4a58 d07a74 eeb096 fcdcbc'),.7)[b]
    s=b&(d>9);im[s]=ramp(np.clip(.26+.07*n3+.05*n2+.20*np.exp(-((X-150)**2+(Y-230)**2)/2/90**2),0,.99),hx('3a2008 6a4410 9a6c1c c69636 e8c05c fce69c'),.85)[s];im[b&(np.abs(d-9)<1)]=INK
    # the gates where each channel opens into the node
    for p in AFF:q=(np.hypot(X-p[-1][0],Y-p[-1][1])<13)&b;im[q]=ramp(np.clip(.42+.05*n2,0,.99),hx('3a2008 6a4410 9a6c1c c69636 e8c05c fce69c'),.85)[q]
    q=(np.hypot(X-EFF[0][0],Y-EFF[0][1])<14);im[q]=ramp(np.clip(.36+.05*n2,0,.99),hx('3a2008 6a4410 9a6c1c c69636 e8c05c fce69c'),.85)[q]
    gg,_=_net(15.,5,1);fibres(im,gg,2.3,s)
    # follicles: packed white cells round a pale centre
    r=np.random.default_rng(4)
    for x,y,R in FOL:
        k=(np.hypot(X-x,Y-y)<R+2.5);shade(im,(np.hypot(X-x-3,Y-y-4)<R+4)&s&~k,.6);im[k&s]=(24,14,48);n=int(R*2.9)
        for i in range(n):
            a=i*2.39996;q=R*math.sqrt((i+.5)/n);spr(im,LY[4 if q>R*.52 else 5][r.integers(4)],x+math.cos(a)*q,y+math.sin(a)*q)
    return im,b,s,gg
# mesh close-up: thick fibres, white cells sitting on them
def _mesh():
    im=ramp(np.clip(.30+.09*n3+.05*n2+.22*np.exp(-((X-150)**2+(Y-160)**2)/2/150**2),0,.99),hx('2a1806 543410 84581a b48430 dcb254 f8dc8c'),.9);g,P=_net(30.,8,1);im=(im*.55).astype(np.uint8);fibres(im,g,3.2,np.ones((H,W),bool),hx('38200e 5c3a18 805828 a07a3c'));im=np.clip(im*1.25,0,255).astype(np.uint8);g,P=_net(52.,3,1);fibres(im,g,6.4,np.ones((H,W),bool));r=np.random.default_rng(1)
    for x,y in P:
        if r.random()<.42 and 0<x<W and 0<y<H:
            for _ in range(r.integers(1,3)):spr(im,LY[9][r.integers(4)],x+r.uniform(-20,20),y+r.uniform(-18,18))
    return im,P
def cache(n,f):
    p=A_+n+'.pkl'
    if not os.path.exists(p):pickle.dump(f(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
def _cor():
    o={}
    for n,(S,cx,cy,tu,bg) in dict(wide=(1.98,0,-26,1,1),wide0=(1.98,0,-26,0,0),mid=(4.7,24,-4,1,1),mid0=(4.7,24,-4,0,0),midb=(4.7,24,-4,0,1),wideb=(1.98,0,-26,0,1),close=(8.2,17,3,1,1),close0=(8.2,17,3,0,1),face=(2.47,3.5,22.7,1,1),faceS=(2.47,34.8,17.4,1,1)).items():s,im=CO.paint(S,cx,cy,1,tu,bg);o[n]=(im,S,cx,cy)
    for k,v in dict(bg='000000 040608 080a0c',skin='3a4044 4a5054 5a6064',fat='14181a 1c2022 24282a',flesh='4a5054 565c60 62686c 6e7478',mus='4a5054 5a6064 6a7074 7a8084',tong='50565a 5e6468 6c7276 7a8084',muc='585e62 6a7074 7c8286 8c9296',bone='a0a4a8 c8ccd0 e8ecf0 ffffff ffffff',canc='6a6e72 8a8e92 aaaeb2 caced2',cart='7c8286 90969a a4aaae b8bec2',lum='000000 000000 040608',back='000000 000000 040608 06080a',vein='7a8084 8a9094 9aa0a4',art='8a9094 9aa0a4 aab0b4',gland='5a6064 666c70 72787c',node='5a6064 6a7074 7a8084',tons='5a6064 6a7074 7a8084',cordp='6a7074 8a9094',tum='7a8084 8a9094 9aa0a4').items():PAL[k]=hx(v)
    s,im=CO.paint(1.98,0,-26,1,1,1);r=np.random.default_rng(3);im=np.repeat((im.astype(float)@np.array([.33,.34,.33]))[...,None],3,2);im=np.clip(gf(im,(.8,.8,0))+r.normal(0,7,(H,W,1)),0,255).astype(np.uint8);o['ct']=(im,1.98,0,-26);return o
CR=cache('cor',_cor);ND=cache('node',_node);MS=cache('mesh',_mesh);EN=pk('endo')
def cp(n,u,v):_,S,cx,cy=CR[n];return 150+(u-cx)*S,260-(v-cy)*S
def chan(im,n,t,flow=0.,main=1.,side=1.,lit=0.):
    """lymph channels on the cut: thin gold tubes; beads run DOWN to the node"""
    S=CR[n][1];r=max(1.5,.62*S)
    for j,(P,a) in enumerate([(q,side) for q in SIDE]+[(ROUTE,main)]):
        if a<=0:continue
        Q=np.array([cp(n,*p) for p in P]);q=[np.round(Q*8).astype(np.int32)];pl=lambda c,w:cv2.polylines(im,q,False,c,max(1,int(round(w))),cv2.LINE_4,3)
        pl(INK,2*r+3);pl((120,78,22) if lit<.5 else (190,130,30),2*r);pl((214,164,52) if lit<.5 else (255,220,110),2*r-2);
        pl((250,222,130),max(1,r*.5)) if S>3 else 0;m=len(Q)
        for i in range(4 if j<3 else 9):
            u=1-(t*flow*.34+i/(4 if j<3 else 9)+j*.13)%1;f=u*(m-1);k=int(min(f,m-2));x,y=Q[k]*(1-f+k)+Q[k+1]*(f-k);spr(im,near(max(2,.75*S),DR),x,y)
def nodeb(im,n,g=1.,can=0.,red=0.,at=NODE,t=0.):
    """the node on the cut. g=1 normal-lump size (26 mm); can 0..1 part taken by cancer cells"""
    S=CR[n][1];cx,cy=cp(n,*at);a,b=8.2*g*S,11.4*g*S;y0,y1,x0,x1=max(0,int(cy-b-6)),min(H,int(cy+b+7)),max(0,int(cx-a-6)),min(W,int(cx+a+7))
    if y1<=y0 or x1<=x0:return
    s=(slice(y0,y1),slice(x0,x1));x,y=(X[s]-cx)/a,(Y[s]-cy)/b;d=np.hypot(x,y)/(1+.05*np.sin(3*np.arctan2(y,x)+1)+.03*np.sin(5*np.arctan2(y,x)));z=np.sqrt(np.clip(1-d*d,0,1));m=d<1;v=.14+.60*np.clip(-.48*x-.6*y+.64*z,0,1)+.05*n2[s]+.18*(np.hypot(x+.36,y+.44)<.13);r=im[s];r[(d<1+3./a)&~m]=INK;sh=(np.hypot(x-.14,y-.16)<1.10)&(d>1+3./a);r[sh]=(r[sh]*.6).astype(np.uint8);p=PAL_N if red<=0 else np.clip(PAL_N*(1-red*.6)+np.array([236,70,60])*red*.6*np.linspace(.25,1.15,8)[:,None],0,255).astype(np.uint8);r[m]=ramp(np.clip(v,0,.99),p,.7)[m]
    if can>0:
        w=(n3[s]*.35+n2[s]*.22-.2*(x*-.6-y*.6)*0+(-y*.3-x*.3));k=m&(d<.93)&(w>1.05-1.9*can);r[k]=ramp(np.clip(v+.04*n1[s],0,.99),TUP,.7)[k];e=m&(cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0)&~k;r[e]=(50,14,50)
PAL_N=hx('3a2030 5e3448 865064 aa7080 ca949a e4bab4 f6dccc fff4e6')
# ------------------------------------------------ inside the channel, swimming against the stream
_vy,_vx=np.mgrid[0:VH,0:VW].astype(float);WT=noise(256,256,9,31,.25)*.6+noise(256,256,2,32,2.5)*.35;TV=TL[:VH,:VW]
WAL=hx('0c0408 260a14 4c1622 7c2c34 ac5048 d2806a eeb290 fcdcb8')
def tunnel(t,sp=2.6,bend=0.):
    cx,cy=135+20*math.sin(t*1.9)+bend,214+16*math.cos(t*1.5);x,y=_vx-cx,_vy-cy;r=np.hypot(x,y*.94)+1e-3;a=np.arctan2(y,x);r2=r*(1+.05*np.sin(a*3+t*2.)+.03*np.sin(a*5-t));z=120/r2;u=z+t*sp
    q=WT[(u*46).astype(int)%256,((a/6.2832+.5)*256).astype(int)%256];ring=np.sin(u*6.2832*1.9);v=.80-.105*z+.085*q+.05*ring-.10*np.cos(a+2.2)*0+.12*(-.5*np.cos(a)-.6*np.sin(a))*np.clip(1-z/6,0,1);row=np.floor(u*3.2+.12*np.sin(a*6));ca=(a/6.2832*13+.5*(row%2)+.10*np.sin(u*9))%1;fu=(u*3.2+.12*np.sin(a*6))%1;wd=np.clip(.016*z,.018,.09);seam=(ca<wd)|(fu<wd*1.5);v=v-.17*seam+.09*((ca>wd)&(ca<wd*2.6)|(fu>wd*1.5)&(fu<wd*3.5));nu=((ca-.5)/.13)**2+((fu-.5)/.17)**2;v=v-.16*(nu<1)+.06*((nu<.5)&(ca<.5));out=ramp(np.clip(v,0,.99),WAL,.8)
    glow=r2<26;out[glow]=ramp(np.clip(.9-r2/40,0,.99),hx('4c1622 a06020 e2b63a fff0a4'),.9)[glow]
    # one-way valves: two leaves, free edges toward us, open because the stream pushes them
    ks=np.arange(math.ceil(t*sp/1.7),math.ceil(t*sp/1.7)+4)[::-1]
    for k in ks:
        dz=k*1.7-t*sp+.16
        if dz<.22 or dz>5.5:continue
        R=120/dz;xx,yy=x/R,y/R;th=k*1.1;c,s=math.cos(th),math.sin(th);p,w=xx*c+yy*s,-xx*s+yy*c;rr=r2/R;op=.46+.06*math.sin(t*9+k);ln=(np.abs(w)<op*np.sqrt(np.clip(1-(p/1.)**2,0,1)));k_=(rr<1.02)&~ln
        if not k_.any():continue
        g=(np.abs(w)-op*np.sqrt(np.clip(1-p**2,0,1)));f=np.clip(.86-.075*dz-.42*np.clip(g/.5,0,1)+.07*np.sin(p*26+w*4)-.10*w,0,.99);o2=ramp(f,hx('3a0e1a 6a222c a04a48 cc7c68 ecb08e fcdab4 fff4d8'),.8);out[k_]=o2[k_];e=k_&(g<.028+.010*dz);out[e]=(255,240,206);e=(rr>=1.02)&(rr<1.05+.02*dz);out[e]=(40,8,16)
    return out,(cx,cy)
def swarm(v,c,t,sp=2.6,n=46,seed=2,cells_=()):
    """beads of lymph that come AT us"""
    r=np.random.default_rng(seed);L=[]
    for i in range(n):a,q,o,s=r.uniform(0,6.28),r.uniform(.12,.80),r.uniform(0,6),r.uniform(.8,1.3);d=6-((t*sp*s+o)%6);L.append((d,a,q,i))
    for d,a,q,i in sorted(L,reverse=True):
        if d<.28:continue
        R=120/d*q;x,y=c[0]+math.cos(a)*R,c[1]+math.sin(a)*R;spr(v,near(9/d,DR) if i%7 else near(16/d,LY)[i%4],x,y)
        if d<1.6:cv2.line(v,(int(x),int(y)),(int(x-(x-c[0])*.10),int(y-(y-c[1])*.10)),(255,240,170),1)
# ------------------------------------------------ the birth place, a few cells wide
def _birth():
    im,_,_=cells(H,W,17,20,hx('3a0c1a 641c2c 923842 bc5c5c dc8a7c f4bca2'),(50,10,24),3,8*np.sin(X/40),0,(4.5,5,hx('2c0c34 50205a 8a5490').tolist(),.95),.35,1.3);im2,_,_=cells(H,W,34,8,hx('30081a 541226 7c2236 a03a48 c0585e d87c7a'),(40,8,20),7,10*np.sin(X/30+1),.12,None,.4,1.)
    lo=Y>300+8*np.sin(X/33);im[lo]=im2[lo];e=np.abs(Y-300-8*np.sin(X/33))<2;im[e]=(250,190,170);im[np.abs(Y-303-8*np.sin(X/33))<1]=INK
    d,u=polyd(X,Y,[tuple(p) for p in CAN]);r=30+3*n3*0;im[d<r+7]=INK;k=d<r+5.5;im[k]=ramp(np.clip(.62-.07*(d-r)+.05*n2,0,.99),hx('4a1020 82283a b85058 e08a7c f8c4ac'),.7)[k];k=d<r;im[k]=ramp(np.clip(.30+.05*n2+.05*n3+.12*(1-d/r),0,.99),hx('3a2008 6a4410 9a6c1c c69636 e8c05c fce69c'),.85)[k]
    # doorway where the wall gives way
    k=(np.hypot((X-168)/20,(Y-322)/30)<1);im[k]=ramp(np.clip(.32+.05*n2,0,.99),hx('3a2008 6a4410 9a6c1c c69636 e8c05c fce69c'),.85)[k];g=np.random.default_rng(6);P=[]
    for i in range(150):
        a,b=g.uniform(0,6.28),g.uniform(0,1)**.5;x,y=150+math.cos(a)*b*108,205+math.sin(a)*b*104
        if all((x-p)**2+(y-q)**2>12.5**2 for p,q in P):P.append((x,y))
    P.sort(key=lambda p:-math.hypot(p[0]-150,p[1]-205));k=np.zeros((H,W),bool)
    for x,y in P:k|=np.hypot(X-x-4,Y-y-5)<17
    shade(im,k,.45)
    for i,(x,y) in enumerate(P):spr(im,TC[12 if i%3 else 15][i%6],x,y)
    return im,P
CAN=[(-20,356),(70,350),(168,362),(250,402),(330,420)]
BI=cache('birth',_birth)
# ------------------------------------------------ letter, tray, pot, virus
def letter(im,x,y,s=1.,rot=0.,op=0.):
    w,h=int(46*s),int(30*s)
    if w<5:return
    n=max(w,h)+6;a=np.zeros((2*n,2*n,3),np.uint8);m=np.zeros((2*n,2*n),np.uint8);yy,xx=np.mgrid[0:2*n,0:2*n]-n;k=(np.abs(xx)<w/2)&(np.abs(yy)<h/2);b=np.tile(B8,(n//4+1,n//4+1))[:2*n,:2*n];P_=hx('8a7458 c0a884 e2d0ac f4e8cc fffaec');fy=-h/2+h*.62*(1-np.abs(xx)/(w/2));v=.74-.12*yy/h-.05*xx/w-.18*((yy<fy+1.5)&(yy>fy-1));fl=yy<fy;v=v+.10*fl;a[k]=P_[np.clip(np.floor(np.clip(v,0,.99)*5+b*.6),0,4).astype(int)][k];lo=np.abs(np.abs(xx)/(w/2)*(-h*.5)+h/2-yy)<.9;a[k&lo&~fl]=(150,122,92);o=(np.abs(xx)<w/2+1.6)&(np.abs(yy)<h/2+1.6)&~k;a[o]=(40,18,24);m[k|o]=1
    R=max(2.5,5.4*s);d=np.hypot(xx,yy-h*.12);q=d<R;a[q]=hx('4c1c50 70306a 944a80 cc88a0')[np.clip((2.2-(xx+yy)/R*.9),0,3).astype(int)][q];a[(d>=R)&(d<R+1.2)]=(40,12,40);put(im,a,m>0,x,y,1.,rot)
TR=pk('tray');PAP=hx('5a5468 8a8494 b4aeb6 d6d0d0 ece8e2 faf8f2 ffffff');FIL=hx('5a2a0c 8a4a18 b8702a d8944a eeb872 fcdca6');CHA=hx('0a080c 1a161c 302a32 4a434a 6a6268')
def tube(im,P,r,pal,bands=()):
    P=np.array(P,float);x0,y0=np.maximum(0,np.floor(P.min(0)-r-3)).astype(int);x1,y1=np.ceil(P.max(0)+r+3).astype(int);s=(slice(y0,min(H,y1)),slice(x0,min(W,x1)));d,u=polyd(X[s],Y[s],[tuple(p) for p in P]);j=np.clip((u*(len(P)-1)).astype(int),0,len(P)-2);T=P[1:]-P[:-1];T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;q=(X[s]-P[j,0])*-T[j,1]+(Y[s]-P[j,1])*T[j,0];nx,ny=-T[j,1]*q/r,T[j,0]*q/r;v=np.clip(.62+.38*(-.6*nx-.7*ny)-.12*(np.abs(q)/r)**3+.05*n1[s],0,.99);z=im[s];z[d<r+1.2]=INK;k=d<r;o=ramp(v,pal,.7)
    for a,e,p in bands:w=(u>=a)&(u<=e);o[w]=ramp(v,p,.7)[w]
    z[k]=o[k]
def _tab():
    """dark blue-grey kitchen table, cold light, a ring where the tray stood"""
    g=np.sin((Y+7*n3)*.16+np.sin(X*.013)*3);im=ramp(np.clip(.40+.10*g+.05*n1+.18*(1-Y/H)-.10*(X/W),0,.99),hx('101624 1c2638 2c3a50 42546c 5e7288 8094a6'),.8);e=(Y.astype(int)%130<2);im[e]=(12,16,28);a=im.copy();k=(((X-166)/134)**2+((Y-296)/82)**2<1)&(TL<.9);shade(a,k,.45);b=np.full((H,W,3),(1,2,3),np.uint8);t=TR['im'];lum=(t@np.array([.3,.59,.11]))/255.;hh,ww=lum.shape;gl=ramp(np.clip(lum*1.02,0,.99),hx('1a1410 3a2a1c 624628 8c6a3a b49050 d6b878 f0dcac fff8e0'),.7);nn=noise(hh,ww,2,7)+.6*noise(hh,ww,6,8);k=TR['floor']&(nn>.4);gl[k]=ramp(np.clip(.45+.16*noise(hh,ww,1,9)+.1*nn,0,.99),hx('2a262e 4a444c 70686e 9a9294 c4bcb8 e8e2da'),.8)[k];put(b,gl,TR['m'],150,276,1.)
    for x,y,q,l in((112,276,.35,1),(178,284,2.7,-1),(144,262,-.25,1),(158,296,.1,-1)):
        shade(b,((X-x-3)/20)**2+((Y-y-6)/8)**2<1,.6);c,s=math.cos(q),math.sin(q);tube(b,bez([(x-c*17,y-s*17),(x+s*l*5,y-c*l*5),(x+c*14,y+s*14)],7),5.4,PAP,[(0,.42,FIL),(.86,1.01,CHA)])
    m=(b!=(1,2,3)).any(-1);a[m]=b[m];q=np.abs(np.hypot((X-150)/104,(Y-292)/58)-1)<.03;im[q&(TL<.6)]=(150,168,184);return im,a
TBL=cache('table',_tab)
def _virus(R=30,n=72):
    """HPV: a bare round shell of 72 knobs"""
    N=int(R+5);y,x=np.mgrid[-N:N+1,-N:N+1].astype(float);d=np.hypot(x,y)/R;m=d<1.03;z=np.sqrt(np.clip(1-d*d,0,1));Q=np.stack([x/R,-y/R,z],-1);i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i;C=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1);fr=[]
    for k in range(8):
        a=k/8*2*np.pi/6;Rm=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]]);D=np.max(Q@(C@Rm.T).T,-1);h=np.sqrt(np.clip(1-((np.arccos(np.clip(D,-1,1)))/.205)**2,0,1));gy,gx=np.gradient(gf(h,.7)*3.2);v=.14+.56*np.clip(-.48*x/R-.6*y/R+.64*z,0,1)+.34*(gx*.55+gy*.83)+.10*h;b=np.tile(B8,(N//4+1,N//4+1))[:2*N+1,:2*N+1];p=hx('04221c 0a443a 14705c 2aa080 5ccca0 a4ecc4 e6ffe8');o=p[np.clip(np.floor(np.clip(v,0,.99)*7+b*.7),0,6).astype(int)].astype(np.uint8);o[(d>=1)&m]=(4,20,18);fr.append((o,m))
    return fr
VI={r:_virus(r) for r in(12,20,46)}
def _pot():
    im=ramp(np.clip(.30+.08*n3+.30*np.exp(-((X-150)**2+(Y-250)**2)/2/110**2),0,.99),hx('062028 0c343e 16505a 247078 3a9496 62b8b2'),.9);k=Y>372;im[k]=ramp(np.clip(.55+.05*n1-.002*(Y-372),0,.99),hx('3a4650 5c6c78 8494a0 aebcc6 d4dee4'),.8)[k];im[371:373]=INK;shade(im,((X-164)/96)**2+((Y-394)/17)**2<1,.55);u=(X-150)/76;c=np.sqrt(np.clip(1-u*u,0,1));bd=(np.abs(u)<1)&(Y>176+9*c-9)&(Y<384+14*c);o=cv2.dilate(bd.astype(np.uint8),np.ones((3,3)))>0;im[o]=(8,20,30);v=.62-.30*u-.25*np.abs(u)**6+.05*n1;im[bd]=ramp(np.clip(v,0,.99),hx('4a7684 78a4b0 a6ccd2 cfe8ea f4ffff'),.7)[bd]
    fl=bd&(np.abs(u)<.93)&(Y>236+8*c)&(Y<378+13*c);im[fl]=ramp(np.clip(.58-.28*u-.0012*(Y-236)+.04*n2,0,.99),hx('3a5a70 5c88a0 88b6c8 b6dce4 def4f6'),.7)[fl];sf=((X-150)/70)**2+((Y-238)/10)**2<1;im[sf]=ramp(np.clip(.8-.2*u,0,.99),hx('88b6c8 b6dce4 def4f6 ffffff'),.7)[sf];k=bd&(u>-.80)&(u<-.70);im[k&(TL<.8)]=(255,255,255)
    lb=(np.abs(u)<.80)&(Y>300+11*c-11)&(Y<356+12*c-11);im[lb]=ramp(np.clip(.86-.22*u,0,.99),hx('a8a08c d0c8b4 ece6d6 fffcf2'),.6)[lb]
    for i,(w0) in enumerate((.55,.35,.62)):
        yy=316+i*13;q=lb&(np.abs(Y-yy-9*c+9)<1.6)&(u>-.66)&(u<-.66+w0*1.7);im[q]=(70,76,92)
    return im
POT=cache('pot',_pot)
BATH=None
def _bath():
    """bathroom behind him: warm glazed tiles, brass rail with a towel"""
    a=np.zeros((H,W,3),np.uint8);sx,sy=34,34;tx,ty=np.floor(X/sx),np.floor(Y/sy);r=np.random.default_rng(3);tn=r.uniform(-.09,.09,(40,40))[ty.astype(int),tx.astype(int)];fx,fy=X%sx,Y%sy;v=.52+tn+.05*n2+.14*np.clip(1-np.minimum(fx,fy)/3,0,1)-.16*np.clip(1-np.minimum(sx-fx,sy-fy)/3,0,1)+.16*np.exp(-((X-60)**2+(Y-60)**2)/2/110**2);alt=((tx+ty)%2==0);a=ramp(np.clip(v,0,.99),hx('0a3a3c 12565a 1e787a 34999a 5abab6 90d6cc c8f0e4'),.8);b=ramp(np.clip(v,0,.99),hx('5a3408 865014 b47422 d89a3c f0c062 fce09a fff6d4'),.8);a[alt&(ty%4==1)]=b[alt&(ty%4==1)];g=(fx<1.6)|(fy<1.6);a[g]=(196,206,196);k=X>248;w=ramp(np.clip(.55+.16*np.sin(X*.5+n3)+.05*n1-.10*(X-248)/50,0,.99),hx('6a1c30 9c3044 c84e58 e88078 fcb8a4'),.8);k&=(Y>150)&(Y<430);a[(X>244)&(Y>146)&(Y<434)]=INK;a[k]=w[k];q=np.abs(Y-146)<5;a[q&(X>200)]=ramp(np.clip(.7-.1*(Y-146),0,.99),hx('5a3808 a06c18 dca838 fce08a fffbe0'),.6)[q&(X>200)];return a
BTH=cache('bath',_bath)
def dim(a,k=.6):
    l=cv2.GaussianBlur(a,(0,0),4)[::3,::3].astype(float)*np.array([k,k*1.02,k*1.15]);l=np.floor((l+(np.tile(B8,(66,38))[:l.shape[0],:l.shape[1],None])*26)/18)*18;return np.clip(l,0,255).astype(np.uint8).repeat(3,0).repeat(3,1)[:H,:W]
if __name__=='__main__':
    nd=ND[0].copy();w=CR['wide'][0].copy();chan(w,'wide',.4,1);nodeb(w,'wide',1.,.5);md=CR['mid'][0].copy();chan(md,'mid',.4,1);nodeb(md,'mid',1.,.5);tn,c=tunnel(1.1);swarm(tn,c,1.1);tn=np.pad(tn,((0,40),(0,30),(0,0)));vi=MS[0].copy();[spr(vi,TC[15][i],60+i*36,150) for i in range(6)];letter(vi,150,300,1.6,8);n_=VI[46][0];spr(vi,(n_[0],n_[1]),150,400)
    ct=CR['ct'][0].copy();o=[nd,w,md,tn,vi,BI[0],TBL[1],POT,BTH,ct];cv2.imwrite('/home/claude/px/vid/filter/t/sc.png',np.concatenate([np.concatenate(o[:5],1),np.concatenate(o[5:],1)],0)[...,::-1])
