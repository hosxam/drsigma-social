"""repairs: glass head without the hair cap; baby with a clean neck, a knitted collar and a soft blotchy rash"""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepvirus','/home/claude/px']
from bk2 import *
D='/home/claude/px/vid/sleepvirus/'
def head_():
    o=pickle.load(open(D+'t/head_old.pkl','rb'));W_=lambda X:tow(STB,h2k(np.asarray(X)));c=W_(np.array([[0,.815,.018]]))[0]
    parts=[p for p in boy(STB,OP) if p[4]!='k_hair']
    for k in(1,2):
        cam=camera(-62,5,1050*k,tuple(c+np.array([0,-.012,0])));w,h=300*k,520*k;d=shot(parts,cam,w=w,h=h,i=0,f=dict(lid=OP),aon=8,edge=.012);N=d['N'];f=np.clip(1-N[...,2],0,1)**1.6;l=np.clip(N@np.array([-.55,.6,.3]),0,1);v=.10+.62*f+.30*l*(.3+f);b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=GP[np.clip(np.floor(np.clip(v,0,.999)*9+b*.8),0,8).astype(int)];gr=(d['im'].astype(float)@np.array([.3,.59,.11]))[...,None]/255;g=np.clip(g*.80+gr*np.array([50,96,150])*.55,0,255)
        e=d['e']&~o['skull%d'%k][1]&~o['br%d'%k][1];g[e]=(150,222,255);o['skin%d'%k]=(g.astype(np.uint8),d['m'],e)
    pickle.dump(o,open(D+'a/head.pkl','wb'));bg=np.full((1040,600,3),(10,8,28),np.uint8);s,m,e=o['skin2'];bg[m]=s[m]
    for n in('skull2','br2'):a,m=o[n];bg[m]=a[m]
    cv2.imwrite(D+'t/head.png',bg[...,::-1])
def view_():
    o=pickle.load(open(D+'t/baby_old.pkl','rb'));r=[]
    for n in('h0','n0','s'):q=o[n];a=q['im'].copy();a[~q['m']]=(150,170,220);r.append(a[280:]);print(n,[q['m'][y].nonzero()[0][[0,-1]] for y in(340,360,380,400,420)])
    cv2.imwrite(D+'t/bv.png',cv2.resize(np.concatenate(r,1),None,fx=2,fy=2,interpolation=0)[...,::-1])
def near(im,src,dst):
    from scipy.ndimage import distance_transform_edt as E
    iy,ix=E(~src,return_distances=False,return_indices=True);im[dst]=im[iy[dst],ix[dst]]
def scalp_():
    o=pickle.load(open(D+'a/head.pkl','rb'))
    for k in(1,2):
        g,m,e=o['skin%d'%k];g,m,e=g.copy(),m.copy(),e.copy();h,w=m.shape;yy,xx=np.mgrid[0:h,0:w].astype(float);r=6*k;K=cv2.getStructuringElement(2,(2*r+1,2*r+1));sk=o['skull%d'%k][1]|o['br%d'%k][1]
        # the scalp always wraps the skull
        new=(cv2.dilate(sk.astype(np.uint8),K)>0)&~m&(yy<290*k);u=m|new;u2=cv2.GaussianBlur(u.astype(np.float32),(0,0),2.2*k)>.5;u=np.where(yy<300*k,u2|sk,u);d=cv2.distanceTransform(u.astype(np.uint8),2,5)/k;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];add=(u&(yy<290*k))&(cv2.dilate(new.astype(np.uint8),K)>0);v=.28+.5*np.exp(-d/2.4)-.10*(xx/w>.72);g[add]=GP[np.clip(np.floor(v*9+b*.8),0,8).astype(int)][add]
        # tidy the back of the collar
        z=(yy>318*k)&(yy<350*k)&(xx>220*k)&(xx<262*k);K2_=cv2.getStructuringElement(2,(10*k+1,10*k+1));op=cv2.morphologyEx(u.astype(np.uint8),cv2.MORPH_OPEN,K2_)>0;src=op&~e&~(z&~op);u=np.where(z,op,u);dst=z&op&e;near(g,src,dst);e=e&~z&u;o['skin%d'%k]=(g,u,e)
    pickle.dump(o,open(D+'a/head.pkl','wb'));bg=np.full((1040,600,3),(10,48,52),np.uint8);s,m,e=o['skin2'];bg[m]=s[m]
    for n in('skull2','br2'):a,m=o[n];bg[m]=a[m]
    bg[e]=s[e];cv2.imwrite(D+'t/head.png',bg[280:760,120:,::-1])
