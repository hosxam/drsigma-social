"""her ward at sunrise: sage walls, a tall window, a whiteboard with a tally, the woman (violet scarf, blue gown, navy blanket), her nurse"""
from ward import *
import ward as WM
A_='/home/claude/px/vid/pinkgush/a/'
from cl import PC
G_=dict(sage=hx('0e1a1c 18282a 253a3a 354f4c 48665f 5d7d73 759489 90aca0 aec4b8 cfdcd2 eff4ee'),dado=hx('08121e 0f1e30 182c44 233d5a 315070 446686 5c7f9c 7c9ab2 a0b7c8 c6d5de ecf2f5'),
 butter=hx('3a2408 5c3c10 82591c a8782c c89640 deb25a eec97a f7dca0 fcebc4 fff7e4 ffffff'),vio=hx('140a26 22123c 341e58 482a76 5e3a92 7650ac 9069c2 ac88d6 c8abe6 e2cff4 f6eefc'),
 teal=hx('041c1c 082c2c 0e4242 165a58 227470 328e88 4aa8a0 70c0b6 9cd6cc c8eae2 f0faf6'),white=PL_['linen'],pine=hx('2a1608 482a12 6a421e 8c5c2e ac7842 c69458 dab076 eaca9a f5e2c2 fcf3e2 ffffff'))
GOWN=PC['gown'];BLAN=PC['blan'];HEM=PC['hem']
# window and board on the wall x=XW_
WZ0,WZ1,WY0_,WY1_=.42,1.30,.30,1.62
BZ0,BZ1,BY0,BY1=-.62,.16,.84,1.40
def wroom():
    X=XW_;wx=lambda a,b,y0,y1,z0,z1:BX(X+a,X+b,y0,y1,z0,z1);P=[(BX(-6,X,FL_-.05,FL_,-2.6,2.6),None,V_['floor'],'floor','floor')]
    P.append((cat(wx(0,.08,.30,3.,-2.6,WZ0),wx(0,.08,.30,3.,WZ1,2.6),wx(0,.08,WY1_,3.,WZ0,WZ1)),None,G_['sage'],'wall','wall'));P.append((wx(0,.08,FL_,.30,-2.6,2.6),None,G_['dado'],'wall','dado'))
    P.append((cat(wx(-.03,.0,.26,.33,-2.6,WZ0),wx(-.03,.0,.26,.33,WZ1,2.6),wx(-.02,0,FL_,FL_+.10,-2.6,2.6)),None,G_['pine'],'wood3','trim'))
    f=.045;P.append((cat(wx(-.02,.08,WY0_-f,WY1_+f,WZ0-f,WZ0),wx(-.02,.08,WY0_-f,WY1_+f,WZ1,WZ1+f),wx(-.02,.08,WY1_,WY1_+f,WZ0,WZ1),wx(-.12,.08,WY0_-f,WY0_,WZ0-.08,WZ1+.08),wx(.03,.05,WY0_,WY1_,(WZ0+WZ1)/2-.014,(WZ0+WZ1)/2+.014),wx(.03,.05,1.10,1.13,WZ0,WZ1)),None,PL_['linen'],'x','wf'));P.append((wx(.07,.075,WY0_-.02,WY1_+.02,WZ0-.02,WZ1+.02),None,PL_['linen'],'x','tsky'))
    cur=lambda z0,z1,n:grid(lambda u,v:(X-.10+.035*np.sin(u*n)+.012*np.sin(u*n*.37+v*2),lp(-.62,1.76,v),lp(z0,z1,u)+.010*np.sin(v*5+u*30)),120,20)
    P.append((cat(cur(1.18,1.9,40),cur(.27,.50,14)),None,G_['butter'],'cloth','cur'));P.append((cyl((X-.10,1.79,.2),(X-.10,1.79,2.2),.018),None,G_['pine'],'gloss','rail'))
    P.append((cat(wx(-.03,0,BY0-.03,BY1+.03,BZ0-.03,BZ1+.03),wx(-.07,0,BY0-.055,BY0-.03,BZ0-.03,BZ1+.03)),None,G_['pine'],'x','bf'));P.append((wx(-.036,-.03,BY0,BY1,BZ0,BZ1),None,PL_['linen'],'x','board'));P.append((cat(wx(-.06,-.03,BY0-.03,BY0-.012,-.3,-.16)),None,V_['coral'],'x','pen'))
    # bedside cabinet with flowers and a jug
    nx,nz=.66,.52;P.append((cat(rbox(nx-.22,nx+.22,-.18,-.14,nz-.20,nz+.20,.01,2),rbox(nx-.20,nx+.20,FL_+.05,-.18,nz-.18,nz+.18,.008,2)),None,G_['pine'],'wood3','cab'))
    P.append((cat(cyl((nx,-.14,nz-.05),(nx,.02,nz-.05),.045,20)),None,G_['teal'],'gloss','vase'));r=np.random.default_rng(5);st_,fl=[],[]
    for i in range(9):
        a=r.uniform(0,6.28);q=r.uniform(.05,.13);p=(nx+q*np.cos(a),.12+r.uniform(0,.12),nz-.05+q*np.sin(a));st_.append(cyl((nx,.0,nz-.05),p,.005,6))
        for k in range(6):b=k*1.047;fl.append(ball((p[0]-.01,p[1]+.020*np.cos(b),p[2]+.020*np.sin(b)),(.010,.013,.013)))
    P.append((cat(*st_),None,Q['leaf'],'x','stem'));P.append((cat(*fl),None,G_['butter'],'x','flow'));return P
