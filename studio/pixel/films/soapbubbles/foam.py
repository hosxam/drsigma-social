"""the place: a cluster of air bubbles cut open. every bubble is shaded live, so each one can shrink, peel, fill with water or soap"""
import sys;sys.path[:0]=['/home/claude/px/vid/soapbubbles','/home/claude/px']
from kit import *
ME='/home/claude/px/vid/soapbubbles/';_l=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'));SP=_l('spr')
XF,YF=X_.astype(np.float32),Y_.astype(np.float32);BMK=np.tile(B8+.5,(66,38))[:H,:W].astype(np.float32);u8=lambda a:np.clip(a,0,255).astype(np.uint8)
RN=np.random.default_rng(21).random((160,4));N3=noise(H,W,3,8).astype(np.float32);N8=noise(H,W,8,5).astype(np.float32);N20=noise(H,W,20,9).astype(np.float32)
AIR=hx('04141e 082636 0e3e50 1a5e6c 2f8688 58b0a4 94d8c0 d2f4e2 ffffff');WALL=hx('30061e 5c1036 901e4e bc3a66 dc6484 f2949c fcc4bc ffe8de');WAT=hx('061a70 0e3cb0 1f6ae6 4aa0fa 90ccff d8f0ff ffffff');SOAP=hx('a85c08 e29a16 ffcc40 fff0a0 ffffff')
def lut(p,v):return p[np.clip(np.floor(v*len(p)+(BMK-.5)*.85),0,len(p)-1).astype(np.int32)]
def sp(im,s,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BMK[(y0+b)%8:(y0+b)%8+d-b,(x0+a)%8:(x0+a)%8+e-a]<al)
    T[k]=q[...,:3][k]
def seg(a,b):
    (ax,ay),(bx,by)=a,b;dx,dy=bx-ax,by-ay;u=np.clip(((XF-ax)*dx+(YF-ay)*dy)/(dx*dx+dy*dy+1e-9),0,1);return np.hypot(XF-ax-u*dx,YF-ay-u*dy).astype(np.float32)
def backdrop(sd,pal,r0=26,glow=(150,240,200)):
    """bubbles further back: round, dim, out of the light"""
    r=np.random.default_rng(sd);P=[]
    for _ in range(4000):
        x,y=r.uniform(-20,320),r.uniform(-20,540)
        if all(math.hypot(x-a,y-b)>r0*1.55 for a,b,_ in P):P.append((x,y,r0*r.uniform(.8,1.12)))
    v=np.full((H,W),.05);
    for x,y,q in P:
        dx,dy=(XF-x)/q,(YF-y)/q;d=np.hypot(dx,dy);k=d<1;z=np.sqrt(np.clip(1-d*d,0,1));s=.20+.42*np.clip(-.48*dx-.60*dy+.64*z,0,1)+.25*np.exp(-((dx+.36)**2+(dy+.40)**2)/.03)-.20*(d>.93);v=np.where(k,s,v)
    v=v*(.30+.75*np.exp(-((XF-glow[0])**2+(YF-glow[1])**2)/(2*glow[2]**2)))+.02*N3;return ramp(np.clip(v,0,.99),hx(pal),.9).astype(np.uint8)
