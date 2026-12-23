"""faces, glass heads with the real brain, the hippocampi, the four jars"""
import sys;sys.path.insert(0,'/home/claude/px/vid/parkedcar')
import pset
from pset import PC,SKA,SKB
from geope import *
import math,geope,time;t0=time.time();HERE='/home/claude/px/vid/parkedcar/'
def dump(n,o):pickle.dump(o,open(D+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
K_=lambda d,k=('im','m','face','P','view'):{q:(d[q].astype(np.float32) if q=='P' else d[q]) for q in k if q in d}
def jaw(v,o,n):
    if n!='VH_F_skin' or o==0:return v
    v=v.copy();x,y,z=v.T;f=np.clip((z+.03)/.05,0,1);w=np.clip((.699-y)/.004,0,1)*np.clip((y-.636)/.03,0,1)*f*np.exp(-(np.abs(x+.006)/.050)**4);v[:,1]-=.0150*o*w;v[:,2]-=.003*o*w;return v
def shape(v,who):
    """A long and narrow, B round and short: a different face, not a different dye"""
    v=np.array(v,float);kx,ky=dict(A=(.95,1.05),B=(1.05,.955),D=(1.,1.))[who];w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(kx-1)*w)-.006;v[:,1]=.70+(v[:,1]-.70)*(1+(ky-1)*w)
    if who=='B':x,y,z=v.T;v[:,2]+=.004*np.exp(-(((np.abs(x+.006)-.040)/.016)**2+((y-.722)/.020)**2))*(z>0)
    return v
WH=dict(A=(SKA,PC['cream'],PC['green'],hx('0a1c16 12302a 1c463c 285e50 387866 4e927e 6cac98 90c4b2 b6dacc dceee6 f6fcfa')),B=(SKB,PC['rose'],PC['blue'],hx('200a18 3a142c 561f42 732c5a 903e72 ab588a c278a2 d69cba e8c0d2 f4e0e8 fdf6f8')),D=(SKB,PC['navy'],PC['oran'],hx('04060f 080c20 0e1532 162048 202e60 2e407a 425692 5e72aa 8294c2 aebad8 dce2f0')))
def head(who,o=0.,aon=16,**kw):
    sk,hj,tu,un=WH[who];geope.TUc=un;c=dict(w=300,h=520,ext=.38,cen=(-.004,.686,0),yaw=dict(A=8,B=-10,D=16)[who],pitch=0);c.update(kw);d=sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),(D+'tunic.glb','.',tu,'skin',drape)],aon=aon,deform=lambda v,n:shape(hijab(jaw(v,o,n),n),who) if n!='tunic' else hijab(v,n),**c);return fix(d)
def bface():
    o={}
    for w in 'AB':o[w]=[K_(head(w))]
    o['D']=[K_(head('D',q)) for q in(0,.35,.7,1.)];dump('faces',o);return [o['A'][0],o['B'][0],o['D'][0],o['D'][3]]
s_=.93;c0=np.array([0,.835,0]);tt=np.array([0,.790,-.052]);T=lambda v:(np.asarray(v)-c0)*s_+tt
HIP='hippocampus_';RAMPH=hx('3a1404 6a2c08 9c4c0e cc741a ee9c2c ffbe48 ffd870 ffeaa0 fff6cc ffffff ffffff')
def bheads():
    """side view: see-through head, whole near half of the brain, hippocampus inside; and the front view"""
    o={};L=[]
    for who in 'AB':
        cam=dict(yaw=78,ext=.40,cen=(0,.715,-.030),aon=12);o[who]=K_(head(who,**cam))
    cam=dict(w=300,h=520,ext=.40,cen=(0,.715,-.030),yaw=78,pitch=0,aol=.012,edge=.003);o['br']=K_(sprite([('brain','.','brain','brain',T)],aon=18,**cam));o['hp']=K_(sprite([('brain',HIP,RAMPH,'smooth',T)],aon=14,**cam));L+=[o['A'],o['B'],o['br'],o['hp']];dump('heads',o)
    f={};cam=dict(w=300,h=520,ext=.300,cen=tuple(T(np.array([[0,.838,-.02]]))[0]),yaw=26,pitch=10,aol=.014,edge=.003);f['br']=K_(sprite([('brain','.','brain','brain',T)],aon=20,**cam));f['hp']=K_(sprite([('brain',HIP,RAMPH,'smooth',T)],aon=16,**cam))
    f['stem']=K_(sprite([('brain','pons|medulla|cerebell|midbrain|peduncle','brain','brain',T)],aon=14,**cam))
    b=np.concatenate([np.asarray(m.vertices) for n,m in O._load('brain') if 'hippocampus_L' in n]);print('hipL',T(b).min(0),T(b).max(0));c=T(b).mean(0)
    cam=dict(w=420,h=520,ext=.062,cen=tuple(c),yaw=70,pitch=26,aol=.008,edge=.006);f['one']=K_(sprite([('brain','hippocampus_L',RAMPH,'lobe',T)],aon=24,**cam));L+=[f['br'],f['hp'],f['one']];dump('front',f);return L
