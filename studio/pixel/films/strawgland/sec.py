"""the cut-away, painted live in millimetres: bladder (real mesh, baked levels), gland with nodules, muscle rings, the pipe, the tube. u = mm to the right (his back), w = mm up, 0,0 = middle of the gland"""
from kit import *
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
HERE='/home/claude/px/vid/strawgland/'
URI=hx('2e1202 5e2a04 984e06 c87a0e eaa41e fcc83e ffe47c fff6c4 ffffff')
MUS=hx('24060e 4c0e1c 7c1c2a ac303a d04c4c e87466 f6a48c fdd0ba ffeee0')
MUC=hx('5a1a30 8a3048 b85064 dc7c84 f4aca6 fcd4c8 fff0e8')
GLP=hx('2a0e12 501c20 7c3232 a64c42 c86c54 e0906c f0b48c fad4b0 fff0d8')
NOD=hx('2a0a20 4e1434 7a244a a43c5c c65c6c dc8482 eeac9c f8d0bc fff0e4')
RNG=hx('30040a 640a14 9c1620 d02c2c f05440 fc8a68 ffc4a0 fff0dc');RNGP=hx('2c1220 562a3c 844a58 ae6e76 d0989a e8c0bc f8e2da fffaf4')
DRK=hx('0a0410 180818 280e22 3c162c 56243a 74384a')
SIL=hx('12343c 246068 40909a 6cbcc0 a0dedc d0f4ee f6fffc')
def q_(v,p,bb,d=.8):return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+bb*d),0,len(p)-1).astype(int)].astype(np.uint8)
def sm_(x,a,b):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
def smo(m,s):return gf(m.astype(float),s)>.5
def cxl(w,g=0.):return -.4+g*.8*np.sin((w+4)*.23)-.012*np.clip(-(w+28),0,99)**2
END=-46.
_BC={}
def ball(im,x,y,r,pal,line):
    key=(round(r*2),tuple(pal.ravel()))
    if key not in _BC:
        n=int(r)*2+7;a=np.zeros((n,n,3),np.uint8);yy,xx=np.mgrid[0:n,0:n]-n//2;d=np.hypot(xx,yy);k=d<r+1.2;a[k]=line;m=d<r;a[m]=q_(.52-.28*(xx*.6+yy*.75)/r,pal,np.tile(B8,(n//8+1,n//8+1))[:n,:n])[m];h=np.hypot(xx+r*.35,yy+r*.4)<max(.8,r*.26);a[h]=(255,255,255);_BC[key]=(a,k)
    a,k=_BC[key];n=a.shape[0];X,Y=int(round(x))-n//2,int(round(y))-n//2;x0,y0,x1,y1=max(0,X),max(0,Y),min(im.shape[1],X+n),min(im.shape[0],Y+n)
    if x1>x0 and y1>y0:q=k[y0-Y:y1-Y,x0-X:x1-X];im[y0:y1,x0:x1][q]=a[y0-Y:y1-Y,x0-X:x1-X][q]
