"""her, about seventy: ivory scarf, cobalt dress. Waters the plant; the right arm goes weak"""
import sys;sys.path.insert(0,'/home/claude/px/vid/stillpond')
from bk_garden import *
from scipy.optimize import minimize
S1=hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff');IV=hx('3a2a40 5e4c62 847284 a8989e c6b8b4 dccfc4 ebe1d4 f5eee2 fbf7ee fffdf8 ffffff')
CB=hx('060a2c 0c164a 14266c 1e3a90 2c52b4 4470d0 6692e2 90b4ee bad2f6 dce8fc ffffff')
WHO['E']=dict(sk=S1,hj=IV,dr=CB,sc=.93,sx=.79)
g=rot(0,42,0);RT=np.array([-.25,0,.02]);w=lambda p:RT+g@np.array(p,float)
B=dict(root=tuple(RT),rroot=(0,42,0),waist=(6,0,0),neck=(16,0,0),shL=(4,0,-13),shR=(2,0,13),elL=(-16,0,0),elR=(-14,0,0),sc=.93,sx=.79,twL=0.,twR=0.)
def pz(n,f):
    p=HERE+'a/pz_%s.pkl'%n
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    q=f();pickle.dump(q,open(p,'wb'));return q
def grip(P):
    c=hpt(P,'R');n=hpt(P,'R',(0,0,0));return c
if __name__=='__main__':
    q='q' in sys.argv;an=5 if q else 14
    up=pz('up',lambda:hold2(B,w((-.12,.245,.47)),'R',g@np.array([.25,-.05,1.]),g@np.array([1.,-.15,-.2])))
    half=pz('half',lambda:hold2(B,w((-.17,.03,.30)),'R',g@np.array([.1,-.75,.7]),g@np.array([1.,0,-.2])))
    limp=dict(B,shR=(3,0,9),elR=(-7,0,0),twR=0.)
    hold_=pz('hold',lambda:hold2(limp,w((-.205,.17,.135)),'L',g@np.array([-1.,.1,.0]),g@np.array([-.2,-.1,-1.])))
    def M(a,b,k):return mix(a,b,k)
    L=[('up0',up,dict(o=1.),0,16,1),('up1',up,dict(o=1.),-.8,16,1),('upb',up,dict(o=.1),-.4,16,1),
       ('f1',M(up,half,.5),dict(o=1.,mouth=.3),0,17,0),('f2',half,dict(o=1.,mouth=.5,brow=.5),1,18,0),('f3',M(half,limp,.55),dict(o=1.,mouth=.5,brow=.6),2,20,0),('l0',M(limp,hold_,.0),dict(o=1.,mouth=.35,brow=.7),3,24,0),('l1',M(limp,hold_,.5),dict(o=1.,mouth=.3,brow=.7),3,26,0),('l2',hold_,dict(o=1.,mouth=.2,brow=.7),3,27,0),('l3',hold_,dict(o=1.,mouth=.2,brow=.7),2.2,27,0),('l4',hold_,dict(o=.08,mouth=.2,brow=.7),2.6,27,0)]
    if q:L=[L[0],L[4],L[8]]
    out={}
    for n,P,f,wd,nk,cup in L:
        P=dict(P,waist=(6+wd,0,0),neck=(nk,0,0));R,Q_=woman('E',P,extra=False);c=hpt(Q_,'R');ex=[]
        if cup:c2=c+g@np.array([.045,.0,.015]);ex=cupm(c2,g@rot(48,0,0)@rot(0,150,0),1.22)
        o=people([R+ex],CAMG,faces=[('fskin',dict(dict(gy=-.003),**f))],aon=an,mood='day',pts=[c,c+g@np.array([.045,0,.015])]);out[n]=o;print(n,round(time.time()-t0,1),flush=True)
    if not q:pickle.dump(out,open(HERE+'a/her.pkl','wb'))
    G=pickle.load(open(HERE+'a/garden.pkl','rb'));o=[]
    for k,s in out.items():a=G['im'].copy();a[~G['m']]=(250,190,150);a[s['m']]=s['im'][s['m']];o.append(a)
    cv2.imwrite(HERE+'t/her.png',cv2.resize(np.concatenate(o[:6],1)[...,::-1],None,fx=1.7,fy=1.7,interpolation=0))