class G:
    def __init__(s,B,trunk,rt,sac,bg,wall=11,neck=.20,cells=(),fill=False,necks=99):
        s.fill=fill
        s.B=np.array(B,np.float32);s.n=len(B);s.wall=wall;s.bg=bg;s.cells=cells
        s.tr=seg(*trunk)-rt;s.sac=sac;s.hs=np.hypot(XF-sac[0],YF-sac[1]).astype(np.float32) if sac else None
        s.HY=[np.hypot(XF-x,YF-y).astype(np.float32) for x,y,r in B];s.TH=[np.arctan2(YF-y,XF-x).astype(np.float32) for x,y,r in B]
        s.WO=[(1+.022*np.cos(3*th+i)+.012*np.cos(7*th+i*2)).astype(np.float32) for i,th in enumerate(s.TH)];s.FO=[(.20+.13*np.cos(3*th+i*1.7)+.08*np.cos(5*th+i)).astype(np.float32) for i,th in enumerate(s.TH)]
        s.NR=np.argmin([h-r for h,(x,y,r) in zip(s.HY,B)],0);s.NK=[]
        for i_,(x,y,r) in enumerate(B):                       # door from each bubble to the nearest open space
            if sac and math.hypot(x-sac[0],y-sac[1])<sac[2]+r+25:e=(sac[0],sac[1])
            else:e=(trunk[0][0]+(trunk[1][0]-trunk[0][0])*cl((y+14-trunk[0][1])/(trunk[1][1]-trunk[0][1]+1e-9)),min(max(y+14,trunk[0][1]),trunk[1][1]))
            s.NK.append((seg((x,y),e),r*neck) if i_<necks else (np.full((H,W),999,np.float32),0.))
    def draw(s,t,op,water=0.,soap=0.,bulge=0.,strand=0.,rbc=1.,shine=1.,wob=1.):
        """op, water, soap: one number per bubble or one for all"""
        f=lambda a:np.broadcast_to(np.array(a,np.float32),(s.n,));op,water,soap=f(op),f(water),f(soap);im=s.bg.copy();mo=float(op.mean())
        d=s.tr-bulge*2-(-2.5*(1-mo));w=9.
        if s.sac:e=s.hs-(s.sac[2]*(.55+.45*mo)+bulge*2);h=np.clip(.5+.5*(e-d)/w,0,1);d=e*(1-h)+d*h-w*h*(1-h)
        out=d-s.wall
        for i,(x,y,r) in enumerate(s.B):
            o=float(op[i]);j=1+wob*.012*math.sin(t*2.3+i*1.9);e=s.HY[i]-(r*o*s.WO[i]*j+(1-o)*r*s.FO[i]);nk=s.NK[i][0]-s.NK[i][1]*(.12+.88*o)
            ww=5+5*o;h=np.clip(.5+.5*(nk-d)/ww,0,1);nk2=nk;h=np.clip(.5+.5*(nk2-e)/ww,0,1);e2=nk2*(1-h)+e*h-ww*h*(1-h);near=s.HY[i]<r*1.9
            h=np.clip(.5+.5*(e2-d)/w,0,1);dn=e2*(1-h)+d*h-w*h*(1-h);d=np.where(near,np.minimum(dn,d+0),np.minimum(d,np.where(nk<0,np.maximum(nk,s.HY[i]-r*1.9),99)))
            out=np.minimum(out,s.HY[i]-(r*(.80+.20*o)+s.wall*.95))
        out=np.minimum(out,d-s.wall*.55);out=np.minimum(out,-6) if s.fill else out;gy,gx=np.gradient(d);ins=d<0;W_=water[s.NR];S_=soap[s.NR];O_=op[s.NR]
        # wall: cut edge, lit from the upper left
        wl=~ins&(out<0);b=np.clip(d/9,0,1);lt=-(gx*.48+gy*.60);v=.50+.20*lt*(1-b)-.10*b+.05*N3+.05*N8+.05*np.sin(d*1.5)*(d<7)-.10*np.clip((out+5)/5,0,1)
        c=lut(WALL,np.where(wl,v,0));im[wl]=c[wl]
        k=(out>=0)&(out<2.2);im[k]=(20,3,18)
        # lumen: deep glassy hollow, soap-bubble colours near the rim
        k_=np.exp(np.clip(d,-60,0)/15.);n1=-gx*k_*.95;n2=-gy*k_*.95;nz=np.sqrt(np.clip(1-n1*n1-n2*n2,0,1));ld=np.clip(-.48*n1-.60*n2+.64*nz,0,1);v=.15+.62*ld-.10*(1-k_)+.03*N20+.02*N3
        c=lut(AIR,np.where(ins,v,0));im[ins]=c[ins]
        if shine>0:
            an=np.arctan2(gy,gx);ir=np.sin(d*.42+an*3+t*1.1+N20*2);k=ins&(d<-3)&(d>-19)&(ir>.35)&(BMK<.40*shine*O_);im[k]=u8(im[k]*.45+np.array([255,150,190])*.55);k=ins&(d<-3)&(d>-19)&(ir<-.55)&(BMK<.34*shine*O_);im[k]=u8(im[k]*.45+np.array([255,222,130])*.55)
        # water film
        if W_.max()>0:
            wd=(3.2+4.6*W_+1.1*np.sin(XF/6+YF/9+t*4))*(W_>0.02);k=ins&(d>-wd);v=.42+.34*lt+.05*N3+.16*(d>-1.8);c=lut(WAT,np.where(k,v,0));im[k]=c[k];e=ins&(d<=-wd)&(d>-wd-1.3)&(W_>.02);im[e]=(214,240,255)
        if S_.max()>0:
            k=ins&(d>-5.2)&(BMK<S_*1.05);v=.55+.35*lt+.12*np.sin(XF*.9+YF*.7+t*5);c=lut(SOAP,np.where(k,v,0));im[k]=c[k]
        k=(np.abs(d)<.8);im[k]=(34,4,24)
        # window light on every open bubble
        if shine>0:
            for i,(x,y,r) in enumerate(s.B):
                R=r*float(op[i])
                if R<14:continue
                q=np.hypot(XF-x,YF-y);a=s.TH[i];k=(np.abs(q-R*.66)<R*.085)&(np.abs(a+2.25+.03*math.sin(t*2+i))<.34)&(np.abs(a+2.25)>.03);im[k]=(255,255,255);k=(np.abs(q-R*.72)<R*.030)&(np.abs(a-.85)<.42)&(BMK<.8);im[k]=(214,248,240)
        # peeling: threads of water between walls that let go
        if np.max(strand)>0:
            sr=f(strand)
            for i,(x,y,r) in enumerate(s.B):
                if sr[i]<=.02:continue
                R=r*float(op[i]);
                for j in range(5):
                    a=.5+i*1.3+(j-2)*.42;px,py=x+math.cos(a)*R,y+math.sin(a)*R*.96;qx,qy=x+math.cos(math.pi+1-(a-.5-i*1.3)+i*1.3)*R,y+math.sin(math.pi+1-(a-.5-i*1.3)+i*1.3)*R*.96;mx,my=(px+qx)/2+2*math.sin(t*9+j),(py+qy)/2+3
                    if (j*37%10)/10<sr[i]:P=[np.array(bez([(px,py),(mx,my),(qx,qy)],8)).round().astype(np.int32)];cv2.polylines(im,P,False,(10,30,120),3);cv2.polylines(im,P,False,(140,206,255),1)
        # red cells squeeze along the thin walls
        if rbc>0:
            for i,(x,y,r) in enumerate(s.B):
                R=r*(.80+.20*float(op[i]))+s.wall*.42 if op[i]<.9 else r*float(op[i])+s.wall*.48;n=max(5,int(r/5.5))
                for j in range(n):
                    a=j/n*6.283+t*(.5 if i%2 else -.45)*40/r+i;px,py=x+math.cos(a)*R,y+math.sin(a)*R;ix,iy=int(px),int(py)
                    if 0<=ix<W and 0<=iy<H and 2.5<d[iy,ix] and out[iy,ix]<0:sp(im,SP['rbc'][13 if r>70 else 9][int(j+t*4)%8],px,py)
        for (x,y,a) in s.cells:sp(im,SP['cell2'],x,y+.8*math.sin(t*2+x))
        s.d=d;return im