def bjars():
    from geo import rbox,cyl,ball,cat,camera,render
    from room import lathe
    cam=camera(-14,12,560,(0,0,0));o={};PL=[((-1.2,1.4,1.6),2.4,.3),((.9,.3,-.6),.8,.1)]
    from pset import lit
    def shot(P,w=150,h=240):d=render(P,cam,w=w,h=h,aon=16,aol=.08,edge=.006,pls=PL);q=lit(d,cam,'room');return dict(im=q['im'],m=q['m'])
    g=lathe([(.001,-.12),(.098,-.12),(.105,-.112),(.105,.085),(.098,.105),(.082,.115),(.082,.125)],60);lid=lathe([(.001,.125),(.088,.125),(.090,.130),(.090,.160),(.084,.166),(.001,.167)],60)
    o['jar']=shot([(g,None,PC['glass'],'gloss','g')]);o['lid']=shot([(lid,None,PC['oran'],'gloss','l')])
    r=np.random.default_rng(2);Q=[[],[],[]]
    def caps(c,R0,L=.024,R_=.0125):m=cat(cyl((0,-L,0),(0,0,0),R_,16),ball((0,-L,0),(R_,)*3));n=cat(cyl((0,0,0),(0,L,0),R_,16),ball((0,L,0),(R_,)*3));f=lambda a:trimesh.Trimesh(np.asarray(a.vertices)@R0.T+c,a.faces,process=False);return f(m),f(n)
    from body import rot
    def pile(n,top):
        for i in range(n):y=-.10+top*(i/n);a=r.uniform(0,6.28);q=.072*math.sqrt(r.uniform());yield np.array([q*math.cos(a),y,q*math.sin(a)]),rot(*r.uniform(-90,90,3))
    import math as math_
    A_1,B_1=[],[]
    for c,R0 in pile(60,.12):a,b=caps(c,R0);A_1.append(a);B_1.append(b)
    o['b12']=shot([(cat(*A_1),None,PC['red'],'gloss','a'),(cat(*B_1),None,PC['rose'],'gloss','b')])
    X=[[],[],[]]
    for i,(c,R0) in enumerate(pile(70,.12)):
        if i%3==2:a,b=caps(c,R0,.020,.011);X[0].append(a);X[1].append(b)
        else:X[2 if i%3 else 0].append(trimesh.Trimesh(np.asarray(lathe([(.001,-.006),(.017,-.006),(.019,-.003),(.019,.003),(.017,.006),(.001,.006)],20).vertices)@R0.T+c,lathe([(.001,-.006),(.017,-.006),(.019,-.003),(.019,.003),(.017,.006),(.001,.006)],20).faces,process=False))
    o['tab']=shot([(cat(*q),None,p,'gloss',str(i)) for i,(q,p) in enumerate(zip(X,(PC['white'],PC['yel'],PC['blue'])))])
    cl=cat(*[ball((x,y,z),(q,q*.86,q)) for x,y,z,q in((-.045,.02,0,.036),(0,.045,0,.046),(.045,.025,0,.038),(.0,.012,.02,.040),(-.02,.015,.03,.03),(.03,.01,.03,.03))]);o['cloud']=shot([(cl,None,PC['navy'],'cloth','c')])
    dump('jars',o);return list(o.values())
def bcart():
    """the returns trolley"""
    from geo import rbox,cyl,ball,cat,render
    import bake1 as B;from pset import lit,PLS
    r=np.random.default_rng(6);wood=PC['oran'];F=-.915;P=[]
    P.append((cat(*[rbox(-.42,.42,y,y+.03,-.20,.20,.01,2) for y in(F+.16,F+.55)],*[rbox(x-.02,x+.02,F+.08,F+.95,z-.02,z+.02,.008,2) for x in(-.40,.40) for z in(-.18,.18)],cyl((.46,F+.93,-.18),(.46,F+.93,.18),.018)),None,wood,'wood3','c'));P.append((cat(*[cyl((x,F+.05,z-.015),(x,F+.05,z+.015),.05,18) for x in(-.38,.38) for z in(-.18,.18)]),None,PC['tyre'],'gloss','w'))
    for y,n in((F+.19,9),(F+.58,6)):
        x=-.36
        for i in range(n):w=r.uniform(.05,.085);h=r.uniform(.22,.29);P.append((rbox(x,x+w-.004,y,y+h,-.13,.12,.01,2),None,[PC['blue'],PC['rose'],PC['green'],PC['cream'],PC['navy'],PC['teal']][i%6],'gloss','b'));x+=w
    cam=dict(B.CL_);cam['c']=np.array([0,F+.5,0]);o=[]
    for mood in('room','night'):d=render(P,cam,w=180,h=190,aon=14,aol=.3,edge=.02,pls=PLS);q=lit(d,cam,mood);o.append(dict(im=q['im'],m=q['m']))
    dump('cart',o);return o
if __name__=='__main__':
    R=[]
    for k in sys.argv[1:]:R+=dict(face=bface,heads=bheads,jars=bjars,cart=bcart)[k]()
    os.chdir('/');o=[]
    for d in R:a=d['im'].copy();a[~d['m']]=(70,60,90);o.append(a)
    h=max(a.shape[0] for a in o);cv2.imwrite(HERE+'t/b3%s.png'%sys.argv[1],np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,4),(0,0))) for a in o],1)[...,::-1])
