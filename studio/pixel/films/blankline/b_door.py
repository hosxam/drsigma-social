"""inside his brain: one heavy door in a wall of folded tissue; an amber arm out of a plain glass pushes from the left, the brain's own arm pushes back from the right"""
import sys;sys.path.insert(0,'/home/claude/px/vid/blankline')
from room import *
import handrig as HR, organ, time
t0=time.time();HERE='/home/claude/px/vid/blankline/';Q_='q' in sys.argv;AO=4 if Q_ else 12
D_=dict(tis=hx('2a0c22 481a34 6c2e48 8e465a ac606c c67e80 da9c96 eabab0 f6d6ca fdece2 ffffff'),flr=hx('12081e 1e1030 2e1a46 40285e 543a76 6a508e 846aa4 a08aba bcaad0 dacee6 f6f2fa'),
 oak=hx('0a1a20 102a32 1a3e48 265460 346c78 46868e 60a0a4 82babA a8d2d0 d0e8e4 f4fbf8'),brass=hx('4a2404 7a420a a86414 cf8a22 eaae3c f8cc62 fee28e fff0ba fffae0 ffffff ffffff'),
 amb=hx('341004 5a2006 86360a b05210 d27218 ea9428 f8b444 fed06e ffe6a2 fff6d6 ffffff'),pink=hx('3a0c20 601a34 8a3048 b04c5e cc6e78 e09090 efb0aa f9ccc4 fee4dc fff6f2 ffffff'),
 glass=hx('1c3444 2c4c60 40687e 5a869c 78a4b8 98c0d0 b6d8e4 d2eaf2 eaf6fa ffffff ffffff'),neu=hx('2c0a2c 501442 7c2050 aa3452 d05046 ea7638 f8a03c fec658 ffe48a fff6cc ffffff'),frame=hx('0e1624 18263a 263a54 38526e 4e6c8a 6888a4 88a4bc aac0d2 ccdce6 e8f0f6 ffffff'))
FL0=-1.;ZH,ZF=-.74,.20;TOP=.98;W0,H0=300,520
CAM=camera(17,12,172,(.03,-.02,-.10))
def leaf(a):
    p=[rbox(-.045,.045,FL0+.02,TOP-.01,0,ZF-ZH,.012,3)]
    for y0,y1 in((-.88,-.22),(-.10,.86)):
        for sx in(-1,1):p.append(rbox(sx*.045-.012,sx*.045+.012,y0,y1,.10,ZF-ZH-.10,.010,2))
    h=[cyl((sx*.05,-.16,ZF-ZH-.085),(sx*.13,-.16,ZF-ZH-.085),.018) for sx in(-1,1)]+[ball((sx*.15,-.16,ZF-ZH-.085),(.040,.045,.045)) for sx in(-1,1)]
    R=rot(0,-a,0);f=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array([0,0,ZH]),m.faces,process=False);return [(f(cat(*p)),None,D_['oak'],'wood3','door'),(f(cat(*h)),None,D_['brass'],'gloss','knob')]
def tree(c,seed,n=6,L=.42):
    """one nerve cell: round body, forking arms; returns mesh and the centre lines"""
    r=np.random.default_rng(seed);M=[ball(c,(.075,.085,.07))];LN=[]
    def go(p,d,l,rad,k):
        q=[np.array(p,float)]
        for i in range(5):d=d+r.normal(0,.22,3)*[1,1,.5];d/=np.linalg.norm(d);q.append(q[-1]+d*l/5)
        for a,b,i in zip(q,q[1:],range(5)):M.append(cyl(a,b,rad*(1-.09*i),8));M.append(ball(b,(rad*(1-.09*i),)*3) if k<2 else cyl(a,b,rad*.8,6))
        LN.append(np.array(q))
        if k<3:
            for s in(-1,1):e=d+np.array([s*r.uniform(.4,.8),r.uniform(-.5,.5),r.uniform(-.2,.2)]);go(q[-1],e/np.linalg.norm(e),l*.68,rad*.66,k+1)
    for i in range(n):a=2*np.pi*i/n+r.uniform(-.3,.3);go(np.array(c),np.array([np.cos(a),np.sin(a),r.uniform(-.1,.2)]),L,.024,1)
    return cat(*M),LN
def world(a):
    P=[(BX(-.08,.08,TOP+.06,3,-2.0,ZF+.05),None,D_['tis'],'gyr','wall'),(BX(-.09,.09,FL0,3,-2.0,ZH-.05),None,D_['tis'],'gyr','wall2')]
    P.append((cat(BX(-.12,.12,FL0,TOP+.08,ZH-.07,ZH),BX(-.10,.10,TOP,TOP+.08,ZH-.07,ZF+.06)),None,D_['frame'],'wood3','frame'))
    P.append((BX(-4,-.0,FL0-.05,FL0,-1.7,4.),None,D_['flr'],'gyr','fl'));P.append((BX(0,4,FL0-.05,FL0,-1.7,4.),None,D_['flr'],'gyr','fr'));P.append((BX(-4,4,FL0-.05,3,-1.8,-1.70),None,D_['flr'],'gyr','bw'))
    return P+leaf(a)
