"""cut through the wall of the large bowel. hollow below, muscle across the middle, the outside above. a pouch climbs through the gap where the artery passes"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
HERE='/home/claude/px/vid/thinpouch/';X,Y=X_,Y_;BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];OL=(18,4,14)
MU=hx('2c0818 561426 8a2a3e b84a56 d8706c ee9a86 fac0a6 ffe4d0');SUB=hx('6a3a30 9a5e44 c48a60 e2b484 f4d8a8 fef0cc');MUS=hx('26061a 481028 701e3a 98344a ba505a d6746e eca08c');LUM=hx('0a0414 160820 28102e 3e1a3c 58284a 744058 946070')
OUT=hx('04121a 082028 0e323a 164a50 24666a 3c8684 62a89e');FAT=hx('3e2806 6e4a0c a07418 cc9e2c ecc64c fce27c fff4b4 fffce0');ART=hx('30040c 64081a 9c1220 d0222c f04a42 ff8268 ffc0a0')
n1,n2,n3,n4=noise(H,W,2.2,3),noise(H,W,1.1,5),noise(H,W,18,7),noise(H,W,5,9);FC,_,_=cells(H,W,15,13,FAT,(70,40,8),seed=6,tone=-.08+.07*n3)
XH=150.;Y0=306.;Y1=462.;MT,MB=226.,290.          # lumen top, lumen bottom, muscle band
smin=lambda a,b,k:(lambda h:b*(1-h)+a*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
def geo(g):
    """centre and radius of the pouch, half width of its neck"""
    e=g*g*(3-2*g);return lp(322,152,e),lp(15,59,min(1,g*1.05)),lp(9,14.5,g)
def path(g):
    """middle line of the artery"""
    cy,r,nw=geo(g);R=r+7;a=np.radians(np.linspace(-172,14,30));A=np.stack([XH+R*1.02*np.cos(a),cy+R*np.sin(a)],1);T=min(MT-10,cy-R*.25);A0=[(-14,92),(24,118),(60,lp(168,128,g))]
    if g<.30:A=np.stack([XH-2+lp(8,R,g/.3)*np.cos(a),np.minimum(cy+R*np.sin(a),9999)],1)
    if g<.30:e=g/.3;G0=np.array([(112,204),(134,222),(144,250),(149,280),(160,296)],float);G0=np.stack([np.interp(np.linspace(0,4,30),range(5),G0[:,i]) for i in(0,1)],1);A=G0*(1-e)+A*e;A0=[(-14,92),(24,118),(lp(84,60,e),lp(178,lp(168,128,g),e))]
    en=[(XH+nw+13,max(A[-1,1]+12,268)),(XH+nw+26,300),(236,299),(310,300)];P=np.concatenate([A0,A,en]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,d[-1],240);Q=np.stack([np.interp(u,d,P[:,i]) for i in(0,1)],1)
    from scipy.ndimage import gaussian_filter1d as gf;Q=gf(Q,5,axis=0,mode='nearest');Q[:,1]=np.minimum(Q[:,1],Y0-9);Q=gf(Q,3,axis=0,mode='nearest');return Q
def dome(Q,g):
    """0..1 how far each point of the artery lies on the dome"""
    cy,r,nw=geo(g);return np.clip(1-(Q[:,1]-(cy-r-8))/(r*1.1),0,1)*np.clip(1-np.abs(Q[:,0]-XH)/(r*1.2),0,1)**.5
TEAR=np.radians(-68)
def world(g=0.,thin=0.,op=0.,clip=0.):
    cy,r,nw=geo(g);fl=5*np.sin(X*.045+.6)+3*np.sin(X*.11)
    fold=9*np.abs(np.sin(X*.034+.9))**10
    dt=(Y0+fl*.6+fold)-Y                                   # above the lumen: positive
    db=Y-(Y1+4*np.sin(X*.05)-10*np.abs(np.sin(X*.03+.2))**8);base=np.maximum(dt,db)
    neck=np.maximum(np.abs(X-XH)-nw*(1+.10*np.sin(Y*.16)),np.maximum(cy-Y,Y-Y0-30));an=np.arctan2(Y-cy,X-XH);bul=np.hypot((X-XH)/1.03,Y-cy)-r*(1+.02*np.sin(an*3+1)+.016*np.sin(an*5));d=smin(base,smin(neck,bul,10),8)
    # a small, quiet neighbour
    g2=min(1,g*1.1);c2,r2=lp(318,214,g2),lp(6,21,g2);x2=276;q=smin(np.maximum(np.abs(X-x2)-6,np.maximum(c2-Y,Y-Y0-30)),np.hypot(X-x2,Y-c2)-r2,7) if g2>.05 else 99.;d=smin(d,q,6)
    up=np.clip((MB-Y)/50,0,1);w=15-9.5*up*min(1,g*1.4)-1.6*thin*up
    im=np.zeros((H,W,3),np.uint8);v=.34+.16*n3*.6+.05*n1+.30*np.exp(-(((X-96)/120)**2+((Y-60)/110)**2))-.10*np.clip((Y-150)/120,0,1);im[:]=ramp(np.clip(v,0,.99),OUT,.9)
    for i in range(5):k=np.abs(Y-(40+i*46+10*np.sin(X*.03+i*2)))<.8;im[k&(BB<.5)]=(60,140,138)
    # lobes of fat lie on the outside, away from the pouch
    cx=np.minimum(np.hypot((X-14)/52,(Y-206)/30),np.hypot((X-226)/22,(Y-214)/15));k=(cx+.10*n4<1)&(Y<MT+6)&(np.hypot(X-XH,Y-cy)>r+16);im[k]=FC[k];o=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[o&~k]=OL
    # muscle: two sleeves, open at the weak spot
    gw=nw+15+3*n1*.4+4*np.clip(np.abs(Y-258)/32,0,1)**2;gap=(np.abs(X-XH)<gw)|(np.abs(X-x2)<14);y=Y+fl*.6+2*np.sin(X*.07);m=(y>MT)&(y<MB)&~gap;bend=np.exp(-(np.abs(X-XH)-gw)/14)*(8*g);yy=y+bend
    v=.50+.17*np.sin((yy-MT)*.72+.7*n1)+.05*n2+.08*np.sin(X*.10+n3)-.16*np.clip((y-MB+16)/16,0,1);im[m]=ramp(np.clip(v,0,.99),MUS,.8)[m]
    lo=m&(y<MT+20);v=.60+.16*np.sin(X*.62+.8*n1+yy*.05)+.05*n2-.02*(y-MT);im[lo]=ramp(np.clip(v,0,.99),MUS,.8)[lo];im[m&(np.abs(y-MT-20)<1)]=(44,8,26)
    m2=(db>25);v=.42+.17*np.sin((Y)*.72+.7*n1)+.05*n2;im[m2]=ramp(np.clip(v,0,.99),MUS,.8)[m2]
    k=((np.abs(X-XH)<gw)|(np.abs(X-x2)<14))&(y>MT+7+3*n1)&(y<=MB)&(d>0);v=.40+.10*n1+.10*n4+.05*n2;im[k]=ramp(np.clip(v,0,.99),SUB,.85)[k]
    e=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0;im[e]=OL
    k=(y>MB)&(d>0)&(Y<Y0+30)|(d>0)&(d<26)&(Y>Y1);v=.52+.10*n1+.07*n2+.06*n4;im[k]=ramp(np.clip(v,0,.99),SUB,.8)[k]
    # lining
    f=d+.5*np.sin((X+Y*.5)*.5+n4)*np.clip(1-up*1.4,0,1);mu=(d<w)&(d>=0);v=.70-.34*(1-np.abs(np.sin((X+Y*.55)*.40+.5*n4)))*np.clip(d/7,0,1)-.018*d+.05*n2+.06*np.clip((XH-X)/100,-1,1);im[mu]=ramp(np.clip(v,0,.99),MU,.8)[mu];k=(np.abs(d-w*.62)<.7)&(w>8);im[k]=(im[k]*.62).astype(np.uint8)
    # hollow
    h=d<0;ins=np.clip(-d/40,0,1);v=.60-.40*ins+.10*np.sin(X*.055+.9*n3)*(Y>Y0)+.05*n1+.03*n2;fo=sum(np.exp(-((X-(c0+22*np.sin((Y-300)*.02))) /5.)**2) for c0 in(38,118,206,276))*np.clip((Y-Y0)/20,0,1);v+=.13*fo*(.6+.4*np.sin(Y*.05));lx=np.where(X>240,(X-x2)/(r2+1),(X-XH)/(r+1));ly=np.where(X>240,(Y-c2)/(r2+1),(Y-cy)/(r+1));bq=.46+.20*np.clip(lx*.7+ly*.8,-1.2,1.0)+.05*n4+.04*n1-.10*ins;k_=np.clip((Y0+16-Y)/50+BB*.25,0,1);v=v*(1-k_)+bq*k_;im[h]=ramp(np.clip(v,0,.99),LUM,.9)[h]
    e=np.abs(d)<1.0;im[e]=OL;e=(d>1)&(d<2.4)&(BB<.75);im[e]=(255,224,206);e=(np.abs(d-w)<1.)&(Y<Y1+30);im[e&~m]=OL
    # the artery on top of everything, thinner where it is stretched
    Q=path(g);dm=dome(Q,g);rad=(3.3-1.5*thin)*dm*min(1,g*1.3)+7.2*(1-dm*min(1,g*1.3));I=np.full((H,W),99.);S=np.zeros((H,W));
    for i in range(0,len(Q)-1):
        a,b_=Q[i],Q[i+1];x0,x1,y0,y1=int(min(a[0],b_[0])-12),int(max(a[0],b_[0])+13),int(min(a[1],b_[1])-12),int(max(a[1],b_[1])+13);sl=(slice(max(0,y0),max(0,y1)),slice(max(0,x0),max(0,x1)));xx,yy_=X[sl],Y[sl]
        if xx.size==0:continue
        ab=b_-a;L=(ab**2).sum()+1e-6;t=np.clip(((xx-a[0])*ab[0]+(yy_-a[1])*ab[1])/L,0,1);px,py=xx-a[0]-t*ab[0],yy_-a[1]-t*ab[1];q=np.hypot(px,py)/rad[i];k=q<I[sl];n_=(-(px*.55+py*.83))/(rad[i]+1e-6);I[sl]=np.where(k,q,I[sl]);S[sl]=np.where(k,n_,S[sl])
    vis=~((Y>MT+4)&(Y<MB)&~gap&(X>XH));k=(I<1+.32)&vis;im[k]=OL;k=(I<1)&vis;v=.50+.34*S+.05*n2-.10*I;im[k]=ramp(np.clip(v,0,.99),ART,.7)[k]
    # it opens, towards the inside of the pouch
    tx,ty=XH+r*1.02*np.cos(TEAR),cy+r*np.sin(TEAR);c_,s_=np.cos(TEAR),np.sin(TEAR);ra=(X-tx)*c_+(Y-ty)*s_;tn=-(X-tx)*s_+(Y-ty)*c_
    if op>0:
        hw=8.*op*(1+.25*n1*.5);k=(ra>-2)&(ra<10.5)&(np.abs(tn)<hw);im[k]=ramp(np.clip(.62-.05*np.abs(tn)+.05*n1,0,.99),ART,.7)[k];k=(ra>-2)&(ra<10)&(np.abs(np.abs(tn)-hw)<1.3);im[k]=OL
    if clip>0:
        z=lp(26,1.5,clip)
        for s in(-1,1):
            P=np.array([(tx-c_*30+s*s_*-3,ty-s_*30+s*c_*3),(tx-c_*14-s*s_*(4+z*.5),ty-s_*14+s*c_*(4+z*.5)),(tx+c_*7-s*s_*(1.5+z*.45),ty+s_*7+s*c_*(1.5+z*.45))]);P=np.round(P).astype(np.int32)
            for th,co in((9,OL),(6,(120,136,156)),(3,(206,220,234))):cv2.polylines(im,[P],False,co,th)
        p0=(int(tx-c_*30),int(ty-s_*30));cv2.line(im,p0,(int(tx-c_*38),int(ty-s_*38)),OL,10);cv2.line(im,p0,(int(tx-c_*37),int(ty-s_*37)),(230,150,50),6)
    return im
if __name__=='__main__':
    import time;T=time.time()
    if sys.argv[1]=='t':cv2.imwrite(HERE+'w/s.png',np.concatenate([world(0),world(.3),world(.65),world(1),world(1,1,1),world(1,1,1,1)],1)[...,::-1]);print(time.time()-T)
    else:pickle.dump(dict(grow=[world(k) for k in np.linspace(0,1,20)],thin=[world(1,k) for k in np.linspace(0,1,4)],open=[world(1,1,k) for k in np.linspace(.2,1,6)],clip=[world(1,1,1,k) for k in np.linspace(.01,1,6)]),open(HERE+'a/sect.pkl','wb'),4);print(time.time()-T)
