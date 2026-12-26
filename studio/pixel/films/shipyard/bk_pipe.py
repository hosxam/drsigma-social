"""thirty years ago, below deck: the young man wraps a hot pipe in white lagging"""
import sys
from eng import *
CP=camera(-8,3,372,(-.02,.40,0));PLS=[((-1.9,2.2,1.5),2.6,.12),((1.6,.0,1.6),1.7,.3)]
PZ,PY,PR=.44,.13,.105
STEEL=hx('0c1420 16222f 223242 304458 425a70 587389 728ea2 92acbb b4c8d2 d4e2e8 f6fafc');LAG=hx('4a4c5a 6a6e7c 8a90a0 a8afbd c2c8d2 d6dae2 e6e9ee f2f4f6 fcfcfc ffffff ffffff');COPP=hx('2c0c06 4e180c 742a14 9a4220 bc5e30 d67e48 e8a068 f4c090 fcdcb8 fff0de ffffff')
def pipe(xw):
    """bare hot pipe with flanges; lagging wound on from the left as far as xw"""
    P=[(cyl((-1.3,PY,PZ),(1.3,PY,PZ),PR,48),None,COPP,'gloss','pipe'),(cat(*[cyl((x-.022,PY,PZ),(x+.022,PY,PZ),PR+.045,40) for x in(.78,)]),None,STEEL,'gloss','flange')]
    def f(u,v):
        x=lp(-1.3,xw,u);a=2*np.pi*v;s=(x/.115+v)%1;r=PR+.032+.016*s**.6-.016*(s>.94)+.003*np.sin(a*7+x*60);r*=1-.0*x;return (x,PY+r*np.sin(a),PZ+r*np.cos(a))
    P.append((grid(f,420,64),None,LAG,'cloth','lag'))
    def g(u,v):
        x=lp(-1.3,1.3,u);a=2*np.pi*v;s=(x/.115+v)%1;r=.135+.016*s**.6-.016*(s>.94)+.003*np.sin(a*7+x*60);return (x,-.185+r*np.sin(a),PZ+.06+r*np.cos(a))
    P.append((grid(g,420,64),None,LAG,'cloth','lag2'));P.append((cat(*[cyl((x-.02,-.185,PZ+.06),(x+.02,-.185,PZ+.06),.165,40) for x in(-.30,.34)]),None,STEEL,'gloss','clamp'));return P
def tail(xw,H1):
    """the loose strip between the wrap and his hand"""
    A=np.array([xw-.05,PY+PR+.03,PZ+.05]);B=np.array(H1)+[0,-.01,.02]
    def f(u,v):p=A*(1-u)+B*u;p=p+np.array([0,.05*np.sin(np.pi*u),.03*np.sin(np.pi*u)]);w=(v-.5)*.11;return (p[0]+w*.9,p[1]+.004*np.sin(u*20),p[2]+w*.35)
    return (grid(f,40,14),None,LAG,'cloth','strip')
BASE=dict(sc=1.,sx=1.,root=(.0,.0,.0),rroot=(0,4,0),waist=(10,0,0),neck=(6,0,0),hipL=(-4,0,-3),hipR=(-4,0,3))
def poses():
    o=[]
    for i in range(6):
        ph=i/6*2*math.pi;xw=lp(-.16,.10,i/5);a=ph;R1=PR+.05
        t1=np.array([xw+.05,PY+R1+.045+.05*math.sin(ph),PZ-.00+.03*math.cos(ph)]);t2=np.array([xw-.22,PY+R1*.9+.02,PZ+.05])
        P=hold2(dict(BASE,neck=(5,-6+3*i,0)),t1,'L',(-.75,-.1,.55),(0,-1,.2),dn=.12,pn=.10);P=hold2(P,t2,'R',(.6,-.2,.65),(0,-1,.0),dn=.12,pn=.10);o.append((P,xw,t1))
    return o
if __name__=='__main__':
    q='q' in sys.argv
    if 'pose' in sys.argv:pickle.dump(poses(),open(AA+'pp.pkl','wb'))
    PP=pickle.load(open(AA+'pp.pkl','rb'));o=[]
    for i in((0,3) if q else range(6)):
        P,xw,t1=PP[i];d=shot2(lagger(P)+pipe(xw)+[tail(xw,t1)],CP,PLS,4 if q else 11,face=dict(o=.75,mouth=0.,brow=.1,gy=-.002),W_=((1.05,.92,.66),(.34,.40,.56),(1.1,.5,.22)));o.append(keep(d));print(i,time.time()-t0,flush=True)
    pickle.dump(o,open(AA+'pipe.pkl','wb'));strip_(o,'pipe.png')
