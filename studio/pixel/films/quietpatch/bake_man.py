from qbody import *
import qbody as Q,math,time
from scipy.interpolate import CubicSpline
HERE='/home/claude/px/vid/quietpatch/'
top=lambda c:(c[:,1]>.10)&(c[:,1]<.70)&~(((c[:,0]/.074)**2+((c[:,2]+.015)/.085)**2<1)&(c[:,1]>.585)|((c[:,1]>.635)&(c[:,2]>.035)))&~(isarm(c)&(c[:,1]<.40))
O._C['h_skt']=[('h_skink',shell(lambda c:~top(c)&((c[:,1]>.45)|isarm(c)),0.))]
GRNS=hx('04201a 083428 0c4c38 12664a 1a825e 289e74 44b88c 70d0a8 a2e4c8 d2f4e4 f4fffa')
NV=hx('060a1c 0c1430 142046 1e305e 2a4278 3a5892 5072ac 6e90c4 94b0d8 c0d2ea e8f0fa')
KITR=[('h_skt','.',SK,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',NV,'smooth'),('h_boot','.',WHT,'smooth'),('h_shirt','.',GRNS,'smooth'),('h_cuff','.',WHT,'x'),('h_under','.',GRNS,'smooth'),('h_coll','.',WHT,'x')]
V_={n:np.asarray(O._C[n][0][1].vertices,float)[::7] for n in('h_boot','h_trou','h_shirt','h_hair')};FL=-.93
def gr(P,up=0.):
    P=dict(P);r=np.array(P.get('root',(0,0,0)),float);f=poser(P);lo=min(f(V_[n],n)[:,1].min() for n in V_);r[1]-=lo-FL-up;P['root']=r;return P
PH=[0,.12,.25,.38,.50,.62,.75,.88,1]
HIP=[-24,0,20,22,2,-32,-54,-46,-24];KNE=[16,22,14,44,88,92,64,24,16];ANK=[-4,-12,22,34,20,4,-6,-6,-4]
cs=lambda y:CubicSpline(PH,y,bc_type='periodic');FH,FK,FA=map(cs,(HIP,KNE,ANK))
def run(p):
    a,b=p%1,(p+.5)%1;h=lambda q:float(FH(q));s=math.sin(2*np.pi*(p+.03));aL,aR=(h(b)+12)*.85,(h(a)+12)*.85
    P=dict(rroot=(7,0,0),waist=(5,11*s*.8,0),neck=(-9,-7*s,0),hipL=(h(a),0,0),hipR=(h(b),0,0),knL=(float(FK(a)),0,0),knR=(float(FK(b)),0,0),anL=(float(FA(a)),0,0),anR=(float(FA(b)),0,0),shL=(aL,0,-16),shR=(aR,0,16),elL=(-86+.15*aL,0,0),elR=(-86+.15*aR,0,0))
    return gr(P,.045*max(0,math.sin(4*np.pi*(p-.14))))
def smile(d,P,amt=1.):
    """soften the painted mouth into a small smile"""
    X=d['P'].astype(float);g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']));nm=np.array(d['names']+['']);x,y=X[...,0],X[...,1];sk=(nm[d['pid']]=='h_skink')&(X[...,2]>.045)
    px=1/d['view']['s'];w=.0265;c=.7375+amt*.0065*((np.abs(x)/w)**2)
    k=sk&(np.abs(x)<w*1.10)&(np.abs(x)>w*.35)&(np.abs(y-c)<max(.0010,px*.55));d['im'][k]=(44,14,18)
    for s in(-1,1):k=sk&(np.abs(x-s*(.031+.003*np.cos((y-.742)*160)))<max(.0008,px*.5))&(np.abs(y-.745)<.009);d['im'][k]=(d['im'][k]*.72).astype(np.uint8)
    return d
def colonpose(P):
    g=lambda k:np.array(P.get(k,(0,0,0)),float)
    def f(v,name):
        w=(ss_(v[:,1],.0,.24)*.8)[:,None];j=np.array(J['waist']);u=v*(1-w)+((v-j)@rot(*g('waist')).T+j)*w;return u@rot(*g('rroot')).T+g('root')
    return f
def spr(P,**k):d=face(sprite(KITR,deform=poser(P),**k),P);return smile(d,P)
WIDE=dict(cen=(0,-.02,.10),ext=1.95,w=430,h=370,pitch=5,yaw=62,aol=.1,aon=12)
MID=dict(cen=(.0,.40,.05),ext=1.14,w=330,h=500,pitch=3,yaw=36,aol=.06,aon=12)
STD=dict(cen=(0,.50,.02),ext=.92,w=300,h=520,pitch=0,yaw=10,aol=.05,aon=16)
def st(i,n=6):q=2*np.pi*i/n;return dict(shL=(4,0,-17+1.2*math.cos(q)),shR=(4,0,17-1.2*math.cos(q)),elL=(-14,0,0),elR=(-14,0,0),waist=(1.2*math.cos(q),0,0),neck=(-1,6,1.5*math.sin(q)))
def col(P,pal,**k):return sprite([('colon','(?<!appendix)$',pal,'haustra')],deform=colonpose(P),**k)
B=dict(wide=lambda n=14:[spr(run(i/n),**WIDE) for i in range(n)],mid=lambda n=14:[spr(run(i/n),**MID) for i in range(n)],midc=lambda n=14:[col(run(i/n),'colon',**MID) for i in range(n)],stand=lambda:[spr(st(i),**STD) for i in range(6)],standc=lambda:[col(st(i),'colon',**STD) for i in range(6)],
 test=lambda:[spr(run(.3),**WIDE),spr(run(.1),**MID),col(run(.1),'colon',**MID),spr(st(0),**STD),col(st(0),'colon',**STD)])
if __name__=='__main__':
    for k in sys.argv[1:]:
        t=time.time();d=[{a:b for a,b in x.items() if a in('im','m')} for x in B[k]()];pickle.dump(d,open(HERE+f'a/{k}.pkl','wb'),4);print(k,len(d),round(time.time()-t,1),flush=True)
        z=[np.where(x['m'][...,None],x['im'],np.uint8([240,170,130])) for x in d];Hh=max(a.shape[0] for a in z);z=[np.pad(a,((0,Hh-a.shape[0]),(0,3),(0,0))) for a in z];n=7
        if k=='test':n=5
        rows=[np.concatenate(z[i:i+n],1) for i in range(0,len(z),n)];rows=[np.pad(r,((0,0),(0,rows[0].shape[1]-r.shape[1]),(0,0))) for r in rows];cv2.imwrite(HERE+f't/{k}.png',np.concatenate(rows,0)[...,::-1])
