"""plain office copier (no brand), scanner, tubes, cut kidney"""
from man import *
from b_shop import lathe
W=sys.argv[1:]
def rn(L,cam,pls,amb,cols,g,w=300,h=520,aon=14,aol=.3,edge=.02):
    d=render(L,cam,w=w,h=h,aon=aon,aol=aol,edge=edge,pls=pls);d['a']=lay(d,amb,cols,g);return d
K['cream2']=hx('2a2420 4a4038 6a5e50 8a7c6a aa9a84 c4b49c dacbb2 eadec8 f6eedc fffaf0 ffffff')
def copier(lid=0.,ex=0):
    P=[]
    def A(m,p,s,n):P.append((m,None,K[p] if isinstance(p,str) else p,s,n))
    A(BX(-4,4,-.02,0,-1.2,5),'cob','x','floor');A(BX(-4,4,0,5,-1.25,-1.2),'plum','wall','wall')
    A(rbox(-.62,.62,.10,.98,-.45,.45,.04,4),'cream2','gloss','body');A(cat(*[cyl((x,.05,z-.03),(x,.05,z+.03),.05,18) for x in(-.5,.5) for z in(-.34,.34)]),'dark','x','whl')
    for y0,y1 in((.14,.33),(.36,.55)):A(rbox(-.56,.56,y0,y1,.44,.475,.012,3),'linen','x','drawer');A(BX(-.14,.14,(y0+y1)/2-.018,(y0+y1)/2+.018,.474,.49),'dark','x','grip')
    A(BX(-.56,.42,.60,.665,.40,.456),'black','x','slot')                                 # paper comes out here
    v=rbox(-.60,.46,.555,.575,.40,.86,.008,3);A(trimesh.Trimesh(np.asarray(v.vertices)+np.array([0,1,0])*(-(np.asarray(v.vertices)[:,2:3]-.40)*.10),v.faces,process=False),'grey','x','tray')
    A(rbox(-.64,.64,.98,1.07,-.47,.47,.025,3),'cream2','gloss','deck');A(BX(-.50,.50,1.07,1.075,-.36,.34),'sky','x','glassp')
    R=rot(-lid,0,0);l=cat(rbox(-.60,.60,0,.075,0,.88,.03,4));A(trimesh.Trimesh(np.asarray(l.vertices)@R.T+[0,1.078,-.44],l.faces,process=False),'grey','gloss','lid')
    pn=rbox(.20,.62,1.02,1.075,.45,.66,.015,3);A(pn,'slate','gloss','panel');A(cat(*[rbox(.24+.055*i,.28+.055*i,1.075,1.088,.50+.05*j,.535+.05*j,.006,1) for i in range(4) for j in range(3)]),'linen','x','keys')
    A(cat(cyl((.54,1.07,-.30),(.54,1.36,-.30),.016,12)),'steel','gloss','mast');A(lathe([(.001,0),(.055,0),(.058,.02),(.055,.10),(.035,.135),(.001,.145)],30,(.54,1.36,-.30)),'saff','gloss','lamp')
    if ex:                                                                                # crumpled sheet stuck in the slot
        def f(u,v):return (lp(-.34,.16,u)+.02*np.sin(v*9+u*5),.632+.05*v*np.sin(v*9+u*7)*(.6+.4*np.sin(u*19))-.05*v*v,.42+.30*v+.03*np.sin(u*15))
        A(grid(f,40,26),'white','x','jam')
    return P
CC=camera(-24,17,190,(.10,.80,.1));CPL=[((-1.8,3.2,2.6),3.2,.15),((.54,1.46,-.05),.55,.35),((0,1.12,.55),.45,.3)]
def cop(lamp,scan,**k):return rn(copier(**k),CC,CPL,(.36,.32,.52),[(.52,.50,.52),(1.2*lamp,.62*lamp,.08*lamp),(.30*scan,.85*scan,.80*scan)],[1.6,1.5,1.4])
def mri(q):
    """white ring scanner, he lies on the table and slides in; q 0..1"""
    P=[]
    def A(m,p,s,n):P.append((m,None,K[p] if isinstance(p,str) else p,s,n))
    A(BX(-4,4,-.02,0,-2,5),'cob','floor','floor');A(BX(-4,4,0,5,-1.7,-1.65),'teal','x','wall')
    pr=[(.44,-.55),(.44,.55),(.52,.62),(1.02,.62),(1.12,.52),(1.12,-.52),(1.02,-.62),(.52,-.62),(.44,-.55)];n=80;th=np.linspace(0,2*np.pi,n,endpoint=False)
    A(loft([np.stack([np.full(n,z),1.05+r*np.sin(th)*(.93),r*np.cos(th)],1) for r,z in pr]),'white','gloss','ring');A(rbox(-.60,.60,0,.35,-.7,.7,.05,3),'white','gloss','foot');A(cat(*[loft([np.stack([np.full(n,z),1.05+r*np.sin(th)*.93,r*np.cos(th)],1) for r,z in((.52,.625),(.56,.632),(.60,.625))])]),'saff','x','trim')
    X0=lp(2.0,1.05,q);A(rbox(X0-1.15,X0+1.1,.70,.77,-.26,.26,.03,3),'slate','x','table');A(rbox(1.2,2.3,.0,.68,-.20,.20,.05,3),'white','gloss','base')
    L=gnd_(dict(root=(X0+.02,.90,0),rroot=(-90,0,0),shL=(-4,0,-10),shR=(-4,0,10),elL=(-22,0,0),elR=(-22,0,0),neck=(8,0,0)))
    return P+L
