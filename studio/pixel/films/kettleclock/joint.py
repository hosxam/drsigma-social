"""painted sections. mcp(sw,cr,er): knuckle cut from front to back seen flat; dip(): the worn end joint; lining close-up"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/kettleclock']
from kit import *
X,Y=X_,Y_;OUT='/home/claude/px/vid/kettleclock/'
def sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
LN=lambda s,a,b:np.clip((s-a)/(b-a),0,1)
BO=hx('3a2418 624228 8a6440 b08858 ccaa78 e2c89c f2e2c0 fcf4e0');TB=hx('2a1010 4e2018 7a3a24 a65c38 c88656 e2b27e f4d6a8');CA=hx('1c3a4a 34647a 5890a4 86b8c4 b2d8dc d8f0ee f6fefa');FL_=hx('061a24 0c2e3a 144652 20626c 348488 5aa8a4')
SY=hx('2a0a1a 54142c 842642 b0405a d0647a e68e9a f6bec0 ffe6e2');PN=hx('26061e 4c0c34 7a1646 a82652 cc3e5c e6666a f69a8a fecabc');CP=hx('3a1a22 6a3440 9a5c62 c48a88 e0b4aa f4dcce');MU_=hx('1a0a1e 301432 4a2046 66305a 82446e');FAT=hx('1c0c22 2c1430 3e1e3e 542a4a 6c3a56 885064')
from scipy.interpolate import PchipInterpolator as PC_
def capw(y,sw):return PC_([-60,120,186,225,300,365,410,600],[44,44,60+6*sw,74+22*sw,80+34*sw,70+24*sw,50+3*sw,46])(y)
n1,n2,n3,n4=(noise(H,W,s,k) for s,k in((14,3),(6,4),(3,5),(26,6)))
def net(s,seed):
    """bone lattice"""
    r=np.random.default_rng(seed);gx,gy=int(W/s)+3,int(H/s)+3;px=(np.arange(gx)[None]+r.random((gy,gx))-1)*s;py=(np.arange(gy)[:,None]+r.random((gy,gx))-1)*s;d1=np.full((H,W),1e9);d2=d1.copy()
    for a,b in zip(px.ravel(),py.ravel()):
        x0,x1,y0,y1=[int(np.clip(q,0,m)) for q,m in((a-3*s,W),(a+3*s+1,W),(b-3*s,H),(b+3*s+1,H))]
        if x1<=x0 or y1<=y0:continue
        d=np.hypot(X[y0:y1,x0:x1]-a,Y[y0:y1,x0:x1]-b);A,B_=d1[y0:y1,x0:x1],d2[y0:y1,x0:x1];n=np.minimum(A,d);B_[:]=np.where(d<A,A,np.minimum(B_,d));A[:]=n
    return d2-d1
NT=net(10.,2);FT=net(17.,8);SYN=net(7.,5)
C0=(150.,336.);RH=64.
def geom(oa=0.):
    x,y=X-150,Y;hd=np.hypot(x*(1.-.02),y-C0[1])-RH;sh=np.maximum(np.abs(x)-(41+3*np.sin(y*.02)+.00035*(y-360).clip(0)**2),380-y);mc=sm(hd,sh,16.)
    w=np.interp(y,[0,60,120,170,205,236,262],[43,38,37,41,52,64,68]);gap=26-13*oa;cup=RH+gap-np.hypot(x*.98,y-C0[1]);pp=np.maximum(np.maximum(np.abs(x)-w,cup),y-272)*1.;return mc,pp
def edgeof(m):return m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)),borderValue=1)>0)
def mcp(sw=0.,cr=0.,er=0.,hard=0.,phase=0.,wear=0.,dy=0.):
    """sw lining swells 0..1; cr creeps over the cartilage; er notch; hard = set stiff; wear = OA cushions gone + spurs"""
    mc,pp=geom(wear*.55);x=X-150;ax=np.abs(x);side=np.sign(x);v0=.42+.10*n1
    if wear>0:       # bony spurs at the rims
        for s in(-1,1):
            u_=(x*s-66);mc=sm(mc,(np.hypot((u_+.55*(Y-318))/17,(.55*u_-(Y-318))/7.)-wear)*6,14.);pp=sm(pp,(np.hypot((u_-.45*(Y-246))/18,(.45*u_+(Y-246))/7.)-wear)*6,14.)
    mc0,pp0=mc,pp
    ew=1.5*n2+1.*n3
    if er>0:
        for s,k in((-1,1.),(1,.72)):mc=np.maximum(mc,-(np.hypot(x-s*63,(Y-331)*.9)-20*er*k-ew));pp=np.maximum(pp,-(np.hypot(x-s*63,(Y-232)*1.0)-12*er*k-ew))
    # capsule: widens with swelling
    cw=capw(Y[:,0],sw)[:,None];cap=ax-cw;incap=(cap<0)&(Y>172)&(Y<412);bone=(mc<0)|(pp<0)
    im=np.zeros((H,W,3));v=.32+.13*n1+.10*(1-Y/H)
    im[:]=ramp(np.clip(v,0,.99),MU_,.9)       # tissue around: fat, then skin at the rim
    ft=(ax>cw+10)&(ax<136+12*sw);f=np.clip(.70-.030*(ax-cw)*.2+.2*np.clip(FT/6,0,1)-.35*(FT<1.6)+.08*n2,0,.99);im[ft]=ramp(f*.82,FAT,.9)[ft]
    # tendon on the back of the finger
    tn=(ax>cw+3)&(ax<cw+11);im[tn]=ramp(np.clip(.62+.22*np.sin((ax-cw)*1.9+.4*np.sin(Y*.05))+.10*np.sin(Y*.9+x),0,.99),CP,.9)[tn]
    # fluid
    c=incap&~bone;im[c]=ramp(np.clip(.34+.10*n4+.10*np.sin(X*.10+Y*.06+phase),0,.99),FL_,.9)[c]
    # cartilage
    ct=9*(1-.62*wear)+(.8+1.8*wear)*n2;ang=np.degrees(np.arctan2(x,C0[1]-Y));onm=(mc>=0)&(mc<ct)&(np.abs(ang)<72)&(pp>0)
    onp=(pp>=0)&(pp<ct)&(ax<62)&(Y>200)&(mc>0)&(np.hypot(x,Y-C0[1])<RH+40)
    if wear>0:k=(np.sin(ang*.16+1.6)+n1*1.0>.35);onm&=k|(mc<1.2);onp&=np.roll(k,7,1)|(pp<1.2)
    for on,d in((onm,mc),(onp,pp)):im[on]=ramp(np.clip(.86-.055*d-.10*(x/70)+.05*n3-.25*wear,0,.99),CA,.9)[on]
    # lining: from the capsule inwards, over the cartilage and the bone
    fr=(3.2*np.sin(Y*.16+phase*.8+side)+2.2*np.sin(Y*.37+side*2+phase*.5)+3*n2)*np.clip(sw*1.6,.12,1);th=3.6+27*sw+fr
    mg=np.clip((np.abs(ang)-(74-48*cr))/10,0,1);cu=(mg*(5+15*cr*np.clip((np.abs(ang)-26)/50,0,1))+1.5*n2*cr)*(cr>0)     # tongue along the bone
    q=c&((-cap<th)|((Y>200)&(Y<400)&(np.minimum(mc0,pp0)<cu)&(ax>16)&(cr>0))|(er>0)&((mc0<0)|(pp0<0)))
    q|=c&(Y>176)&(((Y<206)|(Y>384))&(-cap<8+10*sw))
    dd=cv2.distanceTransform(q.astype(np.uint8),cv2.DIST_L2,3);vv=.30+.055*np.minimum(dd,8)+.16*np.clip(SYN/4,0,1)-.25*(SYN<.9)*min(1,sw*2)-.08*(x/90)+.07*n3
    a=ramp(np.clip(vv,0,.99),SY,.9);b=ramp(np.clip(vv+.05*np.sin(phase*2),0,.99),PN,.9);mix=np.clip(sw*1.5,0,1);DZ=np.tile(B8+.5,(66,38))[:H,:W];im[q]=np.where((DZ<mix)[...,None],b,a)[q]
    if sw>.15:       # new vessels
        r=np.random.default_rng(3)
        for i in range(34):
            s=1 if i%2 else -1;y0=r.uniform(210,392);w0=float(capw(y0,sw));p=[(150+s*(w0-1),y0)]
            for j in range(5):p.append((p[-1][0]-s*r.uniform(3,8)*sw,p[-1][1]+r.uniform(-7,7)))
            l=np.zeros((H,W),np.uint8);cv2.polylines(l,[np.array(p,np.int32)],False,1,1);l=(l>0)&q;im[l]=(255,120,110)
    if hard>0:
        g=q&(((X+Y).astype(int)%7<1)|((X-Y).astype(int)%7<1))&(DZ<hard);im[g]=im[g]*.45+np.array([255,226,170])*.55
    # bone
    for d,b_ in((mc,mc<0),(pp,pp<0)):
        t=.30+.34*np.clip(NT/4.2,0,1)*-1+.42+.08*n1-.10*(x/70);a=ramp(np.clip(t,0,.99),TB,.9);im[b_]=a[b_];co=b_&(d>-6.5-1.5*n2);im[co]=ramp(np.clip(.80+.05*d*.8-.14*(x/70)+.08*n3,0,.99),BO,.8)[co];tr_=b_&(d<=-6.5)&(NT<1.5);im[tr_]=ramp(np.clip(.66-.12*(x/70)+.1*n3,0,.99),BO,.8)[tr_]
        if er>0:rg=b_&(d>-4)&(((mc0>-26)&(d is mc))|((pp0>-20)&(d is pp)))&((mc0<-3)|(pp0<-3));k=b_&(d>-3.)&(((mc0<-3.5)&(b_==(mc<0)).all())|((pp0<-3.5)&(b_==(pp<0)).all()));im[k]=(120,30,34)
        im[edgeof(b_)]=(30,12,14)
    cl_=(np.abs(cap)<3.4)&(Y>168)&(Y<416)&~bone;im[cl_]=ramp(np.clip(.60-.10*cap+.10*np.sin(Y*.8),0,.99),CP,.8)[cl_];k=(np.abs(np.abs(cap)-3.6)<.6)&(Y>168)&(Y<416)&~bone;im[k]=(34,12,24)
    e=edgeof(q);im[e]=(60,8,34);e=(onm|onp);e=edgeof(e);im[e]=(24,60,76)
    vg=np.clip(1.12-(((X-150)/210)**2+((Y-290)/330)**2)*.55,.35,1)[...,None];return np.clip(im*vg,0,255).astype(np.uint8)

# ------------------------------------------------- the lining, close
def _micro():
    v=.30+.10*n1+.08*(Y-300)/220;a=ramp(np.clip(v,0,.99),hx('200a1c 38122c 541e3c 72304e 924862'),.9)
    for i in range(26):       # collagen under the lining
        y0=292+i*9;p=[(x,int(y0+6*math.sin(x*.025+i*1.7)+3*math.sin(x*.07+i))) for x in range(-5,W+6,5)];cv2.polylines(a,[np.array(p,np.int32)],False,((150,84,104),(116,56,82),(182,116,126))[i%3],1)
    for f in range(9):
        r=np.random.default_rng(f+3);x,y=r.uniform(10,290),r.uniform(312,350);cv2.ellipse(a,(int(x),int(y)),(13,4),float(r.uniform(-20,20)),0,360,(40,10,34),-1);cv2.ellipse(a,(int(x),int(y)),(11,3),float(r.uniform(-20,20)),0,360,(196,110,130),-1);cv2.ellipse(a,(int(x),int(y)),(4,2),0,0,360,(90,30,80),-1)
    return a
MIC=_micro();FLU=ramp(np.clip(.42+.12*n4+.30*np.exp(-(((X-90)/150)**2+((Y-60)/120)**2)),0,.99),FL_,.9);VY=(424,500)
CEL=net(17.,12)
def _cell(r,pal,nuc,rough=0.,seed=1):
    n=int(r*2+9)|1;yy,xx=np.mgrid[0:n,0:n]-n//2.;yy=yy-(n//2-n//2.) ;xx=xx-(n//2-n//2.);yy,xx=[q-(q.mean()) for q in(yy,xx)];an=np.arctan2(yy,xx);R_=r*(1+rough*(np.sin(an*7+seed)*.10+np.sin(an*11+2*seed)*.07));d=np.hypot(xx,yy);m=d<R_;v=np.clip(.72-.30*(xx+yy)/(r*1.6)-.32*(d/r)**3,0,.99);bb=np.tile(B8,(n//8+1,n//8+1))[:n,:n];a=pal[np.clip(np.floor(v*len(pal)+bb*.7),0,len(pal)-1).astype(int)].astype(float)
    k=np.hypot(xx+nuc[1],(yy+nuc[2])*1.1)<nuc[0];a[k]=nuc[3][np.clip(np.floor(v[k]*len(nuc[3])+bb[k]*.7),0,len(nuc[3])-1).astype(int)];e=(d>=R_)&(d<R_+1.5);a[e]=(24,8,30);hl=np.hypot(xx+r*.35,yy+r*.42)<r*.13;a[hl]=(255,255,255);return a.astype(np.uint8),m|e
NU=hx('2a1450 4a2a86 6c4cb4 9478d6 c0acf0');LY=_cell(9.,hx('244a7a 3a78b0 62a6d6 9ad2f0 d8f2ff'),(6.4,0,0,NU));MA=_cell(13.,hx('6a2a10 a4501c d8842e f4b458 ffe0a0'),(5.6,-3,1,NU),1.)
RP=np.random.default_rng(11).random((60,6))
def lintop(sw):return 262-150*sw+(1.5+9*sw)*np.sin(X[0]*.045+.6)+(1+5*sw)*np.sin(X[0]*.13+2)+(0+6*sw)*np.sin(X[0]*.29)
def _lin(sw):
    im=np.where((Y<290)[...,None],FLU,MIC).astype(np.uint8);im[290:]=MIC[290:];top=lintop(sw)[None];q=(Y>=top)&(Y<292)
    if sw<.12:v=.72-.05*(Y-top)*.5+.10*n3-.30*(np.abs((X+6*np.sin(Y*.3))%26-13)>12)
    else:v=.34+.36*np.clip(CEL/7,0,1)-.30*(CEL<1.2)+.10*n1+.22*np.clip(1-(Y-top)/26,0,1)
    a=ramp(np.clip(v,0,.99),SY,.9);b=ramp(np.clip(v,0,.99),PN,.9);im[q]=np.where((np.tile(B8+.5,(66,38))[:H,:W]<sw*1.3)[...,None],b,a)[q];e=np.abs(Y-top)<1.4;im[e]=(255,224,226);e=(Y-top<-1.4)&(Y-top>-3);im[e]=(30,8,30)
    if sw<.12:
        for i in range(12):x=13+i*26;y=int(top[0,min(W-1,x)]+14);cv2.ellipse(im,(x,y),(7,4),0,0,360,(70,14,60),-1);cv2.ellipse(im,(x-1,y-1),(4,2),0,0,360,(150,60,130),-1)
    y0,y1=VY;k=(Y>y0-9)&(Y<y1+9);im[k]=ramp(np.clip(.55+.2*np.sin(X*.35)+.1*n3,0,.99),hx('3a0614 701020 a82a34 d6564c f09a80'),.8)[k];k=(Y>y0)&(Y<y1);im[k]=ramp(np.clip(.30+.12*n4-.004*np.abs(Y-(y0+y1)/2),0,.99),hx('1e0410 3a0818 5a0e22 7c182c a02838'),.9)[k];return im
if __name__=='__main__':
    import time;t0=time.time();o={}
    o['sw']=[mcp(s,phase=s*2) for s in np.linspace(0,1,13)];o['cr']=[mcp(1.,c_,max(0,(c_-.25)/.75),phase=2+c_) for c_ in np.linspace(0,1,13)];o['hd']=[mcp(1.,0,0,h_,phase=2) for h_ in(.25,.5,.75,1.)];o['oa']=[mcp(.04,0,0,0,0,w_) for w_ in(0.001,.2,.4,.6,.8,1.)];o['ln']=[_lin(s) for s in np.linspace(0,1,17)];o['LY']=LY;o['MA']=MA
    pickle.dump(o,open(OUT+'a/joint.pkl','wb'));print(time.time()-t0);l=o['ln'][8].copy();put(l,*LY,80,350);put(l,*MA,150,350);I=[o['sw'][0],o['sw'][-1],o['cr'][-1],o['hd'][-1],o['oa'][-1],o['ln'][0],l];cv2.imwrite(OUT+'t/j.png',np.concatenate(I,1)[...,::-1])
