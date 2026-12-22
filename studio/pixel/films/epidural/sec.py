"""live section: lens-shaped clot, brain pushed over, nerve, CT look"""
from people import *
D_=ld('sections')
BLP=hx('24030a 4a0812 78101c a81a26 cc2c30 e64c42 f88062');CTc=np.array([232,236,238])
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
class Sec:
    def __init__(s,n,thc=176.,ct=False):
        d=D_[n];s.d=d;s.s=d['s'];h,w=520,300;y,x=np.mgrid[0:h,0:w];s.X=((x+.5-w/2)/s.s+d['c'][0])*1000;s.Y=(d['c'][1]-(y+.5-h/2)/s.s)*1000;s.cy=d['cy'];s.mm=s.s/1000
        s.th=np.degrees(np.arctan2(s.Y-s.cy,s.X))%360;s.r=np.hypot(s.X,s.Y-s.cy)+1e-6;s.ri=np.interp(s.th,np.arange(721)/2,np.r_[d['rin'],d['rin'][0]]);s.ro=np.interp(s.th,np.arange(721)/2,np.r_[d['rout'],d['rout'][0]]);s.thc=thc
        s.dt=(s.th-thc+180)%360-180;s.ux=s.X/s.r;s.uy=(s.Y-s.cy)/s.r;s.n=noise(h,w,max(.8,1.1*s.mm),5);s.n2=noise(h,w,max(1.6,3.2*s.mm),6);s.b=np.tile(B8,(66,38))[:h,:w];s.ct=ct
        if ct:s.paintct()
        s.C={}
    def px(s,x,y):return ((x/1000-s.d['c'][0])*s.s+150,260-(y/1000-s.d['c'][1])*s.s)
    def rad(s,th,dep=0.,r='rin'):
        q=np.interp(np.asarray(th)%360,np.arange(721)/2,np.r_[s.d[r],s.d[r][0]])-dep;a=np.radians(th);return s.px(q*np.cos(a),s.cy+q*np.sin(a))
    def paintct(s):
        l=s.d['lab'];f=noise(520,300,.6,9);g=np.where(l==4,.47,np.where(l==5,.36,np.where(l==6,.45,np.where(l==7,.10,.16))))
        rg=lambda v:hx('06080c 12161c 20262e 303842 444e5a 5a6674 748290 92a0ac b2bec8 d2dce2 eef4f6 ffffff')[np.clip(np.floor(np.clip(v,0,.999)*12+s.b*.8),0,11).astype(int)]
        s.rg=rg;v=np.full(l.shape,.16);v=np.where(s.r>=s.ro,np.where(s.r<s.ro+2.2,.30,np.where(s.r<s.ro+6.5,.13,np.where(s.r<s.ro+8,.34,0))),v);v=np.where((s.r>=s.ri)&(s.r<s.ro),.97-.09*(np.abs((s.r-s.ri)/(s.ro-s.ri)-.5)<.2),v);s.d['base']=rg(np.where(s.r<s.ro+8,v+.022*f,.0));s.d['brain']=rg(g+.035*f+.02*noise(520,300,2,3));s.d['m']=l>=4;s.d['pb']=l>200
    def dep(s,D):
        """biconvex lens: inner face is a circle arc through both tips"""
        if D<.3:return s.dt*0.,s.dt*0.
        R0=70.;m=R0-D;hw=math.acos(1-.40*D/R0);C=(R0*R0-m*m)/(2*(R0*math.cos(hw)-m));a=np.radians(np.clip(np.abs(s.dt),0,60));k=(C-m)**2-(C*np.sin(a))**2
        r=C*np.cos(a)-np.sqrt(np.maximum(k,0));d=np.where((k>0)&(np.abs(s.dt)<math.degrees(hw)),np.clip(R0-r,0,D),0);return d,D*.80*np.exp(-(s.dt/(math.degrees(hw)*1.25))**2)
    def render(s,D,unc=0.,t=0.,fresh=1.,dura=True,hole=0.,sq=None):
        """D clot depth mm, unc uncal push 0..1, hole = half-width (deg) of the surgical window"""
        k=(round(D*4)/4,round(unc*20)/20);
        if k not in s.C:
            D0,u0=k;d,dw=s.dep(D0);rho=s.ri-s.r;L=118.
            f=np.clip(rho/45,0,1);de=d*(1-f)+dw*f;src=np.where(rho<L,L*(rho-de)/np.maximum(L-de,1),rho);push=src-rho   # negative = came from nearer the skull
            sx=s.X-s.ux*push;sy=s.Y-s.uy*push
            for cx,cy,sg,dx,dy in((-27,806,11,6.5,-4.5),(0,800,17,3.5,-1.5)):
                g=np.exp(-((s.X-cx-dx*u0*.5)**2+(s.Y-cy-dy*u0*.5)**2)/(2*sg*sg))*u0
                if not s.ct:sx-=dx*g;sy-=dy*g
            mx=((sx/1000-s.d['c'][0])*s.s+150-.5).astype(np.float32);my=(260-(sy/1000-s.d['c'][1])*s.s-.5).astype(np.float32)
            b=cv2.remap(s.d['brain'],mx,my,0);m=(cv2.remap(s.d['m'].astype(np.uint8),mx,my,0)>0)&(s.r<s.ri-d)&~s.d['pb'];im=s.d['base'].copy();im[m]=b[m];clot=(rho>0)&(rho<d)&(d>.25)
            e=max(.5,.62/s.mm)
            if not s.ct and dura:
                w_=max(.75,1.15/s.mm);kk=(s.r<s.ri)&(~s.d['pb'])&((np.abs(s.X)>12)|(s.Y>s.cy));bb=kk&(np.abs(rho-d-w_*.5)<w_*.5);vv=(s.uy*.35-s.ux*.45)+.5;im[bb]=hx('b07a80 d8a8a8 f0ccc6 ffe8e0')[np.clip((vv*3+s.b*.8),0,3).astype(int)][bb]
                im[kk&(np.abs(rho-d-w_-e*.5)<e*.5)]=(58,16,30)
            I=np.nonzero(clot);q=np.clip(rho[I]/np.maximum(d[I],.1),0,1);v=.46+.10*s.n[I]+.26*(1-q)*(np.abs(s.dt[I])<30)-.22*np.clip((q-.8)/.2,0,1)+.06*(s.uy[I]>0);rim=rho[I]<e*1.3
            if len(s.C)>90:s.C.pop(next(iter(s.C)))
            s.C[k]=(im,I,q,v,rim)
        im,I,q,v,rim=s.C[k];im=im.copy()
        if len(I[0]):
            if s.ct:im[I]=hx('7a8692 98a6b2 b6c4ce ccd8de dfe8ec')[np.clip(np.floor(np.clip(.60+.10*s.n[I]+.12*s.n2[I],0,.999)*5+s.b[I]*.8),0,4).astype(int)]
            else:
                w=v+.10*np.sin(s.n2[I]*2.2+t*2.4+q*3);o=BLP[np.clip(np.floor(np.clip(w,0,.999)*7+s.b[I]*.9),0,6).astype(int)];o[rim]=(48,4,12);im[I]=o
        return im
    def artery(s,im,t,torn=True,tear=176.,k=1.):
        """middle meningeal artery in its groove on the inner face of the skull"""
        p=(t*1.25)%1;b=.5+.5*max(0,1-abs(p-.12)/.12);a0,a1=212.,tear+(1.5 if torn else -32);A=np.linspace(a0,a1,60);x,y=s.rad(A,1.0);P=np.round(np.stack([x,y],1)).astype(np.int32);w=max(2,int(round((2.3+.5*b)*s.mm)))
        cv2.polylines(im,[P],False,(40,4,10),w+2);cv2.polylines(im,[P],False,(178,24,34),w);
        if w>3:cv2.polylines(im,[P-[max(1,w//5),max(1,w//5)]],False,(240,92,80),max(1,w//3));cv2.polylines(im,[P-[max(1,w//4),max(1,w//4)]],False,(255,176,150),1)
        else:cv2.polylines(im,[P-[1,0]],False,(244,110,92),1)
        if torn:
            A=np.linspace(tear-2.5,tear-34,50);x,y=s.rad(A,1.);P=np.round(np.stack([x,y],1)).astype(np.int32);w2=max(1,w-1);cv2.polylines(im,[P],False,(40,4,10),w2+2);cv2.polylines(im,[P],False,(132,30,40),w2)
        return b
    def crack(s,im,th=176.,k=1.):
        r=np.random.default_rng(3);n=9;x0,y0=s.rad(th,0,'rout');x1,y1=s.rad(th+1,0);u=np.linspace(0,1,n);j=r.normal(0,1,n)*.75*s.mm;P=np.round(np.stack([lp(x0,x1,u),lp(y0,y1,u)+j],1)).astype(np.int32)[:max(2,int(n*k))];cv2.polylines(im,[P],False,(30,8,10),max(2,int(s.mm*1.0)));cv2.polylines(im,[P],False,(120,20,24),1)
    def jet(s,im,t,D,th=176.,pw=1.):
        """spurts in time with the pulse"""
        d=max(1.5,D*.92);R=np.random.default_rng(6);x0,y0=s.rad(th,1.5)
        for i in range(26):
            f=R.uniform();sp=R.uniform(.8,1.25);p=(t*1.25+f*.16)%1;q=p/.62*sp
            if q>1:continue
            hw=math.degrees(math.acos(1-.40*max(D,1.5)/70.))*.78;da=R.uniform(-1,1)*q**.8;a=th+da*hw;x,y=s.rad(a,1.2+(d*.92*(1-da*da)-1.2)*math.sin(min(1,q)*math.pi*.62)*R.uniform(.45,1));c=(1-q)*pw
            rr=max(1,int(round((.55+.75*R.uniform())*s.mm*(.6+.5*c))));cv2.circle(im,(int(x),int(y)),rr+1,(60,4,12),-1);cv2.circle(im,(int(x),int(y)),rr,(236,54,50) if i%3 else (255,120,96),-1)
            if rr>2:im[int(y)-rr//2:int(y)-rr//2+2,int(x)-rr//2:int(x)-rr//2+2]=(255,210,190)
    def nerve(s,im,t,sd,bad=0.):
        """third nerve leaving the midbrain; sd -1 = his right"""
        off=bad*5.5 if sd<0 else bad*2.5;P=[s.px(sd*x+off,y-bad*(2.6 if sd<0 else .8)) for x,y in bez([(7.5,811.5),(12,808.5),(16,804.),(20.5,799.)],14)];P=np.round(np.array(P)).astype(np.int32);w=max(3,int(3.4*s.mm*(1-.38*bad*(sd<0))))
        c=(np.array([236,190,84])*(1-.45*bad*(sd<0))+np.array([90,60,70])*.45*bad*(sd<0));cv2.polylines(im,[P],False,(44,24,8),w+2);cv2.polylines(im,[P],False,tuple(map(int,c*.72)),w);cv2.polylines(im,[P-[1,1]],False,tuple(map(int,c)),max(1,w-3))
        if w>6:
            for k in(-w//4,0,w//5):cv2.polylines(im,[P+[k,k//2]],False,tuple(map(int,np.minimum(255,c*1.16))),1)
        x,y=P[-1];cv2.circle(im,(int(x),int(y)),w//2+1,(44,24,8),-1);cv2.circle(im,(int(x),int(y)),w//2,tuple(map(int,np.minimum(255,c*1.08))),-1);cv2.circle(im,(int(x),int(y)),max(1,w//4),tuple(map(int,c*.7)),1)
        for i in range(3):
            q=(t*1.6+i/3)%1
            if sd<0 and q>1-.62*bad:continue
            j=int(q*13);cv2.circle(im,tuple(map(int,P[j])),max(1,w//4),(255,255,226),-1)
        return tuple(map(int,P[8]))
