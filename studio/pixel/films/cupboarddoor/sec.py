"""live section: an older brain that has shrunk a little, veins across the gap, old blood in a skin, washed out again"""
from kit import *
A_='/home/claude/px/vid/cupboarddoor/a/';D_=pickle.load(open(A_+'sec.pkl','rb'))
BL=hx('12060a 200a0c 34100f 4c1a14 66281a 82391f 9a4c28')           # old blood: brown black
FR=hx('3a060c 6a0e16 9a1a20 c23028 e2553e')                        # a fresh drop, still dark
MB=hx('4e2030 84424a b46c66 dc9c88 f4cdb4 fff0e0')                 # the skin round it
VN=hx('0e1040 1c2470 3046a6 5a78d2 9cb4f2 dce8ff')
THC,HW=145.,54.
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def prof(th,hw=HW,thc=THC):
    u=np.abs((np.asarray(th,float)-thc+180)%360-180)/hw;return np.clip(1-u**2.4,0,1)**.46
def bgS(w=W,h=H):
    v=.24+.10*noise(H,W,26,3)+.05*noise(H,W,7,8)+.30*np.exp(-(((X_-150)**2+(Y_-230)**2)/(2*150.**2)));return ramp(np.clip(v,0,.99),hx('06120e 0b1f18 123026 1b4437 285c4b 3a7662'),.9)
