"""people of the film: her (rose scarf, navy pyjamas) sitting up in a double bed at night, husband half asleep; at the hospital; walking in"""
import sys;sys.path.insert(0,'/home/claude/px/vid/nobarking')
import ward as WM;from ward import *
from hbase import PK,woman,WHO,PC,hpt
import time;t0=time.time();HERE='/home/claude/px/vid/nobarking/'
from trimesh.ray.ray_pyembree import RayMeshIntersector as RMI
from scipy.ndimage import maximum_filter
SKW=hx('34150f 5a2a1e 7e402c a25c40 be7a54 d6966c e8b086 f4c8a2 fcdebe fff0dc ffffff')
E_=dict(rose=hx('30081c 50122c 74203e 983454 b84e6a d06c80 e28c98 f0aeb2 f8cecc fee8e2 ffffff'),nav=hx('080c24 101838 1a2650 26386c 364c88 4a64a2 6480b8 86a0cc aec2e0 d4e0f0 f6faff'),wht=hx('3c4458 5a6478 7a8496 98a2b0 b2bac6 c8ced8 dce0e6 eceef2 f8f8f8 ffffff ffffff'),
 wall=hx('0c2630 123642 1a4854 245c66 327278 468a8a 60a29c 82bab0 aad2c6 d2e8dc f4faf4'),wood=hx('2a1210 44201a 623426 824c34 a26644 be8256 d49e6e e6b98a f3d2a8 fce8c8 fff8e4'),qu=hx('2e1a44 442a5e 5e3e7c 7a5898 9676b0 ae94c4 c4b0d6 d8cae4 eae2f0 f8f4fa ffffff'),qh=hx('102c40 1a4256 285a6c 3a7484 528e9a 70a8ae 94c0c2 b8d6d4 d8eae6 f0f8f4 ffffff'),
 shirt=hx('26303c 3a4854 52646e 6e828a 8c9ea4 a8b8bc c4d0d2 dce4e4 eef2f2 fafcfc ffffff'),brass=hx('3a1c04 5e3006 8c4e0a b87010 dc941c f2b434 fccc5a ffdf88 ffedb4 fff8dc ffffff'),dark=hx('060814 0c1020 141a2e 1e263e 2a3450 384464 4a587a 607092 7c8cac a0aec8 ccd6e6'),steel=PC['grey'],mint=PK['mint'],gown=hx('2c4a3c 3e6450 547e68 6e9a82 8ab49c a8ccb6 c4dece dcece2 eef6f0 fbfefc ffffff'),apri=hx('6a3a34 8a5244 aa6e56 c68a6a dca682 eabc98 f4d0ae fae0c4 fdeeda fff8ec ffffff'))
