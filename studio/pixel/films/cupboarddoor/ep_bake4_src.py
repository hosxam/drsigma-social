"""paint the true sections: coronal (3 zooms) and axial CT"""
import sys;sys.path.insert(0,'/home/claude/px/vid/epidural')
from bake2 import *
from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G
def noise(h,w,s,seed=0):
    g=G(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
bb=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
rmp=lambda v,p,d=.8:hx(p)[np.clip(np.floor(np.clip(v,0,.999)*len(p.split())+bb(*v.shape)*d),0,len(p.split())-1).astype(int)]
CY=835.
def radii(lab,X,Y,cy):
    """inner / outer skull radius per angle in mm"""
    out=[]
    for m in (lab>=3,lab>=2):
        th=np.radians(np.arange(720)/2);R=np.linspace(20,130,1101);s=1350/1000.;x=(R[None]*np.cos(th)[:,None]);y=cy+R[None]*np.sin(th)[:,None];ix=np.clip((x*s+lab.shape[1]/2).astype(int),0,lab.shape[1]-1);iy=np.clip((lab.shape[0]/2-(y-cy0)*s).astype(int),0,lab.shape[0]-1);k=m[iy,ix];r=np.array([R[np.flatnonzero(q)[-1]] for q in k]);r=G(r,3,mode='wrap');out.append(r)
    return out
def grid(c,s,w,h):y,x=np.mgrid[0:h,0:w];return ((x+.5-w/2)/s+c[0])*1000,(c[1]-(y+.5-h/2)/s)*1000
def shade(d,mm,X,Y):   # bevel from distance field
    gy,gx=np.gradient(G(np.minimum(d*mm,3.),.8));return (gx*.7+gy*1.0)
def paint(lab,X,Y,s,cy,rin,rout):
    h,w=lab.shape;mm=1000/s;k=1/mm;N=lambda sc,sd:noise(h,w,max(.6,sc*k),sd);f1,f2,f3=N(.5,1),N(1.6,2),N(6,3)
    th=(np.degrees(np.arctan2(Y-cy,X))%360)*2;ti=th.astype(int)%720;r=np.hypot(X,Y-cy);ri,ro=rin[ti],rout[ti]
    base=np.zeros((h,w,3),np.uint8);
    skin=lab==1
    # neck / face tissue under the skull and scalp
    dsk=E(lab>0)*mm;out=r-ro;scalp=(out>=0)&((out<7.5)|(lab>=1));dep=np.where(lab==1,dsk,7.5-out)
    fat=rmp(.52+.10*f2+.08*f1,'7a4a22 a8703a d09c56 e8c078 f6dc9e');mus=rmp(.42+.16*np.sin((X*.9+Y*2.2+3*f3))*.6+.07*f1-.006*np.clip(800-Y,0,60),'2a060c 4a0e18 701c26 94323a b44c4c');sk_=rmp(.66+.06*f1-.004*X,'5e2220 86392c aa553c c87350 de9068 eeac82')
    base[:]=mus;q=scalp&((out<6)&(Y>790));base[q]=fat[q];q=((dep<2.2))&(scalp|skin);base[q]=sk_[q];base[~(scalp|skin)]=0
    # skull: two hard tables with spongy bone between, thin at the temple
    t_=(r-ri)/np.maximum(ro-ri,1e-3);hard=(np.abs(t_-.5)>.26)|((ro-ri)<4.0);bv=.80-.10*t_+.05*f1-.0016*X;sp=.62+.05*f2-.36*(f1>.55)
    bone=(r>=ri)&(r<ro);bo=rmp(np.where(hard,bv,sp),'5a4226 8a6c40 b89a64 d8c08c ecdcb4 f8f0d6 fffbee');base[bone]=bo[bone]
    base[(np.abs(r-ro)<max(.35,mm*.6))]=(34,16,14)
    # inside: fluid space
    ins=r<ri;br=lab>=4;csf=rmp(.34+.10*f2-.002*(X)+.10*(f1>1.2),'0c0e22 151a36 20284e 2e3a68 42528a');base[ins]=csf[ins]
    # skull base (petrous bone) under the temporal lobes, with room for the brain stem
    if CORO:
        dl=E(~br)*mm;pb=ins&(dl>2.4)&(np.abs(X)>17)&(Y<812);pv=.55+.07*f2-.30*(f1>.75)+.10*np.clip(1-(dl-2.4)/3,0,1);base[pb]=rmp(pv,'5a4226 8a6c40 b89a64 d8c08c ecdcb4 f8f0d6')[pb];e=pb&(dl<2.4+max(.5,mm*1.1));base[e]=(214,170,166);e=pb&(dl>=2.4+max(.5,mm*1.1))&(dl<2.4+max(.9,mm*2));base[e]=(74,44,40)
        vb=(np.abs(X)<31-3*np.cos((Y-756)*2*np.pi/17))&(Y<758)&(r>ro);seg=np.abs((Y-756)%17-8.5)>6.9;vv=.56+.07*f2-.30*(f1>.75)-.004*X;base[vb]=rmp(vv,'5a4226 8a6c40 b89a64 d8c08c ecdcb4 f8f0d6')[vb];base[vb&seg]=rmp(.6+.06*f1,'34505a 547680 789aa2 9cbac0 bcd4d6')[vb&seg];ve_=vb&(cv2.erode(vb.astype(np.uint8),np.ones((3,3),np.uint8))==0);base[ve_]=(40,16,16)
        can=(np.abs(X)<10)&(Y<cy)&~br&(r>=ri-1);base[can]=csf[can];cord=(np.abs(X)<6.2)&(Y<768);cv=.62-.05*np.abs(X)/2-.02*X+.05*f1;base[cord]=rmp(cv,'763c48 9c5a62 be7c7e d69c98 e8bab2 f4d4ca')[cord];base[(np.abs(np.abs(X)-10)<max(.5,mm*.6))&(Y<cy-rin[540]+1)]=(214,170,166)
    # brain layer
    A=np.zeros((h,w,3),np.uint8);g=lab==4;wm=lab==5;nu=lab==6;ve=lab==7
    dg=E(br&~ve)*mm;dw=E(~(wm|nu))*mm;bev=shade(E(br&~ve),mm,X,Y);
    A[g]=rmp(.50+.05*f1+.16*bev+.10*np.clip(1-np.abs(dw-1.5)/1.5,0,1)*0+.05*f2-.0010*X,'5e2a38 8a4852 b06a6e cc8c8a e2aca4 f2cabe')[g]
    fib=np.sin((X*1.1+f3*3)*1.0+Y*.7);A[wm]=rmp(.72+.05*f1+.05*fib+.03*f2-.0008*X,'b8807c d8aca2 ecccc0 f8e4d8 fff4ea ffffff',.7)[wm]
    A[nu]=rmp(.50+.06*f1+.05*f2+.06*np.sin(X*1.4+f3),'6a3438 965656 ba7c72 d4a08e e8c2ac')[nu];A[ve]=rmp(.45+.10*f2-.01*X,'060a1c 0e1732 1a2850 284070 40609c')[ve]
    ed=np.zeros((h,w),bool);cl_=np.where(ve,1,np.where(br,2,0))
    for d_ in((0,1),(1,0)):ed|=(np.roll(cl_,d_,(0,1))!=cl_)&(br|ve)
    A[ed&br]=(66,22,34);e2=np.zeros((h,w),bool)
    for d_ in((0,1),(1,0)):e2|=(np.roll(g,d_,(0,1))!=g)&(wm|nu)
    A[e2&~ed]=(196,138,130)
    R=np.random.default_rng(4);v=(f1>2.75)&(g|wm);A[v]=(176,70,74)
    return base,A,br,(pb if CORO else br*0>0)
if __name__=='__main__':
    OUT={}
    CORO=True;cy0=800.;L0,_=section(2,-.004,(0,.80),1350,300,520);X,Y=grid((0,.80),1350,300,520);ri,ro=radii(L0,X,Y,CY);TH=np.arange(720)/2
    for c_ in(176,4):ro=ro-3.0*np.exp(-(((TH-c_+180)%360-180)/20)**2)
    # widen the floor so the skull base hugs the temporal lobes
    for n,c,s in(('cor',(0,.80),1350),('big',(0,.812),1560),('temple',(-.047,.838),3400),('uncus',(-.020,.806),3400)):
        lab=L0 if n=='cor' else section(2,-.004,c,s,300,520)[0];X,Y=grid(c,s,300,520);b,a,m,pb=paint(lab,X,Y,s,CY,ri,ro);OUT[n]=dict(pb=pb,base=b,brain=a,m=m,c=c,s=s,cy=CY,rin=ri,rout=ro,lab=lab);print(n,flush=True)
    CORO=False;c=(0,-.003);cy0=c[1]*1000;cyA=-3.;L0,_=section(1,.843,c,1350,300,520);X,Y=grid(c,1350,300,520);ri,ro=radii(L0,X,Y,cyA);OUT['ax']=dict(lab=L0,c=c,s=1350,cy=cyA,rin=ri,rout=ro)
    pickle.dump(OUT,open(L+'sections.pkl','wb'))
