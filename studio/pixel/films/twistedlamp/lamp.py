"""splat renderer: twisted strands, the lamp, the isolated gland. Everything is points with x,y,z(+toward viewer),value,palette."""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
X,Y=X_,Y_
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];BB=RIM-.5
LK=np.array([-.48,-.60,.64]);LK/=np.linalg.norm(LK);HV=LK+np.array([0,0,1]);HV/=np.linalg.norm(HV)
PN={};PL=[]
def pal(n,s):
    p=hx(s).astype(float);q=np.stack([np.interp(np.linspace(0,1,12),np.linspace(0,1,len(p)),p[:,i]) for i in range(3)],1);PN[n]=len(PL);PL.append(q)
pal('art','30040a 640a14 9c1620 cc2a2e ea5044 fa8468 ffc0a4 ffeee0')
pal('artd','1c0810 34121c 4e2028 6a3238 84484a 9e6462 ba8a86 d8b4ae')
pal('bead','8c1018 d02026 ff4038 ff7458 ffb090 ffe4d0 ffffff')
pal('vein','080c28 141e4e 243676 3a54a0 5a7ac6 86a4e2 b8d0f6 eef6ff')
pal('veinx','14061e 2a0c38 441a56 602c74 804490 a266ac c896ca eccfe8')
pal('beadv','1c2c70 3c5cb8 6890e8 a0c4ff dcecff ffffff')
pal('vas','3a2614 6a4a26 9a7440 c4a064 e2c68e f6e4ba fffaea')
pal('ok','3e1620 6c2c36 a05252 cc807a e6aa9e f6cdbe fee6da fffaf4')
pal('cong','1e0418 420a28 6e1434 98243e bc3e4a d8645e ec968a fccfc4')
pal('dead','08060e 14101e 241c30 382c42 504256 6a5c6c 8a7c86 b2a6aa')
pal('lob','4a1016 7e2424 b04a34 d67c4c f0ac70 fcd6a0 fff2d4')
pal('lobc','20040e 480a1a 741624 9c2a2e bc4a3e d87a62 f2b89c')
pal('lobd','06040a 100a14 1e1420 30222e 46343e 5e4a50 7c686a')
pal('epi','3e1c12 743a20 a6643a cc925c e6ba86 f6dab2 fff4e0')
pal('epid','100a10 221620 382632 503a44 6a525a 887076 aa9698')
pal('shade','06141c 0c2a36 124856 1c6c78 2c9298 54b8b4 96dcd0 e2faf0')
pal('trimm','2a1604 5c3408 92600e c68c1c eab83c fce07c fffad2')
pal('in0','0a0810 16121c 262028 383036 4c4246 64585a 80726e')
pal('in1','8a4a10 c67a1c f0ac38 ffd468 fff0a8 fffde4 ffffff')
pal('blub','1a1c26 343844 565c68 7e8690 a8b0b6 d0d6d6 f4f8f4')
pal('blon','ffd050 ffe88a fff8cc ffffff ffffff')
pal('thr','0a2a3c 125a74 1e90a8 4ac4d0 9af0ee f0ffff')
pal('brass','20120a 44280e 6e4a16 9c7424 c8a03c ecca66 fff0ae')
pal('cuff','2c0812 5a1624 8c2c34 b84c48 da7a66 f2ae92 ffe0cc')
LUT=np.array(PL);LV=12
class Buf:
    def __init__(s):s.a=[]
    def add(s,x,y,z,v,p):
        n=np.size(x);s.a.append((np.ravel(x),np.ravel(y),np.ravel(z),np.broadcast_to(np.ravel(v),n) if np.size(v)==1 else np.ravel(v),np.full(n,p) if np.size(p)==1 else np.ravel(p)))
    def draw(s,im,edge=5.,line=(16,4,12),off=(0,0)):
        x,y,z,v,p=[np.concatenate(q) for q in zip(*s.a)];ix=np.round(x+off[0]).astype(int);iy=np.round(y+off[1]).astype(int);k=(ix>=0)&(ix<W)&(iy>=0)&(iy<H);ix,iy,z,v,p=ix[k],iy[k],z[k],v[k],p[k]
        o=np.argsort(z,kind='stable');f=iy[o]*W+ix[o];I=np.full(H*W,-1);I[f]=o;I=I.reshape(H,W)
        h=I<0;u=np.roll(I,1,1);d=np.roll(I,-1,1);q=h&(u>=0)&(d>=0);I[q]=u[q];h=I<0;u=np.roll(I,1,0);d=np.roll(I,-1,0);q=h&(u>=0)&(d>=0);I[q]=u[q]
        ys,xs=np.nonzero(I>=0)
        if not len(ys):return np.zeros((H,W),bool)
        y0,y1,x0,x1=max(0,ys.min()-2),min(H,ys.max()+3),max(0,xs.min()-2),min(W,xs.max()+3);S=(slice(y0,y1),slice(x0,x1));I=I[S];m=I>=0;Z=np.where(m,z[I],-1e4);vv=v[I];pp=p[I]
        c=LUT[pp,np.clip(np.floor(np.clip(vv,0,.999)*LV+BB[S]*.95),0,LV-1).astype(int)];b=im[S];mx=cv2.dilate(Z.astype(np.float32),np.ones((3,3)));e=mx-Z>edge;b[m]=c[m].astype(np.uint8);b[e&(mx>-9e3)]=line;M_=np.zeros((H,W),bool);M_[S]=m;return M_
