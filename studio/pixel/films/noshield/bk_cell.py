"""red cells (whole, bitten), the plated shield around them, dark clumps, spleen wall cells"""
from bk_food import *
Q['rbc']=hx('2a040c 520a14 82121c b02028 d63a34 ee5e48 f98c6c fdbc9c ffe0cc ffffff');Q['old']=hx('1c0610 380e1a 561a26 742a32 94403e b05c50 c87e6c dca692 eed0c0 fff4ec');Q['young']=hx('34041a 640c2c 981840 cc2c54 f04e68 fc7c84 ffaaa4 ffd2c6 fff0e8 ffffff')
Q['plate']=hx('061c4c 0c3480 1656b8 2a7ee4 56a8fa 90ccff c4e6ff ecf8ff ffffff')
BT=[(28,.42),(150,.36),(262,.30)]
def disc(bites=(),wob=0.,ph=0.,n=150,m=46):
    """biconcave disc; a bite is a clean round notch in the rim"""
    a=np.linspace(0,2*np.pi,n,endpoint=False);R=np.ones(n)*(1+wob*np.sin(2*a+ph)+.6*wob*np.sin(3*a-ph*1.3))
    for deg,s in bites:
        c=np.array([math.cos(math.radians(deg)),math.sin(math.radians(deg))])*1.02;b=np.cos(a)*c[0]+np.sin(a)*c[1];q=b*b-(c@c-s*s);h=(q>0)&(b>0);R=np.where(h,np.minimum(R,b-np.sqrt(np.maximum(q,0))),R)
    u=np.sin(np.linspace(0,np.pi/2,m));V=[];th=lambda r:(.20+.62*r**2-.45*r**6)*np.sqrt(np.clip(1-r**2,0,1))**.62*.98
    R0=np.ones(n)*(1+wob*np.sin(2*a+ph)+.6*wob*np.sin(3*a-ph*1.3));rr=np.minimum(np.outer(u,R0),R[None]);hh=th(np.minimum(rr/R0[None],1));cut_=(R<R0-1e-6)[None]&(np.outer(u,R0)>=R[None]);edge_=np.clip((R[None]-rr)/.07,0,1);hh=np.where((R<R0-1e-6)[None],hh*np.sqrt(np.clip(1-(1-edge_)**2,.0,1))*.999+1e-4,hh)
    for sg in(1,-1):V.append(np.stack([rr*np.cos(a),rr*np.sin(a),sg*hh],-1).reshape(-1,3))
    V=np.concatenate(V);F=[];o=n*m
    for i in range(m-1):
        for j in range(n):p,q=i*n+j,i*n+(j+1)%n;F+=[(p,p+n,q),(q,p+n,q+n),(o+p,o+q,o+p+n),(o+q,o+q+n,o+p+n)]
    for j in range(n):p,q=(m-1)*n+j,(m-1)*n+(j+1)%n;F+=[(p,o+p,q),(q,o+p,o+q)]
    t=trimesh.Trimesh(V,np.array(F),process=False);t.merge_vertices();t.fix_normals();return t
