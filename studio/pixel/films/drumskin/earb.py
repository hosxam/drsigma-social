"""HIS LEFT EAR cut open from the front: canal on the viewer's right, leaning drum, the small air room with three bones, the tube down to the back of the nose.
built with x = lateral to medial, then mirrored. 1 unit = PP px. canvas 470 x 800"""
from bed import *
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter as gf
def ss(t,a,b):k=np.clip((t-a)/(b-a),0,1);return k*k*(3-2*k)
PP=470;CW_,CH_=470,800;CEN=np.array([.50,-.27,0.]);YAW,PIT=20,8
ECAM=camera(-YAW,PIT,PP,(-CEN[0],CEN[1],0))
Q.update(ebone=hx('241a34 40304e 64506a 8a7284 b0989a d0bcb0 e8dac6 f6eedc fffaf0 ffffff ffffff'),muco=hx('2c0618 540e28 80203a a83a4c c85a62 e07e7c f0a298 f8c4b4 fde0d2 fff2ea ffffff'),swol=hx('32040e 640a18 961426 c02634 de4444 f06a5c fa927c fdb8a0 fed8c6 fff0e6 ffffff'),
 drumc=hx('3a3a5c 5a5c80 7e84a4 a2a8c0 bec4d4 d4d8e2 e6e8ee f4f4f6 fcfcfc ffffff ffffff'),drumr=hx('3a0410 5c0a1a 84142a a82232 c43438 da4c44 ea6a54 f48c6c fcb090 fed4b8 ffeeda'),ossi=hx('3a2c34 645058 927a72 baa28e d8c4a8 ecdec4 f8f0de fffaf0 ffffff ffffff ffffff'),cartl=hx('123040 1e4c5e 2e6e7e 4a909a 70b0b4 9accca c0e2de deF2ee f4fcfa ffffff ffffff'))
def cap3(p,a,b,ra,rb):
    a,b=np.array(a,float),np.array(b,float);ab=b-a;q=np.clip(((p-a)@ab)/(ab@ab),0,1);return np.linalg.norm(p-a-q[...,None]*ab,axis=-1)-(ra+(rb-ra)*q)
def smn(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
ZC=-.030
CAN=[(-.10,.265),(.06,.255),(.17,.225),(.27,.190),(.355,.170)]
TUB=[(.585,.075),(.640,.010),(.690,-.085),(.735,-.205),(.775,-.335),(.815,-.465),(.850,-.590),(.875,-.680)]
TR=[.050,.036,.027,.024,.026,.031,.038,.052]
def dcan(p):return np.min([cap3(p,(*a,ZC),(*b,ZC),.118,.118) for a,b in zip(CAN,CAN[1:])],0)
def droom(p):
    e=lambda c,r:(np.sqrt((((p-np.array(c))/np.array(r))**2).sum(-1))-1)*min(r)
    return smn(smn(e((.515,.170,ZC),(.118,.165,.150)),e((.468,.350,ZC),(.128,.085,.110)),.05),e((.440,.165,ZC),(.085,.160,.13)),.03)
def dtub(p,s=0.,out=0.):
    """s: how far the lining has swollen shut"""
    r=lambda i:TR[i]*(1-.93*s*float(np.interp(i,[0,1,2,6,7],[.35,.9,1,1,.55])))+out;return np.min([cap3(p,(*a,ZC),(*b,ZC),r(i),r(i+1)) for i,(a,b) in enumerate(zip(TUB,TUB[1:]))],0)
def dnose(p):
    e=lambda c,r:(np.sqrt((((p-np.array(c))/np.array(r))**2).sum(-1))-1)*min(r);return smn(e((.99,-.86,-.02),(.16,.26,.20)),e((.90,-.75,-.02),(.07,.08,.09)),.05)
def dprom(p):return np.linalg.norm((p-np.array([.660,.150,ZC-.02]))/np.array([.055,.085,.10]),axis=-1)*.06-.06     # promontory
def vol(s=0.,x=(-.06,1.20),y=(-1.16,.62),z=(-.34,0.),h=.0052):
    g=[np.arange(a,b+h,h) for a,b in(x,y,z)];P=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32);c=dcan(P);c=np.where(P[...,0]>.42,9.,c);r=np.maximum(droom(P),-dprom(P));t=dtub(P,s);n=dnose(P);cav=np.minimum(smn(r,t,.02),n);cav=np.minimum(cav,np.where(P[...,0]<.41,c,9.));box=np.max([P[...,2]-z[1]+1.5*h,z[0]-P[...,2]+1.5*h,x[0]+1.5*h-P[...,0],P[...,0]-x[1]+1.5*h,y[0]+1.5*h-P[...,1],P[...,1]-y[1]+1.5*h],0)
    f=np.maximum(-cav,box);V,F,_,_=marching_cubes(f,0.,spacing=(h,)*3);V=V+np.array([x[0],y[0],z[0]]);return V,F
