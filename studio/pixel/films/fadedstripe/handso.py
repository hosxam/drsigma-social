"""backs of two women's hands. kind 'oa' = bony nodes at the END joints, thin older skin; 'ra' = soft swelling at knuckles + middle joints + wrist, end joints clean"""
import sys;sys.path[:0]=['/home/claude/px/vid/fadedstripe','/home/claude/px/mesh']
from handrig import *
import handrig as HRG
FJ={f:[B[f'finger{f}-{j}.L'][0] for j in(1,2,3)]+[B[f'finger{f}-3.L'][1]] for f in range(1,6)}
D_=-n                                     # dorsal
G=lambda d,s:np.exp(-(d/s)**2)
def nrm(v):return v/np.linalg.norm(v)
def fax(f,j):d=nrm(FJ[f][j+1]-FJ[f][j]);dd=D_-d*(D_@d);dd=nrm(dd) if f>1 else nrm(-(n*.72-lat*.69)-d*(-(n*.72-lat*.69)@d));return d,dd,np.cross(d,dd)
def swell(r,N,kind):
    """displacement (along the skin normal) at rest positions"""
    q=np.zeros(len(r));dn=np.clip(N@D_*.5+.5,0,1)
    if kind=='ra':
        for f,am in((2,.062),(3,.066),(4,.046),(5,.040)):
            x=r-FJ[f][0]-D_*.05;q+=am*G(np.linalg.norm(x*[1,1,1],axis=1),.125)*dn
            d,dd,s=fax(f,1);x=r-FJ[f][1];al=x@d;rr=np.linalg.norm(x-al[:,None]*d,axis=1);q+=(.036 if f<5 else .028)*G(al,.082)*(rr<.13)*(.75+.35*dn)
        d,dd,s=fax(1,1);x=r-FJ[1][1];q+=.026*G(np.linalg.norm(x,axis=1),.13)
        x=r-wr-D_*.06-u*.02;q+=.050*G(np.linalg.norm(x*1.,axis=1),.21)*dn
    else:
        for f in(2,3,4,5):
            d,dd,s=fax(f,2);x=r-FJ[f][2];al=x@d;e=x@s;up=x@dd
            rr=np.hypot(e,up);near=rr<.12
            sc=1. if f<5 else .82
            for sg,a_ in((1,.040),(-1,.036)):q+=near*sc*a_*np.exp(-((al-.004*sg)/.034)**2-((e-sg*.040*sc)/.030)**2-((up-.028)/.040)**2)
            q+=near*.012*G(al,.05)*sc
            q-=near*.007*G(al-np.linalg.norm(FJ[f][2]-FJ[f][1])*-.5,.07)      # thinner between joints
        for a,b in((2,3),(3,4),(4,5)):    # hollow between the hand bones
            m=(FJ[a][0]+FJ[b][0])/2;ax=nrm(wr-m);x=r-m-D_*.05;al=np.clip(x@ax,.10,.52);q-=.024*G(np.linalg.norm(x-al[:,None]*ax,axis=1),.055)*dn
    return q
VEIN=[([(.10,.16),(.30,.13),(.48,.18),(.66,.17)],1.),([(.30,.13),(.46,.04),(.66,.01)],.9),([(.05,-.12),(.24,-.13),(.40,-.08),(.46,.04)],.9),([(.24,-.13),(.44,-.19),(.62,-.17)],.8),([(-.5,.12),(-.25,.17),(.10,.16)],.8),([(-.5,-.16),(-.2,-.10),(.05,-.12)],.7)]
def smooth(pts,k=3):
    for _ in range(k):q=np.array(pts,float);pts=[tuple(q[0])]+[tuple(z) for a0,b0 in zip(q,q[1:]) for z in(a0*.75+b0*.25,a0*.25+b0*.75)]+[tuple(q[-1])]
    return pts
def pld(a,b,pts):
    d=np.full(a.shape,9.)
    for (a0,b0),(a1,b1) in zip(pts,pts[1:]):vx,vy=a1-a0,b1-b0;q=np.clip(((a-a0)*vx+(b-b0)*vy)/(vx*vx+vy*vy+1e-12),0,1);d=np.minimum(d,np.hypot(a-a0-vx*q,b-b0-vy*q))
    return d