def gnd_(P):
    H=man_(P);R=rot(0,90,0);c=np.array(P['root']);o=[]                                    # head points into the ring (-x)
    for m,v,p,s,n in H:o.append((trimesh.Trimesh((np.asarray(m.vertices)-c)@R.T+c,m.faces,process=False),v,p,s,n))
    return o
CMR=camera(-42,14,150,(.80,1.10,0));MPL=[((2.6,3.4,3.0),4.,.15),((.0,1.1,.0),.8,.4)]
def mr(q):
    d=rn(mri(q),CMR,MPL,(.46,.48,.62),[(.62,.56,.42),(.10,.30,.36)],[1.5,1.4],edge=.025,aol=.4);d['a']=np.clip(paint(d,d['a'].astype(float),.15),0,255).astype(np.uint8);return d
def tube(col,fill):
    L=[(lathe([(.001,-.5),(.06,-.49),(.105,-.45),(.12,-.38),(.12,.42),(.105,.42),(.105,-.36),(.001,-.36)],50),None,K['sky'],'gloss','glass'),(lathe([(.001,-.488),(.055,-.478),(.097,-.44),(.111,-.37),(.1215,-.36),(.1215,fill),(.001,fill)],50),None,hx('2a040a 480812 6a0e1a 8c1822 ae262c c83c38 dc5a4c ec8068 f8aa90 ffd6c4 ffffff'),'gloss','blood'),(lathe([(.001,.60),(.10,.60),(.135,.575),(.14,.42),(.14,.36),(.118,.36)],50),None,K[col],'gloss','cap'),(lathe([(.1225,-.20),(.1225,.22)],50),None,K['white'],'x','lab')]
    d=rn(L,camera(-10,9,205,(0,.05,0)),[((-1.4,1.6,2.),2.4,.2)],(.62,.58,.70),[(.62,.56,.46)],[1.6],w=70,h=250,edge=.03);return dict(im=d['a'],m=d['m'])
def tb(P,r0,r1,m=50,k=14):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];C=CubicSpline(d,P)(np.linspace(0,d[-1],m));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);u=np.cross(T,[.03,.05,1.]);u/=np.linalg.norm(u,axis=1,keepdims=True);w=np.cross(T,u);a=np.linspace(0,2*np.pi,k,endpoint=False);r=np.linspace(r0,r1,m)
    return loft([C[i]+r[i]*(np.cos(a)[:,None]*u[i]+np.sin(a)[:,None]*w[i]) for i in range(m)])
def kidney():
    KC=hx('240a14 48141e 742832 9c3c42 bc5450 d6705e e6907a f2b29c fbd4c2 ffeee4 ffffff')
    A_=np.concatenate([np.asarray(m.vertices) for n,m in load('bv.glb') if 'descending_aorta' in n]);k=np.abs(A_[:,1]-.30)<.02;c=A_[k].mean(0);print('aorta',c)
    M=[(c[0]-.002,.301,c[2]),(-.012,.300,.004),(-.034,.294,.008),(-.050,.291,.005)];O._C['q_a']=[('q_a',cat(tb(M,.0040,.0032),*[tb([(-.044,.2925,.0068),(-.054,.292+.4*q,.004),(-.066,.291+q,-.012)],.0026,.0015,24) for q in(.014,.001,-.014)]))]
    d=sprite([('kr.glb','capsule|hilum',KC,'lobe'),('bv.glb','descending_aorta',P_['artery'],'wet'),('q_a','.',P_['artery'],'wet')],cen=(-.043,.288,-.008),ext=.200,w=300,h=520,yaw=-6,pitch=2,aol=.02,aon=22,edge=.002)
    u=np.array([(c[0],.40,c[2]),(c[0],.35,c[2]),(c[0]-.0005,.312,c[2])]+M[1:]+[(-.058,.291,-.0)]);d['path']=np.stack(d['pix'](u),-1);d['path2']=np.stack(d['pix'](np.array([(c[0],.40,c[2]),(c[0],.30,c[2]),(c[0],.18,c[2])])),-1);return d
if __name__=='__main__':
    o={}
    if 'cop' in W or not W:
        o=dict(off=cop(0,0)['a'],jam=cop(1.,0,ex=1)['a'],jam0=cop(0.,0,ex=1)['a'],scan=cop(0,1.)['a']);o['q']={k:proj(CC,np.array([v],float))[0].tolist() for k,v in dict(lamp=(.54,1.44,-.30),slot=(-.09,.63,.46),tray=(-.09,.52,.80),l0=(-.60,1.085,.44),l1=(.60,1.085,.44),l2=(.60,1.085,-.44)).items()};save('cop',o);shw('cop.png',o['off'],o['jam'],o['scan'])
    if 'mri' in W or not W:o=[mr(q)['a'] for q in np.linspace(0,1,7)];save('mri',o);shw('mri.png',o[0],o[3],o[-1])
    if 'tube' in W or not W:o=[tube(c,f) for c,f in(('plumv',.05),('saff',-.02),('teal',.08),('rose',.0))];save('tube',o);shw('tube.png',*o)
    if 'kid' in W or not W:d=kidney();nm=np.array(d['names']+['']);save('kid',dict(path=d['path'],path2=d['path2'],im=d['im'],m=d['m'],kid=np.char.find(nm,'capsule')[d['pid']]>=0,art=np.char.find(nm,'arter')[d['pid']]>=0));shw('kid.png',d);print(d['names'])