def patch(P,a,b,o,pal,nm,y0=.195,n=26):
    """a rectangle lying on the front of her gown, in rest coordinates, then posed with her"""
    P=dict(dict(sc=.97,sx=.88),**P);m=RAW['b_tee'];I=RayMeshIntersector(m);u=np.linspace(-1,1,n);xx,yy=np.meshgrid(u,u,indexing='ij');xx=np.sign(xx)*np.abs(xx);r=np.maximum(np.abs(xx),np.abs(yy));X=np.stack([(xx*a).ravel(),(y0+yy*b).ravel(),np.full(n*n,1.)],1);l,ri,_=I.intersects_location(X,np.tile([0,0,-1.],(n*n,1)),multiple_hits=False);z=np.full(n*n,np.nan);z[ri]=l[:,2];z=np.where(np.isnan(z),np.nanmean(z),z);z=gaussian_filter(z.reshape(n,n),2.,mode='nearest');X[:,2]=z.ravel()+(o*(1-.8*st5(r))).ravel()
    F=[]
    for i in range(n-1):
        for j in range(n-1):A=i*n+j;F+=[[A,A+n,A+1],[A+1,A+n,A+n+1]]
    return (trimesh.Trimesh(poser(P)(X,'b_tee'),np.array(F),process=False),X,pal,'x',nm)
st5=lambda r:np.clip((r-.86)/.14,0,1)**2
def lady(P,dress_=True,z0=.115,bl=True,seed=0.):
    P=dict(dict(sc=.97,sx=.88),**P);old=(PL_['linen'],V_['wine']);R=[]
    for m,v,p,s,n in her(P):R.append((m,v,G_['vio'] if n=='hijab' else GOWN if n in('m_slv','top') else p,s,n))
    R.append(bibm(P,G_['vio'],'bib'))
    if bl:
        for q in quilt1(P,z0,seed):R.append((q[0],q[1],BLAN if q[4]=='quilt' else HEM,q[3],q[4]))
    low=pose('h_trou',P,GOWN,'cloth','top');m=RAW['h_trou'];v=np.asarray(m.vertices,float);n=np.asarray(m.vertex_normals);R.append((trimesh.Trimesh(poser(P)(v+n*.014,'h_trou'),m.faces,process=False),v,GOWN,'cloth','top'))
    if dress_:R+=[patch(P,.080,.074,.007,SKM,'window'),patch(P,.060,.056,.015,PC['dr'],'dressing')]
    return R
