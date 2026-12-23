"""live face painting, each half on its own. index 0 = HIS RIGHT half (viewer left), 1 = his left. millimetres."""
from kit import *
LA='/home/claude/px/vid/eyelidwire/a/'
def ld(n):return pickle.load(open(LA+n+'.pkl','rb'))
PAL=dict(E=dict(SK=hx('260e0a 48201a 703a2a 965438 b67048 ce8c5e e0a87a eec298 f7d8b6 fdecd2'),LIP=hx('341014 5e2628 864240 a45c54 c0786a d89886 ecbaa6'),IR=hx('1c2412 38461c 5a6a2a 82903e a8b25a ccd080 ece8b0'),BR=hx('08060a 120c10 20161a 34262a 4c3a3a')),A=dict(SK=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda'),LIP=hx('3a0e14 6a2226 94403c b45c52 cc7a6a e09a86 f2bca8'),IR=hx('301808 5a3416 7e4e22 a06a32 bc8a4a d6ac6c efd09a'),BR=hx('10080a 1c1012 2c1c1c 46302c 604640')),
 B=dict(SK=hx('240e0c 42201a 643426 864a34 a46244 bc7a56 d0946c e0ae86 eec6a2 f8dec2'),LIP=hx('2c0c12 562024 7c3a36 9c544a b87062 d09080 e8b4a2'),IR=hx('0c1c26 1c3a48 2e5a6a 487e8c 6ca0a8 98c2c4 c8e2de'),BR=hx('2a2a32 42424c 5e5e6a 82828e a8a8b2')))
SCP=hx('5a4450 8c767e b4a4a6 d4c8c6 ebe4de f8f5f0 ffffff')
_b8=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def q_(v,p,b):return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)]
def idx(im,pal):   # nearest palette step of every pixel, for shading in palette space
    return im
def dressing(s,im):
    '''small white pad low on the right side of his neck, just above the collarbone'''
    a=math.radians(-24);dx,dy=s.X+54,s.Y-653.5;u=dx*math.cos(a)-dy*math.sin(a);v=dx*math.sin(a)+dy*math.cos(a);b=_b8(s.h,s.w);W_,H_=21,10.5
    k=s.m&(np.abs(u)<W_)&(np.abs(v)<H_)&~((np.abs(u)>W_-1.6)&(np.abs(v)>H_-1.6));sh=np.roll(k,(max(1,int(1.8/s.e)),max(1,int(1.4/s.e))),(0,1))&s.m&~k;im[sh]=(im[sh]*.58).astype(np.uint8)
    pd=(np.abs(u)<12)&(np.abs(v)<7);vv=.70-.010*u+.018*v+.05*np.sin(u*2.1)*np.sin(v*2.1)*(~pd)+.12*pd;im[k]=q_(vv,hx('6c5a58 9a8a84 c4b8b0 e2dad0 f4efe6 fffdf8'),b)[k]
    e=k&pd&((np.abs(np.abs(u)-12)<max(.5,s.e*.6))|(np.abs(np.abs(v)-7)<max(.5,s.e*.6)));im[e]=(176,160,152);o=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[o]=(70,44,44)