BGS=bgS()
class Sec:
    def __init__(s,n):
        d=D_[n];s.d=d;s.s=d['s'];y,x=np.mgrid[0:H,0:W];s.X=((x+.5-W/2)/s.s+d['c'][0])*1000;s.Y=(d['c'][1]-(y+.5-H/2)/s.s)*1000;s.cy=d['cy'];s.mm=s.s/1000
        s.th=np.degrees(np.arctan2(s.Y-s.cy,s.X))%360;s.r=np.hypot(s.X,s.Y-s.cy)+1e-6;tt=np.arange(721)/2;s.ri=np.interp(s.th,tt,np.r_[d['rin'],d['rin'][0]]);s.ro=np.interp(s.th,tt,np.r_[d['rout'],d['rout'][0]]);s.rho=s.ri-s.r;s.ux=s.X/s.r;s.uy=(s.Y-s.cy)/s.r
        s.n=noise(H,W,max(.8,1.0*s.mm),5);s.n2=noise(H,W,max(1.6,3.2*s.mm),6);s.b=np.tile(B8,(66,38))[:H,:W];s.C={};s.base=d['base'].copy();k=(s.base.sum(-1)==0);s.base[k]=BGS[k];s.zone=sm((s.uy+.10)/.35);s.p=prof(s.th);s.ax=s.d['lab'] if n=='ax' else None
    def px(s,x,y):return ((np.asarray(x)/1000-s.d['c'][0])*s.s+150,260-(np.asarray(y)/1000-s.d['c'][1])*s.s)
    def at(s,th,dep=0.,r='rin'):
        q=np.interp(np.asarray(th,float)%360,np.arange(721)/2,np.r_[s.d[r],s.d[r][0]])-dep;a=np.radians(th);return s.px(q*np.cos(a),s.cy+q*np.sin(a))
    def gap(s,th,a,pr=0.):
        th=np.asarray(th,float);uy=np.sin(np.radians(th));z=sm((uy+.10)/.35);side=sm((np.cos(np.radians(th))+.2)/.4);return a*z*(1-.80*pr*side)
    def surf(s,th,a,D):pr=max(0.,(D-a)/8.);return np.maximum(s.gap(th,a,min(1,pr)),D*prof(th)+.5*(prof(th)>0)*(D>.3))
    def render(s,a,D,t=0.,skin=0.,fluid=0.):
        """a gap mm, D blood depth mm, skin 0..1 of the membrane drawn, fluid 0..1 how much of the pool is rinse water"""
        k=(round(a*4)/4,round(D*5)/5)
        if k not in s.C:
            a0,D0=k;pr=max(0.,(D0-a0)/8.);d=np.where(s.p>0,D0*s.p,0);S_=np.maximum(s.gap(s.th,a0,min(1,pr)),d+.5*(d>.3));L=70.;rho=s.rho;src=np.where(rho<L,L*(rho-S_)/np.maximum(L-S_,1),rho);push=src-rho
            M_=8.2*min(1,pr)*sm(rho/34.)*sm((s.Y-752)/45.);sx=s.X-s.ux*push-M_;sy=s.Y-s.uy*push
            # the outer 1.6 mm of the atlas gap is already there: brain starts a little inside
            mx=((sx/1000-s.d['c'][0])*s.s+150-.5).astype(np.float32);my=(260-(sy/1000-s.d['c'][1])*s.s-.5).astype(np.float32)
            b=cv2.remap(s.d['brain'],mx,my,0);m=(cv2.remap(s.d['m'].astype(np.uint8),mx,my,0)>0)&(rho>d)&~s.d['pb'];im=s.base.copy();im[m]=b[m]
            e=max(.45,.62/s.mm);w_=max(.8,1.2/s.mm);kk=(rho>=0)&(~s.d['pb'])&((np.abs(s.X)>12)|(s.Y>s.cy))
            bb_=kk&(rho<w_);v=(s.uy*.35-s.ux*.45)+.55;im[bb_]=hx('8a6470 c49a9a ecd0c4 fff0e4')[np.clip((v*3+s.b*.8),0,3).astype(int)][bb_];im[kk&(rho>=w_)&(rho<w_+e)]=(38,18,34)
            # thin shine on the edge of the brain
            ed=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8))>0);im[ed]=(70,26,42);clot=(rho>w_)&(rho<d)&(d>w_+.2)
            I=np.nonzero(clot);q=np.clip((rho[I]-w_)/np.maximum(d[I]-w_,.1),0,1)
            if len(s.C)>70:s.C.pop(next(iter(s.C)))
            s.C[k]=(im,I,q,d,w_)
        im,I,q,d,w_=s.C[k];im=im.copy()
        if len(I[0]):
            w=.36+.10*s.n[I]+.10*s.n2[I]-.20*np.clip((q-.75)/.25,0,1)+.16*np.clip(1-q*3,0,1)+.07*np.sin(s.n2[I]*2.4+t*1.7+q*4)+.04*np.sin(s.th[I]*.5+t);o=BL[np.clip(np.floor(np.clip(w,0,.999)*7+s.b[I]*.9),0,6).astype(int)]
            if fluid>0:
                wv=.55+.12*s.n2[I]+.12*np.sin(s.th[I]*.4-t*5+q*5);z=hx('0a4458 126478 2a8c9a 66bcc0 b4e6e0')[np.clip(np.floor(np.clip(wv,0,.99)*5+s.b[I]*.9),0,4).astype(int)];u=(s.b[I]+.5+.14*s.n2[I])<fluid;o[u]=z[u]
            im[I]=o
        if skin>0 and k[1]>1.5:s.skin(im,k[1],skin,t)
        return im
    def skin(s,im,D,k,t):
        """membrane all the way round the pool; grows from both tips"""
        A=np.linspace(THC-HW+.7,THC+HW-.7,150);d=D*prof(A);w=max(2,int(round(.72*s.mm)));o=np.full(len(A),max(.8,1.2/s.mm)+.55);n=len(A);j=max(2,int(n*k))
        for dep in(o,d-.1):
            x,y=s.at(A,np.maximum(dep,o));P=np.round(np.c_[x,y]).astype(np.int32)
            P=P[:j]
            for th_,c in((w+3,MB[0]),(w+1,MB[2]),(max(1,w-1),MB[4])):cv2.polylines(im,[P],False,tuple(map(int,c)),th_)
            if w>3:cv2.polylines(im,[P-[1,1]],False,tuple(map(int,MB[5])),1)
        if k<1 and s.mm>2:
            x,y=P[-1];cv2.circle(im,(int(x),int(y)),4+int(2*math.sin(t*20)),(255,240,214),-1)
    def veins(s,im,t,a,D,th=(98,109,121,133,146),tw=0.,torn=None,side=True,al=1.):
        """bridging veins: brain surface to the inside of the skull, pulled tight"""
        out=[];w=max(1,int(round(1.15*s.mm)))
        for i,h in enumerate(list(th)+([180-q for q in th[:4]] if side else [])):
            g=float(s.surf(h,a,D));sg=1 if h<90 else -1;A0=h;A1=h+sg*(-2.0-.55*g)*1.;sg_=1
            x1,y1=s.at(h+(3. if h>90 else -3.),g+1.6);x0,y0=s.at(h-(3.6 if h>90 else -3.6),.4);n=14;u=np.linspace(0,1,n);nx,ny=-(y1-y0),(x1-x0);l=math.hypot(nx,ny)+1e-6;am=(tw*math.sin(t*46+i*2)+.18*math.sin(t*2.2+i))*s.mm;o=np.sin(math.pi*u)*am;P=np.c_[x0+(x1-x0)*u+nx/l*o,y0+(y1-y0)*u+ny/l*o]
            segs=[P]
            if torn is not None and i==torn:segs=[P[:6]+np.c_[np.zeros(6),np.zeros(6)],P[9:]]
            for q in segs:
                Q=np.round(q).astype(np.int32)
                cv2.polylines(im,[Q],False,(10,8,34),w+2);cv2.polylines(im,[Q],False,tuple(map(int,VN[2])),w)
                if w>2:cv2.polylines(im,[Q-[max(1,w//4)]*2],False,tuple(map(int,VN[4])),max(1,w//3))
            if w>4:
                for (x,y) in(P[0],P[-1]):cv2.circle(im,(int(x),int(y)),w//2+2,(10,8,34),-1);cv2.circle(im,(int(x),int(y)),w//2+1,tuple(map(int,VN[1])),-1)
            out.append(P)
        return out
    def twigs(s,im,t,D,k,th0=108.,th1=172.,n=11,ooze=1.):
        """new vessels on the OUTER side of the skin, thin and leaky"""
        r=np.random.default_rng(12);o=max(.8,1.2/s.mm)+.7
        for i in range(n):
            q=cl(k*1.7-.7*r.uniform());h=lp(th0,th1,(i+.5)/n)+r.uniform(-1.4,1.4);dm=D*float(prof(h));L=max(.4,min(dm*.62,5.2,dm-o-1.7))*r.uniform(.7,1.);
            if q<=0:continue
            for br in range(3):
                sg=(-1,0,1)[br];m=7;u=np.linspace(0,q,m);jj=r.normal(0,.35,m)*np.linspace(0,1,m);x,y=s.at(h+sg*u*u*1.9+jj*.35+(0 if br==1 else sg*.3),o+L*u*(1 if br==1 else .78));P=np.round(np.c_[x,y]).astype(np.int32);w=max(1,int(.34*s.mm))
                cv2.polylines(im,[P],False,(44,6,12),w+2);cv2.polylines(im,[P],False,(214,52,48),w)
                if w>1:cv2.polylines(im,[P-[1,1]],False,(255,150,124),1)
                if q>.95 and ooze>0:
                    f=(t*.55+r.uniform())%1;x0,y0=P[-1];hh=h+sg*q*q*1.9+f*2.6;x1,y1=s.at(hh,min(o+L+.5*f,D*float(prof(hh))-1.5));R_=max(1,int(round(.42*s.mm*min(1,f*3)*(1-f*.4))));cv2.circle(im,(int(x1),int(y1)),R_+1,(40,6,10),-1);cv2.circle(im,(int(x1),int(y1)),R_,tuple(map(int,FR[3])),-1)
                    if R_>1:im[int(y1)-1,int(x1)-1]=(255,190,160)
def drip(s,im,P,t,D,g):
    """one slow dark drop after another from the torn vein; never a jet"""
    x0,y0=P[5]
    for i in range(3):
        f=(t*.62+i/3)%1;R_=max(1,int(round(s.mm*.62*min(1,f*4))));x=x0-f*f*3.4*s.mm;y=y0+(max(0,f-.22)/.78)**1.6*4.6*s.mm;cv2.circle(im,(int(x),int(y)),R_+1,(34,4,10),-1);cv2.circle(im,(int(x),int(y)),R_,tuple(map(int,FR[2])),-1)
        if R_>1:cv2.circle(im,(int(x)-max(1,R_//3),int(y)-max(1,R_//3)),max(1,R_//4),(246,150,124),-1)
if __name__=='__main__':
    import time;o=[]
    F_,M_,N_=Sec('full'),Sec('mid'),Sec('near')
    a=F_.render(0,0);o.append(a);a=F_.render(7,0);F_.veins(a,.3,7,0);o.append(a);a=F_.render(7,13,.3,1);o.append(a)
    a=M_.render(7,0);M_.veins(a,.3,7,0);o.append(a);a=M_.render(7,5,.3,1.);M_.twigs(a,.3,5,1);o.append(a)
    a=N_.render(7,0);v=N_.veins(a,.3,7,0,torn=1);drip(N_,a,v[1],.6,0,7);o.append(a);a=N_.render(7,5.4,.3,.7);N_.twigs(a,.3,5.4,1);o.append(a)
    a=M_.render(7,13,.3,1);o.append(a)
    t0=time.time();N_.render(7,5.4,.5,1);print(time.time()-t0)
    cv2.imwrite('/home/claude/px/vid/cupboarddoor/t/s2.png',np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)],0)[...,::-1])
