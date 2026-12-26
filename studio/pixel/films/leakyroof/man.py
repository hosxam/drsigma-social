"""live face painting on the man sprites (metric body coordinates)"""
from kit import *
LA='/home/claude/px/vid/leakyroof/a/'
def ld(n):return pickle.load(open(LA+n+'.pkl','rb'))
SKP=hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda');LIP=hx('3a0e14 6a2226 94403c b45c52 cc7a6a e09a86 f2bca8');IRP=hx('301808 5a3416 7e4e22 a06a32 bc8a4a d6ac6c efd09a');SCP=hx('5a4450 8c767e b4a4a6 d4c8c6 ebe4de f8f5f0 ffffff')
_b8=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def q_(v,p,b):return p[np.clip(np.floor(v*len(p)+b*.8),0,len(p)-1).astype(int)]
class Man:
    def __init__(s,n):
        d=ld(n);s.im,s.m,vw=d['im'],d['m'],d['view'];s.s=vw['s'];s.h,s.w=s.m.shape;s.c=vw['c'];y,x=np.mgrid[0:s.h,0:s.w];s.X=((x+.5-s.w/2)/s.s+s.c[0])*1000;s.Y=(s.c[1]-(y+.5-s.h/2)/s.s)*1000;s.C={};s.X=d['P'][...,0].astype(float)*1000;s.Y=d['P'][...,1].astype(float)*1000;s.Z=d['P'][...,2].astype(float)*1000;s.X[~s.m]=9e3;s.SK=s.m&(s.Z>(s.m*0+20));s.rac=0.;s.mas=0.
    def px(s,x,y):return ((x/1000-s.c[0])*s.s+s.w/2,s.h/2-(y/1000-s.c[1])*s.s)
    def box(s,x0,x1,y0,y1):
        k=(s.X>x0)&(s.X<x1)&(s.Y>y0)&(s.Y<y1)&(s.Z>35)
        if k.sum()<12:return None
        yy=np.flatnonzero(k.any(1));xx=np.flatnonzero(k.any(0));return (slice(yy[0],yy[-1]+1),slice(xx[0],xx[-1]+1))
    def face(s,open=(1.,1.),pup=(1.75,1.75),gaze=(0,0),smile=0.,mouth=0.,brow=0.,pain=0.,pale=0.,light=(0,0),rac=0.):
        """open,pup,light: (his right = viewer left, his left). mm units. mouth 0..1 open. brow + raised, pain furrow"""
        key=tuple(np.round([*open,*pup,*gaze,smile,mouth,brow,pain,pale,*light,rac],2))
        if key in s.C:return s.C[key]
        EY=np.zeros(s.m.shape,bool);im=s.im.copy();e1=1/s.s*1000;b0=_b8(s.h,s.w)
        if pale>0:
            sk=(im[...,0]>im[...,2].astype(int)+25);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([1.0,.97,.90]);im[sk]=np.clip(im*(1-pale)+g*pale,0,255).astype(np.uint8)[sk]
        for i,sd in enumerate((-1,1)):
            cx,cy=36.5*sd,808.5;bx=s.box(cx-22,cx+22,cy-16,cy+17)
            if bx is None:continue
            X,Y=s.X[bx],s.Y[bx];b=_b8(*X.shape);r=im[bx];u=(X-cx)/15.2*sd;v=Y-cy;o=open[i]    # u -1 inner corner .. +1 outer
            a=np.clip(1-np.abs(u)**2.3,0,1);tilt=1.1*u;up=tilt+(-3.3+9.3*o)*a**.8+(-.0);lo=tilt-4.0*a**.9;up=np.maximum(up,lo+.0);inn=(np.abs(u)<1)&(v<up)&(v>lo);EY[bx]|=inn&(o>.03)
            # lids: soft shading + crease
            lid=(np.abs(u)<1.12)&(v>=up)&(v<up+3.4+2.2*(1-o));
            f=q_(np.clip(.56-.05*(v-up)+.10*(1-np.abs(u))-.16*(u*sd>0.5)-.12*pain,0,.99),SKP,b)
            if pale>0:g=(f@np.array([.3,.59,.11]))[...,None]*np.array([1.,.97,.9]);f=np.clip(f*(1-pale)+g*pale,0,255).astype(np.uint8)
            r[lid]=f[lid]
            cr=(np.abs(u)<1.05)&(np.abs(v-(tilt+(4.2+3.2*o)*np.clip(1-np.abs(u*.92)**2.2,0,1)**.8+.9))<max(.35,e1*.55));r[cr]=SKP[2]
            bag=(np.abs(u)<.95)&(np.abs(v-(lo-2.8*a**.6))<max(.3,e1*.5));r[bag]=SKP[3]
            if o>.03:
                sv=.80-.12*u*sd-.10*np.abs(u)-.40*np.clip(1-(up-v)/3.2,0,1)+.10*np.clip((v-lo)/5,0,1);r[inn]=q_(np.clip(sv,0,.99),SCP,b)[inn]
                car=inn&(u<-.80);r[car]=(214,120,108)
                gx,gy=cx+gaze[0],cy+1.6+gaze[1];D=np.hypot(X-gx,v+cy-gy);A=np.arctan2(v+cy-gy,X-gx);R=6.3
                ir=inn&(D<R);iv=.36+.30*np.sin(A*17+2*np.sin(A*5))*.35+.34*np.clip((-(v+cy-gy)+(X-gx)*.3)/R,-.6,1)-.5*np.clip((D-R+1.5)/1.5,0,1)-.35*np.clip(1-(up-v)/3.0,0,1)+.16*light[i];r[ir]=q_(np.clip(iv,0,.99),IRP,b)[ir]
                r[inn&(np.abs(D-R)<max(.45,e1*.5))]=(24,10,8);r[inn&(D<pup[i])]=(6,4,8);
                for hx_,hy_,hr_ in((-1.9,2.3,1.25),(2.2,-2.4,.6)):r[inn&(np.hypot(X-gx-hx_,v+cy-gy-hy_)<max(hr_,e1*.6))]=(255,255,255)
                if light[i]>0:
                    r[inn&(np.hypot(X-gx+.2,v+cy-gy)<max(.9,e1*.7))]=(255,250,220)
            ls=(np.abs(u)<1.06)&(np.abs(v-up)<max(.75,e1*.62)*(1.25-.4*np.abs(u)));r[ls]=(26,10,12)
            lash=(np.abs(u)<1.12)&(v>up-.2-(2.4 if o<.15 else 0))&(v<up+(2.2 if o>=.15 else .3))&(np.sin((X-cx)*3.1*(1.)+v*.8*sd+np.sin(X*1.7))>.62)&(u>-.55);r[lash]=(26,10,12) if e1<.5 else r[lash]
            ll=(np.abs(u)<.98)&(np.abs(v-lo)<max(.3,e1*.5));r[ll]=SKP[2]
            # brow
            bx=s.box(cx-24,cx+24,cy+9,cy+27)
            if bx is None:continue
            X,Y=s.X[bx],s.Y[bx];b=_b8(*X.shape);r=im[bx];u=(X-cx)/19.5*sd+.0;yb=cy+16.5+2.6*brow+3.0*(1-(u-.35)**2)-1.6-pain*(2.4*np.clip(.2-u,0,1.2))+pain*1.0*(u>.2)
            th=3.3*np.clip(1.12-.62*np.clip(u+.3,0,2)**1.2,0,1)*np.clip((u+1.08)*4,0,1);d_=np.abs(Y-yb)-th;hr=np.sin((X*sd-cx*sd)*2.1-(Y-yb)*(1.5-2*u))
            k=(np.abs(u)<1.12)&(d_<0)&((hr*.5+.5)*.75+b*.45<np.clip(-d_/1.1,0,1)*1.1);r[k]=q_(np.clip(.22+.22*hr,0,.99),hx('10080a 1c1012 2c1c1c 46302c 604640'),b)[k]
        if rac>0:
            for sd in(-1,1):
                u=(s.X-36.5*sd)/21.;v=(s.Y-806.5)/15.5;g=np.hypot(u,v*(1+.25*(v>0)));a=np.clip(1.5-g,0,1)*1.25*rac;L_=(im@np.array([.3,.59,.11]))[...,None]/255.
                k=s.SK&~EY&(b0+.5<np.minimum(a*1.35,.94));tint=np.where((g<.78)[...,None],np.array([104,58,108]),np.array([146,82,104]));q=np.clip(L_*tint*1.75+np.array([10,4,16]),0,255);im[k]=(im*.18+q*.82)[k].astype(np.uint8)
        for sd in(-1,1):
            k=s.SK&(((s.X-9.2*sd)/4.4)**2+((s.Z-122.5)/6.0)**2<1)&(s.Y<763.5)&(s.Y>756.5);im[k]=(im[k]*.30+np.array([26,6,8])).astype(np.uint8);k=s.SK&(((s.X-9.2*sd)/3.4)**2+((s.Z-121.5)/4.6)**2<1)&(s.Y<762.5)&(s.Y>757.5);im[k]=(30,10,12)
        # mouth
        bx=s.box(-36,36,700,760)
        if bx is not None:
            X,Y=s.X[bx],s.Y[bx];b=_b8(*X.shape);r=im[bx];w=25+3.5*smile-3*mouth*(smile<.3);u=X/w;a=np.clip(1-np.abs(u)**2.2,0,1);cy=728.5;v=Y-cy-(smile*5.2*np.abs(u)**1.8-pain*3.*np.abs(u)**2-smile*1.4)
            ul=5.6*a**.75*(1-.22*np.exp(-(u/.14)**2))*(1-.25*smile);dn=7.2*a**.7*(1-.18*smile);op=mouth*13*a**.6
            U=(np.abs(u)<1)&(v>=0)&(v<ul);Lw=(np.abs(u)<1)&(v<-op)&(v>-op-dn);O=(np.abs(u)<1)&(v<0)&(v>=-op)
            r[U]=q_(np.clip(.30+.055*v-.12*u,0,.99),LIP,b)[U];r[Lw]=q_(np.clip(.62-.06*np.abs(v+op+dn*.42)*1.4-.14*u+.05*np.sin(X*1.9),0,.99),LIP,b)[Lw]
            if mouth>.02:
                r[O]=(38,8,14);t_=O&(v>-min(5.2,op.max()*.62))&(np.abs(u)<.84);r[t_]=q_(np.clip(.86-.35*np.abs(u)-.10*(v>-1.),0,.99),hx('8a7a78 c4b8b0 e8e0d4 fbf7ee ffffff'),b)[t_];r[t_&(np.abs((X+3.6)%7.2-3.6)<max(.22,e1*.42))]=(150,132,126)
                tg=O&(v<-op+4.5*a)&(op>7);r[tg]=q_(np.clip(.5+.1*(v+op),0,.99),LIP,b)[tg]
            r[(np.abs(u)<1.03)&(np.abs(v)<max(.55,e1*.55))&(op<1.2)]=(60,16,18);r[(np.abs(np.abs(u)-1.01)<.022)&(np.abs(v)<.8)]=(110,44,34)
            if smile>.25:
                for sd in(-1,1):
                    k=np.abs(X*sd-(24+11*np.clip((752-Y)/26,0,1)**.8+2.5*smile-9*np.clip((732-Y)/12,0,1)**2))<max(.4,e1*.5);k&=(Y>723)&(Y<751);r[k]=SKP[4 if sd<0 else 2]
        if len(s.C)>260:s.C.clear()
        s.C[key]=im;return im
