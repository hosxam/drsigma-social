"""the door with three padlocks: sculpted, lit from the upper left"""
from geo import *
from film3 import ramp
Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);OL=(14,8,24)
WOOD=hx('0a1c20 10323a 184e54 226e6e 34908a 56b0a2 88ccba bce6d4 e6f8ec')
IRON=hx('0c0a18 1c1a30 32304c 4e4e6c 70728e 989cb2 c2c6d4 e6eaf0 ffffff')
BRS=hx('2a1206 542a0a 844c12 b4761e d8a034 f0c65c fae296 fff6d4 ffffff')
STON=hx('1a1230 2e2248 463866 625286 8272a4 a698c0 cabfda ece6f2')
EN=[hx('4c0814 8c1424 cc2c38 f05450 ff8c7c ffc8b8 fff0e8'),hx('4a2c04 8c5a08 cc8e14 f4bc34 ffd96c fff0b0 fffbe6'),hx('04303c 0a5868 148a98 38b8c0 78dcdc baf2ec f0fffc')]
SC=78.;CX,CY=150,250
def door(ang=0.):
    s=S();hx_=-1.12;R=rotm(0,-ang,0);T=np.array([hx_,0,0])-R@np.array([hx_,0,0]);s.at(R,T)
    for i in range(6):s.box((-.93+i*.373,0,0),(.186,2.18,.10),.035,1,0,.02)
    for y in(-1.62,1.62):s.box((0,y,.12),(1.12,.13,.05),.03,2,1,.02)
    s.box((1.02,0,.13),(.09,2.0,.05),.03,2,1,.02)
    for y in(-1.62,1.62):
        for i in range(6):s.ell((-.93+i*.373,y,.19),(.05,.05,.04),2,1,.02)
    o=s.render(W,H,0,0,SC,6,.5);P=(o['P']-T)@R;x,y=P[...,0],P[...,1];pl=np.round((x+.93)/.373);g=.020*np.sin(x*46+pl*3+2.2*np.sin(y*1.7+pl)+nz(26,4,.3)*1.6)+.010*nz(1.4,6,.35)+.02*nz(9,8);
    im,M=shade(o,{1:(WOOD,.10,1.05),2:(IRON,.45,1.05)},dz=.8,edge=.10,ol=OL,bump=np.where(o['m']==1,g*.45,.004*nz(1.6,5)),tint=np.where(o['m']==1,.05*nz(5,9,.3),.05*nz(4,3)));return rgba(im,M)