TRM=hx('70809a a8b4c8 d0d8e4 ecf0f6 fafcff ffffff')
def baby_():
    o=pickle.load(open(D+'t/baby_old.pkl','rb'));yy,xx=np.mgrid[0:520,0:300].astype(float);b=np.tile(B8,(66,38))[:520,:300];r=np.random.default_rng(12);R=[]
    # measles: many small soft spots that run together, thicker near the hairline and cheeks
    pts=[(r.uniform(10,290),r.uniform(120,345),r.uniform(2.2,5.2)) for _ in range(300)];f=np.zeros((520,300))
    for x,y,q in pts:f=np.maximum(f,1-np.hypot((xx-x)*r.uniform(.8,1.2),(yy-y)*r.uniform(.85,1.2))/q*.62)
    f=np.clip(f+.10*vn(np.stack([xx/5,yy/5,0*xx],-1),1.,3),0,1)
    for n in('h0','h1','h2','h3','n0','o','s'):
        q=o[n];im,m=q['im'],q['m'];hand=q['hand'];sk=q['sk']&~hand
        ex=208+4*np.clip((yy-300)/52,0,1);z=(yy>298)&(yy<354)&(xx>196)&(xx<226);old=sk&z;good=sk&(xx<200);ins=z&(xx<=ex)&(xx>199)&(yy<353);im[ins&~sk&~hand]=0;src=q['sk']&(xx<206)&(xx>190)&(yy>296)&~(im.sum(-1)<90);near(im,src,ins&~hand&(~sk|(im.sum(-1)<90)|(xx>204)));m[ins]=True;out=z&(xx>ex)&(yy<353)&~hand;gr=(im[...,1]>im[...,0].astype(int)+8);m[out&~gr]=False;ed=ins&(xx>ex-1)&~hand;im[ed]=(40,14,16)
        e=np.hypot((xx-156)/57,(yy-350)/27)
        low=yy>=349;fill=low&(e<1)&(gr|(im.sum(-1)<90))&~hand;src=q['sk']&(yy>335)&(yy<368)&(xx>112)&(xx<196)&(im[...,0]>90);near(im,src,fill);m[fill]=True
        dd=(e-1)*33;band=low&(dd>=-1)&(dd<9)&~hand;an=np.arctan2(yy-350,xx-156);v=.72-.045*np.abs(dd-3.5)-.22*np.clip((xx-156)/57,0,1)+.05*np.sin(an*70);im[band]=TRM[np.clip(np.floor(v*6+(b-.5)*.8),0,5).astype(int)][band];m[band]=True;im[low&(np.abs(dd+1)<.8)&~hand]=(60,34,40);im[low&(np.abs(dd-9)<.7)&~hand]=(18,70,40)
        sh=low&(dd<-1)&(dd>-6)&~hand;k=sh&(b<.5);im[k]=(im[k]*.72).astype(np.uint8)
        q['f']=np.where(q['sk']&(q['ry']>6.02)&(q['ry']<7.66),f,0).astype(np.float32)
    for n in('p0','p1','p2'):o[n]['f']=np.zeros((520,300),np.float32)
    for n in('p0','p1','p2'):pass
    pickle.dump(o,open(D+'a/baby.pkl','wb'));L=[]
    for n in('h0','n0','s'):
        q=o[n];a=q['im'].copy();rashy(a,q,1. if n!='s' else 0);a[~q['m']]=(150,170,220);L.append(a[60:430])
    cv2.imwrite(D+'t/bv.png',cv2.resize(np.concatenate(L,1),None,fx=2,fy=2,interpolation=0)[...,::-1])
def rashy(im,q,den):
    if den<=0:return
    b=np.tile(B8,(66,38))[:520,:300];f=q['f'];a=np.clip((f-(1-.62*den))/.34,0,1);a=np.floor(a*4+(b+.5)*.9)/4*.70*min(1,den*1.4);im[:]=np.clip(im*(1-a[...,None]*np.array([.02,.52,.50]))+a[...,None]*np.array([26,2,6]),0,255).astype(np.uint8)
if __name__=='__main__':[globals()[n]() for n in sys.argv[1:]]