def shotd(kind,R,c,ext,w,h,aon=16,seed=1,sub=2,swk=1.,lx=1,**kw):
    m,r,I=build(sub=sub,**kw);rv=np.asarray(r.vertices);rn=np.asarray(r.vertex_normals)
    if kind:m=trimesh.Trimesh(m.vertices+m.vertex_normals*(swell(rv,rn,kind)*swk)[:,None],m.faces,process=False)
    IR,t,N,P=cast(m,R,np.asarray(c,float),ext,w,h);M=t>=0;s=h/ext;A=ao(IR,t,N,P,.6,aon,seed);X=P@R+c;k=M
    f_=m.faces[np.clip(t,0,None)];p0=np.zeros((h,w,3));n0=np.zeros((h,w,3));bc=trimesh.triangles.points_to_barycentric(m.vertices[f_[k]],X[k]);bc=np.clip(np.nan_to_num(bc,nan=.33),0,1);p0[k]=(rv[f_[k]]*bc[...,None]).sum(1);n0[k]=(rn[f_[k]]*bc[...,None]).sum(1)
    dors=np.clip((n0@D_-.05)/.35,0,1)*M;pix=lambda q:np.array([((np.asarray(q)-c)@R.T)[0]*s+w/2,-((np.asarray(q)-c)@R.T)[1]*s+h/2])
    best=np.full((h,w),9.);part=np.zeros((h,w),int);wri=np.zeros((h,w));red=np.zeros((h,w));bmp=np.zeros((h,w));old=kind=='oa'
    for f in range(1,6):
        for j in range(3):
            d,dd,sx=fax(f,j);L=np.linalg.norm(FJ[f][j+1]-FJ[f][j]);x=p0-FJ[f][j];al=x@d;ac=np.clip(al,0,L*(1.6 if j==2 else 1));dq=np.linalg.norm(x-ac[...,None]*d,axis=-1);z=(dq<best)&M;best[z]=dq[z];part[z]=np.where(al>(0 if j else L*.36),f*10+j,0)[z]
            if (f>1 and j>0) or (f==1 and j==2):      # skin folds over the joint
                e=x@sx;up=x@dd;g=(np.linalg.norm(x-al[...,None]*d,axis=-1)<.15)&(up>-.02)&M
                st=(-.052,-.032,-.012,.010,.031,.050) if j==1 or f==1 else (-.022,-.004,.016)
                if kind=='ra' and j==1:st=(-.030,0,.030)
                for i,o_ in enumerate(st):wri+=g*(1. if kind!='ra' else .55)*np.exp(-((al-o_-(.6*(1 if o_>0 else -1)*(abs(o_)+.004)/.05)*e*e*6*-1+.004*np.sin(e*70+i))/.0062)**2)*np.exp(-(e/(.062-.0004*i))**4)
                if kind=='ra' and j==1:red+=g*G(al,.075)*.55
    a_=(p0-wr)@u;b_=(p0-wr)@lat
    if kind=='ra':
        for f in(2,3,4,5):red+=M*G(np.linalg.norm(p0-FJ[f][0]-D_*.06,axis=-1),.115)*.60
        red+=M*G(np.linalg.norm(p0-wr-D_*.08,axis=-1),.17)*.32
    for f in(2,3,4,5):       # tendons
        k0=((FJ[f][0]-wr)@u,(FJ[f][0]-wr)@lat);dt=pld(a_,b_,[k0,(.02,k0[1]*.30)]);bmp+=(.016 if old else .007 if kind is None else .003)*G(dt,.022)*dors*np.clip((a_-.02)/.2,0,1)
    ve=np.zeros((h,w))
    for pts,am in VEIN:ve=np.maximum(ve,am*G(pld(a_,b_,smooth(pts)),.017)*dors)
    bmp+=ve*(.017 if old else .004);sp=np.zeros((h,w))
    if old:q=vn(p0,17,31)+.35*vn(p0,40,5);sp=np.clip((q-.62)/.14,0,1)*dors
    fine=(.0030 if old else .0012)*vn(p0,34,2)+(.0022 if old else .0009)*vn(p0*[1,1,1],80,4)
    nail=np.zeros((h,w),int);ne=np.zeros((h,w),bool);lun=np.zeros((h,w))
    for f in range(1,6):
        q=I['jp'][f];d=q[3]-q[2];L=np.linalg.norm(d);d=d/L;D=-I['nd'][f] if f>1 else -(I['W'][:3,:3]@(n*.72-lat*.69));D=D-d*(D@d);D/=np.linalg.norm(D);S2=np.cross(d,D);x=X-q[2];al=x@d;ee=x@S2;up=x@D;Wd=.056 if f in(2,3,4) else .045 if f==5 else .068;a0,a1=L*.36,L*.92;ca=(al-(a0+a1)/2)/((a1-a0)/2);kk=(np.abs(ca)**3.2+np.abs(ee/Wd)**2.6)**(1/2.9);reg=M&(part//10==f)&(up>.008)&(al>0)&(np.linalg.norm(x,axis=-1)<L*1.6);nail[reg&(kk<1)]=f;ne|=reg&(kk>=1)&(kk<1.22);lun=np.where(reg&(kk<1)&(ca<-.55),1,lun)
    ht=np.where(M,fine*(nail==0)+bmp-.0125*np.clip(wri,0,1)*(nail==0),0);gy,gx=np.gradient(gaussian_filter(ht,.5));N2=N.copy();N2[...,0]-=gx*s;N2[...,1]+=gy*s;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    Lk=nrm(np.array([-.50*lx,.58,.64]));Hh=nrm(Lk+np.array([0,0,1]));dif=np.clip(N2@Lk,-.2,1);spc=np.clip(N2@Hh,0,1)
    v=.09+.64*np.clip(dif*.88+.12,0,1)*(.35+.65*A)+.15*A+.08*np.clip(N2@np.array([.8*lx,-.3,.3]),0,1)+(.07 if old else .12)*spc**20-.15*np.clip(wri,0,1)*(nail==0)-.05*sp
    v=np.where(nail>0,v*.9+.10+.22*spc**40+.05*lun,v);z=np.where(M,P[...,2],-9);e=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=M&((np.roll(z,(dy,dx),(0,1))-z)>.055);e|=M&~np.roll(M,(dy,dx),(0,1))
    return dict(z=np.where(M,P[...,2],-9).astype(np.float32),v=np.where(M,v,0).astype(np.float32),m=M,e=e,red=np.clip(red,0,1).astype(np.float32),ve=ve.astype(np.float32),sp=sp.astype(np.float32),nail=nail,ne=ne,part=part.astype(np.int8),a=a_.astype(np.float16),jp={f:[pix(p) for p in q] for f,q in I['jp'].items()},wr=pix(wr))
# two different skins
P_OA=hx('260f0e 451d17 673225 8b4a34 a96546 c1805c d69c78 e8b998 f4d4b8 ffebd6');P_OAv=hx('241418 402830 5e3e46 7c5858 987068 b08884 c4a09c d6b6b0 e6cec4 f4e6dc');P_OAs=hx('24100c 3e1c12 5a2e1c 78442a 905a3a a8724e be8c66 d2a684 e4c2a6 f4dcc8')
P_RA=hx('1e0a0c 3a1614 5c281e 7e3e2a 9c563a b66e4c cc8a62 e0a880 f0c8a4 fce6cc');P_RAr=hx('220a0e 44161a 6a2622 903a30 b04e42 cc6250 dc7660 e88e76 f2ac94 f8c8b4')
def paint(o,kind):
    h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ix=np.clip(np.floor(np.clip(o['v'],0,.999)*10+bb*.62),0,9).astype(int)
    if kind=='oa':
        im=P_OA[ix];im=np.where((o['ve']*.8+bb*.7>.52)[...,None],P_OAv[ix],im);im=np.where((o['sp']+bb*.6>.55)[...,None],P_OAs[ix],im)
    else:im=P_RA[ix];im=np.where((o['red']+bb*.8>.50)[...,None],P_RAr[ix],im)
    k=o['nail']>0;im[k]=np.clip(im[k]*.72+np.array([255,224,214] if kind!='oa' else [246,226,200])*.28,0,255);im[o['ne']]=im[o['ne']]*.72;im[o['e']]=(30,10,18);return np.clip(im,0,255).astype(np.uint8)
# poses : k 0 open, .5 stuck halfway, 1 full fist
OPEN={2:(4,9,5),3:(5,10,6),4:(7,12,7),5:(9,13,7),1:(-4,4,8)};FIST={2:(80,98,62),3:(84,100,64),4:(86,100,64),5:(86,98,62),1:(18,38,52)}
SO=dict(SPR);SF={2:0,3:0,4:-1,5:-2,1:0}
def pose(k,kind='ra',fing=None,flex=-8):
    m=lambda a,b,z:a*(1-z)+b*z;K={f:(fing or {}).get(f,k) for f in range(1,6)}
    o0={f:tuple(x+(y if kind=='oa' else 6) for x,y in zip(OPEN[f],(3,6,6))) for f in OPEN}
    c={f:tuple(m(a,b,K[f]) for a,b in zip(o0[f],FIST[f])) for f in OPEN};s={f:m(SO[f],SF[f],K[f]) for f in SO};return dict(curl=c,spr=s,op=(42*K[1],-8*K[1]),flex=m(flex,-22,k))
CAMA=lambda tilt=.32,down=.35:Rv(u,D_+lat*tilt+u*down)
if __name__=='__main__':
    import time;t0=time.time();I=[]
    for kind in('oa','ra'):
        for k in(0,.5,1.):o=shotd(kind,CAMA(),wr+u*.62,2.35,300,360,8,**pose(k,kind));q=paint(o,kind);q[~o['m']]=(60,80,96);I.append(q)
    print(time.time()-t0);cv2.imwrite('/home/claude/px/vid/fadedstripe/t/h1.png',np.concatenate([np.concatenate(I[:3],1),np.concatenate(I[3:],1)],0)[...,::-1])
