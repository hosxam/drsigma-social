"""a small airway in 3D, front wedge cut away: ray-marched distance field, own colours"""
import sys;sys.path.insert(0,'/home/claude/px/vid/tiredchest')
import numpy as np,cv2,pickle,time
from rend import vn,ss,hx,B8
OUT='/home/claude/px/vid/tiredchest/a/'
P_=np.radians(17);YT=172.;BY=np.array([-52,-14,24,62,100,138.])
A0,AW=np.radians(-9),np.radians(50)
SAC=np.array([(0,-98,-6,54),(0,-126,0,42),(-52,-140,-6,38),(52,-138,-8,39),(-27,-186,2,37),(30,-187,-2,36),(0,-150,-34,44),(-60,-92,-18,27),(60,-90,-20,27)],float)
PAL=dict(sac=hx('1c0a2c 3a1648 5e2862 8a4278 b4668c d6929e f0c0b8 ffe6da'),mus=hx('2a0408 560a10 8a1218 b8241e dc4628 f2703a fca064 ffd8a4'),out=hx('3a1420 6c2c38 a05254 cc8074 e8ac98 f8d4c0 fff0e2'),epi=hx('4a1030 7c2048 b03c62 dc6c84 f49ca4 ffc8c4 ffeee6'),raw=hx('30040c 560a14 84141c ac2c2a cc5240 e8886a'),sub=hx('5a1c26 8e3a40 c0645c e0907e f4baa2 ffe0cc'),mucus=hx('2c2a08 54500e 80781a aca22c d0c64a e8e07c f8f4b8 ffffff'))
def shape(s,w,seed=0):
    def f(y,th):
        g=ss_(y,-62,-30)*(1-.75*ss_(y,120,172));B=np.zeros_like(y)
        for b in BY:B=np.maximum(B,np.exp(-((y-b)/14.)**4))
        k=1-s*(.50*g+.10*B*g);ro=74*k;ri=52*k*(1-s*.36*g)
        ri=ri*(1+s*g*(.16*np.sin(7*th+.6*np.sin(y*.03))));ri=ri-w*(17+4.5*np.sin(y*.071+1.3*np.sin(th*2))+3.*np.sin(th*3+y*.05+1))
        ro=ro+w*3
        return ro+B*(11+5*s*g),np.maximum(ri,3.),B
    return f