def light(n,sp=40,g=.42):
    d=np.clip(n@LK,0,1);h=np.clip(n@HV,0,1);r=np.clip(1-n[...,2],0,1)**2*np.clip(n[...,0]*.8+n[...,1]*.2,0,1);return .10+.62*d+g*h**sp+.14*r
def tube(B,P,r,p,vf=None,sp=46):
    """P (n,3) densely sampled, r (n,), p palette id or (n,m) array fn"""
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;n1=np.stack([-T[:,1],T[:,0],0*T[:,0]],1);n1/=np.linalg.norm(n1,axis=1,keepdims=True)+1e-6;n2=np.cross(T,n1);n2*=np.sign(n2[:,2:3]+1e-9)
    m=int(max(5,np.max(r)*2.9+3));a=np.linspace(-np.pi/2,np.pi/2,m);u=np.sin(a);N=n1[:,None]*u[None,:,None]+n2[:,None]*np.cos(a)[None,:,None];Q=P[:,None]+N*np.asarray(r)[:,None,None];v=light(N,sp);pp=np.full(v.shape,p) if np.ndim(p)==0 else np.repeat(np.asarray(p)[:,None],m,1)
    if vf is not None:v,pp=vf(v,pp,u)
    B.add(Q[...,0],Q[...,1],Q[...,2],v,pp)
def ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
s3=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
# ------------------------------------------------------------------ the cord
VE=[(1.0,2.2,4.6),(2.3,2.6,4.2),(3.9,2.0,4.8),(5.2,2.4,4.0)]      # angle, wobble, radius : four veins of the plexus
def cord(B,A,E,phi,k=1.,pv=0.,pa=0.,sw=0.,fa=0.,fv=0.,dead=0.,z0=.46,z1=.94,bend=0.,beads=True):
    """A top anchor, E end (x,y,z); phi twist in radians; pv,pa pinch of veins, artery; sw back-pressure; fa,fv bead phase"""
    A,E=np.array(A,float),np.array(E,float);L=np.linalg.norm(E-A);n=int(L*1.5+abs(phi)*26*k);s=np.linspace(0,1,n);w=s3(s,z0,z1);tw=abs(phi)/(2*np.pi);zone=np.exp(-((s-(z0+z1)/2)/.12)**2)
    ax=A+(E-A)*s[:,None];ax[:,0]+=bend*np.sin(np.pi*s);rd=(9.0*k)*(1-.26*min(1,tw)*np.exp(-((s-(z0+z1)/2)/.20)**2))*(1-.35*s3(s,.93,1.))
    def strand(a0,wob,R,ph):
        th=a0+phi*w+.35*np.sin(s*9+ph)+s*1.2;r_=rd*R*(1+.10*wob*np.sin(s*17+ph*2)*(1-.6*zone*min(1,tw)));return ax+np.stack([np.sin(th)*r_,0*th,np.cos(th)*r_],1)
    # artery
    r=3.7*k*(1-.80*pa*zone)*(1-.35*pa*s3(s,.70,.80));P=strand(0.1,.3,.86,0.);dist=s>.70;p=np.where(dist&(pa>.72),PN['artd'],PN['art'])
    def fa_(v,pp,u):
        if beads:
            q=(s*L/ (17*k)-fa)%1;b=(q<.46)&(~(dist&(pa>.72)));g=b[:,None]&(np.abs(u)[None]<.66*np.sin(np.pi*np.clip(q/.46,0,1))[:,None]**.5);pp=np.where(g,PN['bead'],pp);v=np.where(g,v*.8+.24,v)
        return v,pp
    tube(B,P,np.maximum(r,.9),p,fa_)
    for i,(a0,wb,r0) in enumerate(VE):
        rr=r0*k*(1-.88*pv*np.exp(-((s-(z0+z1)/2)/.15)**4))*(1+.55*sw*s3(s,.74,.86)-.25*pv*(1-s3(s,.2,.62)));P=strand(a0,wb,1.,i*1.7);p=np.where((s>.70)&(sw>.45),PN['veinx'],PN['vein'])
        def fv_(v,pp,u,i=i):
            if beads:
                q=(s*L/(20*k)+fv+i*.27)%1;b=(q<.42);ok=1-pv*s3(s,.55,.62) if pv>.3 else np.ones_like(s);g=b[:,None]&(np.abs(u)[None]<.55*np.sin(np.pi*np.clip(q/.42,0,1))[:,None]**.5)&(ok[:,None]>.25);pp=np.where(g,PN['beadv'],pp);v=np.where(g,v*.85+.12,v)
            return v,pp
        tube(B,P,np.maximum(rr,1.),p,fv_)
    tube(B,strand(3.1,.2,.80,5.),3.3*k*(1-.25*tw*zone),PN['vas'],lambda v,pp,u:(v-.07*(np.sin(s*L*.55)[:,None]>.6),pp))
    return ax
def cuff(B,A,k=1.):
    """cut sleeve of wrapping layers where the cord comes out"""
    th=np.linspace(0,2*np.pi,150);
    for r0,h,p,z in((17,26,PN['cuff'],0),(13.5,30,PN['epi'],0)):
        y=np.linspace(-60,h,int(80));Th,Yy=np.meshgrid(th,y);R_=(r0+.5*np.sin(Yy*.16+2*np.sin(Th*2))-2.5*(1-np.clip((h-Yy)/20,0,1))**2*0)*k;yy=Yy*k+(1.6*np.sin(Th*5)+1.0*np.sin(Th*9+1))*k*(Yy>h-3);N=np.stack([np.sin(Th),0*Th,np.cos(Th)],-1);v=light(N,30,.2)*.9+.13*np.sin(Th*26+Yy*.05+1.5*np.sin(Yy*.09))-.02;f=N[...,2]>-.05;v=np.where(Yy>h-2.2,v+.3,v)
        B.add((A[0]+N[...,0]*R_)[f],(A[1]+yy)[f],(A[2] if len(A)>2 else 0)+(N[...,2]*R_)[f]+(1 if p==PN['epi'] else 3),v[f],p)