NE=[tree((.92,.62,-1.35),3),tree((1.55,-.10,-1.4),5),tree((.62,1.35,-1.4),8,5)]
def hand3(side,sc=.40,at=(0,0,.02),fl=-52,tw=0.,cv=0.):
    """palm flat on the door; side -1 = amber arm on the left face, +1 = the brain's arm on the right face"""
    m,r,I=HR.build(curl={2:(-4-cv,8,4),3:(-3-cv,8,4),4:(-3-cv,9,5),5:(-4-cv,10,5),1:(-6,2,4)},spr={2:8,3:2,4:-4,5:-12,1:10},op=(4,-12),flex=fl,sub=1)
    W=I['W'];u=W[:3,:3]@HR.u;nn=W[:3,:3]@HR.n;l=np.cross(nn,u);A=np.stack([u,nn,l])       # rows
    n2=np.array([1.,0,0])*(-side);u2=np.array([0,np.cos(np.radians(tw)),-np.sin(np.radians(tw))]);l2=np.cross(n2,u2);w=I['W'][:3,:3]@HR.wr+I['W'][:3,3];c=w+u*.75+nn*.16
    f=lambda p:((np.asarray(p)-c)@A.T*sc)@np.stack([u2,n2,l2])+np.array(at)+np.array([side*.062,0,0]);q=trimesh.Trimesh(f(m.vertices),m.faces,process=False);return q,f(HR.el),f(w)
def tumbler(c,r=.17,h=.42):
    g=lathe([(.001,0),(r*.86,0),(r*.88,.02),(r,h),(r*.95,h),(r*.83,.05),(.001,.05)],44,None,tuple(c));liq=lathe([(.001,.052),(r*.82,.052),(r*.90,h*.62),(.001,h*.62)],44,None,tuple(c));return g,liq
PLD=[((-1.7,1.6,1.2),1.9,.28),((1.15,.75,-.35),1.55,.22)]
def layd(d):
    e=d['e'];pl=d['PL'];o={}
    for k,L,c,amb in(('c',pl[0]*1.5,(.72,.80,.92),(.26,.26,.44)),('s',pl[1]*1.6,(1.45,.60,.34),(.06,.01,.05))):
        a=pal_(d,.15+.66*d['v']+.22*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([8,3,16])*(k=='c');o[k]=np.clip(a,0,255).astype(np.uint8)
    o['m']=d['m'];o['z']=d['z'].astype(np.float32);return o
def rn(P,aon=None):d=render(P,CAM,aon=aon or AO,aol=.35,edge=.03,pls=PLD,line=(18,6,20));return layd(d),d
g=lambda q:[tuple(float(a) for a in v[:2]) for v in proj(CAM,np.array(q,float))]
if __name__=='__main__':
    o={};AN=(0,88) if Q_ else (0,4,9,16,26,40,56,72,88)
    nm=[(m,None,D_['neu'],'gloss','neu%d'%i) for i,(m,_) in enumerate(NE)];o['d']=[]
    for a in AN:L,_=rn(world(a)+nm);o['d'].append(L);print(a,round(time.time()-t0),flush=True)
    o['an']=AN;o['lines']=[np.array(g(q)) for _,LN in NE for q in LN]
    o['free']=[g([(-(ZF-ZH)*math.sin(math.radians(a)),y,ZH+(ZF-ZH)*math.cos(math.radians(a))) for y in(-.9,-.1,.8)]) for a in AN]
    ha,el,wr_=hand3(-1,at=(0,.16,-.12),tw=-6);print('amber elbow',el.round(2),wr_.round(2));gc=np.array([el[0]*.93,FL0,el[2]*.93]);gl,lq=tumbler(gc,h=max(.30,el[1]-FL0+.16));o['ga']=g([gc+[0,.2,0]])[0]
    L,d=rn([(ha,None,D_['amb'],'gloss','arm')]);o['A']=L;L,d=rn([(gl,None,D_['glass'],'gloss','gls')]);o['G']=L;L,_=rn([(lq,None,D_['amb'],'gloss','liq')]);o['Q']=L
    hb,el,wr_=hand3(1,at=(0,.10,.02),tw=4);print('brain elbow',el.round(2))
    br=cat(*[m for n,m in organ._load('brain') if 'atrium' not in n and re.search('gyrus|lobule|cerebell|pole|pons|medulla|cuneus|operculum',n)]);v=np.asarray(br.vertices,float);cc=(v.max(0)+v.min(0))/2;s=.60/(v.max(0)-v.min(0))[2];v2=(v-cc)*s@rot(0,-62,0).T+np.array([el[0]+.06,FL0+.30,el[2]]);bm=trimesh.Trimesh(v2,br.faces,process=False)
    o['B']=[rn([(trimesh.Trimesh(np.asarray(hand3(1,at=(-x,.10,.02),tw=4,fl=f_)[0].vertices),hb.faces,process=False),None,D_['pink'],'skin','armb')])[0] for x,f_ in(((0,-52),) if Q_ else ((0,-52),(.10,-44),(.22,-34)))];o['BR']=rn([(bm,None,P_['brain'],'x','brain')])[0]
    if not Q_:pickle.dump(o,open(A_+'door.pkl','wb'))
    def comp(b,L,w):
        im=b['c']*w[0]+b['s']*w[1];z=b['z'].copy()
        for q in L:k=q['m']&(q['z']>z);im[k]=(q['c']*w[0]+q['s']*w[1])[k];z[k]=q['z'][k]
        return np.clip(im,0,255).astype(np.uint8)
    cv2.imwrite(HERE+'t/door.png',cv2.resize(np.concatenate([comp(o['d'][0],[o['Q'],o['G'],o['A'],o['BR'],o['B'][0]],(1,.8)),comp(o['d'][-1],[o['BR'],o['B'][-1]],(1,1.1))],1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0));print(time.time()-t0)