mir=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*np.array([-1,1,1]),np.asarray(m.faces)[:,::-1],process=False)
DC_=np.array([.385,.165,ZC]);LEAN=math.radians(24)          # top edge towards the canal opening
def dframe():ax=np.array([math.cos(LEAN),math.sin(LEAN),0]);up=np.array([-math.sin(LEAN),math.cos(LEAN),0]);return ax,up
def dprof(r,k):
    """displacement along +ax (towards the room). k=-1 healthy cone .. 1 bulging out into the canal"""
    a=.040*(1-r)**1.15*(r<1);b=-.105*np.clip(1-r**2.3,0,1)**.85;q=(k+1)/2;return a*(1-q)+b*q
def drum(k,half=True,R=.150,th=.022):
    ax,up=dframe();lat=np.array([0,0,1.])
    def f(sd):
        def g(u,v):
            a=v*(math.pi if half else 2*math.pi)+(math.pi if half else 0);d=float(dprof(np.array(u),k))+sd*th/2;o=DC_+ax*d+up*(R*u*math.cos(a+math.pi/2*0))*1.0+lat*(.106*u*math.sin(a));o[2]=min(o[2],-.002) if half else o[2];return o
        return grid(g,26,60)
    cap=grid(lambda u,v:(lambda r_:DC_+ax*(float(dprof(np.array(abs(r_)),k))+(v-.5)*th)+up*(R*r_)+np.array([0,0,-ZC-.004]))(u*2-1),60,4)
    return cat(f(1),f(-1),cap)
def dpt(k,r,a=0.,off=0.):
    ax,up=dframe();return DC_+ax*(float(dprof(np.array(abs(r)),k))+off)+up*(.150*r)