# ------------------------------------------------------------------ the gland
AX=np.array([33.,47.,30.]);ATT=np.array([0,-45.,-7.])
_n3=noise(256,256,3,5);_n9=noise(256,256,9,6)
def tn(n,a,b):return n[(a.astype(int))%256,(b.astype(int))%256]
def gland(B,E,phi,tilt=0.,k=1.,sw=0.,cong=0.,dead=0.,side=1,nod=0.):
    """E = where the cord joins. returns nothing. cong 0..1 congested, dead 0..1 dusky"""
    ax=AX*k*(1+.24*sw*np.array([1.1,.8,1.1]));R=rz(tilt)@rx(nod)@ry(phi);C=np.array(E,float)-R@(ATT*k*(1+.19*sw));Ri=R.T
    rr=int(ax.max()+3);xx,yy=np.meshgrid(np.arange(-rr,rr+1),np.arange(-rr,rr+1));cx,cy=C[0],C[1];px=np.round(cx)+xx-cx;py=np.round(cy)+yy-cy
    d=Ri@np.array([0,0,1.])/ax;o=(np.stack([px,py,0*px],-1)@Ri.T)/ax;a=(d**2).sum();b=(o*d).sum(-1);c=(o**2).sum(-1)-1;D=b*b-a*c;m=D>0;t=np.where(m,(-b+np.sqrt(np.maximum(D,0)))/a,0);q=o+t[...,None]*d;n=(q/ax)@R.T;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9
    v=light(n,60,.40);az=np.arctan2(q[...,0]*side,q[...,2]);la=q[...,1]    # az 0 = front
    u1,u2=az*46,la*52;fine=tn(_n3,u2*2+300,u1*2+300);soft=tn(_n9,u2*2+90,u1*2+90)
    base=PN['dead'] if dead>.5 else PN['cong'] if cong>.5 else PN['ok'];pp=np.full(v.shape,base);v=v+.022*fine+.03*soft
    # soft change between states: dithered
    dz=BB[:v.shape[0],:v.shape[1]]+.5
    if 0<cong<1 and dead<=0:pp=np.where(dz<cong,PN['cong'],PN['ok'])
    if 0<dead<1:pp=np.where(dz<dead,PN['dead'],PN['cong'])
    # surface vessels
    w1=np.abs(np.sin(az*3.0+1.2*np.sin(la*4+1)+.6*la));k1=(w1<.085+.05*sw)&(np.abs(la)<.9);v=np.where(k1,v*.72-.03,v);pp=np.where(k1&(dead<.5),PN['cong'] if cong<.5 else PN['veinx'],pp)
    # window cut in the coat: lobules inside
    e=(np.abs((az-.05)/.72)**2.8+np.abs((la-.06-.10*az)/.60)**2.8)**(1/2.8)*(1+.035*np.sin(az*9+la*7));win=e<1;rim=(e>=1)&(e<1.13);v=np.where(rim,v*.8+.30,v);pp=np.where(rim,PN['vas'] if dead<.5 else PN['epid'],pp)
    X0=(az+1.25)/2.2;f=np.arctan2(la-.10,X0);sep=np.abs(np.sin(f*7.5));coil=np.sin(X0*44+3*np.sin(f*15)+f*9)*np.sin(f*46+2*np.sin(X0*19));lv=.50+.20*coil+.16*n[...,0]*-1+.08*fine-.34*(sep<.17)+.10*(sep>.6)-.42*np.clip((e-.80)/.2,0,1)*np.clip(-(n[...,0]+n[...,1])+.9,0,1)
    v=np.where(win,lv*(1-.10*cong),v);lp_=PN['lobd'] if dead>.5 else PN['lobc'] if cong>.5 else PN['lob'];pl=np.full(v.shape,lp_)
    if 0<cong<1 and dead<=0:pl=np.where(dz<cong,PN['lobc'],PN['lob'])
    if 0<dead<1:pl=np.where(dz<dead,PN['lobd'],PN['lobc'])
    pp=np.where(win,pl,pp);z=t+C[2];z=np.where(win,z-7,z);B.add((np.round(cx)+xx)[m],(np.round(cy)+yy)[m],z[m],v[m],pp[m])
    # epididymis: cap on the top, down the back edge, tail
    s=np.linspace(0,1,150);al=lp(-1.25,1.30,1);la_=np.interp(s,[0,.18,.5,.85,1],[-.72,-.86,-.05,.80,.93]);za=np.interp(s,[0,.18,.5,.85,1],[.75,1.45,1.95,1.9,1.5])*-side;cs=np.sqrt(np.clip(1-la_**2,0,1));Q=np.stack([np.sin(za)*cs,la_,np.cos(za)*cs],1)*ax*1.10;P=Q@R.T+C;r=np.interp(s,[0,.12,.3,.7,.88,1],[7,10,6,4.6,6.6,4])*k*(1+.15*sw);pe=PN['epid'] if dead>.5 else PN['cong'] if cong>.6 else PN['epi']
    tube(B,P,r,pe,lambda v,p_,u:(v+.12*np.sin(s*170)[:,None]*np.cos(u*3+2*np.sin(s*60)[:,None])-.02,p_))
    return C
