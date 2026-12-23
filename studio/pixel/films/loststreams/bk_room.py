"""her bedroom at night : moon layer + lamp layer"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loststreams')
import bedr;from bedr import *
from ward import hold2
import room,time;import organ as O;from organ import P_;t0=time.time()
A_='/home/claude/px/vid/loststreams/a/';HERE='/home/claude/px/vid/loststreams/'
ROSW=hx('1c0a14 341424 4e2036 6a2e48 863e58 a25268 bc6c7a d08a90 e2aaa8 f2cec6 fcece4');TEAL=hx('04141c 08242e 0e3844 16505c 226a74 34868c 50a2a2 78bcb6 a4d6cc ceebe2 f0faf6');PURP=hx('180a26 2a1440 40205e 58307c 72449a 8c5eb4 a67ccc c09ce0 d8bef0 ecdcfa ffffff');IVO=hx('3a3040 5c5060 7e7078 a0908e beaea2 d6c8b6 e8dcca f4ecdc fcf7ec ffffff ffffff')
PL_['plum']=ROSW;PL_['peri']=PURP;PL_['honey']=IVO;SKH=hx('2c100e 502420 7a3c30 a05842 c07858 d89672 eab08c f6c8a6 fcdec2 fff0de ffffff');bedr.SKM=SKH
nx,nz=.74,-.74
def base():
    P=[q for q in room3() if q[4] not in('clk','cface')];P=[(trimesh.Trimesh(np.asarray(q[0].vertices)+np.array([-.06,0,.16]),q[0].faces,process=False),)+tuple(q[1:]) if q[4] in('ntab','knob') else q for q in P]
    P.append((lathe([(.001,0),(.075,0),(.078,.015),(.03,.035),(.05,.09),(.055,.13),(.02,.19),(.012,.24),(.001,.24)],32,None,(nx+.02,-.10,nz)),None,P2['brass'],'gloss','lbase'));P.append((lathe([(.155,.20),(.088,.44),(.001,.44)],40,None,(nx+.02,-.10,nz)),None,P2['shade'],'x','lshade'))
    return P+bedp()
PLL=[((-.6,1.7,-.3),1.9,.25),((nx-.20,.62,nz+.75),1.15,.40)]
SITH=dict(root=(0,.0,-.10),rroot=(-74,0,0),hipL=(-14,0,-3),hipR=(-14,0,3),waist=(66,0,0),neck=(14,0,0),shL=(-30,0,-14),shR=(-30,0,14),elL=(-60,0,0),elR=(-60,0,0),sc=.95,sx=.80)
def arms(q,rub):
    """left forearm across the lap, right hand on it"""
    n=poser(q)(np.array([[0,.55,0.]]),'b_tee')[0]
    q=hold2(q,np.array([-.10,n[1]-.23,n[2]+.36]),'L',(-.92,.10,.25),(.1,.9,-.4),seed=1)
    return hold2(q,np.array([.055+.07*rub,n[1]-.165+.012*rub,n[2]+.375]),'R',(.80,-.42,.30),(.0,-.75,.45),seed=2)
CR=camera(-13,17,226,(.22,.24,-.40));CF=camera(-9,8,560,(.03,.47,-.2))
def livr(q,cam):
    """the real liver, moved with her body, same camera"""
    os.chdir('/home/claude/px/mesh');R_=[];go=poser(q)
    for n,m in O._load('liver'):v=np.asarray(m.vertices,float);R_.append((trimesh.Trimesh(go(v+np.array([0,.03,0]),'organ'),m.faces,process=False),v,P_['liver'],'skin','liver'))
    d=render(R_,cam,aon=16,aol=.05,edge=.006,pls=());a=np.clip(pal_(d,-.02+.92*d['v']),0,255);a[d['e']]=a[d['e']]*.2;ys,xs=np.nonzero(d['m']);print('liver',xs.mean(),ys.mean(),xs.min(),xs.max());return dict(im=a.astype(np.uint8),m=d['m'],c=(float(xs.mean()),float(ys.mean())))
def fr(P,cam,o=1.,brow=.9,mouth=0.,gaze=0.,gy=0.,extra=(),aon=12):
    d=render(P,cam,aon=aon,aol=.3,edge=.02,pls=PLL);paint(d,o=o,mouth=mouth,brow=brow,gaze=gaze,gy=gy,bd=False,who='fskin');e=d['e'];r={}
    for k,L,c,amb in(('n',d['PL'][0]*1.4,(.42,.52,.86),(.24,.25,.44)),('l',d['PL'][1]*1.35,(.86,.62,.36),(.42,.33,.40))):
        a=pal_(d,.16+.62*d['v']+.20*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e]=a[e]*.1+np.array([8,5,14]);r[k]=np.clip(a,0,255).astype(np.uint8)
    for (x0,y0,x1,y1) in (((60,274,122,312),(200,362,226,402)) if cam is CF else ((60,212,92,248),)):   # close the small gaps in the cloth
        for k in r:
            q=r[k][y0:y1,x0:x1];g=q.astype(int).sum(-1);md=cv2.medianBlur(q,9);m_=(g<md.astype(int).sum(-1)*.80).astype(np.uint8);m_=cv2.dilate(m_,np.ones((3,3)));r[k][y0:y1,x0:x1]=cv2.inpaint(q,m_,3,cv2.INPAINT_TELEA)
    nm=np.array(d['names']+['']);p=nm[d['pid']];s=p=='lshade';yy=np.linspace(0,1,s.shape[0]);b=pal_(d,.62+.30*d['v']);r['l'][s&~e]=np.clip(b*np.array([1.3,1.12,.86]),0,255)[s&~e].astype(np.uint8);r['sky']=(p=='tsky')|~d['m'];r['shade']=s
    return r
if __name__=='__main__':
    B=base();o=dict(room=[],face=[]);A=pickle.load(open(A_+'arms.pkl','rb')) if os.path.exists(A_+'arms.pkl') else [arms(dict(SITH),r) for r in(0,.5,1.)];pickle.dump(A,open(A_+'arms.pkl','wb'));print(time.time()-t0,flush=True)
    N=1 if 'test' in sys.argv else 3
    for i in range(N):
        P=A[i];L=B+herb(P)+quilt1(P,-.10);o['room'].append(fr(L,CR,1.,.9));print(i,time.time()-t0,flush=True)
        if i==0:
            o['roomb']=fr(L,CR,.05,.9)
            for kw in(dict(o=.85),dict(o=.05),dict(o=.85,gaze=.005,gy=-.002),dict(o=1.,brow=1.5)):o['face'].append(fr(L,CF,**dict(dict(brow=.9),**kw)))
    o['livr']=livr(A[0],CR);o['livf']=livr(A[0],CF)
    pr=lambda c,*p:tuple(float(q) for q in proj(c,np.array([p],float))[0,:2]);o['lamp']=pr(CR,nx+.02,.20,nz);o['lampf']=pr(CF,nx+.02,.20,nz)
    pickle.dump(o,open(A_+'room.pkl','wb'));cv2.imwrite(HERE+'t/room.png',np.concatenate([o['room'][0]['n'],o['room'][-1]['l'],o['face'][0]['l'],np.where(o['livf']['m'][...,None],o['livf']['im'],o['face'][1]['n'])],1)[...,::-1]);print(o['lamp'],time.time()-t0)