def tubm(pts,rs,n=14):
    S=[];pts=np.asarray(pts,float);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];u=np.linspace(0,t[-1],40);p=np.stack([np.interp(u,t,pts[:,i]) for i in range(3)],1);p=gf(p,(2,0),mode='nearest');r=np.interp(u,t,rs);T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T,[0,0,1.]);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);th=np.linspace(0,2*np.pi,n,endpoint=False)
    m=loft([p[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(40)]);return cat(m,ball(p[0],(r[0],)*3),ball(p[-1],(r[-1],)*3))
def ossicles(k):
    """malleus (handle in the drum), incus, stapes in the oval window"""
    um=dpt(k,-.02,off=.010);tp=dpt(k,.80,off=.010);h=tp-um;z=lambda p,dz:np.array([p[0],p[1],ZC+dz]);tilt=(k+1)/2
    head=np.array([.408-.008*tilt,.372,ZC-.004]);mal=cat(tubm([z(um,.034),z((um+tp)/2,.034),z(tp,.030),z(tp+(head-tp)*.45,.012),head],[.009,.011,.013,.013,.016]),ball(head,(.034,.041,.034)),ball(z(tp+np.array([-.010,.004,0]),.032),(.013,.012,.012)))
    ib=np.array([.486,.362,ZC-.012]);le=np.array([.560,.205,ZC-.004]);inc=cat(ball(ib,(.038,.036,.032)),tubm([ib,(.522,.305,ZC-.008),(.548,.250,ZC-.004),le],[.026,.016,.011,.010]),tubm([ib,(.545,.388,ZC-.05)],[.024,.010]),ball(le+np.array([.006,-.004,0]),(.013,.012,.012)))
    fx=.630;sta=cat(tubm([le+np.array([.010,-.004,0]),(.592,.198,ZC)],[.009,.008]),tubm([(.592,.198,ZC),(.606,.226,ZC),(fx,.232,ZC)],[.007,.006,.007]),tubm([(.592,.198,ZC),(.606,.170,ZC),(fx,.164,ZC)],[.007,.006,.007]),ball((fx+.004,.198,ZC),(.010,.045,.034)));return mal,inc,sta
def paintear(d,s=0.):
    """bone, lining, cartilage on the cut face; wet lining in the hollows"""
    nm=np.array(d['names']+[''])[d['pid']];X=d['X']*np.array([-1,1,1]);h,w=nm.shape;b=B5(h,w);k=(nm=='blk')&~d['e'];im=d['im'];N=d['N'];v=.07+.44*np.clip(N@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac']+.14*np.clip(1-N[...,2],0,1)**2.2*np.clip(N@np.array([.85,-.1,-.2])+.25,0,1);P=np.stack([X[...,0],X[...,1],np.full((h,w),ZC)],-1)
    ys,xs=np.nonzero(k);q=P[ys,xs];c=np.full((h,w),9.);r=c.copy();t=c.copy();n_=c.copy();to=c.copy();c[ys,xs]=np.where(q[:,0]<.42,dcan(q),9);r[ys,xs]=np.maximum(droom(q),-dprom(q));t[ys,xs]=dtub(q,s);to[ys,xs]=dtub(q);n_[ys,xs]=dnose(q);cut=k&(X[...,2]>-.012)
    a1=vn(X,9,3);a2=vn(X,26,5);a3=vn(X,70,8);cell=np.abs(vn(X,17,11)+.35*vn(X,34,12));Z=lambda m,p,vv:im.__setitem__(m,Q[p][np.clip(np.floor(np.clip(vv,0,.999)*11+b*.85),0,10).astype(int)][m])
    deep=np.minimum(np.minimum(c,r),np.minimum(to,n_));x,y=X[...,0],X[...,1]
    # soft tissue takes over from bone lower down along the tube and at the outer canal
    soft=ss(y+.25*(x-.7)+.02*a1,-.10,-.20);outer=ss(.17-x+.015*a1,0,.02)*(y>-.2)
    spg=(cell<.12)&(deep>.050)&(soft<.5)&(outer<.5);vb=.50+.10*a1+.05*a2+.03*a3-.18*np.exp(-np.clip(deep-.03,0,9)/.05)*0+.10*np.exp(-((deep-.034)/.012)**2)
    Z(cut,'ebone',vb+.06);Z(cut&~spg&(cell<.17)&(deep>.050),'ebone',vb+.20);Z(cut&spg,'plum',.20+.25*cell/.12+.06*a2)
    m=cut&(soft>.5);str_=np.sin((x*1.0+y*.32)*150+3*a1);Z(m,'muco',.15+.045*str_+.07*a1+.03*a3);ct=m&(to>.026)&(to<.062)&((x-.70)*.3+y*.05>-.2)&(x>np.interp(y,[t_[1] for t_ in TUB[::-1]],[t_[0] for t_ in TUB[::-1]]));Z(ct,'cartl',.52+.08*a2+.10*np.clip((to-.03)*30,-1,1))
    m=cut&(outer>.5);Z(m,'muco',.20+.07*a1+.04*a3);m=cut&(outer>.5)&(c<.075+.012*a1);Z(m,'cartl',.46+.09*a1+.05*a3);m=cut&(x<.155)&(c<.030);Z(m,'must',.62+.14*a2)
    # linings on the cut
    m=cut&(c<.017);Z(m,'pinkb',.72+.05*a3);m=cut&(np.minimum(r,n_)<.016);Z(m,'muco',.60+.07*a3-.15*(np.minimum(r,n_)>.012));m=cut&(to<.015)&(np.minimum(r,n_)>.004);Z(m,'swol' if s>.4 else 'muco',.62-.12*s+.05*a3-.18*(np.abs(to-.012)<.003)+(.05+.05*s)*np.sin(y*95+4*a2)-.28*s*np.exp(-(np.maximum(t,0)/.004)**2)*(to<0))
    dk=cut&(np.abs(deep-.017)<.0032)&(deep>0);im[dk]=(im[dk]*.55).astype(np.uint8)
    # inside the hollows
    ins=k&~cut;m=ins&(c<np.minimum(np.minimum(r,to),n_))&(x<.41);Z(m,'pinkb',v*.92+.04+.03*a2);m=ins&~m;ve=np.abs(vn(X,13,21))<.045;Z(m,'muco',v*.94+.03+.03*a2);z=m&ve;im[z]=np.clip(im[z]*np.array([.92,.62,.62]),0,255);m=m&(to<np.minimum(r,n_))&(y<.035)&(y>-.66);Z(m,'swol' if s>.4 else 'muco',v+.05+.05*a2+.05*np.sin(y*120))
    im[d['e']&(nm=='blk')]=(26,6,24);d['im']=im;d['cut']=cut;return d
def parts_ear(k,s,V=None,x=None,y=None):
    a={}
    if x is not None:a.update(x=x)
    if y is not None:a.update(y=y)
    v,F=vol(s,**a) if V is None else V;m=trimesh.Trimesh(v*np.array([-1,1,1]),F[:,::-1],process=False);mal,inc,sta=ossicles(k);D=mir(drum(k));kk=(k+1)/2;mix_=(Q['drumc']*(1-kk)+Q['drumr']*kk);return [(m,None,Q['ebone'],'x','blk'),(D,None,mix_,'gloss','drum'),(mir(mal),None,Q['ossi'],'gloss','mal'),(mir(inc),None,Q['ossi'],'gloss','inc'),(mir(sta),None,Q['ossi'],'gloss','sta')]
def rend(k,s,V=None):
    d=render(parts_ear(k,s,V),ECAM,CW_,CH_,aon=AO,aol=.16,edge=.012,line=(26,6,24));return paintear(d,s)
def plane():
    """for every pixel the point of the cut plane behind it, and what is hollow there"""
    j,i=np.meshgrid(np.arange(CW_)+.5-CW_/2,-(np.arange(CH_)+.5-CH_/2));R0=ECAM['R'];q=np.stack([j/PP,i/PP,0*j],-1);D=R0.T@np.array([0,0,1.]);X=q@R0+ECAM['c'];t=(ZC-X[...,2])/D[2];X=X+t[...,None]*D;X=X*np.array([-1,1,1]);return X
KS=np.linspace(-1,1,9);SS=np.linspace(0,1,6)
if __name__=='__main__':
    import geo
    if T_:
        a=[rend(-1,0),rend(1,1)];print(time.time()-t0);geo.show([(d['im'],d['m']) for d in a],HERE+'t/ear.png',2)
    else:
        o=dict(tub=[],dr=[]);V=None
        for s in SS:V_=vol(s);V=V_ if V is None else V;o['tub'].append(rend(-1,s,V_)['im']);print('s',s,time.time()-t0,flush=True)
        for k in KS:o['dr'].append(rend(k,0,V)['im']);print('k',k,time.time()-t0,flush=True)
        X=plane();P=X.reshape(-1,3);sh=(CH_,CW_);o['x']=X[...,0].astype(np.float32);o['y']=X[...,1].astype(np.float32);o['room']=np.maximum(droom(P),-dprom(P)).reshape(sh).astype(np.float32);o['can']=np.where(X[...,0]<.42,dcan(P).reshape(sh),9).astype(np.float32);o['tubd']=[dtub(P,s).reshape(sh).astype(np.float32) for s in SS];o['nose']=dnose(P).reshape(sh).astype(np.float32)
        ax,up=dframe();r=(X-DC_)@up/.150;d=(X-DC_)@ax;o['side']=[np.where(np.abs(r)<1,d-dprof(np.abs(r),k),np.where(X[...,0]>.40,1,-1)).astype(np.float32) for k in KS]
        W1('ear',o)