# ------------------------------------------------------------------ the lamp
def cable(B,A,E,phi,k=1.,base=7.,gap=0.):
    A,E=np.array(A,float),np.array(E,float);L=np.linalg.norm(E-A);n=max(20,int(L*1.6+abs(phi)*22*k));s=np.linspace(0,1,n);tw=phi/(2*np.pi);ax=A+(E-A)*s[:,None];kn=np.exp(-((s-.62)/.20)**2)*min(1.,abs(tw)/2);dens=1+1.2*kn;w=np.cumsum(dens);w/=w[-1]
    for i,(p,r) in enumerate((('art',2.9),('vein',2.9),('vas',2.5),('vein',2.6))):
        th=i*np.pi/2+w*(base+phi*1.9);R=(4.0+3.4*kn)*k;P=ax+np.stack([np.sin(th)*R,0*s,np.cos(th)*R],1);tube(B,P,np.full(n,r*k*(1-.12*kn.max())),PN[p],lambda v,pp,u:(v+.10*np.sin(s*L*1.5)[:,None]*np.cos(u*5),pp),20)
PROF=np.array([(6,0),(7.5,2),(7.5,15),(10,17),(10.5,21),(16,25),(27,30),(38,38),(47,49),(53,62),(55,70),(57,72),(57,76)],float)
def _prof(n=165):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(PROF,axis=0).T))];u=np.linspace(0,d[-1],n);return np.interp(u,d,PROF[:,0]),np.interp(u,d,PROF[:,1])
_pr,_py=_prof();_dn=np.stack([np.gradient(_py),-np.gradient(_pr)],1);_dn/=np.linalg.norm(_dn,axis=1,keepdims=True)
_th=np.linspace(0,2*np.pi,720);_TH,_PRr=np.meshgrid(_th,_pr);_PYy=np.repeat(_py[:,None],720,1);_NR=np.repeat(_dn[:,:1],720,1);_NY=np.repeat(_dn[:,1:],720,1)
def lamp(B,E,phi,on=1.,k=1.,pitch=.30,tilt=0.):
    """E = top of the socket. returns the bulb centre"""
    M_=rz(tilt)@rx(pitch);E=np.array(E,float);th=_TH+phi
    def tf(P):return P@M_.T*k+E
    n=np.stack([np.sin(_TH)*_NR,_NY,np.cos(_TH)*_NR],-1);P=np.stack([np.sin(_TH)*_PRr,_PYy,np.cos(_TH)*_PRr],-1);Q=tf(P);N=n@M_.T;f=N[...,2]>-.02
    v=light(N,36,.5);p=np.full(v.shape,PN['shade']);p=np.where(_PYy<21,PN['brass'],p);p=np.where(_PYy>69.5,PN['trimm'],p);v=v+.05*np.cos((_TH-phi)*24)*(_PYy>26)
    a=((_TH-phi)/(2*np.pi)*6+.5)%1-.5;row=(_PYy>26)&(_PYy<69);hy=(_PYy-54)/13.;hxx=a*(2*np.pi*_PRr/6)/11.;R_=np.hypot(hxx,hy);A_=np.arctan2(hxx,-hy);star=(R_<.86)&(np.hypot(hxx-.42,hy+.26)>.70)
    e_=(R_<1.12)&~star&row&(R_<1.02)&(np.hypot(hxx-.42,hy+.26)>.56);st=star&row
    glow=PN['in1'] if on>.12 else PN['in0'];p=np.where(st,glow,p);v=np.where(st,.25+.65*on if on>.12 else .25,v);v=np.where(e_,v*.55,v)
    B.add(Q[f][:,0],Q[f][:,1],Q[f][:,2],v[f],p[f])
    # inside
    n2=-N;P2=np.stack([np.sin(_TH)*(_PRr-2),_PYy,np.cos(_TH)*(_PRr-2)],-1);Q2=tf(P2);f=(n2[...,2]>-.02)&(_PYy>28);v=(.28+.72*on*np.clip(1-(_PYy-30)/80,0,1)) if on>.12 else .20+.5*light(n2,10,.1)*.5;v=v+.05*np.cos((_TH-phi)*24);B.add(Q2[f][:,0],Q2[f][:,1],Q2[f][:,2]-1,v[f],np.full(f.sum(),glow))
    c=tf(np.array([0,58.,0]));r=13*k;g=np.linspace(-1,1,int(r*2.6)+2);gx,gy=np.meshgrid(g,g);m=gx**2+gy**2<1;nz=np.sqrt(np.clip(1-gx**2-gy**2,0,1));N=np.stack([gx,gy,nz],-1);v=light(N,30,.5)*(.8 if on<.12 else .6)+(.45*on);B.add((c[0]+gx*r)[m],(c[1]+gy*r*1.12)[m],(c[2]+nz*r)[m],v[m],np.full(m.sum(),PN['blon'] if on>.12 else PN['blub']))
    return c