RAW['m_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.010+.008*(1-ss_(v[:,1],.12,.25))-.004*ss_(v[:,1],.50,.58),10)
RAW['b_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.008+.016*np.clip((.40-v[:,1])/.3,0,1),16)
mv=lambda q,d:(trimesh.Trimesh(np.asarray(q[0].vertices)+np.array(d),q[0].faces,process=False),)+tuple(q[1:])
def lady(P,cl='nav',hj='rose'):
    P=dict(dict(sc=.97,sx=.86,twL=0.,twR=0.),**P);C=E_[cl];R=[pose('f_skin',P,SKW,'skin','fskin'),pose('f_hijab',P,E_[hj],'cloth','hijab'),armcut('h_skinc',P,SKW,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,C,'cloth',lambda c:c[:,1]>-9),bibm(P,E_[hj],'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,C,'cloth','top'));R.append(pose('h_trou',P,C,'cloth','trou'));return R
SKH=(P_['skin']*.60+P_['skindark']*.40).astype(np.uint8)
def guy(P,sh='shirt',tr='dark',legs=True):
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);R=[pose('h_skinc',P,SKH,'skin','skin') if legs!=2 else armcut('h_skinc',P,SKH,'skin',lambda c:~isarm(c)&(c[:,1]>.5))[:4]+('skin',),pose('h_hair',P,P2['hair'],'hair','hair'),pose('h_brow',P,P2['hair'],'x','brow'),armcut('m_slv',P,E_[sh],'cloth',lambda c:c[:,1]>-9)[:4]+('hslv',),pose('b_tee',P,E_[sh],'cloth','tee')]
    return R+([pose('h_trou',P,E_[tr],'cloth','htrou')] if legs else [])
def blanket(parts,pal,z0=-.20,seed=0.,hem='wht',skew=0.,cap=.34):
    L=[q[0] for q in parts if q[4] in('top','trou','tee','htrou')];m=trimesh.util.concatenate(L);I=RMI(m);xs=np.arange(-.65,.65,.01);zs=np.arange(-1.15,1.2,.01);XX,ZZ=np.meshgrid(xs,zs);o=np.stack([XX.ravel(),np.full(XX.size,3.),ZZ.ravel()],1);loc,ir,_=I.intersects_location(o,np.tile([0,-1.,0],(len(o),1)),multiple_hits=False)
    HM=np.zeros(XX.size);HM[ir]=np.maximum(loc[:,1]-MT,0);HM=np.minimum(HM.reshape(XX.shape),cap);HM=maximum_filter(HM,5);A=HM.copy()
    for _ in range(24):A=np.maximum(gaussian_filter(A,2.),HM)
    D=gaussian_filter(A,1.5)+.010;W=W_
    def f(u,v):
        x=lp(-W-.12,W+.12,u);zz=z0+.03*np.sin(u*9+seed)+skew*x;z=lp(zz,1.09,v);i=(z+1.15)*100;j=(np.clip(x,-.6,.6)+.65)*100;i0=int(np.clip(i,0,len(zs)-2));j0=int(np.clip(j,0,len(xs)-2));a=np.clip(i-i0,0,1);b=np.clip(j-j0,0,1);h=(D[i0,j0]*(1-a)+D[i0+1,j0]*a)*(1-b)+(D[i0,j0+1]*(1-a)+D[i0+1,j0+1]*a)*b
        h=h*min(1,max(0,(1.05-z)/.06))+.026;w=.008*np.sin(x*20+z*9+2.2*np.sin(z*5+x*3)+seed)+.006*np.sin(z*26+x*13+1.5*np.sin(x*9)+seed*2);pf=.012*abs(np.sin(x*np.pi/.19))**.5*abs(np.sin(z*np.pi/.19))**.5
        ov=max(0,abs(x)-W+.015);h=h+w+pf-3.4*ov-1.2*max(0,z-1.0);r=.040*np.exp(-(v/.03)**2);return (np.sign(x)*min(abs(x),W+.075+.014*np.sin(z*24)),MT+max(h+r,-.46),z)
    n=150;m=grid(f,n,n);F_=np.asarray(m.faces);vj=(F_%n).max(1);he=vj<10
    return [(trimesh.Trimesh(m.vertices,F_[~he],process=False),None,E_[pal],'cloth','blk'),(trimesh.Trimesh(m.vertices,F_[he],process=False),None,E_[hem],'cloth','hem')]
DX=.82;Z_=-1.36     # he lies at x=+DX, wall behind the heads
WIN=(.92,1.62,.62,1.52)
def nroom():
    a,b,y0,y1=WIN;P=[(BX(-3.4,3.4,FL_-.05,FL_,Z_,3),None,E_['wood'],'wood2','floor')]
    P.append((cat(BX(-3.4,a,FL_,3,Z_-.06,Z_),BX(b,3.4,FL_,3,Z_-.06,Z_),BX(a,b,FL_,y0,Z_-.06,Z_),BX(a,b,y1,3,Z_-.06,Z_)),None,E_['wall'],'wall','wall'))
    P.append((cat(BX(a-.05,a,y0-.05,y1+.05,Z_-.05,Z_+.03),BX(b,b+.05,y0-.05,y1+.05,Z_-.05,Z_+.03),BX(a-.05,b+.05,y1,y1+.05,Z_-.05,Z_+.03),BX(a-.09,b+.09,y0-.06,y0,Z_-.05,Z_+.08),BX((a+b)/2-.014,(a+b)/2+.014,y0,y1,Z_-.05,Z_-.01),BX(a,b,1.10,1.125,Z_-.05,Z_-.01)),None,E_['wht'],'x','win'));P.append((BX(a,b,y0,y1,Z_-.08,Z_-.07),None,E_['dark'],'x','tsky'))
    cur=lambda q,r:grid(lambda u,v:(lp(q,r,u)+.012*np.sin(v*7+u*20),lp(-.55,1.74,v),Z_+.075+.028*np.sin(u*34)+.012*np.sin(u*14+v*3)),110,20);P.append((cat(cur(a-.36,a+.06),cur(b-.06,b+.36)),None,E_['rose'],'cloth','cur'));P.append((cyl((a-.45,1.76,Z_+.08),(b+.45,1.76,Z_+.08),.016),None,E_['brass'],'gloss','rail'))
    # three round frames of pressed leaves above the headboard
    for x,y,r in((-.16,1.12,.13),(.18,1.34,.10),(.20,1.02,.08)):P.append((cyl((x,y,Z_),(x,y,Z_+.03),r,30),None,E_['brass'],'gloss','frm'));P.append((cyl((x,y,Z_),(x,y,Z_+.034),r*.84,30),None,E_['wht'],'x','pic'));P.append((cat(*[ball((x+.02*math.cos(i*2.1),y-r*.5+i*r*.17,Z_+.036),(r*.24,r*.09,.004)) for i in range(7)]),None,E_['mint'],'x','lf'))
    # double bed
    c=DX/2;H=W_+DX/2+.03;P.append((rbox(c-H,c+H,MT-.17,MT,-1.04,1.04,.045,4),None,E_['wht'],'x','matt'));P.append((cat(*[rbox(c-H-.05+i*(2*H+.1)/7+.006,c-H-.05+(i+1)*(2*H+.1)/7-.006,MT-.3,.50,-1.17,-1.09,.035,4) for i in range(7)]),None,E_['brass'][:9],'cloth','hbd'))
    P.append((cat(rbox(c-H-.03,c+H+.03,MT-.28,MT-.15,-1.10,1.10,.012,2),*[BX(sx*(H+.0)+c-.035,sx*(H+.0)+c+.035,FL_,MT-.1,sz*1.06-.035,sz*1.06+.035) for sx in(-1,1) for sz in(-1,1)]),None,E_['wood'],'wood3','frame'))
    def pill(o,dn,seed):
        def f(u,v):x=lp(-.36,.36,u);z=lp(-1.05,-.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x+o,MT+.006+.16*max(0,e)**.6-dn*np.exp(-((x/.12)**2+((z+.82)/.12)**2))+.005*np.sin(x*50+z*30+seed),z)
        return grid(f,70,50)
    P.append((cat(pill(0,.02,0),pill(DX,.05,2)),None,E_['wht'],'x','pill'))
    # night table on her side with a lamp
    nx,nz=-.80,-.86;P.append((cat(rbox(nx-.27,nx+.27,-.10,-.06,nz-.24,nz+.24,.01,2),rbox(nx-.24,nx+.24,-.42,-.10,nz-.21,nz+.21,.008,2),*[BX(nx+q-.018,nx+q+.018,FL_,-.40,nz+w-.018,nz+w+.018) for q in(-.2,.2) for w in(-.18,.18)]),None,E_['wood'],'wood3','ntab'));P.append((ball((nx,-.26,nz+.23),.018),None,E_['brass'],'gloss','knob'))
    P.append((lathe([(.001,0),(.08,0),(.09,.05),(.05,.12),(.022,.17),(.016,.26),(.001,.26)],30,None,(nx-.08,-.06,nz-.05)),None,E_['mint'],'gloss','lbase'));P.append((lathe([(.155,.22),(.085,.44),(.001,.44)],36,None,(nx-.08,-.06,nz-.05)),None,E_['brass'][5:],'x','shade'))
    P.append((grid(lambda u,v:(-.95+.7*math.cos(6.2832*u)*v,FL_+.012,.6+.95*math.sin(6.2832*u)*v),90,24),None,E_['rose'],'rug','rug'));return P
PLN=[((-.88,.42,-.56),1.25,.30),((1.2,1.5,.7),2.0,.30),((-1.6,1.9,2.2),2.4,.30)]
def layn(d,cam):
    """w = warm lamp, n = moon and dim room"""
    e=d['e'];o={}
    for k,L,c,amb in(('n',d['PL'][1]*1.2+.35*d['PL'][2],(.34,.44,.86),(.26,.28,.52)),('w',d['PL'][0]*1.7+.25*d['PL'][2],(1.25,.78,.40),(.05,.02,.02))):
        a=pal_(d,.20+.62*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.3))*np.array(c));a[e]=a[e]*.1+np.array([8,5,16])*(k=='n');o[k]=np.clip(a,0,255).astype(np.uint8)
    nm=np.array(d['names']+['']);p=nm[d['pid']];o['sky']=(p=='tsky')|~d['m'];o['shade']=p=='shade';o['her']=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','trou','bib']);return o
def shotn(ps,cam,who,aon=10,pts=(),L_=layn,pls=PLN,w_=300):
    d=render(ps,cam,w=w_,h=520,aon=aon,aol=.3,edge=.02,pls=pls);m=c=None
    for w,kw in who:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=w)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    d['ovm'],d['ovc']=m,c;o=L_(d,cam);o['pt']=[tuple(float(a) for a in proj(cam,np.array([p]),w_,520)[0,:2]) for p in pts];return o
