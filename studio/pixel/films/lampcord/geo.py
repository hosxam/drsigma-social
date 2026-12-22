"""splats for this film: a ribbon stalk with vessels in it, an ovary with a cyst, a mosaic glass lamp"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lampcord')
from splat import *
import splat as SP
pal('lig','2a0a1c 541a30 86344a b45866 d6868a eeb2aa fcd8cc fff4ec')
pal('ligc','180620 30103a 501e54 74306a 98487e ba6e96 d8a2b8 f2dae2')
pal('ligd','08060e 14101e 241a30 382a44 4e3e58 685870 8c7e90 b4aab4')
pal('ov','4a2420 7c4a3a ae7a5c d2a47e eac8a2 f6e0c2 fdf2e0 ffffff')
pal('ovc','22061c 46102e 721c3e 9c3048 c05050 da7e6e eeb0a0 fcdcd0')
pal('ovd','08060e 150f1e 251a2e 38283e 4e3a4e 6a5464 90808a b8acb0')
pal('cy','3c1c34 6c3a50 a0647a c890a0 e4b6b8 f4d6cc fcece0 ffffff')
pal('cyc','200830 40124a 681e5c 8e2e66 b04a72 cc7488 e6a8ae f8dcda')
pal('cyd','06050c 100c1a 1c142a 2c203c 40304e 584664 80708a b2a6b6')
pal('brs','1e0e06 46260c 744412 a46a1e cc9630 eac45a fae69a fffbe0')
pal('clo','3a0c10 6e1a1e a83028 d2503a ee8058 fab088 ffe0c0 ffffff')
pal('clw','4a3420 7a5c3a ac8a5a d4b684 ecd8ac faf0d2 ffffff')
pal('stl','10161e 283440 485a68 708694 9cb0bc c6d4dc eaf2f6 ffffff')
pal('gB','041a3a 08346c 0c589c 1a86c8 50b8ea a4e2ff f0fcff');pal('gT','042a2a 085450 108478 28b49c 68dcbc bcf6dc f8fff8')
pal('gR','30040a 6a0a14 a41a1e dc3a28 fa7048 ffb488 fff0dc');pal('gO','3a1604 78340a b65a10 ee8c1c ffbc48 ffe292 fffbe4');pal('gY','40300a 80600e be9418 eec22c ffe25c fff4a4 fffef0');pal('gW','403c38 746c60 a89c88 d6cab0 f2e8d0 fffaf0 ffffff')
SP.LUT=np.array(PL)
LK2=LK
def ribbon(B,ax,phi,k=1.,pv=0.,pa=0.,cg=0.,dd=0.,fa=0.,fv=0.,w0=20.,wt=None,z0=.34,z1=.86,face=.12,beads=True,see=1.):
    """flat fold of lining with one artery and two veins in it, wrung by phi. ax (n,3) dense path, top to bottom"""
    n=len(ax);s=np.linspace(0,1,n);d=np.r_[0,np.cumsum(np.hypot(*np.diff(ax[:,:2],axis=0).T))];L=d[-1];tw=min(1.,abs(phi)/9.);zc=(z0+z1)/2;zone=np.exp(-((s-zc)/.21)**4)
    th=face+phi*s3(s,z0,z1)+.18*np.sin(s*5);W_=(w0*k if wt is None else wt*k)*(1-.50*tw*zone)*(1+.05*np.sin(s*19))
    T=np.gradient(ax,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;n1=np.stack([-T[:,1],T[:,0],0*s],1);n1/=np.linalg.norm(n1,axis=1,keepdims=True)+1e-6;n1*=np.where(n1[:,:1]*0+T[:,1:2]>0,-1,1);n2=np.cross(T,n1);n2*=np.sign(n2[:,2:3]+1e-9)
    c,sn=np.cos(th)[:,None],np.sin(th)[:,None];U=n1*c+n2*sn;Nn=-n1*sn+n2*c
    m=int(max(w0*k,np.max(W_))*2.4)+6;u=np.linspace(-1,1,m)
    base,cb,db=PN['lig'],PN['ligc'],PN['ligd'];dz=(np.arange(n)[:,None]*5+np.arange(m)[None]*3)%8/8.;pp=np.where(dz<dd,db,np.where(dz<cg*s3(s,.45,.7)[:,None],cb,base))
    Q=ax[:,None]+U[:,None]*(u[None,:,None]*W_[:,None,None]);f=np.sign(Nn[:,2])[:,None];N=(Nn*f)[:,None]+U[:,None]*(u[None,:,None]**3*.8);N/=np.linalg.norm(N,axis=-1,keepdims=True);N[...,2]=np.abs(N[...,2])
    v=light(N,30,.25)*.92+.06*np.sin(u[None]*9+s[:,None]*22+2*np.sin(s*9)[:,None])+.04*np.sin(u[None]*21+s[:,None]*7)-.20*tw*zone[:,None]*(np.abs(np.sin(th))[:,None])
    v=np.where(np.abs(u)[None]>.93,v+.20,v);B.add(Q[...,0],Q[...,1],Q[...,2],v,pp)
    def vessel(u0,r,p,ph,art):
        off=ax+U*(u0*W_*(1+.10*np.sin(s*13+ph)))[:,None]+Nn*0
        pinch=np.exp(-((s-zc)/.20)**4)
        rr=r*k*((1-.86*pa*pinch)*(1-.30*pa*s3(s,zc,zc+.12)) if art else (1-.90*pv*pinch)*(1+.45*pv*s3(s,zc+.12,zc+.26)-.25*pv*(1-s3(s,zc-.25,zc-.1))))
        def vf(v,pp,uu):
            if beads:
                q=((d/((17 if art else 20)*k)-fa) if art else (d/(20*k)+fv+ph))%1;o=q<.46;on=np.where(s>zc,1-pa*1.2 if art else 1-pv*.2,1.) if art else np.where(np.abs(s-zc)<.22,1-pv*1.2,1.)
                g=o[:,None]&(np.abs(uu)[None]<.64*np.sin(np.pi*np.clip(q/.46,0,1))[:,None]**.5)&(on[:,None]>.2);pp=np.where(g,PN['bead' if art else 'beadv'],pp);v=np.where(g,v*.8+.2,v)
            return v,pp
        for sd in(1,-1):tube(B,off+Nn*(sd*1.6*k),np.maximum(rr,.8),np.where((s>zc)&(pa>.7),PN['artd'],PN[p]) if art else np.where((s>zc)&(pv>.5),PN['veinx'],PN[p]),vf)
    vessel(-.44,3.3,'vein',.2,False);vessel(.46,3.0,'vein',.65,False);vessel(.02,3.1,'art',0.,True);return ax
_n3b=noise(256,256,2.2,8);_n9b=noise(256,256,12,16)
def ray(R,ax,C):
    rr=int(np.max(ax)+3);xx,yy=np.meshgrid(np.arange(-rr,rr+1),np.arange(-rr,rr+1));X0,Y0=np.round(C[0])+xx,np.round(C[1])+yy;Ri=R.T;d=Ri@np.array([0,0,1.])/ax;o=(np.stack([X0-C[0],Y0-C[1],0.*xx],-1)@Ri.T)/ax;a=(d**2).sum();b=(o*d).sum(-1);c=(o**2).sum(-1)-1;D=b*b-a*c;m=D>0;t=np.where(m,(-b+np.sqrt(np.maximum(D,0)))/a,0);q=o+t[...,None]*d;n=(q/ax)@R.T;n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9;return X0,Y0,t+C[2],m,q,n
def mixp(dz,a,b,c,cg,dd):return np.where(dz<dd,PN[c],np.where(dz<cg,PN[b],PN[a]))
def ovary(B,E,phi,tilt=0.,k=1.,sw=0.,cg=0.,dd=0.,nod=0.,cyst=1.):
    """hangs from E. the cyst sits low and to one side, so every turn shows"""
    R=rz(tilt)@rx(nod)@ry(phi);g=k*(1+.20*sw);E=np.array(E,float);sc=np.array([1.,1.,1.])
    # ovary body
    ax=np.array([38.,25.,25.])*g;C1=E+R@(np.array([-3.,20.,0.])*g);X0,Y0,z,m,q,n=ray(R@rz(.16),ax,C1);az=np.arctan2(q[...,0],q[...,2]);la=q[...,1];dz=BB[:z.shape[0],:z.shape[1]]+.5
    f=tn(_n3b,la*60+300,az*46+300);h=tn(_n9b,la*70+90,az*60+90);v=light(n,46,.40)+.03*f+.035*h
    # little follicles and scars on the surface
    r=np.random.default_rng(4)
    for i in range(15):
        a0,l0,r0=r.uniform(-3.1,3.1),r.uniform(-.75,.75),r.uniform(.12,.23);da=(az-a0+np.pi)%(2*np.pi)-np.pi;dd_=np.hypot(da*np.sqrt(np.clip(1-la**2,.05,1)),la-l0)/r0;w=dd_<1;v=np.where(w,v+.13-.20*dd_**2+.12*((da+la-l0)/r0<-.4),v);v=np.where((dd_>=1)&(dd_<1.22),v-.13,v)
    B.add(X0[m],Y0[m],z[m],v[m],mixp(dz,'ov','ovc','ovd',cg,dd)[m])
    if cyst<=0:return C1
    # the cyst, with a cap of stretched ovary over its top
    rc=41.*cyst*g;C2=E+R@(np.array([12.*cyst,20.+42.*cyst,5.])*g);X0,Y0,z,m,q,n=ray(R,np.array([rc*1.06,rc,rc]),C2);az=np.arctan2(q[...,0],q[...,2]);la=q[...,1];dz=BB[:z.shape[0],:z.shape[1]]+.5
    f=tn(_n3b,la*60+500,az*50+400);v=light(n,90,.55)+.012*f;tr=np.clip(n@np.array([.55,.60,-.1]),0,1);v=v+.30*tr**2.2           # light passing through
    cap=la<-.52+.13*np.sin(az*3+.5)+.06*np.sin(az*7+2);cap2=la<-.44+.13*np.sin(az*3+.5)+.06*np.sin(az*7+2)
    w1=np.abs(np.sin(az*2.5+1.3*np.sin(la*3.3+1)+.5*la));w2=np.abs(np.sin(az*4+2.2*np.sin(la*5+2)+3));ve=((w1<.055+.05*sw)|((w2<.05)&(la>-.2)))&(np.abs(la)<.93);pp=mixp(dz,'cy','cyc','cyd',cg,dd);v=np.where(ve,v-.17,v);pp=np.where(ve&(dd<.6),PN['ovc'] if cg<.5 else PN['veinx'],pp)
    v=np.where(cap,light(n,40,.35)+.05*f+.02,np.where(cap2,v-.16,v));pp=np.where(cap,mixp(dz,'ov','ovc','ovd',cg,dd),pp);B.add(X0[m],Y0[m],z[m],v[m],pp[m]);return C2
# ------------------------------------------------------------------ mosaic lamp on a cloth cord
def cordc(B,ax,phi,k=1.):
    n=len(ax);s=np.linspace(0,1,n);d=np.r_[0,np.cumsum(np.hypot(*np.diff(ax[:,:2],axis=0).T))];tw=min(1.,abs(phi)/9.);kn=np.exp(-((s-.58)/.22)**2)*tw;w=np.cumsum(1+1.4*kn);w/=w[-1]
    for i,p in enumerate(('clo','clw')):
        th=i*np.pi+w*(d[-1]*.045+phi*2.2);R=(2.5+2.6*kn)*k;P=ax+np.stack([np.sin(th)*R,0*s,np.cos(th)*R],1);tube(B,P,np.full(n,2.9*k),PN[p],lambda v,pp,u:(v+.13*np.sin(d*1.7/k)[:,None]*np.cos(u*5),pp),20)
_r=np.random.default_rng(12);NR_,NC=9,16
_cells=[]
for j in range(NR_):
    for i in range(NC):_cells.append(((i+.5*(j%2)+_r.uniform(-.22,.22))/NC*2*np.pi-np.pi,-.86+1.72*(j+.5)/NR_+_r.uniform(-.04,.04)))
_cells=np.array(_cells);_cx=np.stack([np.sin(_cells[:,0])*np.sqrt(1-_cells[:,1]**2),_cells[:,1],np.cos(_cells[:,0])*np.sqrt(1-_cells[:,1]**2)],1)
from scipy.spatial import cKDTree
_kt=cKDTree(_cx);_row=np.repeat(np.arange(NR_),NC);_col=np.tile(np.arange(NC),NR_);_cp=np.array([PN[['gR','gO','gY','gT','gB','gT','gY','gO','gR'][r]] if (c+r)%4 else PN['gW'] for r,c in zip(_row,_col)]);_cv=_r.uniform(-.09,.09,len(_cp))
def lamp2(B,E,phi,on=1.,k=1.,tilt=0.):
    """E = where cord meets the brass cap. returns the centre of the globe"""
    E=np.array(E,float);R=rz(tilt)@rx(.10)@ry(phi);rad_=44.*k
    def turned(prof,p='brs',nn=130):
        q=np.array(prof,float);u=np.linspace(0,len(q)-1,int(np.abs(np.diff(q,axis=0)).sum()*k*1.6)+6);r_=np.interp(u,range(len(q)),q[:,0]);y_=np.interp(u,range(len(q)),q[:,1]);a=np.linspace(0,2*np.pi,int(max(24,q[:,0].max()*k*8)),endpoint=False);A_,_=np.meshgrid(a,y_);dn=np.stack([np.gradient(y_),-np.gradient(r_)],1);dn/=np.linalg.norm(dn,axis=1,keepdims=True)+1e-9
        P=np.stack([np.sin(A_)*r_[:,None],np.repeat(y_[:,None],len(a),1),np.cos(A_)*r_[:,None]],-1)*k;N=np.stack([np.sin(A_)*dn[:,:1],np.repeat(dn[:,1:],len(a),1),np.cos(A_)*dn[:,:1]],-1);Q=P@R.T+E;N=N@R.T;f=N[...,2]>-.05;v=light(N,34,.5)+.07*np.sin(A_*14)*(r_[:,None]>10);B.add(Q[f][:,0],Q[f][:,1],Q[f][:,2]+1,v[f],PN[p])
    turned([(3,-2),(5,2),(5,8),(9,10),(9,13),(14,16),(21,20),(23,25),(22,28)])
    C=E+R@np.array([0,64.*k,0]);X0,Y0,z,m,q,n=ray(R,np.array([rad_]*3),C);d,i=_kt.query(q[m]/np.linalg.norm(q[m],axis=1,keepdims=True),k=2);gap=d[:,1]-d[:,0];i=i[:,0];v0=light(n,60,.45)[m];nz=n[...,2][m]
    v=v0*(.95-.45*on)+on*(.24+.40*nz**1.5)+_cv[i];p=_cp[i].copy();g=gap<.038;v=np.where(g,.18+.5*v0,v+.10*np.clip((gap-.04)*9,0,1)-.05);p=np.where(g,PN['brs'],p);sp=np.clip(n[m]@HV,0,1)**70;v=v+.5*sp;B.add(X0[m],Y0[m],z[m],v,p)
    turned([(20,100),(21,104),(15,108),(8,111),(6,114),(7,117),(4,121),(1,124)]);return C
def line(A,E,sag=0.,bend=0.,k=1.,dens=1.7):
    A,E=np.array(A,float),np.array(E,float);n=max(12,int(np.linalg.norm(E-A)*dens));s=np.linspace(0,1,n)[:,None];P=A+(E-A)*s;P[:,0]+=bend*np.sin(np.pi*s[:,0]);return P
if __name__=='__main__':
    import time;o=[];bg=bgd('100818 1c1028 2c1a3e 422858 5a3a72',3,(150,200,120));P2=2*np.pi
    for a in((0,0,0,0,0,0,1),(6.28,.6,0,.3,.5,0,1),(12.57,1,1,1,1,1,.1)):
        phi,pv,pa,sw,cg,dd,on=a;im=bg.copy();t=time.time();B=Buf();E=(150,215-9*phi/6.28,0);ribbon(B,line((150,-10,0),E),phi,1.45,pv,pa,cg,dd,.3,.2);ovary(B,E,phi,0.,1.45,sw,cg,dd);B.draw(im);print('organ',time.time()-t);o.append(im)
        im=bg.copy();t=time.time();B=Buf();E=(150,190-8*phi/6.28,0);cordc(B,line((150,20,0),E),phi,1.3);c=lamp2(B,E,phi,on,1.5);B.draw(im,7);glow(im,c,on,110);print('lamp',time.time()-t);o.append(im)
    cv2.imwrite('/home/claude/px/vid/lampcord/t/v.png',np.concatenate(o,1)[...,::-1])