def bedm():return [(m,v,G_['dado'] if n=='frame' else PL_['linen'] if n!='pill' else hx('34405a 4c5a78 687898 8696b2 a4b2c8 bfcada d6dee8 e8edf2 f6f8fa ffffff ffffff') ,s,n) for m,v,p,s,n in hbed() if n not in('pole','ivb')]
def nurse_(P):return [(m,v,G_['teal'] if n in('dslv','dtop','h_trou') else PL_['linen'] if n=='dhij' else p,s,n) for m,v,p,s,n in doc(P)]
RP=dict(root=(0,.035,-.10),rroot=(-80,0,0),hipL=(-8,0,-3),hipR=(-8,0,3),waist=(38,0,0),neck=(14,-30,3),shR=(6,0,13),elR=(-16,0,0),shL=(6,0,-17),elL=(-12,0,0))
CW=camera(60,17,146,(.40,.42,-.02));CM=camera(58,22,236,(.22,.27,-.28))
PLS_=[((-2.2,2.4,.4),2.6,.35),((XW_-.25,1.35,.95),1.5,.18),((-.4,1.5,-1.5),1.4,.2)]
WM.PLW=PLS_
def lay4(d,cam):
    e=d['e'];o={}
    for k,L,c,amb in(('f',d['PL'][0]*1.35,(.62,.62,.66),(.36,.37,.44)),('s',d['PL'][1]*1.7,(1.15,.80,.46),(0,0,0)),('r',d['PL'][2]*1.4,(1.1,.34,.34),(.05,.0,.02))):
        a=pal_(d,.18+.66*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([5,5,12]);o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=(p=='tsky')|~d['m'];o['msky']=p=='tsky';q=lambda y0,y1,z0,z1,x:proj(cam,np.array([(x,y1,z0),(x,y1,z1),(x,y0,z1),(x,y0,z0)]))[:,:2];o['brd']=q(BY0,BY1,BZ0,BZ1,XW_-.036);o['win']=q(WY0_,WY1_,WZ0,WZ1,XW_+.07);o['mbrd']=p=='board'
    k=p=='dressing';o['mdr']=k;o['A']=np.stack([d['A'][...,0]/.060,(d['A'][...,1]-.195)/.056],-1).astype(np.float32)*k[...,None];o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','bib','quilt','hem','window','dressing']);return o
WM.lay3=lay4
def pk_(o):
    """mirror everything: head on the right"""
    w=300;r={}
    for k,v in o.items():
        if isinstance(v,np.ndarray) and v.shape[:2]==(520,300):r[k]=v[:,::-1].copy()
        elif k in('brd','win'):r[k]=np.stack([w-1-v[:,0],v[:,1]],1)
        elif k=='pt' and v is not None:r[k]=(w-1-v[0],v[1])
        else:r[k]=v
    return r
def mouthpt(P,o=.06):P=dict(dict(sc=.97,sx=.88),**P);return poser(P)(np.array([[-.006,.690,.085+o]]),'f_skin')[0]
def cough(P,w,n,o=.045):
    P=dict(P,waist=(w,0,0),neck=(n,-30,3));p=dict(dict(sc=.97,sx=.88),**P);q=poser(p)(np.array([[0,.69,.09],[0,.69,.19]]),'f_skin');d=q[1]-q[0];d/=np.linalg.norm(d)
    P=hold2(P,q[0]+d*o,'R',(.55,.75,-.1),-d);b=bel(P,.09,.16,.03);return P
if __name__=='__main__':
    A=sys.argv[1:];ao=4 if 'q' in A else 11;B_=wroom()+bedm()
    def save(n,L):
        L=[pk_(o) for o in L];
        if 'q' not in A:pickle.dump(L,open(A_+n+'.pkl','wb'))
        showo(L,'t/'+n+'.png',(1,.8,0));print(n,round(time.time()-t0,1),flush=True)
    if 'wide' in A:save('wide',[shot(B_+lady(RP),CW,aon=ao,pt=bel(RP,0,.15),brow=.3)])
    if 'cough' in A:
        c1=cough(RP,44,18);c2=cough(RP,62,34,.040);o=[shot(B_+lady(RP),CM,aon=ao,pt=mouthpt(RP),brow=.2)]
        lk=dict(RP,neck=(36,-14,0),waist=(42,0,0))
        for P,kw in((c1,dict(e=.8,mouth=.4,brow=-.6)),(c2,dict(e=.1,mouth=1.,brow=-1.)),(lk,dict(e=.7,mouth=.35,brow=-.9,gy=-.003))):o.append(shot(B_+lady(P),CM,aon=ao,pt=mouthpt(P),**kw))
        save('cough',o)
    if 'keep' in A:
        N=dict(root=(.52,FL_+.90,-.16),rroot=(0,-96,0),waist=(26,0,0),neck=(8,6,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88);o=[]
        for k in(0,1):
            H=dict(RP,waist=(38-5*k,0,0),neck=(14,-30,3));H_=dict(dict(sc=.97,sx=.88),**H);q=poser(H_)(np.array([[.165,.535,.06]]),'b_tee')[0]+np.array([.0,.03+.03*(1-k),0]);N1=hold2(dict(N,waist=(26+4*k,0,0)),q,'R',(-.8,-.35,.1),(0,-1,0));N1=hold2(N1,np.array([.20,MT+.20,.22]),'L',(-.9,-.2,.1),(0,-1,0));o.append(shot(B_+lady(H)+nurse_(N1),camera(58,17,186,(.40,.46,-.22)),aon=ao,doc_=True,brow=.3))
        save('keep',o)