def sh(o):return u8_(o['n'].astype(float)+o['w']*.95)
u8_=lambda a:np.clip(a,0,255).astype(np.uint8)
def save(L,f,k=1.5):cv2.imwrite(HERE+f,cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def loose(p):
    """only the shoulders of the top stay, the straight robe hangs below"""
    if p[4] not in('top','tee'):return p
    v=np.asarray(p[1]);f=np.asarray(p[0].faces);return (trimesh.Trimesh(p[0].vertices,f[v[f][:,:,1].min(1)>.43],process=False),)+tuple(p[1:])
def stick(P):
    c=hpt(dict(dict(sc=.97,sx=.86,twL=0.,twR=0.),**P),'R')+np.array([.02,.03,.035]);u=np.array([-.45,.85,.25]);u/=np.linalg.norm(u)
    return [(cat(cyl(c-u*.07,c+u*.05,.015,12),cyl(c+u*.05,c+u*.10,.007,8)),None,E_['wht'],'gloss','stick'),(cyl(c+u*.01+[0,0,.004],c+u*.045+[0,0,.004],.013,12),None,E_['mint'],'gloss','stl')]
LY=dict(root=(0,.045,-.06),rroot=(-88,0,0),waist=(8,0,0),neck=(22,0,0),shL=(2,0,-14),shR=(2,0,14),elL=(-14,0,0),elR=(-14,0,0))
UP=dict(root=(0,.0,-.18),rroot=(-76,0,0),hipL=(-14,0,-3),hipR=(-14,0,3),waist=(66,0,0),neck=(14,0,0),shL=(-10,0,-14),shR=(-20,0,14),elL=(-26,0,0),elR=(-40,0,0))
HIM=dict(root=(0,.050,-.03),rroot=(-88,0,0),waist=(6,0,0),neck=(18,28,0),shL=(2,0,-12),shR=(2,0,12),elL=(-12,0,0),elR=(-12,0,0))
CW=camera(10,17,205,(.12,.34,-.42));WW=440
if __name__=='__main__':
    q='q' in sys.argv;n=3 if q else 11;A=sys.argv[1:]
    if 'bed' in A:
        bg=nroom();o=[];h=guy(HIM,legs=2);h=[mv(p,(DX,0,0)) for p in h+blanket(h,'qh',-.42,2.,cap=.23)]
        U=dict(dict(sc=.97,sx=.86,twL=0.,twR=0.),**UP);U1=hold2(U,poser(U)(np.array([[.03,.48,.30]]),'b_tee')[0],'R',(.55,.75,.2),(.1,.1,-1.));g=poser(U1)(np.array([[-.31,.0,.0]]),'h_skinc')[0]
        BL=blanket(lady(LY),'qu',-.12,0.);K=[(LY,dict(o=.05)),(dict(U,waist=(34,0,0),shR=(0,0,14)),dict(o=.6)),(dict(U1,neck=(24,8,0)),dict(o=.75,mouth=0,brow=1.)),(dict(U1,neck=(8,26,0)),dict(o=1.,mouth=.0,brow=1.2))]
        if q:K=K[2:3]
        for i,(P,f) in enumerate(K):
            o.append(shotn(bg+lady(P)+(stick(P) if i>1 or q else [])+(BL if i==0 and not q else blanket(lady(dict(P,waist=(0,0,0),shR=(0,0,12),shL=(0,0,-12))),'qu',.0,0.))+h,CW,(('fskin',f),('skin',dict(o=.05 if i<3 else .55,mouth=.0))),n,(poser(P)(np.array([[0,.78,.09]]),'f_skin')[0],(-.80,-.06,-.74),g,(DX,.12,-.8)),w_=WW));print(i,time.time()-t0,flush=True)
        save([sh(x) for x in o],'t/bed.png')
        if not q:pickle.dump(o,open(A_+'bed.pkl','wb'))

    if 'him' in A:
        bg=nroom();CH=camera(16,26,560,(DX-.10,MT+.24,-.80));h=guy(dict(HIM,neck=(24,-34,6)),legs=2);h=[mv(p,(DX,0,0)) for p in h+blanket(h,'qh',-.42,2.,cap=.23)];o=[]
        U=dict(dict(sc=.97,sx=.86,twL=0.,twR=0.),**UP);L=[p for p in lady(U) if p[4] in('fskin','hijab','bib','top')]+blanket(lady(dict(LY)),'qu',-.05,0.,cap=.23)
        for f in((dict(o=.35,mouth=.0),) if q else (dict(o=.05),dict(o=.4),dict(o=.4,mouth=.45),dict(o=.35,mouth=.2))):o.append(shotn(bg+L+h,CH,(('skin',f),('fskin',dict(brow=1.))),n));print('him',time.time()-t0,flush=True)
        save([sh(x) for x in o],'t/him.png')
        if not q:pickle.dump(o,open(A_+'him.pkl','wb'))
    if 'ward' in A:
        V_.update(cur=E_['nav'],apri=E_['apri'],dado=E_['mint'],floor=E_['steel']);WM.BA=48;PL_['peri']=E_['mint'];bg=[p for p in WM.ward()]+WM.hbed();o=[]
        P=dict(dict(sc=.97,sx=.86,twL=0.,twR=0.),**dict(PRP,neck=(10,-44,4),shL=(4,0,-16),elL=(-14,0,0),shR=(4,0,16),elR=(-24,0,0)));L=lady(P,'gown');B=blanket(lady(dict(P,waist=(0,0,0))),'qh',-.14,1.,cap=.23);C=camera(68,13,236,(.34,.52,-.34));P=hold2(P,poser(P)(np.array([[.06,.20,.15]]),'b_tee')[0],'L',(-.8,-.1,.5),(0,-1.,-.1));w=poser(P)(np.array([[.33,.06,.03]]),'h_skinc')[0]
        from scipy.interpolate import CubicSpline
        pts=np.array([(.55,1.28,-.90),(.60,.90,-.62),(.60,.50,-.25),(.40,.36,-.12),tuple(w)]);cs=CubicSpline(np.linspace(0,1,5),pts)(np.linspace(0,1,50));tb=(cat(*[cyl(a,b,.007,6) for a,b in zip(cs,cs[1:])]),None,E_['wht'],'x','line')
        G=guy(dict(root=(.62,FL_+.50,.36),rroot=(0,-128,0),hipL=(-84,0,-4),hipR=(-84,0,4),knL=(84,0,0),knR=(84,0,0),waist=(14,0,0),neck=(8,0,0),shL=(-24,0,-6),shR=(-24,0,6),elL=(-52,0,0),elR=(-52,0,0)))
        for f in((dict(o=.8,brow=1.),) if q else (dict(o=.8,brow=1.),dict(o=.05,brow=1.),dict(o=.7,brow=.6,smile=.5))):
            d=render(bg+L+B+[tb],C,aon=n,aol=.3,edge=.02,pls=PLW);paint(d,**dict(dict(mouth=0.,bd=False),**f),who='fskin');r=WM.lay3(d,C);r['line']=proj(C,cs)[:,:2];r['bag']=proj(C,np.array([(.55,1.42,-.90)]))[0,:2];o.append(r);print('ward',time.time()-t0,flush=True)
        save([WM.flatv(x) for x in o],'t/ward.png')
        if not q:pickle.dump(o,open(A_+'ward.pkl','wb'))
    if 'walk' in A:
        WHO['W']=dict(sk=SKW,hj=E_['rose'],dr=PK['plum'],sc=.95,sx=.80);CWK=camera(-14,8,205,(0,.02,0));o=[]
        for i in((1,) if q else range(8)):
            u=i/8;s_=math.sin(2*math.pi*u);co=math.cos(2*math.pi*u);L,_=woman('W',dict(root=(-.24,0,0),rroot=(0,172,0),waist=(3,0,0),neck=(4,0,0),shL=(14*s_,0,-7),shR=(-14*s_,0,7),elL=(-14,0,0),elR=(-14,0,0)),u,1.,extra=False);L=[loose(p) for p in L]
            Q=dict(root=(.27,.0,.0),rroot=(0,186,0),waist=(3,0,0),neck=(2,0,0),shL=(-16*s_,0,-7),shR=(16*s_,0,7),elL=(-20,0,0),elR=(-20,0,0),sc=1.,sx=.88);G=[('KAN' if p[2] is E_['wht'] else 1) and p for p in guy(Q,'shirt','dark',legs=False)];G=[loose(p) for p in G];r_=robe(Q,(u+.5)%1,1.);G.append((r_[0],r_[1],E_['shirt'],'cloth','krobe'))
            for s2 in(-1,1):k=math.sin(((u+.5)%1)*2*math.pi)*s2;lf=max(0,math.cos(((u+.5)%1)*2*math.pi)*s2);b_=rbox(s2*.09-.05,s2*.09+.05,-.905+.05*lf,-.835+.05*lf,-.09+.17*k,.16+.17*k,.025,3);G.append((trimesh.Trimesh(np.asarray(b_.vertices)@rot(0,186,0).T+np.array([.27,0,0]),b_.faces,process=False),None,E_['wood'],'x','sho'))
            d=render(L+G,CWK,aon=n,aol=.3,edge=.02,pls=[((-.3,1.2,-1.8),1.9,.3),((1.6,1.6,1.4),2.2,.2),((-1.5,1.6,1.8),2.6,.2)]);r=layn(d,CWK);r['im']=u8_(r['n'].astype(float)*1.05+r['w']*.75);r['m']=d['m'];o.append(dict(im=r['im'],m=r['m']));print('walk',time.time()-t0,flush=True)
        b=[]
        for r in o[::3]:a=r['im'].copy();a[~r['m']]=(200,190,150);b.append(a)
        save(b,'t/walk.png')
        if not q:pickle.dump(o,open(A_+'walk.pkl','wb'))
    if 'arm' in A:
        o=[]
        for tw in((-60,-10,40,150) if q else (float(sys.argv[-1]),)):
            P=dict(dict(sc=.97,sx=.86),shL=(0,0,0),shR=(0,0,0),twL=0.,twR=float(tw));L=lady(P);L=[armcut('h_skinc',P,SKW,'skin',lambda c:isarm(c)&(c[:,1]<.34)),armcut('m_slv',P,E_['nav'],'cloth',lambda c:c[:,1]>.20)];w=hpt(P,'R');v=np.asarray(L[0][0].vertices);zb=v[(np.abs(v[:,1]-w[1])<.2)&(v[:,0]<-.2),2].min()
            cl_=grid(lambda u,v:(w[0]+(u-.5)*1.1,w[1]+(v-.5)*1.3,zb-.004+.006*np.sin(u*17+3*np.sin(v*6))+.004*np.sin(v*25+u*9)),120,120)
            C=camera(0,0,1080,(w[0]+.035,w[1]+.135,0));d=render(L+[(cl_,None,E_['qu'],'cloth','sheet')],C,aon=n,aol=.10,edge=.008,pls=[((w[0]-.45,w[1]+.6,1.1),1.35,.3),((w[0]+.5,w[1]+.2,1.0),1.,.3),((w[0],w[1]+1.2,1.3),1.7,.3)]);nm=np.array(d['names']+['']);p=nm[d['pid']];r=layn(d,C);r['im']=u8_(r['n']*.75+r['w']*.55);r['skin']=(p=='h_skinc')&~d['e'];o.append(r)
        save([r['im'] for r in o],'t/arm.png');pickle.dump(o[0],open(A_+'arm.pkl','wb'));print('arm',time.time()-t0)
