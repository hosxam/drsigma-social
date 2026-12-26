from bake import *
import rend as R_
SKIN=hx('2a0d12 4c1a1c 74302a 9a4a38 ba664a d48660 e6a67c f2c29a fadcb8 fff0d8')
SLEEVE=hx('1c1030 2e1a4c 46286a 604088 7a5aa6 967ac2 b29ad8 ccbcea e2d6f6 f2ecff')
GLOVE=hx('081a34 0e2c54 164474 225e94 327ab2 4a98cc 6ab4e0 96d0ee c4e8f8 eefaff')
BL=hx('0a1226 13203e 1e3258 2c4a7a 3c659c 5283ba 72a2d0 98c0e2 bcd8ee dceaf6 f6fbff')
STR=hx('2a2e44 484e68 686e84 888ea0 a6acba c0c6d0 d6dae2 e8ebf0 f4f6f8 ffffff')
Z0={f:(4,6,4) for f in (2,3,4,5)}
def hand3(curl,spr,dev=0.,flex=0.,splint=False,ycut=-.8):
    m,r,I=build(curl=curl,spr=spr,dev=dev,flex=flex)
    V=tocm(m.vertices);c0=tocm(r.vertices);c=c0[r.faces].mean(1);F=np.asarray(m.faces)[:,::1]
    mm=trimesh.Trimesh(V,F,process=False)
    if mm.volume<0:F=F[:,::-1]
    N_=trimesh.Trimesh(V,F,process=False).vertex_normals
    thm=(c[:,0]-2.55-.12*(c[:,1]-3)>0)&(c[:,1]>2.4)
    def sub(sel,off=0.):
        q=trimesh.Trimesh(V+N_*off,F[sel],process=False);q.remove_unreferenced_vertices();return q
    keep=c[:,1]>ycut
    out=dict(rest=sub(keep&~thm),thumb=sub(keep&thm))
    if splint:
        ip=np.array([5.62,7.9,-3.63]);mp=np.array([3.92,5.08,-2.23]);td=(ip-mp)/np.linalg.norm(ip-mp);lon=(c-ip)@td
        t2=(c[:,0]-2.55-.12*(c[:,1]-3)>0)&(c[:,1]>2.4)&(c[:,2]<.4-.35*(c[:,0]-2.5))
        sel=(c[:,1]>-7.6)&np.where(t2,lon<.15,c[:,1]<5.6)
        st=np.zeros(len(c),bool)
        for a,b in [(-6.6,-5.4),(-3.6,-2.4),(-.8,.4)]:st|=(c[:,1]>a)&(c[:,1]<b)
        out['splint']=sub(sel,.30);out['strap']=sub(sel&st,.46)
    W=I['W'];jp={f:[tocm(p) for p in q] for f,q in I['jp'].items()}
    return out,jp,N_
def sleeve_tube(y1=-.3,y0=-16,r=2.5):
    ys=np.linspace(y0,y1,70);el=np.array([0,0,0.])
    P=np.stack([np.interp(ys,[-16,-8,-1],[.9,.4,.15]),ys,np.interp(ys,[-16,-8,-1],[-.5,-.45,-.45])],1)
    rr=np.interp(ys,[-16,-8,-2,0],[4.6,3.7,r+.35,r+.25])*(1+.035*np.sin(ys*2.3)*np.sin(ys*.9))
    rr[-5:]*=1.10
    a=tube(P,rr,40)
    V=a.vertices.copy();c=np.stack([np.interp(V[:,1],ys,P[:,0]),V[:,1],np.interp(V[:,1],ys,P[:,2])],1);d=V-c;d[:,2]*=.82;return trimesh.Trimesh(c+d,a.faces,process=False)
def rz(a):a=np.radians(a);return np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
def shot(parts,Rm,c,ppm,w,h,**k):
    P_=dict((n,m) for n,m,p in parts);th=None
    if 'thumb' in P_:
        a=P_['rest'];b=P_['thumb'];both=trimesh.Trimesh(np.r_[a.vertices,b.vertices],np.r_[a.faces,b.faces+len(a.vertices)],process=False)
        th=ren([('t',b,SKIN)],Rm,c,ppm,w,h,aon=2,edge=.55);parts=[('rest',both,SKIN)]+[p for p in parts if p[0] not in('rest','thumb')]
    d=ren(parts,Rm,c,ppm,w,h,aon=16,aol=2.0,edge=.55,bump=.7,**k);tm=(th['m']&(th['z']>=d['z']-.08)) if th is not None else d['m']&False
    return dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),thumb=tm,d=d)
def scoop():
    o={}
    for name,spr,curl in (('wide',{1:20,2:6,3:1,4:-4,5:-9},{**Z0,1:(-6,0,0)}),('safe',{1:-26,2:2,3:0,4:-1,5:-3},{2:(14,22,10),3:(14,22,10),4:(14,22,10),5:(14,22,10),1:(10,8,6)})):
        H,jp,_=hand3(curl,{f:spr[f] for f in range(1,6)})
        parts=[('rest',H['rest'],SKIN),('thumb',H['thumb'],SKIN),('sl',sleeve_tube(),SLEEVE)]
        # fingers point up and inwards
        Rm=rz(-14)
        d=shot(parts,Rm,(1.0,1.0,0),10.2,340,520)
        q=d.pop('d');d['wr']=px(q,(.6,-.2,.8));d['base']=px(q,(2.6,2.0,.4));d['tip']=px(q,jp[1][3]);o[name]=d
    dump('scoop',o);return o