def frame():
    s=S();r=np.random.default_rng(4)
    for sd in(-1,1):
        for i in range(9):w=.30+.05*(i%2);s.box((sd*(1.24+w),-2.12+.53*i,0),(w,.245,.22+.03*r.uniform()),.05,1,0,0,rot=(0,0,r.uniform(-1.2,1.2)))
    for i in range(5):s.box((-1.36+.68*i,2.50,.04),(.32,.27,.26),.05,1,0,0)
    s.box((0,-2.36,.05),(2.0,.12,.34),.04,1,0,0)
    o=s.render(W,H,0,0,SC,6,.5);im,M=shade(o,{1:(STON,.05,1.)},dz=.8,edge=.10,ol=OL,bump=.020*nz(3,4)+.02*nz(9,6),tint=.05*nz(12,3))
    v=.36+.10*nz(26,3)+.05*nz(2,5)-.0004*(Y-200);b=ramp(np.clip(v,0,.99),STON*np.array([.72,.72,.86]),.9);br=(np.abs((Y%34)-1)<1.2)|(np.abs(((X+17*((Y//34)%2))%52)-1)<1.2);b[br]=(b[br]*.6)
    fl=ramp(np.clip(.34+.05*nz(16,7,3)+.10*np.exp(-((X-150)/90)**2),0,.99),STON*np.array([.8,.72,.8]),.9);k=Y>445;b[k]=fl[k];b=b.astype(np.uint8);b[M]=im[M];hole=(np.abs(X-150)<1.17*SC)&(np.abs(Y-250)<2.24*SC)&~M;return b,hole
def lock(i,sc,w,h,op=0.,plate=None):
    """padlock. op 0 shut, 1 shackle up and swung open"""
    s=S();s.at(rotm(6,-14,0));s.box((0,-.28,0),(.62,.52,.20),.12,1,0,0);s.box((0,-.28,.17),(.46,.38,.06),.08,2,1,.0)
    a=np.linspace(0,np.pi,15);L=.36*op;sw=rotm(0,-24*op,0);pv=np.array([.38,0,0]);P=[np.array([.38*math.cos(q),.40+.36*math.sin(q)+L,0]) for q in a];P=[np.array([.38,.05,0])]+P+[np.array([-.38,.05 if op<.05 else .30+L,0])];P=[sw@(p-pv)+pv for p in P]
    s.chain(P,[.105]*len(P),3,2,.0);s.R=rotm(6,-14,0)
    for x in(-.52,.52):
        for y in(-.70,.14):s.ell((x,y,.19),(.045,.045,.04),1,3,0)
    o=s.render(w,h,0,.20,sc,4,.4);n=noise(h,w,1.5,3);im,M=shade(o,{1:(BRS,.5,1.05),2:(EN[i],.22,.80),3:(IRON,.7,1.1)},dz=.7,edge=.09,ol=OL,bump=np.where(o['m']==1,.0011*n,0),tint=.03*noise(h,w,6,5)*(o['m']==1))
    L_=o['P']@rotm(6,-14,0);x,y=L_[...,0],L_[...,1]+.28;pl=(o['m']==2)&(o['P'][...,2]>0)
    if plate is not None:                                     # a real silhouette, engraved
        ph,pw=plate.shape;u=np.clip(((x/.40)*.5+.5)*pw,0,pw-1).astype(int);v=np.clip((.5-(y/.33)*.5)*ph,0,ph-1).astype(int);k=pl&(np.abs(x)<.40)&(np.abs(y)<.33);q=k&(plate[v,u]);sh=np.roll(q,(1,1),(0,1))&pl;im[sh&~q]=(255,244,226);im[q]=EN[i][0]*.7
    return rgba(im,M)
if __name__=='__main__':
    A=pickle.load(open(AD+'anat.pkl','rb'));O={}
    from fet import fetus;b=fetus(FAR,-2,cord=False);lab=(b[...,3]>0).astype(np.uint8);ys,xs=np.nonzero(lab);c=lab[ys.min():ys.max()+1,xs.min():xs.max()+1];s=max(c.shape[0]/200,c.shape[1]/240);q=cv2.resize(c,None,fx=1/s,fy=1/s,interpolation=0);P1=np.zeros((210,250),np.uint8);y0,x0=(210-q.shape[0])//2,(250-q.shape[1])//2;P1[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q
    P0=np.zeros((210,250),np.uint8);cv2.ellipse(P0,(125,105),(42,52),0,0,360,1,13)
    for a in(35,145,215,325,0,180):
        d=np.array([math.cos(math.radians(a)),-math.sin(math.radians(a))]);n=np.array([-d[1],d[0]]);c_=np.array([125,105]);t=c_+d*np.array([66,72]);e=t+d*44
        cv2.fillPoly(P0,[np.array([t,t+d*24+n*18,t+d*24+n*7,e+n*7,e-n*7,t+d*24-n*7,t+d*24-n*18]).round().astype(np.int32)],1)
    P0=P0[:,:];TT=pickle.load(open(AD+'pel.pkl','rb'));m=TT['fr'][6][1];ys,xs=np.nonzero(m);c=m[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8);s=max(c.shape[0]/190,c.shape[1]/236);q=cv2.resize(c,None,fx=1/s,fy=1/s,interpolation=0);P2=np.zeros((210,250),np.uint8);y0,x0=(210-q.shape[0])//2,(250-q.shape[1])//2;P2[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q
    IC=[P>0 for P in(P0,P1,P2)];O['icon']=IC
    O['door']=[door(a) for a in np.linspace(0,78,9)];O['wall'],O['hole']=frame()
    O['small']=[[lock(i,46,84,116,op,IC[i]) for op in(0,.35,.7,1)] for i in range(3)]
    O['big']=[[lock(i,150,270,380,op,IC[i]) for op in(0,1)] for i in range(3)]
    pickle.dump(O,open(AD+'door.pkl','wb'))
    a=O['wall'].copy();a[O['hole']]=(255,220,120);b=a.copy()
    for x,j in((a,0),(b,7)):k=O['door'][j][...,3]>0;x[k]=O['door'][j][...,:3][k]
    for i in range(3):
        s=O['small'][i][0];y0=98+100*i-40;k=s[...,3]>0;a[y0:y0+116,172:256][k]=s[...,:3][k]
    show([a,b]+[O['big'][i][0] for i in range(3)]+[O['big'][1][1]]+[O['small'][i][3] for i in range(3)],D+'tmp/d.png',k=1,cols=6)