K_=.78;sy=lambda y:(y-92)*K_+124;sx=lambda x:(x-150)*K_+150
S0=(150,sy(292),46*K_);_r=88
B1=[(98,92,38),(202,88,39),(92,176,38),(208,172,39)]+[(150+_r*math.cos(math.radians(a)),292+_r*math.sin(math.radians(a)),r) for a,r in((-14,37),(38,38),(90,38),(142,38),(194,37))]
B1=[(sx(x),sy(y),r*K_) for x,y,r in B1]
BG1=backdrop(3,'020a12 04161e 082630 0e3a42 185256 2a7068 4a9280')
CL=G(B1,((150,-30),(150,S0[1])),12,S0,BG1,wall=8)
BIG=(150,254,100);BG2=backdrop(6,'020a12 04161e 082630 0e3a42 185256 2a7068 4a9280',44)
ONE=G([BIG,(-52,130,86),(352,128,86),(-46,372,84),(346,376,84),(150,474,98),(20,-10,64),(280,-10,64)],((150,-40),(150,150)),17,None,BG2,wall=17,neck=.17,cells=((258,322,0),(40,320,0),(256,196,0),(44,190,0)),fill=True,necks=1)
if __name__=='__main__':
    import time;t0=time.time();r=np.random.default_rng(2).permutation(9)
    o=[CL.draw(1,1,.5),CL.draw(1.,[.05 if i in r[:6] else .95 for i in range(9)],.6),CL.draw(1.,.45,.5,strand=1.),CL.draw(1,1,0,1),ONE.draw(1,1,1),ONE.draw(1,[.5]+[.9]*7,1),ONE.draw(1,[.04]+[.9]*7,1),ONE.draw(1,1,0,1)];print((time.time()-t0)/8)
    cv2.imwrite(ME+'t/f.png',np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)],0)[...,::-1])
