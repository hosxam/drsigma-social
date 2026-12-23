"""garden hammock with a heavy ball, specimen cup, dripping tap"""
import sys;sys.path.insert(0,'/home/claude/px/vid/slackhammock')
from bk_ppl import *
def cloth(s,k=1.,n=90,m=46):
    """s sag in metres, between two posts at x=-.95/.95 ; k ball weight for a round dent"""
    def f(u,v):
        x=lp(-.80,.80,u);q=(v-.5)*2;w=.10+.26*math.sin(math.pi*u)**.6;y=.12-s*(4*u*(1-u))**.9+.11*q*q*math.sin(math.pi*u)+.006*math.sin(v*60);return (x,y-.05*k*math.exp(-((x/.22)**2+(q/.6)**2)),q*w)
    g=grid(f,n,m);c=g.triangles_center;i=(np.floor((c[:,0]+2)/.115)%2).astype(int);A=trimesh.Trimesh(g.vertices,g.faces[i==0],process=False);B=trimesh.Trimesh(g.vertices,g.faces[i==1],process=False)
    ro=[]
    for sd in(-1,1):
        for q in np.linspace(-1,1,9):p=np.array(f(0. if sd<0 else 1.,q/2+.5));ro.append(cyl(tuple(p),(sd*1.02,.26,0),.006,6))
    edge_=[cyl(tuple(np.array(f(a,v))),tuple(np.array(f(a+1/40,v))),.012,8) for v in(0.,1.) for a in np.arange(0,1,1/40)]
    return [(A,None,PC['coral'],'cloth','c1'),(B,None,PC['cream'],'cloth','c2'),(cat(*ro,*edge_),None,PC['sand'],'x','rope')]
CH_=camera(-16,14,172,(0,-.10,0));LH=[((-1.8,2.3,2.0),3.4,.32),((1.9,.9,.8),1.9,.2)]
def bham():
    r=np.random.default_rng(3);post=[(cat(*[cyl((sd*1.05,FL0,0),(sd*1.02,1.5,-.0),.055,18) for sd in(-1,1)]),None,PC['oran'],'wood3','post')];gr=[(BX(-6,6,FL0-.05,FL0,-2.2,5),None,PC['leaf'],'wall','grass')]
    tu=[]
    for i in range(150):
        x,z=r.uniform(-1.6,1.6),r.uniform(-1.6,1.4);h=r.uniform(.05,.13);tu.append(trimesh.Trimesh([[x-.012,FL0,z],[x+.012,FL0,z],[x+r.uniform(-.04,.04),FL0+h,z]],[[0,1,2]],process=False))
    gr.append((cat(*tu),None,PC['leaf'],'x','tuft'));gr.append((cat(*[ball((x,y,-1.9),(q,q*.8,.4)) for x,y,q in((-1.5,-.5,.7),(-.6,-.62,.55),(.4,-.55,.65),(1.4,-.45,.75))]),None,PC['leaf'][:7],'wall','bush'))
    o=[]
    for s,b in((.20,None),(.24,.30),(.30,0.),(.40,0.),(.50,0.),(.56,0.),(.55,.22),(.53,.75),(.52,None)):
        P=gr+post+cloth(s,1. if b is not None and b<.1 else .0)
        if b is not None:P.append((ball((0,.12-s+.17+b,0),(.21,.21,.21)),None,PC['navy'],'gloss','ball'))
        d=render(P,CH_,w=WP,h=HP,aon=9,aol=.4,edge=.03,pls=LH);q=lit(d,CH_,'room');k=~q['m'];sk=ramp(np.clip(np.linspace(.10,.95,HP)[:,None]*np.ones((1,WP))+.05*cv2.resize(noise(H,W,20,4),(WP,HP)),0,.99),PCsky,.9).astype(np.uint8);q['im'][k]=sk[k];o.append(dict(im=q['im'],m=q['m'],cam=1))
    dump('gham',o);return [o[0],o[4],o[8]]
from kit import ramp,noise,hx as hk
H,W=520,300
PCsky=hk('1e1a4a 34286a 57398a 8a4c96 c0648e e88878 f8b06c fcd884 fff0b8')
def bcup():
    cam=camera(0,14,1500,(0,.045,0));LQ=[((-.5,.8,.7),1.1,.35),((.5,.3,.5),.7,.2)];pr=[(.001,0),(.036,0),(.040,.004),(.044,.092),(.047,.094),(.047,.098),(.043,.098),(.0425,.09)]
    A=render([(lathe(pr,70),None,PC['white'],'gloss','cup')],cam,w=200,h=260,aon=12,aol=.05,edge=.004,pls=LQ);B=render([(lathe([(.001,.004),(.0375,.004),(.0410,.060),(.001,.0605)],70),None,PC['must'],'gloss','ur')],cam,w=200,h=260,aon=12,aol=.05,edge=.004,pls=LQ);a,b=lit(A,cam,'room'),lit(B,cam,'room');o=dict(cup=(a['im'],a['m']),ur=(b['im'],b['m']));dump('cup',o);im=a['im'].copy();k=b['m'];im[k]=(im[k]*.35+b['im'][k]*.65).astype(np.uint8);return [dict(im=im,m=a['m'])]
def btap():
    cam=camera(-34,8,760,(.0,.0,.06));LQ=[((-.9,.9,.9),1.7,.35),((.8,.3,.5),1.0,.2)]
    from scipy.interpolate import CubicSpline
    Pt=CubicSpline(np.linspace(0,1,6),np.array([(0,-.09,0),(0,.09,0),(0,.165,.035),(0,.175,.10),(0,.13,.150),(0,.07,.155)]))(np.linspace(0,1,60));T_=np.gradient(Pt,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);tt=np.linspace(0,2*np.pi,40,endpoint=False);sp=loft([p+.018*(np.cos(tt)[:,None]*np.array([1.,0,0])+np.sin(tt)[:,None]*np.cross(t_,[1.,0,0])) for p,t_ in zip(Pt,T_)])
    P=[(cat(sp,cyl((0,.075,.155),(0,.058,.155),.022,24)),None,PC['grey'],'gloss','sp'),(cat(cyl((0,-.10,0),(0,-.06,0),.042,30),cyl((.0,.02,0),(.075,.02,0),.013,16),ball((.085,.02,0),(.022,.022,.022))),None,PC['must'],'gloss','hd')]
    P.append((cat(BX(-.6,.6,-.13,-.10,-.10,.02)),None,PC['cream'],'gloss','top'))
    d=render(P,cam,w=W,h=H,aon=12,aol=.1,edge=.008,pls=LQ);q=lit(d,cam,'room');q['tip']=tuple(proj(cam,np.array([(0,.055,.155)]),W,H)[0,:2]);dump('tap',dict(im=q['im'],m=q['m'],tip=q['tip']));return [q]
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R+=dict(ham=bham,cup=bcup,tap=btap)[k]()
    showim(R,'t/prop.png',1.2)