def smn(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
ss_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def sph(x,y,z,a,off):
    d=None
    for cx,cy,cz,r in SAC:
        f=1+.13*a;q=np.sqrt((x-cx*f)**2+(y-(-105+(cy+105)*f))**2+(z-cz)**2)-(r*(1+.11*a)+off);d=q if d is None else smn(d,q,6.)
    return d
def march(s,w,p,scale=1.,W=300,H=520,cy=250,peel=0.,gap=1.,seed=3,a_=0.):
    F=shape(s,w);X,Y=np.meshgrid((np.arange(W)+.5-W/2)/scale,(cy-(np.arange(H)+.5))/scale);cp,sp=np.cos(P_),np.sin(P_)
    # orthographic, camera looks down by P_
    D=np.array([0,-sp,-cp]);U=np.array([0,cp,-sp]);n=X.size;O=np.stack([X.ravel(),Y.ravel()*U[1],Y.ravel()*U[2]],1)-D*150
    def sd(q,part=False):
        x,y,z=q[:,0],q[:,1],q[:,2];r=np.hypot(x,z)+1e-6;th=np.arctan2(x,z);ro,ri,B=F(y,th);a=(th-A0+np.pi)%(2*np.pi)-np.pi
        sw_=ss_(y,-62,-92);to=np.maximum(r-ro,-y-86);ti=np.maximum(r-ri,-y-92);so=sph(x,y,z,a_,5.);si=sph(x,y,z,a_,0.);out=smn(to,so,10.);inn=smn(ti,si,11.);sh=np.maximum(out,-inn);cw=r*np.sin(np.clip(AW-np.abs(a),-1.5,1.5));cut=cw*(1-sw_)+(z-9)*sw_;d=np.maximum(np.maximum(sh,cut),y-YT)
        if p>0:
            n1=np.sin(x*.14+1.7*np.sin(y*.05))*np.sin(y*.115+1.4*np.sin(x*.07))+.6*np.sin(y*.23+x*.05+np.sin(x*.19+1))*np.sin(x*.21+z*.1);ln=66*p**.7;e=np.clip(1-(np.abs(y-34+5*np.sin(th*2))/ln)**4,-.6,1);rp=(ri+2.5)*np.minimum(1.02,.25+.85*p)*np.sign(e)*np.abs(e)**.5
            hx_,hz_=x+ (ri-7)*.92,z-6;pl=(r-rp)-3.2*n1
            pl=np.maximum(pl,(8.5*gap-np.hypot(hx_,hz_*.8)))   # the slit the air still finds, on the left
        else:pl=np.full(len(x),1e3)
        if part:return d,pl,r,th,ro,ri,B,sh,cut,y,out,inn,sw_
        return np.minimum(d,pl)
    t=np.zeros(n);alive=np.arange(n);hit=np.zeros(n,bool)
    for i in range(110):
        d=sd(O[alive]+D*t[alive,None]);h=d<.35;hit[alive[h]]=True;t[alive]+=np.where(h,0,d*.62);k=~h&(t[alive]<330);alive=alive[k]
        if not len(alive):break
    I=np.flatnonzero(hit);q=O[I]+D*t[I,None];e=.8
    N=np.stack([sd(q+np.eye(3)[j]*e)-sd(q-np.eye(3)[j]*e) for j in range(3)],1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    ao=np.zeros(len(I))
    for j,h in enumerate((3,8,16,28)):ao+=np.clip((h-sd(q+N*h))/h,0,1)*(.36,.28,.22,.18)[j]
    ao=1-ao
    L=np.array([-.52,.62,.60]);L/=np.linalg.norm(L);sdw=np.ones(len(I))
    for h in(6,13,24,40,62):sdw=np.minimum(sdw,np.clip(sd(q+N*1.5+L*h)/h*5+.5,0,1))
    V=-D;Hh=L+V;Hh/=np.linalg.norm(Hh);d,pl,r,th,ro,ri,B,sh,cut,y,out,inn,sw_=sd(q,True);f=np.clip((r-ri)/(ro-ri),0,1);x,z=q[:,0],q[:,2]
    face=np.where(pl<d,4,np.where(y>YT-1.2,3,np.where(cut>sh-.3,2,np.where(-inn>out,1,0))))
    ht=np.zeros(len(I));sg=np.where(th>0,1,-1);im=np.zeros((len(I),3));pal=np.full(len(I),0,object)
    n1=vn(q,.05,1);n2=vn(q,.22,2);n3=vn(q,.7,4)
    df=np.clip(N@L,0,1);sp_=np.clip(N@Hh,0,1);v=.10+.52*df*(.35+.65*sdw)*(.4+.6*ao)+.22*ao;gl=np.zeros(len(I))
    Mk=np.zeros(len(I),int)  # 0 mus 1 out 2 epi 3 raw 4 sub 5 mucus
    k=face==0;fb=np.sin(y*1.25+2.2*vn(np.stack([th*2.4,y*.03,0*y],1),1.,7));Mk[k]=np.where(B[k]>.42,0,1);v=np.where(k,v+np.where(B>.42,.10*fb+.06*n2,.05*n2+.03*n3),v);v=np.where(k&(np.abs(B-.42)<.10),v-.22,v);gl[k]=.30
    # inner lining: rows of cells
    cu=th*np.maximum(ri,18)/7.6;row=np.floor(y/7.);cu=cu+.5*(row%2);cx=np.abs(cu%1-.5)*2;cyy=np.abs((y/7.)%1-.5)*2;cell=np.maximum(cx,cyy);nu=np.hypot((cu%1-.5)*1.1,((y/7.)%1-.5))
    k=face==1;Mk[k]=2;v=np.where(k,v*1.02+.08*(1-cell)-.16*(cell>.80)+.03*n3+.10*np.exp(-((z+30)/50)**2),v);v=np.where(k&(nu<.16),v-.16,v);gl[k]=.22
    pk=vn(np.stack([th*3.,y*.055,0*y],1),1.,seed)*.5+.5+.18*n2;rw=k&(peel>0)&(pk<peel*1.35);Mk[rw]=3;v=np.where(rw,.12+.62*v+.08*n2-.10*(np.abs(pk-peel*1.35)<.045),v)
    # cut face: layers
    k=(face==2)|(face==3);co=(y if 1 else 0)/6.4;co=np.where(face==3,th*np.maximum(ri,14)/6.4,co);ew=np.minimum(.30,9./np.maximum(ro-ri,1));e_=k&(f<ew);ep=e_.copy();Mk[k]=4;v=np.where(k,.50+.14*ao+.07*n2+.06*n3+.06*df,v)
    bub=k&~e_&(w>.05)&(n2+.6*n1>.62-.2*w);v=np.where(bub,v+.20*w,v)      # swollen, watery wall
    Mk[ep]=2;v=np.where(ep,.66-.26*(np.abs(co%1-.5)>.40)-.12*(f>ew*.88)+.04*n3,v);v=np.where(ep&(np.hypot((co%1-.5)*1.3,(f/ew-.62)*1.6)<.27),.16,v)
    die=ep&(peel>0)&(pk<peel*1.35);Mk[die]=3;v=np.where(die,.55+.2*n2,v)
    b_=k&(f>.70)&(B>.42);Mk[b_]=0;v=np.where(b_,.58+.12*np.sin(r*1.7+n2*3)*np.sin(np.where(face==3,th*40,y)*1.5)+.12*ao-.25*((f<.745)|(np.abs(B-.42)<.12)),v)
    v=np.where(k&~b_&(f>.92),v-.2,v)
    sk=(sw_>.5)&(face!=4)&(face!=2);net=np.abs(vn(q,.085,9));v=np.where(sk&(face==1),.10+.60*df*(.4+.6*sdw)+.30*ao+.05*n2-.0*(net<.1),v);v=np.where(sk&(face==0),.12+.5*df+.2*ao,v);Mk[sk]=6;cp=sk&(net<.085)&(face==1);Mk[cp]=0;v=np.where(cp,v*.9,v);gl[sk]=.25
    k=(sw_>.5)&(face==2);Mk[k]=2;v=np.where(k,.72+.1*n3,v)
    k=face==4;Mk[k]=5;v=np.where(k,.10+.50*df*(.5+.5*sdw)+.26*ao+.05*n2+.10*np.clip(1-N@V,0,1),v);gl[k]=.75
    v=v+gl*sp_**38*sdw+.08*gl*sp_**8;v=v*(.80+.20*np.clip((y+260)/200,0,1))
    PL=[PAL[c] for c in('mus','out','epi','raw','sub','mucus','sac')];yy,xx=np.divmod(I,W);b=np.tile(B8,(66,38))[yy%8,xx%8]
    for i,p_ in enumerate(PL):
        k=Mk==i;im[k]=p_[np.clip(np.floor(np.clip(v[k],0,.999)*len(p_)+b[k]*.8),0,len(p_)-1).astype(int)]
    A=np.zeros((H*W,3),np.uint8);A[I]=im;m=np.zeros(H*W,bool);m[I]=True;dz=np.full(H*W,-999.);dz[I]=-(t[I]-150);fc=np.full(H*W,-1,np.int8);fc[I]=face
    A,m,dz,fc=A.reshape(H,W,3),m.reshape(H,W),dz.reshape(H,W),fc.reshape(H,W);e=np.zeros((H,W),bool)
    for a,b in((0,1),(1,0),(0,-1),(-1,0)):
        Z=np.roll(dz,(a,b),(0,1));e|=m&(Z-dz>9)
        e|=m&(np.roll(fc,(a,b),(0,1))!=fc)&(fc==4)&(np.abs(Z-dz)>2)
    A[e]=(28,4,14);o=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;A[o]=(20,4,12)
    return dict(im=A,m=m|o,z=dz.astype(np.float16),f=fc)
def fr(s,w,p,a=0.,gap=1.):
    r=march(s,w,p,scale=1.17,cy=226,a_=a,gap=gap);f=r['f'];y=(226-(np.arange(520)+.5))/1.17;ro,ri,_=shape(s,w)(y,np.zeros(520));return dict(im=r['im'],m=r['m'],air=np.isin(f,(1,)),mu=f==4,ri=ri*1.17)
if __name__=='__main__':
    t=time.time()
    if len(sys.argv)>1:
        R=[fr(0,0,0),fr(0,.55,0),fr(.62,.55,0),fr(.62,.55,.95,1.)]
    else:
        L=np.linspace;o=dict(sw=[fr(0,.55*k,0) for k in L(0,1,6)],sq=[fr(.62*k,.55,0) for k in L(0,1,7)][1:],mu=[fr(.62,.55,p,.3*p) for p in(.04,.12,.25,.45,.7,.95)],tr=[fr(.62,.55,.95,a) for a in(.45,.6,.8,1.)],op=[fr(.62*(1-k),.55-.4*k,.95*(1-k)**1.3+.03,1-k,1+1.5*k) for k in L(.15,1,7)])
        pickle.dump(o,open(OUT+'airw.pkl','wb'));R=[o['sw'][0],o['sw'][5],o['sq'][5],o['mu'][2],o['mu'][5],o['tr'][3],o['op'][6]]
    print(time.time()-t);cv2.imwrite(OUT+'../ref/air.png',np.concatenate([np.where(r['m'][...,None],r['im'],np.array([14,40,56],np.uint8)) for r in R],1)[...,::-1])