class Man:
    def __init__(s,n,who):
        d=ld(n+who);s.who=who;s.p=PAL[who];s.im,s.m,vw=d['im'].copy(),d['m'],d['view'];s.s=vw['s'];s.h,s.w=s.m.shape;s.c=vw['c'];y,x=np.mgrid[0:s.h,0:s.w];s.X=((x+.5-s.w/2)/s.s+s.c[0])*1000;s.Y=(s.c[1]-(y+.5-s.h/2)/s.s)*1000;s.C={};s.xx,s.yy=x.astype(np.float32),y.astype(np.float32);s.e=1/s.s*1000
        X,Y=s.X,s.Y;b=_b8(s.h,s.w)+.5;q=max(1,int(round(.9/s.e)));n1=cv2.resize(noise(s.h//q+1,s.w//q+1,.6,4).astype(np.float32),None,fx=q,fy=q,interpolation=0)[:s.h,:s.w];ax=np.abs(X)
        top=np.interp(ax,[0,20,30,40,52,60,70],[716,717,727,735,752,785,800]);bot=np.interp(ax,[0,20,40,56,70],[684,686,696,716,740]);wd=np.clip(np.minimum((top-Y)/7,(Y-bot)/7),0,1)*s.m*(ax<71);mo=np.clip(np.minimum((741.5-.0*ax-Y)/2.5,(Y-733.5)/2.),0,1)*(ax<28)*s.m+np.clip(1-np.abs(ax-29)/4.5,0,1)*(Y<741)*(Y>708)*s.m
        w=np.clip(np.maximum(wd,mo),0,1);k=(w>.04)&(b*.75+.18*n1<w*.62);v=np.clip(.34+.16*n1-.10*(s.X>20),0,.99);hb=ramp(v,hx('140a0c 22140f 34201a 4a3026 624434'),.7);s.im[k]=(s.im[k]*.30+hb[k]*.70).astype(np.uint8)
    def px(s,x,y):return ((x/1000-s.c[0])*s.s+s.w/2,s.h/2-(y/1000-s.c[1])*s.s)
    def box(s,x0,x1,y0,y1):
        a,b=s.px(x0,y1);c,d=s.px(x1,y0);a,b,c,d=max(0,int(a)),max(0,int(b)),min(s.w,int(c)+1),min(s.h,int(d)+1)
        return (slice(b,d),slice(a,c)) if c>a and d>b else None
    def face(s,open=(1.,1.),gaze=(0.,0.),brow=(0.,0.),droop=0.,smile=0.,roll=0.,lag=0.,mouth=0.,dead=0.,deady=0.,pup=(2.2,2.2),worry=0.,dress=0.):
        """droop 0..1 his right mouth corner falls; brow -.5..1 per side (wrinkles follow); roll: right eyeball rolls up (Bell's sign); lag: right lower lid sags; dead 0..1 grey right half, painted from the top down when deady<1"""
        key=tuple(np.round([*open,*gaze,*brow,droop,smile,roll,lag,mouth,dead,deady,*pup,worry,dress],2))
        if key in s.C:return s.C[key]
        SK,LIP,IR,BR=s.p['SK'],s.p['LIP'],s.p['IR'],s.p['BR'];im=s.im;e1=s.e
        if droop>0:   # the soft cheek really slides
            g=np.exp(-(((s.X+34)/21)**2+((s.Y-733)/19)**2))*7.5*droop+np.exp(-(((s.X+50)/16)**2+((s.Y-712)/14)**2))*3.5*droop;g2=np.exp(-(((s.X-4)/30)**2+((s.Y-735)/16)**2))*2.2*droop
            im=cv2.remap(im,s.xx-(g2*s.s/1000).astype(np.float32),s.yy-(g*s.s/1000).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);im[~s.m]=s.im[~s.m]
        else:im=im.copy()
        def dk(k,f):im[k]=(im[k]*f).astype(np.uint8)
        # forehead: folds lie across, each half driven by its own brow
        bx=s.box(-58,58,834,874)
        if bx is not None:
            X,Y=s.X[bx],s.Y[bx];b=_b8(*X.shape);r=im[bx]
            for sd in(0,1):
                w=max(0,brow[sd]);base=.30 if False else 0.;st=max(base*(1 if not(sd==0 and lag>0) else 0),w);ax=(X if sd else -X)
                if st<=.02:continue
                for i,(y0,x1) in enumerate(((839,47),(846.5,51),(854,48),(861,38))):
                    if y0>857 and w<.35 :continue
                    yl=y0+3.4*w+1.5*np.sin(ax*.085+i*.9)-2.8*(ax/50)**2+(.5*np.sin(ax*.31+i*2));u=np.clip((x1-ax)/12,0,1)*np.clip((ax+1.5)/5,0,1);a=st*u;v=Y-yl;t_=max(.62,e1*.62)*(1+.35*w)
                    k=(ax>-1.5)&(np.abs(v)<t_)&(a*1.5>b+.5);r[k]=SK[1 if w>.4 else 3]
                    k=(ax>-1.5)&(v<-t_)&(v>-t_-1.9)&(a*1.0>b+.5);r[k]=(r[k]*.80).astype(np.uint8)
                    k=(ax>-1.5)&(v>t_)&(v<t_+2.0)&(a*1.05>b+.5);r[k]=np.minimum(255,r[k]*1.0+np.array([26,26,24])*1.).astype(np.uint8)
        for i,sd in enumerate((-1,1)):
            cx,cy=36.5*sd,808.5;bx=s.box(cx-22,cx+22,cy-18,cy+17)
            if bx is None:continue
            X,Y=s.X[bx],s.Y[bx];b=_b8(*X.shape);r=im[bx];u=(X-cx)/15.2*sd;v=Y-cy;o=open[i];lg=lag if i==0 else 0.
            a=np.clip(1-np.abs(u)**2.3,0,1);tilt=1.1*u;up=tilt+(-3.3+9.3*o)*a**.8;lo=tilt-(4.0+2.4*lg)*a**.9;up=np.maximum(up,lo);inn=(np.abs(u)<1)&(v<up)&(v>lo)
            lid=(np.abs(u)<1.12)&(v>=up)&(v<up+(3.4+2.2*(1-o))*np.sqrt(np.clip((1.12-np.abs(u))/.45,0,1)));r[lid]=q_(.56-.05*(v-up)+.10*(1-np.abs(u))-.15*np.clip((u*sd-.1)/.9,0,1),SK,b)[lid]
            cr=(np.abs(u)<1.05)&(np.abs(v-(tilt+(4.2+3.2*o)*np.clip(1-np.abs(u*.92)**2.2,0,1)**.8+.9))<max(.35,e1*.55));r[cr]=SK[2]
            bag=(np.abs(u)<.95)&(np.abs(v-(lo-2.8*a**.6))<max(.3,e1*.5));r[bag]=SK[3]
            if False:
                for j in range(3):
                    k=(u>1.05)&(u<1.42)&(np.abs(v-(1.5+(j-1)*(2.+4.5*(u-1.05))))<max(.3,e1*.5));r[k]=SK[3]
            if o>.03:
                r[inn]=q_(.80-.12*u*sd-.10*np.abs(u)-.40*np.clip(1-(up-v)/3.2,0,1)+.10*np.clip((v-lo)/5,0,1),SCP,b)[inn];car=inn&(u<-.80);r[car]=(214,120,108)
                if lg>.2:k=inn&(v<lo+1.3);r[k]=(222,120,112)
                gx,gy=cx+gaze[0],cy+1.6+gaze[1]+(6.6*roll if i==0 else 0);D=np.hypot(X-gx,Y-gy);A=np.arctan2(Y-gy,X-gx);R=6.3;ir=inn&(D<R)
                iv=.36+.30*np.sin(A*17+2*np.sin(A*5))*.35+.34*np.clip((-(Y-gy)+(X-gx)*.3)/R,-.6,1)-.5*np.clip((D-R+1.5)/1.5,0,1)-.35*np.clip(1-(up-v)/3.0,0,1);r[ir]=q_(iv,IR,b)[ir]
                r[inn&(np.abs(D-R)<max(.45,e1*.5))]=(20,10,12);r[inn&(D<pup[i])]=(6,4,8)
                for hx_,hy_,hr_ in((-1.9,2.3,1.25),(2.2,-2.4,.6)):r[inn&(np.hypot(X-gx-hx_,Y-gy-hy_)<max(hr_,e1*.6))]=(255,255,255)
            ls=(np.abs(u)<1.06)&(np.abs(v-up)<max(.75,e1*.62)*(1.25-.4*np.abs(u)));r[ls]=(26,10,12)
            if o<.15:lash=(np.abs(u)<1.0)&(v<up)&(v>up-3.)&(np.sin((X-cx)*2.6+v*.8*sd)>.55);r[lash]=(26,10,12)
            ll=(np.abs(u)<.98)&(np.abs(v-lo)<max(.3,e1*.5));r[ll]=SK[2]
            bx=s.box(cx-25,cx+25,cy+7,cy+34)
            if bx is None:continue
            X,Y=s.X[bx],s.Y[bx];b=_b8(*X.shape);r=im[bx];u=(X-cx)/19.5*sd;B_=brow[i];yb=cy+16.0+7.0*B_+(3.0+1.6*max(0,B_))*(1-(u-.35)**2)-1.6+worry*2.6*np.clip(.2-u,-.6,1.2)
            th=(3.6 if False else 3.3)*np.clip(1.12-.62*np.clip(u+.3,0,2)**1.2,0,1)*np.clip((u+1.08)*4,0,1);d_=np.abs(Y-yb)-th;hr=np.sin((X*sd-cx*sd)*2.1-(Y-yb)*(1.5-2*u))
            k=(np.abs(u)<1.12)&(d_<0)&((hr*.5+.5)*.75+b*.45<np.clip(-d_/1.1,0,1)*1.1);sh=np.roll(k,(max(1,int(1/e1)),1),(0,1))&~k;r[sh]=(r[sh]*.66).astype(np.uint8);r[k]=q_(.24+.24*hr+(.2 if False else 0),BR,b)[k]
        # mouth: one line, two halves
        bx=s.box(-44,44,696,762)
        if bx is not None:
            X,Y=s.X[bx],s.Y[bx];b=_b8(*X.shape);r=im[bx];x0=2.6*droop;w=np.where(X<x0,26-1.0*droop,26+3.*smile);u=(X-x0)/w;au=np.abs(u);a=np.clip(1-au**2.2,0,1)
            ln=np.where(u<0,-(10.5*droop)*np.clip(au,0,1.15)**1.25+(5.0*smile*(1-droop))*au**1.8,(4.0*smile+1.6*droop)*au**1.7)-1.2*smile;v=Y-728.5-ln
            ul=5.6*a**.75*(1-.22*np.exp(-(u/.14)**2))*(1-.25*smile*(u>0));dn=7.2*a**.7*(1-.18*smile*(u>0));op=(mouth*11*a**.6)*np.where(u<0,1.,1.)+.0*u;op=op+droop*1.7*np.exp(-((u+.55)/.26)**2)*(au<1)
            U=(au<1)&(v>=0)&(v<ul);Lw=(au<1)&(v<-op)&(v>-op-dn);O=(au<1)&(v<0)&(v>=-op)
            r[U]=q_(.30+.055*v-.12*u,LIP,b)[U];r[Lw]=q_(.62-.084*np.abs(v+op+dn*.42)-.14*u+.05*np.sin(X*1.9),LIP,b)[Lw]
            r[O]=(38,8,14)
            if mouth>.15:t_=O&(v>-min(5.2,op.max()*.62))&(au<.84);r[t_]=q_(.86-.35*au-.10*(v>-1.),hx('8a7a78 c4b8b0 e8e0d4 fbf7ee ffffff'),b)[t_];r[t_&(np.abs((X+3.6)%7.2-3.6)<max(.22,e1*.42))]=(150,132,126)
            r[(au<1.03)&(np.abs(v)<max(.6,e1*.6))]=(56,14,18)
            k=(np.abs(au-1.02)<.035)&(np.abs(v)<1.3);r[k]=SK[1]
            # folds beside the mouth: deep on the working side, ironed flat on the weak one
            for sd in(-1,1):
                g=(1-droop) if sd<0 else min(1,.55+.45*droop+.4*smile);q=np.clip((752-Y)/30,0,1);xf=19+15*q**.8+2.5*smile*(sd>0)
                k=(np.abs(X*sd-xf)<max(.55,e1*.55))&(Y>721)&(Y<752)&(g>b*.6+.45);r[k]=SK[2 if sd<0 else 1]
                k=(X*sd-xf<-max(.55,e1*.55))&(X*sd-xf>-3.5)&(Y>723)&(Y<750)&(g*.7>b+.5);r[k]=(r[k]*.84).astype(np.uint8)
            if droop>.3:   # line running down from the fallen corner
                q=np.clip((716-Y)/14,0,1);k=(np.abs(X-(x0-26-3*q))<max(.5,e1*.5))&(Y<717)&(Y>702)&(droop>b+.55);r[k]=SK[1]
        if dead>0:
            q=(s.Y>lp(880,690,deady) if deady<1 else s.Y>-1)&(s.X<-.6*np.sin(s.Y*.4))&s.m&(s.Y>694+36*np.clip(np.abs(s.X)/62,0,1.3)**3);b=_b8(s.h,s.w);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([.60,.68,.86])*.80;k=q&(b+.5<dead*1.02);im[k]=np.clip(im*.16+g*.84,0,255).astype(np.uint8)[k]
        if dress:dressing(s,im)
        if len(s.C)>90:s.C.clear()
        s.C[key]=im;return im

if __name__=='__main__':
    o=[]
    for n in('bust','head','eyes','one'):
        for kw in(dict(dress=1.),dict(dress=1.,open=(.56,1),pup=(1.2,2.8),brow=(.25,0))):
            m=Man(n,'E');a=m.face(**kw).copy();a[~m.m]=(150,190,160);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));o.append(a)
    cv2.imwrite('/home/claude/px/vid/eyelidwire/t/m.png',np.concatenate(o,1)[...,::-1])
