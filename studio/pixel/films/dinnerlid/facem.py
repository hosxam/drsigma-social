"""live face: each upper lid on its own. mm geometry, index 0 = HER RIGHT eye (viewer left). The pupil never changes with the lid."""
from kit import *
HERE='/home/claude/px/vid/dinnerlid/'
FD=pickle.load(open(HERE+'a/face.pkl','rb'))
SKC=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda');SC=hx('5a4450 8c767e b4a4a6 d4c8c6 ebe4de f8f5f0 ffffff');IR=hx('1c0c06 3a1a0a 5c2e12 7e451c a0622c c08442 dcaa66 f0cc92')
LP=hx('2e0a12 561420 7c2430 a03a42 bc5456 d27470 e8998e f6c0b2 ffe6da')
def q_(v,p,b):return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)]
_b8=lambda y0,x0,h,w:np.tile(B8,(h//8+2,w//8+2))[y0%8:y0%8+h,x0%8:x0%8+w]
EC=((-42.5,764.),(30.5,764.));WD=17.4
class Face:
    def __init__(s,n):
        d=FD[n];s.n=n;s.im,s.m,s.f,P=d['im'],d['m'],d['face'],d['P'];s.X,s.Y=P[...,0]*1000,P[...,1]*1000;s.h,s.w=s.m.shape;s.k=d['view']['s']/1000;s.e=1/s.k;s.C={};s.A=[];s.bx=[]
        fr=s.f&(P[...,2]>-.045);s.fr=fr
        for (ex,ey) in EC:
            k=fr&(np.abs(s.X-ex)<22)&(np.abs(s.Y-ey)<22)
            if k.sum()<50:s.A.append(None);s.bx.append(None);continue
            ys,xs=np.nonzero(k);M_=np.stack([s.X[k]-ex,s.Y[k]-ey,np.ones(k.sum())],1);s.A.append(np.linalg.lstsq(M_,np.stack([xs,ys],1),rcond=None)[0])
            k=fr&(np.abs(s.X-ex)<27)&(s.Y-ey<36)&(s.Y-ey>-18);ys,xs=np.nonzero(k);s.bx.append((slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1)))
    def px(s,i,x,y):return np.array([x,y,1.])@s.A[i]
    def lid(s,i,u,o):
        """upper lid edge (mm above eye centre) at u"""
        a=np.clip(1-np.abs(u)**2.3,0,1);t=.9*u-.3;lo=t-5.2*a**.9;up=lo+(t+8.6*a**.74-lo)*o;return up,lo,t,a
    def face(s,o=(1.,1.),gaze=(0.,0.),worry=0.,smile=0.,brow=0.,pup=2.1,mouth=0.):
        key=tuple(np.round([*o,*gaze,worry,smile,brow,pup,mouth],2))
        if key in s.C:return s.C[key]
        im=s.im.copy();e1=s.e;X0,Y0,fr=s.X,s.Y,s.fr
        # lips
        k=np.abs(X0+7.5)<44;k&=np.abs(Y0-698.5)<22;ys,xs=np.nonzero(k&fr)
        if len(ys):
            bx=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));X,Y,f=X0[bx],Y0[bx],fr[bx];r=im[bx];b=_b8(bx[0].start,bx[1].start,*X.shape);g=(r@np.array([.3,.59,.11]))/255.;u=(X+7.5)/(26.5+5*smile);my=698.5+(6.*smile-2.*worry)*np.clip(np.abs(u),0,1.2)**2;v=Y-my;au=np.abs(u)
            up=7.2*np.clip(1-au**2.2,0,1)**.75*(1-.18*np.exp(-(u/.16)**2));lo=-9.2*np.clip(1-au**2.4,0,1)**.7;op=mouth*9*np.clip(1-au**2,0,1)**.6
            q=f&(au<1)&(v<up)&(v>0);r[q]=q_(g*.98-.06,LP,b)[q];q=f&(au<1)&(v<-op)&(v>lo-op);r[q]=q_(g*1.05+.0-.05*np.abs(v+op+4)*.3,LP,b)[q];q=f&(au<1)&(v<=0)&(v>=-op)&(op>.6);r[q]=(44,10,18);q=q&(v>-min(4.,op.max()*.5))&(au<.8);r[q]=(238,230,220)
            q=f&(au<1.04)&(np.abs(v)<max(.6,e1*.5)+.3*(1-u*u))&(op<=.6);r[q]=(58,10,20);q=f&(np.abs(au-1.05)<.04)&(np.abs(v)<1.4);r[q]=SKC[2]
        for i,sd in enumerate((-1,1)):
            ex,ey=EC[i];bx=s.bx[i]
            if bx is None:continue
            X,Y,f=X0[bx],Y0[bx],fr[bx];r=im[bx];b=_b8(bx[0].start,bx[1].start,*X.shape);u=(X-ex)/WD*sd;v=Y-ey;au=np.abs(u);oo=o[i];br=brow+(.55*np.clip(1-oo,0,.6) if (oo>.12) else 0)
            up,lo,tl,a=s.lid(i,u,oo);inn=f&(au<1)&(v<up)&(v>lo)
            crv=tl+(9.6+1.6*min(oo,1)+.6*br)*np.clip(1-np.abs(u*.93)**2.2,0,1)**.72+1.2
            # lid plate: a rounded shell, lit from the upper left
            pl=f&(au<1.05)&(v>=up)&(v<crv);tt=np.clip((v-up)/np.maximum(crv-up,.5),0,1);sh=.55-.16*u*sd-.10*np.clip(-u,0,1)**2+.20*np.sin(np.pi*np.clip(tt*.95+.05,0,1))-.30*tt**3-.03*(1-oo);r[pl]=q_(sh,SKC,b)[pl]
            soc=f&(au<1.15)&(v>=crv)&(v<crv+4.5);r[soc]=np.clip(r[soc]*(1.0+.06*(v-crv)[soc][:,None]*.5),0,255).astype(np.uint8)
            cr=f&(au<1.03)&(np.abs(v-crv)<max(.45,e1*.5));r[cr]=SKC[1];cr=f&(au<1.0)&(v>crv)&(v<crv+max(1.1,e1*1.4))&(b<.05);r[cr]=SKC[3]
            for dd,cc in((3.0,3),(5.6,4)):
                bg_=f&(au<.92)&(np.abs(v-(lo-dd*a**.6))<max(.32,e1*.45))&(b<(.3 if dd<4 else -.05));r[bg_]=SKC[cc]
            if oo>.04:
                r[inn]=q_(.84-.10*u*sd-.12*au**2-.46*np.clip(1-(up-v)/3.6,0,1)+.02*(v-lo),SC,b)[inn];car=inn&(u<-.84);r[car]=q_(.62+0*u,hx('8c3a3c c4605c e08a80 f2b4a4'),b)[car]
                if e1<.4:
                    vs=inn&(au>.52)&(np.abs(np.sin(v*1.1+np.sin(X*.7)*1.3+i))<.10)&(b>-.1);r[vs]=(222,160,156)
                gx,gy=ex+gaze[0],ey+1.7+gaze[1];D=np.hypot(X-gx,Y-gy);A=np.arctan2(Y-gy,X-gx);R=6.9;ir=inn&(D<R)
                iv=.40+.13*np.sin(A*23+2*np.sin(A*5))+.07*np.sin(A*41+D*2)+.34*np.clip((-(Y-gy)*1.+(X-gx)*.3)/R,-.6,1)-.45*np.clip((D-R+1.6)/1.6,0,1)-.34*np.clip(1-(up-v)/3.2,0,1)+.14*np.exp(-((D-pup-1.1)/.7)**2);r[ir]=q_(iv,IR,b)[ir]
                r[inn&(np.abs(D-R)<max(.45,e1*.5))]=(20,10,12);r[inn&(D<pup)]=(6,4,8)
                for hx_,hy_,hr_ in((-2.3,2.3,1.35),(2.4,-2.6,.65)):r[inn&(np.hypot(X-gx-hx_,Y-gy-hy_)<max(hr_,e1*.6))]=(255,255,255)
            ls=f&(au<1.05)&(np.abs(v-up-.25)<max(.85,e1*.62)*(1.25-.45*au));r[ls]=(26,10,12);ll=f&(au<.97)&(np.abs(v-lo+.2)<max(.4,e1*.5));r[ll]=SKC[2]
            if e1<.45:
                wl=f&(au<.95)&(v<lo-.3)&(v>lo-1.5)&(oo>.04);r[wl]=q_(.74-.1*u*sd,SKC,b)[wl]
            # brow
            uu=(X-ex)/19.*sd+.02;yb=ey+17.6+5.*br+3.2*(1-(uu-.35)**2)-1.6+worry*3.*np.clip(.2-uu,-.5,1.2);th=2.7*np.clip(1.12-.62*np.clip(uu+.3,0,2)**1.2,0,1)*np.clip((uu+1.08)*4,0,1);d_=np.abs(Y-yb)-th;hr=np.sin((X-ex)*sd*2.1-(Y-yb)*(1.5-2*uu)+1.6*np.sin(X*.9+Y*.6)+np.sin(X*2.7));q=f&(np.abs(uu)<1.12)&(d_<0)&((hr*.5+.5)*.75+b*.45<np.clip(-d_/1.1,0,1)*1.1);r[q]=q_(.24+.24*hr,hx('140a0c 24141a 3a2224 523432 6e4a42'),b)[q]
            # lashes: real strokes that go with the lid
            if e1<.75:
                n=30 if e1<.4 else 22;lay=np.zeros(im.shape[:2],np.uint8)
                for j in range(n):
                    uj=lp(-.62,1.0,j/(n-1));y0=s.lid(i,uj,oo)[0];x0=uj*WD*sd;ln=(2.4+2.4*np.clip(uj+.3,0,1))*(1+.22*math.sin(j*2.4))*(.72 if .12<oo<.9 else 1);an=1.75-1.15*np.clip((uj+.6)/1.6,0,1)+.13*math.sin(j*5.3);
                    if oo<.75:an-=lp(1.9,1.35,cl(oo/.75))          # the lower the lid, the more the lashes point down
                    p0,p1,p2=[s.px(i,x0+sd*math.cos(an)*ln*q,y0+math.sin(an)*ln*q+(.8*q*q)) for q in(0,.5,1)];cv2.polylines(lay,[np.round([p0,p1,p2]).astype(np.int32)],False,1,(1+(j%3>0)) if e1<.3 else 1)
                q=(lay>0)&fr;im[q]=(26,10,12)
                if e1<.4:
                    for j in range(18):
                        uj=lp(-.4,.95,j/17);y0=s.lid(i,uj,oo)[1]-.4;x0=uj*WD*sd;p0,p1=s.px(i,x0,y0),s.px(i,x0+sd*(.6+uj)*.9,y0-1.7);cv2.line(im,tuple(np.round(p0).astype(int)),tuple(np.round(p1).astype(int)),(70,30,28),1)
        if len(s.C)>140:s.C.clear()
        s.C[key]=im;return im
if __name__=='__main__':
    o=[]
    for n in('bust','face','eyes','one'):
        F=Face(n)
        for kw in(dict(smile=.4),dict(o=(.5,1)),dict(o=(.02,.02))):
            a=F.face(**kw).copy();a[~F.m]=(20,30,40);o.append(a)
    cv2.imwrite(HERE+'ref/fm.png',np.concatenate([np.concatenate(o[:6],1),np.concatenate(o[6:],1)],0)[...,::-1])
