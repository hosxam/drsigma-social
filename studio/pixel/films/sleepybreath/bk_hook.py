"""the scrub room: surgeon (theatre hood, mask) washes at a steel trough; door with a sign lamp behind her. also the theatre itself, same surgeon."""
import sys;sys.path[:0]=['/home/claude/px/vid/sleepybreath']
from bk_her import *
import bk_her
OUT='/home/claude/px/vid/sleepybreath/a/';TO='/home/claude/px/vid/sleepybreath/t/'
HOOD=hx('2c0618 4e0c2a 78163e a22452 c63c68 de5e80 ee869a f8b0b8 fcd2d2 ffeaea ffffff');GRN=hx('03140f 06241a 0b3828 125038 1c6a4a 2a865e 44a276 6cbc92 9cd6b4 cceedc f4fff8')
APR=hx('3a1a1e 5e2e2c 86483c ac664e cc8664 e2a47e f0be9a f8d4b4 fce6cc fff2e2 ffffff');COB=hx('060c2c 0c1848 142868 1e3c8c 2c54ae 4470c8 668edc 8eaeea b6ccf4 dce8fc ffffff');STE=hx('121826 20283a 323c50 48546a 627086 808ea2 a0acbc bec8d4 d8e0e8 eef2f6 ffffff');CRE=hx('4a3438 6e5454 947872 b69c8e d2bcaa e6d6c4 f2e8da faf4ea ffffff ffffff')
MSK=hx('183848 285464 3e7484 5c94a2 80b2bc a6ccd2 c6e2e4 e0f2f2 f4fcfc ffffff');FLX=hx('140e20 201832 302648 443862 5a4c7c 746696 9284b0 b2a6c8 d0c8de eae4f0 ffffff')
K.HIJ=HOOD;K.TUN=GRN;K.NAV=GRN;K.SKW=hx('34140e 5a2818 844428 aa623e c87e56 de9c70 eebc90 f8d8b0 fee8cc fff4e4 ffffff')
WZ=-.72;q_='q' in sys.argv;AO=3 if q_ else 12
B=dict(root=(0,0,0),rroot=(0,0,0),hipL=(0,0,-2),hipR=(0,0,2),knL=(0,0,0),knR=(0,0,0),anL=(0,0,0),anR=(0,0,0),waist=(6,0,0),neck=(14,0,0),shL=(-50,0,-10),shR=(-50,0,10),elL=(-110,0,0),elR=(-110,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
def sleeves(L):
    """short of the wrist: scrubbing arms are bare to mid forearm"""
    return L
def surg(P):
    P=dict(P);R=[pose('f_skin',P,K.SKW,'skin','fskin'),pose('f_hijab',P,HOOD,'cloth','hijab'),armcut('h_skinc',P,K.SKW,'skin',lambda c:isarm(c)&(c[:,1]<.26)),armcut('m_slv',P,GRN,'cloth',lambda c:c[:,1]>.215),bibm(P,HOOD,'bib')]
    m=RAW['tunl'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,GRN,'cloth','top'));return R
def tilewall(x0,x1,y0,y1,z,s=.112):
    a=[BX(x+.003,x+s-.003,y+.003,y+s-.003,z-.01,z) for x in np.arange(x0,x1,s) for y in np.arange(y0,y1,s)];return a
def scrubroom():
    P=[V(CRE[:7],BX(-1.4,1.4,-1,1.8,WZ-.1,WZ-.004),'x','grout')]
    A=[t for t in tilewall(-1.344,1.34,-.392,1.5,WZ)];keep=[t for t in A if not(t.bounds[1][0]>-.262 and t.bounds[0][0]<.262 and t.bounds[0][1]<.86)];st=[t for t in keep if .50<t.vertices[:,1].mean()<.62];P+=[V(APR,cat(*[t for t in keep if not .50<t.vertices[:,1].mean()<.62]),'gloss','tile'),V(COB,cat(*st),'gloss','band')]
    # double door with round windows, frame
    P.append(V(STE,cat(BX(-.275,-.245,-1,.89,WZ-.02,WZ+.03),BX(.245,.275,-1,.89,WZ-.02,WZ+.03),BX(-.275,.275,.86,.89,WZ-.02,WZ+.03)),'gloss','dfr'));P.append(V(COB,cat(BX(-.245,-.004,-1,.86,WZ-.03,WZ),BX(.004,.245,-1,.86,WZ-.03,WZ)),'wall','door'))
    P.append(V(STE,cat(*[lathe([(.078,0),(.094,0),(.094,.02),(.078,.02)],36,None,(0,0,0)).apply_transform(np.block([[rot(90,0,0),np.array([[x],[.62],[WZ]])],[np.zeros((1,3)),np.ones((1,1))]])) for x in(-.125,.125)]),'gloss','port'));P.append(V(hx('0e3a52 185a74 2a7e98 4aa4b8 80c8d2 b8e6e8 e6faf8'),cat(*[cyl((x,.62,WZ),(x,.62,WZ+.004),.078,40) for x in(-.125,.125)]),'gloss','glass'))
    # sign lamp above the door
    x0,x1,y0,y1=SG;P.append(V(STE,cat(rbox(x0-.022,x1+.022,y0-.022,y1+.022,WZ,WZ+.09,.02,4)),'gloss','lbox'));P.append(V(CRE,BX(x0,x1,y0,y1,WZ+.09,WZ+.094),'flatc','panel'))
    # soap bottles and a clock-free shelf on the right, brush box on the left
    P.append(V(STE,cat(BX(.285,.60,.42,.44,WZ,WZ+.14),BX(-.60,-.285,.42,.44,WZ,WZ+.14)),'gloss','shelf'))
    for i,(x,p) in enumerate(((.325,HOOD),(.42,MSK),(-.325,GRN),(-.42,MSK))):P.append(V(p,lathe([(.001,0),(.042,0),(.045,.015),(.045,.13),(.02,.155),(.016,.18),(.001,.18)],24,None,(x,.44,WZ+.07)),'gloss','bot%d'%i));P.append(V(CRE,cat(cyl((x,.61,WZ+.07),(x,.66,WZ+.07),.007),rbox(x-.03,x+.012,.655,.67,WZ+.06,WZ+.08,.004,2)),'gloss','pump%d'%i))
    return P
SG=(-.25,.25,.955,1.095)
def trough():
    z0,z1=.17,.62;y1=.20;out=[];n=60
    # rolled steel trough: back lip, front wall towards us
    P=[V(STE,cat(rbox(-1.2,1.2,-.16,y1,z1,z1+.03,.012,3),rbox(-1.2,1.2,y1-.012,y1+.016,z1-.02,z1+.05,.014,3),rbox(-1.2,1.2,-.16,y1-.03,z0-.03,z0,.012,3),rbox(-1.2,1.2,y1-.045,y1-.02,z0-.045,z0+.012,.01,3),BX(-1.2,1.2,-.16,-.13,z0,z1)),'gloss','tr')]
    c=[(.27,.21,.60),(.27,.46,.56),(.262,.56,.52),(.215,.605,.47),(.12,.612,.43),(.03,.60,.40),(.004,.56,.390)];c=spl(c,60);P.append(V(STE,tub(c,.0165,.0165,16),'gloss','tap'));P.append(V(STE,cat(cyl(c[-1]+[0,.012,0],c[-1]-[0,.012,0],.023,20),cyl((.27,.19,.60),(.27,.25,.60),.032,24)),'gloss','taph'));P.append(V(HOOD,cat(cyl((.335,.21,.60),(.335,.30,.60),.012),rbox(.285,.385,.295,.315,.585,.615,.008,3)),'gloss','lev'));return P,c[-1]
def scrub_poses():
    f=OUT+'pscrub.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    o=[];xL=xR=None
    for i,(dy,dz,tw) in enumerate(((.028,.0,0),(-.028,.008,0),(.0,-.012,14))):
        p=dict(B)
        for sd,s,yy in(('L',1,dy),('R',-1,-dy)):
            x0=[-50,0,-10*s,-115,0,0,0] if i==0 else list(o[0]['sh'+sd])+list(o[0]['el'+sd])+[o[0]['tw'+sd]];p=hand(p,sd,(s*.030,.43+yy,.375+s*dz),(-s*.22,.96,.05),(-s*1.,0,.12*s+tw*.02),n=5 if i==0 else 2,x0=x0)
        o.append(p)
    p=dict(B)
    for sd,s in(('L',1),('R',-1)):p=hand(p,sd,(s*.115,.47,.37),(-s*.15,.97,.05),(-s*.6,.05,-.75),n=5,x0=[-50,0,-10*s,-115,0,0,0])
    o.append(p);pickle.dump(o,open(f,'wb'));return o
def bake(parts,cam,face,pls,mask=True,w=300,h=520,red=None):
    d=render(parts,cam,w=w,h=h,aon=AO,aol=.3,edge=.02,pls=pls+([red] if red else []));paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**face),who='fskin');nm=np.array(d['names']+['']);p=nm[d['pid']];A=d['A'];x,y,z=A[...,0]+.006,A[...,1],A[...,2];bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
    if mask:
        sk=p=='fskin';top=.745-2.4*x*x;m=sk&(z>-.045)&(y<top)&(y>.60);v=d['v']*.86+.12+.05*np.sin((y-.70)*560)*(np.abs(y-.70)<.034);q=MSK[np.clip(np.floor(np.clip(v,0,.99)*10+(bb-.5)*.8),0,9).astype(int)];d['ovm']|=m;d['ovc'][m]=q[m];e=m&(y>top-.0030);d['ovc'][e]=(226,248,248);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);d['ovc'][e]=(30,62,84)
    # small white dots on the hood
    hj=(p=='hijab')|(p=='bib');u=(np.arctan2(x,z+.05)*5.5);w_=A[...,1]*46;fx=(u+.5*(np.floor(w_)%2))%1-.5;fy=w_%1-.5;dot=hj&(np.hypot(fx*1.0,fy)<.17);d['ovm']|=dot;d['ovc'][dot]=(255,232,226)
    L0=np.minimum(d['PL'][0]*1.4,1.3);L1=np.minimum(d['PL'][1]*1.5,1.2);a=pal_(d,.15+.64*d['v']+.18*np.minimum(L0,1)+.08*L1)*(np.array([.58,.56,.68])+q8(L0)*np.array([.52,.47,.36])+q8(L1)*np.array([.20,.26,.34]));e=d['e'];a[e]=a[e]*.12+np.array([12,5,18])
    k=p=='panel';a[k]=(74,60,70);o=dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],p=d['pid'].astype(np.int8),names=d['names'],z=d['z'].astype(np.float32))
    if red:o['red']=(np.minimum(d['PL'][2]*1.6,1.4)*(~e)).astype(np.float32)
    return o