def glow(im,c,on,r=70,col=(255,214,130)):
    if on<.05:return
    d=np.hypot(X-c[0],(Y-c[1]))/r;k=on*.62*np.exp(-d*d*1.4);k=np.floor(k*7+BB*.9+.5)/7;k=np.clip(k,0,1)[...,None];im[:]=np.clip(im+(np.array(col)-im*.35)*k*.75,0,255).astype(np.uint8)
def rose(im,x,y,k=1.):
    """ceiling cup"""
    for r,h,c in((21,11,(14,10,18)),(19,9,(150,112,48)),(15,7,(206,166,82))):cv2.ellipse(im,(int(x),int(y)),(int(r*k),int(h*k)),0,0,180,c,-1);
    cv2.ellipse(im,(int(x-5*k),int(y+2*k)),(int(5*k),int(2*k)),0,0,360,(250,226,150),-1)
if __name__=='__main__':
    import time
    o=[]
    bg=bgd('060a14 0c1422 142034 1e2e46 2a4060',3,(150,200,120))
    for a in((0,0,0,0,0,0,0,0),(6.28,.6,0,.3,.4,0,.0,.7),(12.57,1,1,1,1,1,1.2,0)):
        phi,pv,pa,sw,cg,dd,ti,on=a;im=bg.copy();t=time.time();B=Buf();E=(150,300-18*phi/6.28,0);cuff(B,(150,40,0),1.3);cord(B,(150,40,0),E,phi,1.35,pv,pa,sw,.3,.2,dd);gland(B,E,phi,ti,1.5,sw,cg,dd);B.draw(im);print('organ',time.time()-t);o.append(im)
        im=bg.copy();t=time.time();B=Buf();E=(150,250-14*phi/6.28,0);cable(B,(150,30,0),E,phi,1.3);c=lamp(B,E,phi,1.-pa,1.6);B.draw(im,7);rose(im,150,24,1.3);glow(im,c,1.-pa,110);print('lamp',time.time()-t);o.append(im)
    cv2.imwrite('/tmp/tl2.png',np.concatenate(o,1)[...,::-1])
