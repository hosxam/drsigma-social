"""endoscopy room (mustard wall, emerald tiles) and the young woman: coral hijab, cobalt dress"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loudwire')
from her0 import *
import time;t0=time.time();HERE='/home/claude/px/vid/loudwire/'
K_=dict(must=hx('2a1406 482408 6c3a0c 90540f b27016 cc8c26 dfa63e ecbe60 f5d48a fbe6b6 fff6e0'),em=hx('021a16 062a24 0b3e34 125446 1c6c5a 2c8670 46a088 6cb8a2 9acfbc c6e4d8 f0faf6'),
 coral=hx('2e060c 520e16 7c1a22 a62a30 cc4240 e4604e f2806a f8a088 fcc0aa fedccc fff2ea'),cob=hx('060a2a 0c1448 14226c 1e3492 2c4ab4 4264d0 6082e2 84a2ee acc2f6 d2def b f2f6fe'.replace('d2def b','d2defb')),
 plum=hx('100818 1c0f28 2a183a 3a2350 4c3166 60427e 785a96 9478ac b29ac4 d0c0dc ece4f2'),mint=hx('163038 264a50 3a666a 548486 72a09e 92bab4 b0d0c8 cce2da e2f0ea f4faf6 ffffff'),blk=hx('06060c 0c0c16 141420 1e1e2c 2a2a3a 38384a 4a4a5e 626276 808094 a6a6b8 dcdce8'),
 white=PC_['white'] if 'PC_' in globals() else hx('2a2a38 44465a 60647a 80869a a0a6b6 bcc2ce d2d6de e4e6ec f2f4f6 ffffff ffffff'))
MX0,MX1,MY0,MY1=-.42,.36,.86,1.40
def torus(c,R_,r,n=60,ax='z',ry=1.):
    a=np.linspace(0,2*np.pi,n);p=[(c[0]+R_*np.cos(q),c[1]+R_*ry*np.sin(q),c[2]+.012*np.sin(3*q)) for q in a];return cat(*[cyl(p[i],p[i+1],r,10) for i in range(n-1)])
def room2():
    P=[(BX(-4,4,FLR-.05,FLR,-1.4,3),None,K_['plum'],'floor','floor')]
    P.append((BX(-4,4,FLR,3.2,WB-.1,WB),None,K_['must'],'wall','wall'))
    T=.15;P.append((cat(*[BX(i*T+.005,i*T+T-.005,FLR+j*T,FLR+j*T+T-.010,WB,WB+.018) for i in range(-14,15) for j in range(6)]),None,K_['em'],'gloss','tiles'));P.append((BX(-4,4,FLR+6*T-.006,FLR+6*T+.03,WB,WB+.032),None,K_['white'],'x','cap'))
    # monitor on its arm
    cx=(MX0+MX1)/2;P.append((rbox(MX0-.05,MX1+.05,MY0-.05,MY1+.05,WB+.10,WB+.17,.025,4),None,K_['blk'],'gloss','bez'));P.append((BX(MX0,MX1,MY0,MY1,WB+.17,WB+.174),None,K_['blk'],'x','screen'))
    P.append((cat(BX(cx-.05,cx+.05,1.1,3.0,WB+.02,WB+.09)),None,K_['white'],'gloss','arm'))
    # two scopes hanging in loops, left; the light-source cart, right
    P.append((cat(BX(-1.15,-.52,1.30,1.36,WB,WB+.05)),None,K_['white'],'gloss','rack'))
    for x,k in((-.66,1.),(-.90,.9)):P.append((cat(torus((x,.86,WB+.06),.085*k,.014,40,ry=4.2),cyl((x+.085*k,.86,WB+.06),(x+.085*k,.55,WB+.07),.012)),None,K_['blk'],'gloss','scope'));P.append((cat(rbox(x-.035,x+.035,1.18,1.32,WB+.04,WB+.10,.02,3)),None,K_['cob'],'gloss','grip'))
    x=1.10;P.append((cat(*[rbox(x-.27,x+.27,y,y+.03,-1.0,-.55,.01,2) for y in(-.42,-.05,.32,.62)],*[cyl((x+a*.25,FLR+.06,z),(x+a*.25,.64,z),.014) for a in(-1,1) for z in(-.97,-.58)]),None,K_['white'],'gloss','cart'))
    P.append((cat(rbox(x-.23,x+.23,.35,.55,-.95,-.60,.02,3),rbox(x-.23,x+.23,-.02,.20,-.95,-.60,.02,3)),None,K_['cob'],'gloss','unit'));P.append((cat(*[cyl((x-.16+i*.10,.45,-.605),(x-.16+i*.10,.45,-.58),.022,16) for i in range(4)]),None,K_['must'],'gloss','kn'))
    # trolley
    P.append((rbox(-1.05,1.0,MT-.15,MT,-.72,BZ+.05,.045,5),None,K_['mint'],'x','matt'))
    def cov(u,v):xx=lp(-.98,.96,u);z=lp(-.74,BZ+.06,v);return (xx,MT+.012+.005*math.sin(xx*19+z*7)+.004*math.sin(z*23+xx*6),z)
    P.append((grid(cov,110,40),None,K_['mint'],'cloth','sheet'));P.append((cat(rbox(-1.08,1.03,MT-.24,MT-.14,-.74,BZ+.03,.012,2)),None,K_['em'],'gloss','frame'))
    P.append((cat(*[cyl((sx_,MT-.2,sz),(sx_*.92,FLR+.09,sz),.024) for sx_ in(-.85,.85) for sz in(-.62,BZ-.06)],cyl((-.8,FLR+.17,BZ-.06),(.8,FLR+.17,BZ-.06),.016)),None,K_['white'],'gloss','leg'));P.append((cat(*[ball((sx_*.92,FLR+.055,sz),(.05,.055,.028)) for sx_ in(-.85,.85) for sz in(-.62,BZ-.06)]),None,K_['blk'],'gloss','wheel'))
    def pil(u,v):xx=lp(-1.02,-.62,u);z=lp(-.66,-.10,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (xx,MT+.01+.12*max(0,e)**.6+.005*math.sin(xx*40+z*30),z)
    P.append((grid(pil,50,60),None,K_['cob'],'cloth','pil'));return P
def her(P):return lady(P,hij=K_['coral'],dr=K_['cob'],preg=False,feet=False,shoe=K_['white'],skn=SKW)
S0=dict(root=(.02,MT+.10,BZ-.02),rroot=(0,-10,0),hipL=(-86,0,-4),hipR=(-86,0,4),knL=(82,0,0),knR=(82,0,0),anL=(0,0,0),anR=(0,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
def belly(P,s,y,o):
    f=poser(P);q=f(np.array([[s,y,.13]]),'b_tee')[0];q2=f(np.array([[s,y,.23]]),'b_tee')[0];n=(q2-q)/np.linalg.norm(q2-q);return q+n*o,-n
def hug(P,y=.17,o=.03):
    """both forearms crossed over the belly"""
    R={}
    for side,s in(('L',-.05),('R',.05)):
        sg=1 if side=='L' else -1;p,n=belly(P,s,y+(.035 if side=='L' else -.02),o+(.03 if side=='L' else 0));u=np.array((-sg*1.,-.12,.10))@rot(*P['rroot']).T;q=hold2(P,p,side,u,n);R.update({k+side:q[k+side] for k in('sh','el','tw')})
    return dict(P,**R)
def cached(n,f):
    p=A_+n+'.pkl'
    if not os.path.exists(p):pickle.dump(f(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
BENT=dict(S0,waist=(44,0,0),neck=(-6,6,0));UPR=dict(S0,waist=(4,0,0),neck=(2,4,0))
CW=camera(-12,9,206,(-.03,.33,0));CM=camera(-10,6,430,(.03,.36,.15));CU=camera(-10,4,430,(.03,.56,.05))
PLG=[((-1.8,2.4,2.2),2.6,.32),((.05,1.15,-.2),1.1,.25),((1.5,1.2,.9),1.6,.3)]     # soft key, glow of the monitor, warm side
import inspect,room as RM_
_s=inspect.getsource(RM_.paint).replace("bd=True):","bd=True,worry=0.,frown=0.):").replace("max(0,-brow);put_","max(0,-brow)+worry*(.0085*np.clip(.006-e,0,.022)/.022-.0045*np.clip(e,0,.02)/.02);put_").replace("q=y-my+.001;op_","q=y-my+.001+frown*.0075*(x/w_)**2;op_")
assert _s.count('worry')==2 and _s.count('frown')==2
_g=dict(vars(RM_));exec(_s,_g);paint=_g['paint']
def shot2(parts,cam,aon,**kw):
    d=render(parts,cam,aon=aon,aol=.3,edge=.02,pls=PLG);paint(d,**dict(dict(o=1.,mouth=0.,brow=0.,who='fskin',bd=False,gaze=0.,gy=0.),**kw));e=d['e'];p=[np.minimum(a*k,1.3) for a,k in zip(d['PL'],(1.5,1.4,1.3))]
    a=pal_(d,.15+.66*d['v']+.24*np.minimum(p[0],1)+.08*p[1]);a=a*(np.array([.56,.54,.70])+q8(p[0])*np.array([.50,.44,.32])+q8(p[1])*np.array([.34,.20,.22])+q8(p[2])*np.array([.30,.22,.08]));a[e]=a[e]*.12+np.array([12,5,14]);nm=np.array(d['names']+['']);q=nm[d['pid']]
    return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],scr=q=='screen',her=np.isin(q,['fskin','hijab','h_skinc','m_slv','bib','top','lap','trou','shoe']))
def quad(cam):return proj(cam,np.array([(MX0,MY1,WB+.174),(MX1,MY1,WB+.174),(MX1,MY0,WB+.174),(MX0,MY0,WB+.174)]))[:,:2].tolist()
def show2(L,f,k=1.5):cv2.imwrite(HERE+f,cv2.resize(np.concatenate([o['im'] for o in L],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
if __name__=='__main__':
    A=sys.argv[1:];B0=cached('p_bent',lambda:hug(BENT));U0=cached('p_upr',lambda:hug(UPR,.10));R0_=dict(UPR,shL=(-22,0,-6),shR=(-22,0,6),elL=(-34,0,0),elR=(-34,0,0));ARM=('shL','elL','twL','shR','elR','twR');base=room2();print(time.time()-t0,flush=True)
    bent=lambda dw,dn:dict(B0,waist=(44+dw,0,0),neck=(-6+dn,6,0))
    if 'cu' in A:
        o=pickle.load(open(A_+'ppl.pkl','rb'));o['cu']=[shot2(base+her(dict(R0_,neck=(2+3*m,4,0),shL=(-22-5*m,0,-6),shR=(-22-3*m,0,6))),CU,10,mouth=m,brow=.1,worry=.35,frown=b,o=e) for m,b,e in((0.,.1,1.),(.45,.2,1.),(.9,.2,1.),(0.,.1,.05))]
        o['sm']=[shot2(base+her(dict(R0_,neck=(n,4,0))),CU,10,brow=.4,frown=-.8,o=e) for n,e in((2,1.),(3,.05))];pickle.dump(o,open(A_+'ppl.pkl','wb'),4);show2(o['cu'][:3]+o['sm'][:1],'t/m2.png',1.3)
    if 'ok' in A:
        o=pickle.load(open(A_+'ppl.pkl','rb'));o['ok']=[shot2(base+her(dict(R0_,neck=(n,4,0),waist=(1,0,0))),CW,10,brow=1.1,worry=.5,mouth=m,o=e) for n,e,m in((-7,1.,0.),(-5,1.,0.),(-6,.05,0.))];pickle.dump(o,open(A_+'ppl.pkl','wb'),4);show2(o['ok'],'t/ok.png',2)
    if 'q' in A:L=[shot2(base+her(B0),CW,4,mouth=.6,brow=-1.,o=.6),shot2(base+her(R0_),CW,4),shot2(base+her(bent(0,-12)),CM,4,mouth=.6,brow=-1.),shot2(base+her(dict(R0_,neck=(2+4*m,4,0))),CU,4,mouth=.3)];show2(L,'t/q.png',1.3)
    if 'all' in A:
        o={};o['q']=quad(CW)
        o['wide']=[shot2(base+her(bent(a,b)),CW,10,mouth=m,brow=.2,worry=1.,frown=1.,o=e) for a,b,m,e in((0,0,.6,1.),(3,3,.4,.05),(6,6,.2,.05))];print('w',time.time()-t0,flush=True)
        o['ok']=[shot2(base+her(dict(R0_,neck=(n,4,0))),CW,10,brow=.2,frown=-.6,o=e) for n,e in((0,1.),(2,1.),(1,.05))];print('ok',time.time()-t0,flush=True)
        o['cm']=[shot2(base+her(bent(a,b)),CM,10,mouth=m,brow=.2,worry=1.,frown=1.,o=e) for a,b,m,e in((0,-12,.55,1.),(2,-10,.8,1.),(4,-6,.3,.05))];print('cm',time.time()-t0,flush=True)
        o['cu']=[shot2(base+her(dict(R0_,neck=(2+4*m,4,0))),CU,10,mouth=m,brow=.1,worry=.35,frown=b,o=e) for m,b,e in((0.,.1,1.),(.45,.2,1.),(.9,.2,1.),(0.,.1,.05))];print('cu',time.time()-t0,flush=True);o['sm']=[shot2(base+her(dict(R0_,neck=(n,4,0))),CU,10,brow=.4,frown=-.8,o=e) for n,e in((2,1.),(3,.05))]
        pickle.dump(o,open(A_+'ppl.pkl','wb'),4);show2(o['wide']+o['ok'][:1],'t/w.png',1.3);show2(o['cm'][:2]+o['cu'][:2]+o['sm'][:1],'t/m.png',1.3)