def cell(m,pal,s,rot_,net=False,keep=()):
    R=RR.from_euler('xyz',rot_,degrees=True).as_matrix();v=np.asarray(m.vertices);d=render([(trimesh.Trimesh(v@R.T,m.faces,process=False),v,Q[pal],'x','c')],camera(0,0,s/2.35,(0,0,0)),s,s,aon=AO,aol=.6,edge=.10,line=(34,4,14));im=d['im'];b=np.tile(B8,(s//8+1,s//8+1))[:s,:s];v=.10+.46*np.clip(d['N']@LK,0,1)*(.35+.65*d['ac'])+.22*d['ac']+.30*np.clip(d['N']@HH,0,1)**40+.035*vn(d['A'],5,4)+.10*np.clip(1-d['N'][...,2],0,1)**2;p=Q[pal];k=d['m']&~d['e'];im[k]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)][k]
    if net:q=k&(np.abs(vn(d['A'],4.2,7))<.10)&(np.hypot(d['A'][...,0],d['A'][...,1])<.80);im[q]=(70,70,190)
    d['e2']=d['e'];d['A']=d['A'].astype(np.float32);return grab(d,keep)
TU=[(-28+8*math.sin(i/12*2*math.pi),22*math.cos(i/12*2*math.pi)-10,360*i/12) for i in range(12)]
def cells():
    o={};g=disc()
    o['big']=[cell(disc((),.012,i/12*2*np.pi),'rbc',190,(-24,-14+3*math.sin(i/12*2*math.pi),0),keep=('A',)) for i in range(12)]
    for n,b in enumerate((BT[:1],BT[:2],BT[:3])):o['bite%d'%(n+1)]=[cell(disc(b,.012,i/12*2*np.pi),'rbc',190,(-24,-14+3*math.sin(i/12*2*math.pi),0),keep=('A',)) for i in(0,3,6,9)]
    for s in(20,30,46,72):
        o['r%d'%s]=[cell(g,'rbc',s,(20+37*i%70,31*i%60-30,i*40)) for i in range(8)];o['b%d'%s]=[cell(disc(((40*i,.42),(40*i+130,.34))[:1+i%2]),'rbc',s,(-20+9*i%30,14*math.sin(i),i*25)) for i in range(6)];o['o%d'%s]=[cell(g,'old',s,(20+37*i%70,31*i%60-30,i*40)) for i in range(6)]
    for s in(46,72):o['y%d'%s]=[cell(disc(),'young',s,(18+23*i%50,25*i%50-25,i*40),net=True) for i in range(6)]
    W1('cells',o);show_([o['big'][0],o['bite3'][0],[o['r72'][0]],o['b72'][1],o['y72'][0],o['o72'][1]],'cells',(20,34,70),1.2)
def shield():
    """rounded plates on a sphere (goldberg faces) : full armour, and his: few, thin, cracked"""
    ico=trimesh.creation.icosphere(2);C=np.asarray(ico.vertices);adj=ico.vertex_neighbors;tc=ico.triangles_center;tc=tc/np.linalg.norm(tc,axis=1,keepdims=True);vf=ico.vertex_faces;o=dict(full=[],weak=[]);g=np.random.default_rng(5);keepw=set(g.permutation(len(C))[:int(len(C)*.42)].tolist())
    def plates(idx,shrink,th):
        M=[]
        for i in idx:
            f=vf[i];f=f[f>=0];P=tc[f];c=C[i];u=np.cross(c,[.1,.97,.2]);u/=np.linalg.norm(u);w=np.cross(c,u);a=np.arctan2((P-c)@w,(P-c)@u);P=P[np.argsort(a)];n=len(P);P=c+(P-c)*shrink;P/=np.linalg.norm(P,axis=1,keepdims=True);r2=c+(P-c)*.80;V=np.concatenate([P*1.0,P*(1+th*.6),r2*(1+th),[c*(1+th*1.1)]]);F=[]
            for j in range(n):k=(j+1)%n;F+=[(j,k,n+j),(k,n+k,n+j),(n+j,n+k,2*n+j),(n+k,2*n+k,2*n+j),(2*n+j,2*n+k,3*n)]
            m=trimesh.Trimesh(V,np.array(F),process=False);m=flat(m);M.append(m)
        return cat(*M)
    A=plates(range(len(C)),.86,.10);B=plates(sorted(keepw),.62,.03)
    for i in range(10):
        R=RR.from_euler('xyz',[14,i*7.2,8],degrees=True).as_matrix()
        for n,m in(('full',A),('weak',B)):
            d=render([(trimesh.Trimesh(np.asarray(m.vertices)@R.T,m.faces,process=False),None,Q['plate'],'gloss','p')],camera(0,0,100,(0,0,0)),230,230,aon=AO,aol=.3,edge=.03,line=(6,16,50));d['nz']=d['N'][...,2].astype(np.float32);ins=np.hypot(*(np.mgrid[0:230,0:230]-114.5))/100;d['rr']=ins.astype(np.float32);d['m']&=(d['z']>-.15);o[n].append(grab(d,('rr',)))
    W1('shield',o);show_([o['full'][0],o['weak'][0]],'shield',(20,34,70),1.4)
def wall():
    """splenic sinus wall, cut across: plump lining cells with nuclei, slits between"""
    o={};Q['wl']=hx('1a0828 34104a 541c6c 78308c 9a4aa6 b86abc d090ce e4b8e0 f4def2 fff8ff')
    for i,s in enumerate((1,2,3)):
        e=icosphere(4);v=np.asarray(e.vertices);w=np.sign(v)*np.abs(v)**.8*np.array([1.,.52,.62]);w=w*(1+.10*vn(v,1.8,s))[:,None];d=render([(trimesh.Trimesh(w,e.faces,process=False),v,Q['wl'],'x','w')],camera(0,8,46,(0,0,0)),110,70,aon=AO,aol=.5,edge=.05,line=(18,4,26));im=d['im'];yy,xx=np.mgrid[0:70,0:110];r=np.hypot((xx-54-3*i)/17.,(yy-34)/9.);n=d['m']&(r<1);b=np.tile(B8,(10,15))[:70,:110];p=hx('140a34 281860 402c90 6248b8 8c74d4');im[n]=p[np.clip(np.floor((.62-.3*(xx-54)/20-.25*(yy-34)/9+.05*vn(d['A'],9,2))*5+b*.8),0,4).astype(int)][n];im[d['m']&(r>=1)&(r<1.12)]=(18,8,40);o['w%d'%i]=grab(d)
    W1('wall',o);show_([o['w%d'%i] for i in range(3)],'wall',(80,10,30),1.4)
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n!='t':globals()[n]()