def rotv(a,b):
    """rotation matrix with columns = images of x,y,z"""
    x=norm(a);y=np.asarray(b,float);y=norm(y-x*(x@y));return np.stack([x,y,np.cross(x,y)],1)
def fink():
    o=[]
    R_.Lk=norm((-.5,-.6,.62));R_.Hh=norm(R_.Lk+[0,0,1])   # image is flipped upside down afterwards
    Rm=rz(-90)@np.eye(3)
    ex,ejp,_=hand3({2:(62,70,45),3:(66,75,45),4:(68,75,45),5:(70,75,45),1:(8,18,22)},{1:14,2:2,3:0,4:-2,5:-4},ycut=-.3)
    for dev in (0.,-9.,-18.,-27.):
        H,jp,_=hand3({2:(10,14,8),3:(14,18,10),4:(18,22,12),5:(22,24,12),1:(10,12,10)},{1:0,2:3,3:0,4:-2,5:-4},dev=dev)
        a,b=jp[1][1],jp[1][3];axis=norm(b-a);grip=a*.4+b*.6
        # the cylinder inside the examiner's curled hand lies along their x axis
        A_=rotv((1,0,0),(0,1,0));B_=rotv(axis,(-.55,.25,-.8))
        Q=B_@A_.T;ctr=np.array([.3,8.0,-2.6])
        mv=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-ctr)@Q.T+grip,m.faces,process=False)
        sl=sleeve_tube(.0,-18,2.6)
        parts=[('rest',H['rest'],SKIN),('thumb',H['thumb'],SKIN),('sl',sleeve_tube(),SLEEVE),('g1',mv(ex['rest']),GLOVE),('g2',mv(ex['thumb']),GLOVE),('es',mv(sl),STR)]
        d=shot(parts,Rm,(4.2,3.0,0),15.5,340,520);q=d.pop('d')
        e=px(q,(2.3,.4,.3));d['sty']=np.array([e[0],520-e[1]]);e=px(q,jp[3][3]);d['tip']=np.array([e[0],520-e[1]])
        d['im']=d['im'][::-1].copy();d['m']=d['m'][::-1].copy();d['thumb']=d['thumb'][::-1].copy();o.append(d)
    R_.Lk=norm((-.50,.60,.62));R_.Hh=norm(R_.Lk+[0,0,1])
    dump('fink',o);return o
def splint():
    H,jp,_=hand3({2:(12,16,8),3:(16,20,10),4:(20,24,12),5:(22,26,12),1:(0,0,0)},{1:0,2:4,3:0,4:-3,5:-6},splint=True,ycut=-7.2)
    o={}
    for n,extra in (('bare',[]),('on',[('splint',H['splint'],BL),('strap',H['strap'],STR)])):
        parts=[('rest',H['rest'],SKIN),('thumb',H['thumb'],SKIN),('sl',sleeve_tube(-6.8),SLEEVE)]+[e for e in extra if e[0]!='strap']
        Rm=np.array([[.90,0,-.43],[0,1,0],[.43,0,.90]])
        d=shot(parts,Rm,(1.2,2.0,0),15.5,300,520);q=d.pop('d')
        if extra:
            X=q['X'];y=X[...,1];k=d['pid']==parts.index(next(p for p in parts if p[0]=='rest'))
            sp=d['m']&(np.abs(d['im'].astype(int)[...,2]-d['im'].astype(int)[...,0])>25)&(d['im'][...,2]>d['im'][...,0])&(y>-7.4)
            off=sp&(y>5.0)&(X[...,0]<2.6);d['im'][off]=o['bare']['im'][off]
            g=d['im']@np.array([.3,.59,.11]);st=np.zeros_like(sp)
            for a_,b_ in [(-6.4,-5.3),(-3.5,-2.4),(-.8,.3)]:st|=sp&(y>a_)&(y<b_)
            v=np.clip(g/255.*1.15+.12,0,.99);d['im'][st]=STR[(v*len(STR)).astype(int)][st]
            ed=st&~(np.roll(st,1,0)&np.roll(st,-1,0));d['im'][ed]=(20,30,60)
        o[n]=d
    dump('splint',o);return o
def blank(d,bg=(30,70,70)):a=d['im'].copy();a[~d['m']]=bg;return a
if __name__=='__main__':
    q=sys.argv[1:];t=time.time();S=[]
    if 'scoop' in q:o=scoop();S+=[blank(o['wide']),blank(o['safe'])]
    if 'fink' in q:o=fink();S+=[blank(o[0]),blank(o[-1])]
    if 'splint' in q:o=splint();S+=[blank(o['bare']),blank(o['on'])]
    see(S,'h.png',1);print(time.time()-t)