CF=camera(0,3,1010,(.004,.690,0));CH=camera(0,5,420,(0,.555,0));PLH=[((-1.2,1.9,1.9),2.3,.34),((1.3,1.1,1.3),1.6,.25)];REDL=((0,1.0,WZ+.34),.85,.22)
if __name__=='__main__':
    A=sys.argv[1:]
    if 'face' in A:
        Z=scrub_poses();R0=scrubroom();o=[]
        for n,f in(((4,14,0),dict(o=1.,brow=.9,gaze=.003)),((4,14,0),dict(o=.55,brow=.8,gaze=.003)),((4,14,0),dict(o=.04,brow=.6)),((2,-4,0),dict(o=.78,brow=1.,gaze=-.001)),((5,-4,0),dict(o=.04,brow=1.))):
            o.append(bake(R0+surg(dict(Z[3],neck=n)),CF,f,PLH,red=((.35,1.05,.55),.75,.25)));print(round(time.time()-t0),flush=True)
            if q_:break
        if not q_:pickle.dump(o,open(OUT+'face.pkl','wb'))
        cv2.imwrite(TO+'face.png',np.concatenate([a['im'] for a in o],1)[...,::-1])
    if 'oper' in A:
        T=.24
        def drape(u,v):
            x=lp(-1.,1.,u);z=lp(.12,.95,v);return (x,T+.115*math.exp(-((x+.02)/.26)**4-((z-.42)/.13)**2)+.006*math.sin(u*46+v*8)+.005*math.sin(u*21-v*13)-(1.2*max(0,v-.72)),z)
        th=np.linspace(0,2*np.pi,48,endpoint=False);ring=lambda r,h:np.stack([r*np.sin(th),np.full(48,h),r*np.cos(th)],1);dome=loft([ring(r,h) for r,h in((.02,.13),(.12,.125),(.23,.07),(.25,.0),(.225,-.006),(.01,-.004))]);Tm=rot(-40,0,0);f_=lambda m,c:trimesh.Trimesh(np.asarray(m.vertices)@Tm.T+np.array(c),m.faces,process=False);LC=(0,1.06,-.10);bl=cat(*[cyl((.145*math.sin(a),-.014,.145*math.cos(a)),(.145*math.sin(a),-.002,.145*math.cos(a)),.048,24) for a in np.arange(7)*2*math.pi/7],cyl((0,-.014,0),(0,-.002,0),.055,24))
        R0=[V(APR,cat(*tilewall(-1.344,1.34,-.392,1.5,WZ)),'gloss','tile'),V(CRE[:7],BX(-1.4,1.4,-1,1.8,WZ-.1,WZ-.004),'x','grout'),V(COB,grid(drape,150,60),'cloth','drape'),V(COB,grid(lambda u,v:(.09*math.cos(6.2832*u)*(1-.35*v)-.02,T+.120+.004*math.sin(18*u),.42+.055*math.sin(6.2832*u)*(1-.35*v)),50,5),'cloth','hem'),V(STE,f_(dome,LC),'gloss','lamp'),V(hx('ffe9b0 fff2cc fffbe6 ffffff'),f_(bl,LC),'flatc','bulb'),V(STE,cyl((0,1.16,-.16),(.3,1.9,-.5),.024),'gloss','arm')]
        R0+=[V(STE,cat(BX(.24,.62,.36,.80,WZ,WZ+.09)),'gloss','mon'),V(FLX[:5],BX(.262,.60,.385,.775,WZ+.09,WZ+.094),'x','scr')]
        o=[];xl=None
        for i,(a,b,n) in enumerate(((0,0,0),(.018,-.012,2),(-.008,.016,-2))):
            p=dict(B,waist=(12,0,0),neck=(18,n,0))
            for sd,s in(('L',1),('R',-1)):
                d=(a,b)[s<0];p=hand(p,sd,(s*.085+.3*d,.400+d,.385),(-s*.62,-.55,.35),(-s*.45,-.85,.05),n=4 if i==0 else 1,x0=[-40,0,-10*s,-80,0,0,0] if i==0 else list(o[0][0]['sh'+sd])+list(o[0][0]['el'+sd])+[o[0][0]['tw'+sd]])
            L=[pose('f_skin',p,K.SKW,'skin','fskin'),pose('f_hijab',p,HOOD,'cloth','hijab'),armcut('h_skinc',p,MSK,'gloss',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',p,GRN,'cloth',lambda c:c[:,1]>-9),bibm(p,HOOD,'bib')];m=RAW['tunl'];v=np.asarray(m.vertices,float);L.append((trimesh.Trimesh(poser(p)(v,'b_tee'),m.faces,process=False),v,GRN,'cloth','top'))
            o.append((p,bake(R0+L,camera(0,9,400,(0,.56,0)),dict(o=.42,brow=.2,gy=-.002),[((0,1.0,.12),.72,.2),((-1.2,1.6,1.9),1.6,.3)])));print(round(time.time()-t0),flush=True)
            if q_:break
        C_=camera(0,9,400,(0,.56,0));o=[a for _,a in o];pt_=dict(scr=pt(C_,[(.262,.775,WZ+.094),(.60,.385,WZ+.094)]))
        for a in o:k=np.array(a['names']+[''])[a['p']]=='bulb';a['im'][k]=(255,250,226)
        if not q_:pickle.dump(dict(L=o,pt=pt_),open(OUT+'oper.pkl','wb'))
        cv2.imwrite(TO+'oper.png',np.concatenate([a['im'] for a in o],1)[...,::-1])
    if 'hook' in A:
        Z=scrub_poses();T_,tip=trough();R0=scrubroom()+T_;o=[]
        J=[(Z[0],dict(neck=(20,0,0)),dict(o=.42,brow=.1,gy=-.002)),(Z[1],dict(neck=(20,0,0)),dict(o=.42,brow=.1,gy=-.002)),(Z[2],dict(neck=(20,2,0)),dict(o=.42,brow=.1,gy=-.002)),(Z[3],dict(neck=(4,26,0)),dict(o=1.,brow=.9,gaze=.004)),(Z[3],dict(neck=(4,26,0)),dict(o=.05,brow=.6)),(Z[3],dict(neck=(6,0,0)),dict(o=.8,brow=.8))]
        for i,(p,u,f) in enumerate(J[:4:3] if q_ else J):o.append(bake(R0+surg(dict(p,**u)),CH,f,PLH,red=REDL));print(i,round(time.time()-t0),flush=True)
        x0,x1,y0,y1=SG;pt_=dict(sign=pt(CH,[(x0,y1,WZ+.094),(x1,y0,WZ+.094)]),tap=pt(CH,[tip])[0],hands=pt(CH,[(0,.43,.38)])[0]);print(pt_)
        if not q_:pickle.dump(dict(L=o,pt=pt_),open(OUT+'hook.pkl','wb'))
        I=[a['im'] for a in o]+[np.clip(o[-1]['im']+o[-1]['red'][...,None]*np.array([190,20,20]),0,255).astype(np.uint8)];cv2.imwrite(TO+'hook.png',np.concatenate(I,1)[...,::-1])