class Sec:
    def __init__(s,f):
        d=pickle.load(open(HERE+f'a/{f}.pkl','rb'));s.S,s.ox,s.oy,s.w,s.h=[d[k] for k in('S','ox','oy','w','h')];h,w=s.h,s.w;yy,xx=np.mgrid[0:h,0:w].astype(float);s.U=(xx+.5-s.ox)/s.S;s.W=(s.oy-yy-.5)/s.S;s.bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];s.n1=noise(h,w,1.2,3);s.n4=noise(h,w,5,4);s.n20=noise(h,w,22,5);s.n60=noise(h,w,60,6);s.xx,s.yy=xx,yy
        s.bg=s._bg();s.BL=[s._bl(k,i/(len(d['bl'])-1)) for i,k in enumerate(d['bl'])];s.GL=[s._gl(m,i/(len(d['gl'])-1)) for i,m in enumerate(d['gl'])]
        a,b=[int(s.ox+k*s.S) for k in(-14,14)];s.cr=(slice(0,h),slice(max(0,a),min(w,b)))
    def _bg(s):
        v=.24+.10*s.n20+.12*s.n60+.30*np.exp(-((s.U/42)**2+((s.W-8)/60)**2));im=q_(v,hx('04100e 081c1a 0e2c28 16403a 20564c 306e60'),s.bb,.9)
        # faint fibres round the organs
        f=np.sin((s.U*.9+s.W*.35)*1.1+3*s.n20)+.4*s.n4;k=(f>1.12);im[k]=np.minimum(255,im[k].astype(int)+[10,20,16]).astype(np.uint8);return im
    def _bl(s,k,q):
        S=s.S;o,i=smo(k['out'],1.6*S/2.4),smo(k['inn'],1.6*S/2.4);i&=o;fun=(np.abs(s.U-cxl(s.W))<np.clip(3.2+1.0*np.clip(s.W-13,0,9)**1.25,0,9))&(s.W>10)&(s.W<21)&o;i=smo(i|fun,2.6*S/2.4)&o
        di=edt(~i)/S;do=edt(o)/S;im=np.zeros((s.h,s.w,3),np.uint8);wall=o&~i;tt=np.maximum(di+do,.1);x=di/tt
        g=lambda a:np.gradient(gf(a,2));gy,gx=np.gradient(gf(o.astype(float),4*S/2.4));n=np.hypot(gx,gy)+1e-6;li=np.clip((gx*.55+gy*.83)/n,-1,1)
        an=np.arctan2(s.W-40*q-14,s.U+3)*(20+34*q);v=.40+.16*np.sin(an+3.2*x*3+1.5*s.n4)+.07*s.n1+.14*li-.10*np.abs(x-.5);im[wall]=q_(v,MUS,s.bb)[wall]
        m=wall&(di<1.15);im[m]=q_(.62+.12*np.sin(an*2.4)+.10*li+.05*s.n1,MUC,s.bb)[m];im[wall&(do<1.3/S*1.)]=(30,4,14);e=wall&(do>1.3/S)&(do<2.6/S)&(li>-.1);im[e]=(255,206,190)
        lum=k['im']@np.array([.3,.59,.11])/255.;ix=edt(~k['m'],return_distances=False,return_indices=True);lum=gf(lum[ix[0],ix[1]],1.6*S/2.4);dd=edt(i)/S;v=.20+.66*lum+.10*np.clip(s.W/80,0,1)+.018*s.n4+.03*s.n20-.25*np.clip(1-dd/1.2,0,1);im[i]=q_(v,URI,s.bb,.9)[i];im[i&(dd<1.2/S)]=(64,18,10)
        return dict(im=im,o=o,i=i)
    def _gl(s,m,g):
        S=s.S;m=smo(m,1.2*S/2.4);d=edt(m)/S;gy,gx=np.gradient(gf(m.astype(float),5*S/2.4));n=np.hypot(gx,gy)+1e-6;li=np.clip((gx*.55+gy*.83)/n,-1,1);im=np.zeros((s.h,s.w,3),np.uint8);U,W=s.U,s.W;c=cxl(W,g);R=np.hypot(U-c,(W+3*g)*.8)
        v=.47+.10*np.sin(np.arctan2(W+2,U)*26+2*s.n4)+.07*s.n1+.20*li*np.clip(1-d/7,0,1)+.05*s.n20;im[m]=q_(v,GLP,s.bb)[m]
        r=np.random.default_rng(3)                          # little gland hollows in the outer rim
        for _ in range(90):
            a=r.uniform(0,6.28);rr=r.uniform(.62,.90);x,y=13.6*(1+.42*g)*rr*math.cos(a),(16.*(1+.40*g))*rr*math.sin(a)-4.5*g;e=np.hypot(U-x,(W-y)*1.1);z=r.uniform(.7,1.25);k=m&(e<z+.45);im[k]=(250,214,176);k=m&(e<z);im[k]=(110,40,44)
        ND=[]
        for sd in(-1,1):
            for y,ra in((8.5,4.0),(-.5,5.0),(-9.3,3.9),(4.2,2.3),(-5.4,2.4),(12.8,2.0)):
                R_=(1.1+(ra*1.12-1.1)*g)*(1 if ra>3 else .4+.6*g);yy=y*(1+.36*g)*.92-4.2*g+(1.3*sd*g);off=2.8+R_*1.02+1.8*(1-g)+(0 if ra>3 else 7.2*g);ND.append((sd,off,yy,R_))
        for sd,off,yy,R_ in sorted(ND,key=lambda a:a[3]):
            x=cxl(yy,g)+sd*off;du,dw=(U-x)/R_,(W-yy)/(R_*1.06);e=np.hypot(du,dw)*(1+.05*np.sin(np.arctan2(dw,du)*5+off));k=m&(e<1.)&(d>1.0);kk=m&(e<1.13+.25/R_)&(d>.8);im[kk]=(44,10,26);th=np.arctan2(dw,du)
            v=.52-.24*(du*.5-dw*.7)+.13*np.sin(e*R_*2.6+1.3*np.sin(th*3+yy)+1.2*s.n4)-.18*np.clip((e-.8)/.2,0,1)+.05*s.n1;im[k]=q_(v,NOD,s.bb)[k]
            q=np.random.default_rng(int(abs(off*77+yy*13)))
            for _ in range(int(R_*1.7)):
                a,b=q.uniform(0,6.28),q.uniform(0,.72)*R_;h=np.hypot(U-x-b*math.cos(a),(W-yy-b*math.sin(a))*1.3);z=q.uniform(.38,.8);kk=k&(h<z+.35);im[kk]=(255,222,196);kk=k&(h<z);im[kk]=(96,24,48)
            h=k&(np.hypot(du+.38,dw-.45)<.17)&(R_>2);im[h]=(255,240,226)
        cap=m&(d<1.15);im[cap]=q_(.66+.22*li+.08*np.sin(np.arctan2(W,U)*70),hx('4a1a26 7c3440 ac5a5a d48a7c f0baa0 fce0c6 fff4e4'),s.bb)[cap];im[m&(d<1.25/S)]=(26,4,12);return dict(im=im,m=m)
    def px(s,u,w):return s.ox+u*s.S,s.oy-w*s.S
    def draw(s,t,st=.3,g=0.,q=0.,flow=0.,tip=None,wall=0.,beads=None,dash=0.,still=False,relax=0.):
        """st bladder 0..1 | g gland | q squeeze 0..1 | flow 0..1 through the pipe | tip = tube tip in mm (w) | relax 0..1 rings go pale and thin | beads=[(kind,t0,n)]"""
        im=s.bg.copy();G=s.GL[int(round(cl(g)*(len(s.GL)-1)))];B=s.BL[int(round(cl(st)*(len(s.BL)-1)))]
        for m_,al in((B['o'],.5),(G['m'],.5)):
            k=np.roll(np.roll(m_,int(3*s.S/2.4),1),int(4*s.S/2.4),0);im[k]=(im[k]*.45).astype(np.uint8)
        # pipe below the gland + everything live sits in the crop
        im[G['m']]=G['im'][G['m']];im[B['o']]=B['im'][B['o']]
        cr=s.cr;U,W,bb,n1,n4=s.U[cr],s.W[cr],s.bb[cr],s.n1[cr],s.n4[cr];o=im[cr];S=s.S;gt=13.2+1.2*g;gb=-(16.+11.5*g);c=cxl(W,g);x=np.abs(U-c);sx=U-c
        ins=sm_(W,gb-1.5,gb+4)*(1-sm_(W,gt-2.5,gt+1.6));wob=.5+.5*np.sin(W*.62+1.)
        hin=3.0*(1-g*(.60+.16*wob))*(1-cl(q))+relax*1.0;hw=(3.0*(1-ins)+hin*ins);hw=np.where(W>gt-1,np.maximum(hw,3.0+1.0*np.clip(W-13,0,9)**1.25),hw);hw=np.where((W<gb-1)&(flow<.05)&(tip is None),hw*.72,hw);hw=np.where((W<gb-1)&(flow>=.05)&(tip is None),hw*(.70+.30*flow),hw)
        if tip is not None:op=1-sm_(W,tip-1,tip+3);hw=np.maximum(hw,2.45*op)
        pipe=(W>END)&(W<gb+3)&(x<hw+2.6)&~G['m'][cr];o[pipe]=q_(.46+.14*np.sin(W*2.0+.5*n4)-.16*sx/5.6+.06*n1,MUS,bb)[pipe];k=(W>END)&(W<gb+3)&(x>=hw+2.6-1.3/S)&(x<hw+2.6)&~G['m'][cr];o[k]=(28,4,12);k=pipe&(x<hw+.95);o[k]=q_(.66-.05*sx+.08*np.sin(W*1.1),MUC,bb)[k]
        low=(W<gt+.8);L=(x<hw)&(W>END)&low;mu=(x<hw+.8)&(W>gb)&(W<gt)&~L;o[mu]=q_(.62-.06*sx+.10*np.sin(W*2.2),MUC,bb)[mu]
        # rings of muscle: cut ends on both sides, the far half seen across the hollow
        rp=(RNG*(1-relax)+RNGP*relax);NR=7;RY=[lp(gt-3.4,gb+4.2,i/(NR-1)) for i in range(NR)];P=[]
        u=cl(1-(hw.min() if 0 else 0));sg=sm_(sx/np.maximum(hw,.2),-1,1);v=.20+.18*(1-sg)+.05*n1;o[L]=q_(v,DRK,bb)[L]
        for i,y in enumerate(RY):
            rr=1.55+.75*cl(q)-.25*relax;kb=L&(np.abs(W-y-.9*np.sqrt(np.clip(1-(sx/np.maximum(hw,.3))**2,0,1)))<rr*.42);o[kb]=q_(.36-.12*sx/3,rp,bb)[kb]
            h0=float(np.interp(y,W[::-1,0],hw[::-1,0]));cc=float(cxl(y,g))
            for sd in(-1,1):
                X=cc+sd*(h0+rr*.92+.30);du,dw=(U-X)/(rr*.92),(W-y)/(rr*1.12);e=(np.abs(du)**2.6+np.abs(dw)**2.6)**(1/2.6);k=(e<1.0+1.4/S/rr);o[k]=(34,2,12);k=e<1
                fa=np.hypot((((U-X)*1.9+(np.floor((W-y)*1.9+.5)%2)*.5+.5)%1)-.5,(((W-y)*1.9+.5)%1)-.5)      # bundles of fibres, cut across
                o[k]=q_(.56-.20*(du*.5-dw*.7)-.34*np.clip(fa-.30,0,1)*1.6-.12*np.clip((e-.75)/.25,0,1)+.07*(q>.5)*math.sin(t*9),rp,bb)[k];k=(np.hypot(du+.38,dw-.45)<.16);o[k]=(255,226,200);P.append((X+sd*rr*.9,y,sd))
        # urine in the pipe
        am=np.zeros_like(L);blk=None
        if flow>.02:am=L&(x<np.maximum(hw*(.55+.45*min(1,flow*1.6)),.0))
        else:
            col=(hw[:,0]<.42)&(W[:,0]<gt)&(W[:,0]>gb);w0=W[:,0][col].max() if col.any() else (gb+6 if q>.4 else END);am=L&(W>w0)
            if tip is not None:am=L&(W>min(gt,max(tip,gb)))&(x<hw)
        v=.58-.09*sx/np.maximum(hw,.5)*2+.12*np.sin(W*.8+t*22+1.2*n4)*(flow>.02)+.05*n1;o[am]=q_(v,URI,bb)[am]
        if flow>.02:k=am&(np.sin(W*.7+t*26+3*np.sign(sx))>.72)&(np.abs(x-hw*.42)<.28);o[k]=(255,250,210)
        # the tube
        if tip is not None:
            r=1.95;y=W-tip;T_=(x<r)&(W<tip-r)|(np.hypot(sx,W-(tip-r))<r)&(W<=tip);k=((x<r+1.2/S)&(W<tip-r)|(np.hypot(sx,W-(tip-r))<r+1.2/S)&(W<=tip+.5));o[k]=(6,30,36);o[T_]=q_(.62-.24*sx/r+.04*np.sin(W*3),SIL,bb)[T_]
            lu=T_&(x<1.05)&(W<tip-3.2);o[lu]=q_(.30-.1*sx,DRK*np.array([.5,1.3,1.3]),bb)[lu]
            if dash>0:k=lu&(W>lp(tip,-60,cl(dash)));o[k]=q_(.62-.12*sx+.16*np.sin(W*.8+t*24),URI,bb)[k]
            for a in(5.2,8.6):k=np.hypot(sx-.4,(W-(tip-a))/1.7)<.72;o[k]=(6,30,36);k=np.hypot(sx-.4,(W-(tip-a))/1.7)<.45;o[k]=(250,190,60) if dash>0 else (20,70,78)
        im[cr]=o
        # below the cut end: the stream, or one drop that will not fall
        ex,ey=s.px(float(cxl(np.array(END))),END)
        if tip is None:
            if flow>.22:
                w_=max(1.,flow*3.0*S);
                for y in range(int(ey),s.h):
                    d=y-ey;a=ex-d*.05+math.sin(d*.09-t*20)*(.5+d*.006*S/2.4);h=w_/2*(1-.25*min(1,d/200))*(1+.18*math.sin(d*.16-t*24));x0,x1=int(round(a-h)),int(round(a+h));im[y,max(0,x0-1):x1+2]=(74,30,6);im[y,x0:x1+1]=(244,176,38);im[y,x0:max(x0+1,x0+int(h*.7))]=(255,226,120)
            elif flow>.02:
                for i in range(6):p_=(t*1.15+i/6)%1;y=ey+p_**1.7*(s.h-ey+20);s.drop(im,ex-.05*(y-ey)+2*math.sin(i*2.1),y,1.1*S/2)
            elif dash<0:s.drop(im,ex,ey+(2.2+.25*math.sin(t*7))*S,1.5*S,1)
        s.P=P
        for kd,t0,n in(beads or []):s.beads(im,t,kd,t0,n,P)
        return im
    def drop(s,im,x,y,r,hang=0):
        yy,xx=np.mgrid[int(y-3*r)-2:int(y+r)+4,int(x-r)-3:int(x+r)+4];ok=(yy>=0)&(yy<s.h)&(xx>=0)&(xx<s.w);d=(yy-y)/r;w=np.where(d<0,np.clip(1+d/2.3,0,1)**1.4,np.sqrt(np.clip(1-d*d,0,1)));a=np.abs(xx-x)/r
        for e,c in((1.6/r,(60,24,4)),(0,None)):
            k=(a<w+e*(w>0))&(d<1+e)&ok
            if c:im[yy[k],xx[k]]=c
            else:im[yy[k],xx[k]]=q_(.62-.22*((xx-x)/r-d*.4),URI,np.zeros(xx.shape))[k];k=(np.hypot(xx-x+r*.35,yy-y+r*.1)<max(.8,r*.22))&ok;im[yy[k],xx[k]]=(255,255,240)
    def beads(s,im,t,kd,t0,n,P):
        pal=hx('1c0c40 4a2498 8450e0 b894ff ece0ff') if kd=='cold' else hx('04283c 0a5a80 18a0c8 6cdcf0 e0fcff');r=np.random.default_rng(5 if kd=='cold' else 8)
        for i in range(n):
            X,y,sd=P[i%len(P)];a=r.uniform(-1.6,1.6);j=(i//len(P));x0=sd*r.uniform(34,46);y0=y+r.uniform(-14,16);q=ss(t,t0+i*.045,t0+i*.045+.62)
            if q<=0:continue
            u=lp(x0,X+sd*(.9+1.7*j),q);w=lp(y0,y+a*.4*(j+1),q)+3*math.sin(q*math.pi)*math.sin(i);x_,y_=s.px(u,w);ball(im,x_+.6*math.sin(t*5+i),y_+.6*math.cos(t*4+i),max(2,1.05*s.S*.82),pal,(10,6,24))
def load(n):
    p=HERE+f'a/S_{n}.pkl'
    if os.path.exists(p) and os.path.getmtime(p)>max(os.path.getmtime(HERE+'sec.py'),os.path.getmtime(HERE+f'a/{n}.pkl')):s=Sec.__new__(Sec);s.__dict__=pickle.load(open(p,'rb'));return s
    s=Sec(n);pickle.dump(s.__dict__,open(p,'wb'));return s
if __name__=='__main__':
    import time;t0=time.time();F,N=load('far'),load('near');print('load',time.time()-t0);A=[dict(st=.35,g=0,flow=1),dict(st=.6,g=1,flow=.4),dict(st=.95,g=1,q=1,dash=-1),dict(st=.8,g=1,q=1,tip=24,dash=1),dict(st=.2,g=1,q=0,relax=1,tip=-5,dash=1,beads=[('al',0,28)])]
    t0=time.time();a=[F.draw(2.,**k) for k in A];b=[N.draw(2.,**k) for k in A];print((time.time()-t0)/10);cv2.imwrite(HERE+'w/far.png',np.concatenate(a,1)[...,::-1]);cv2.imwrite(HERE+'w/near.png',np.concatenate(b,1)[...,::-1])
