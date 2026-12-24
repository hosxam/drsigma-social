"""ward at night: mint walls, she sits up in bed, dressed, scarf on; a doctor at the wall phone"""
import sys;sys.path.insert(0,'/home/claude/px/vid/yellowwater')
from bk_din import *
import bedr as BR_
G.update(mint=hx('06181c 0c2a2e 144044 1f585a 2f7270 468c86 66a69c 8cbfb2 b2d6c8 d4eade f0faf4'),blan=hx('1c0c34 2e1650 44246e 5c368c 764ca8 9268c0 ae88d4 c8aae6 dfcaf2 f0e4fa ffffff'),scr=hx('061c2c 0a3044 10465e 185e78 247892 3692aa 50aabe 76c2d0 a0d8e0 c8eaee ecf8fa'),steel=Q['steel'],crim=hx('240208 48060e 720c16 9c1420 c4202c e03a3e f05e56 f88a7a fcb8a6 fedcd0 ffffff'),dark=P2['dark'])
W=W_;wx0,wx1,wy0,wy1=-.92,-.10,.55,1.52;WC=np.array([.27,1.17,WZ_+.03])
def wroom():
    P=[(BX(-1.9,1.9,FL_-.05,FL_,WZ_,1.9),None,G['floor'],'floor','floor')]
    P.append((cat(BX(-1.9,wx0,.44,2.7,WZ_-.06,WZ_),BX(wx1,1.9,.44,2.7,WZ_-.06,WZ_),BX(wx0,wx1,.44,wy0,WZ_-.06,WZ_),BX(wx0,wx1,wy1,2.7,WZ_-.06,WZ_)),None,G['mint'],'wall','wall'));P.append((cat(BX(-1.9,1.9,FL_,.44,WZ_-.06,WZ_)),None,(G['mint']*.72).astype(np.uint8),'wall','dado'));P.append((cat(BX(-1.9,1.9,.42,.475,WZ_,WZ_+.03),BX(-1.9,1.9,FL_,FL_+.09,WZ_,WZ_+.015)),None,G['white'],'x','rail'))
    P.append((cat(BX(wx0-.05,wx0,wy0-.05,wy1+.05,WZ_-.05,WZ_+.03),BX(wx1,wx1+.05,wy0-.05,wy1+.05,WZ_-.05,WZ_+.03),BX(wx0-.05,wx1+.05,wy1,wy1+.05,WZ_-.05,WZ_+.03),BX(wx0-.09,wx1+.09,wy0-.06,wy0,WZ_-.05,WZ_+.07),BX((wx0+wx1)/2-.014,(wx0+wx1)/2+.014,wy0,wy1,WZ_-.05,WZ_-.01)),None,G['white'],'x','win'));P.append((BX(wx0-.02,wx1+.02,wy0-.02,wy1+.02,WZ_-.08,WZ_-.07),None,G['white'],'x','tsky'))
    x,y,z=WC;P.append((cyl((x,y,z-.02),(x,y,z+.025),.175,64),None,G['steel'],'gloss','ck'));P.append((cyl((x,y,z+.025),(x,y,z+.027),.152,64),None,G['white'],'flatc','cface'))
    # curtain on a rail, right
    cu=grid(lambda u,v:(lp(.86,1.35,u)+.012*np.sin(v*7+u*20),lp(-.50,1.85,v),-1.02+.035*np.sin(u*30)+.012*np.sin(u*14+v*3)),110,20);P.append((cu,None,G['blan'],'cloth','cur'));P.append((cyl((.80,1.88,-1.02),(1.9,1.88,-1.02),.014),None,G['steel'],'gloss','rod'))
    # bedside locker with a jug of water
    nx,nz=-.80,-.92;P.append((cat(rbox(nx-.20,nx+.20,-.12,-.08,nz-.20,nz+.20,.01,2),rbox(nx-.18,nx+.18,FL_+.03,-.12,nz-.18,nz+.18,.008,2)),None,G['cream'],'x','lock'));P.append((lathe([(.001,0),(.05,0),(.055,.16),(.050,.16),(.046,.01),(.001,.01)],32,None,(nx-.03,-.08,nz)),None,G['blue'],'gloss','jug'))
    return P
def wbed():
    P=[(rbox(-W,W,MT-.17,MT,-1.04,1.04,.045,4),None,G['white'],'x','matt')]
    hb=[rbox(-W-.02,W+.02,MT-.10,.42,-1.16,-1.11,.03,3)];P.append((cat(*hb),None,G['cream'],'x','head'));bars=[]
    for sx in(-1,1):
        x=sx*(W+.045)
        for y in(MT+.06,MT+.14,MT+.22):bars.append(cyl((x,y,-.72),(x,y,.10),.012))
        for z in(-.72,-.45,-.18,.10):bars.append(cyl((x,MT-.10,z),(x,MT+.22,z),.012))
    P.append((cat(*bars),None,G['steel'],'gloss','bars'));P.append((cat(rbox(-W-.03,W+.03,MT-.26,MT-.16,-1.08,1.08,.012,2),*[BX(sx*(W+.01)-.03,sx*(W+.01)+.03,FL_,MT-.1,sz*1.0-.03,sz*1.0+.03) for sx in(-1,1) for sz in(-1,1)]),None,G['steel'],'gloss','frame'))
    # tall pillow against the head end
    def pill(u,v):x=lp(-.36,.36,u);y=lp(MT+.0,MT+.60,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**5);return (x,y,-1.10+.10*(1-v)+.17*max(0,e)**.6+.005*np.sin(x*50+y*30))
    P.append((grid(pill,60,60),None,G['white'],'x','pill'));return P
def quiltw(P,z0,br=0.):
    o=BR_.quilt(P,z0,0,br);b=[q[0] for q in o if q[4]!='q_hem'];h=[q for q in o if q[4]=='q_hem'][0];return [(cat(*b),None,G['blan'],'cloth','quilt'),(h[0],None,G['white'],'cloth','hem')]
SITW=dict(root=(0,.0,-.16),rroot=(-74,0,0),hipL=(-14,0,-3),hipR=(-14,0,3),waist=(56,0,0),neck=(14,0,0),shL=(-26,0,-12),shR=(-26,0,12),elL=(-44,-14,0),elR=(-44,14,0),sc=.97,sx=.88)
CW=camera(-14,17,222,(.02,.33,-.45));CF=camera(-10,8,430,(-.02,.56,-.6));CD=camera(4,9,300,(.36,.70,-.35))
PLA[:]=[((-1.0,1.6,.6),1.9,.25),((-.35,1.2,-1.05),1.4,.30),((.25,1.75,-.35),1.15,.25)]   # room, window, bed lamp
def doc(P):
    SC=G['scr'];return [pose('h_skinc',P,SKB,'skin','skin'),pose('h_hair',P,G['hair'],'hair','hair'),pose('h_brow',P,G['hair'],'x','brow'),pose('h_trou',P,SC,'cloth'),pose('h_boot',P,Q['shoe'],'x'),armcut('b_tee',P,G['white'],'cloth',lambda c:(c[:,1]>.47)&(np.abs(c[:,0])<.11)),pose('h_scrub',P,SC,'cloth')]
def tube(C,r,k=8):
    C=np.asarray(C,float);T_=np.gradient(C,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9;a=np.cross(T_,[.13,.2,.97]);a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T_,a);th=np.linspace(0,2*np.pi,k,endpoint=False);return loft([C[i]+r*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(C))])
def handset():
    x=np.linspace(-.095,.095,40);g=tube(np.stack([x,.018*(1-(x/.095)**2)-.004,0*x],1),.0175,18);o=[g]
    for sx in(-1,1):o.append(lathe([(.001,.022),(.022,.020),(.031,.008),(.033,-.012),(.036,-.028),(.034,-.036),(.026,-.038),(.001,-.034)],26,None,(sx*.098,0,0)))
    return cat(*o)
def shotw(ps,cam,e=1.,mouth=0.,brow=-.3,aon=12,gaze=0.,gy=0.,doc_=False):
    o=shot(ps,cam,e,mouth,brow,aon,gaze,gy);return o
def shot2(ps,cam,e,mouth,brow,aon,gaze=0.,gy=0.,de=1.):
    d=render(ps,cam,aon=aon,aol=.3,edge=.02,pls=PLA);paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);M1,C1=d['ovm'],d['ovc']
    if 'skin' in d['names']:paint(d,o=de,mouth=.45,brow=-.2,who='skin',bd=False,gaze=-.003);M2=d['ovm'];C1[M2]=d['ovc'][M2];M1=M1|M2
    d['ovm'],d['ovc']=M1,C1;nm=np.array(d['names']+['']);A=d['A'];d['e']=d['e']&~(np.isin(nm[d['pid']],['top','robe'])&(A[...,1]>.42)&(A[...,1]<.535)&(np.abs(A[...,0])<.165));e_=d['e'];o={}
    for k,L,c,amb in(('d',d['PL'][0]*1.4,(.62,.70,.72),(.42,.46,.52)),('w',d['PL'][1]*1.5,(.70,.62,.40),(.10,.08,.05)),('n',d['PL'][0]*1.2,(.16,.24,.46),(.20,.24,.42)),('l',d['PL'][2]*1.5,(1.05,.84,.52),(.03,.02,.01))):
        a=pal_(d,.20+.62*d['v']+.24*np.minimum(L,1))*(np.array(amb)+q8(np.minimum(L,1.25))*np.array(c));a[e_]=a[e_]*.12+np.array([6,10,18]);o[k]=np.clip(a,0,255).astype(np.uint8)
    o['sky']=(nm[d['pid']]=='tsky');o['ck']=proj(cam,WC+[0,0,.027])[:2];o['ckr']=.152*cam['ppm'];return o
_her=her
def her(P):
    R=_her(P);m,v=R[-1][:2];k=v[np.asarray(m.faces)][:,:,1].min(1)>.10;R[-1]=(trimesh.Trimesh(m.vertices,np.asarray(m.faces)[k],process=False),)+R[-1][1:];return R
if __name__=='__main__':
    T='test' in sys.argv;aon=4 if T else 14;base=wroom()+wbed();t0=time.time();o={}
    def H(n,a,b=0.):return dict(SITW,neck=(n,0,a),waist=(56+b,0,0))
    HP=hold(SITW,np.array([.125,.175,.03]),'L',down=(-.75,-.1,.6));HP=hold(HP,np.array([-.125,.175,.03]),'R',down=(.75,-.1,.6))
    for s_ in('L','R'):HP['tw'+s_]=HP['tw'+s_]+(175 if s_=='L' else -175)
    SITW.update({k:HP[k] for k in('shL','shR','elL','elR','twL','twR')});up=[H(8,0),H(9.5,0,.8)];dz=[H(16,0,2),H(30,-10,6),H(38,-14,9)]
    if T:up=up[:1];dz=dz[1:2]
    if 'call' in sys.argv:o=pickle.load(open(A_+'ward.pkl','rb'))
    else:o['up']=[shot2(base+quiltw(P,-.10)+her(P),CW,.95,0,-.6,aon,gaze=.002) for P in up]
    if 'call' not in sys.argv:o['dz']=[shot2(base+quiltw(P,-.10)+her(P),CW,e,.15,-.5,aon) for P,e in zip(dz,(.6,.3,.0) if not T else(.3,))]
    print('bed',time.time()-t0,flush=True)
    D=dict(root=(.62,FL_+.86,-.42),rroot=(0,-52,0),shL=(2,0,-13),shR=(4,0,13),elL=(-14,0,0),elR=(-24,0,0),neck=(8,0,0),waist=(3,0,0))
    # handset beside the right cheek (viewer's left ear stays free): left hand, viewer's right
    ear=np.array([.098,.800,-.005]);mo=np.array([.062,.728,.088]);u=(mo-ear);u/=np.linalg.norm(u);inn=np.array([-1.,0,-.35]);inn-=u*(inn@u);inn/=np.linalg.norm(inn);R=np.stack([u,-inn,np.cross(u,-inn)],1);hs=handset();hv=(np.asarray(hs.vertices)*.92)@R.T+(ear+mo)/2-inn*.030
    gr=(ear+mo)/2-inn*.045;D=back(D,tuple(gr),'L',nrm=tuple(-inn),across=(0,1,-.1),dn=.3);dp=doc(D);hw=poser(D)(hv,'g_hair');dp.append((trimesh.Trimesh(hw,hs.faces,process=False),None,G['crim'],'gloss','hs'))
    a=poser(D)(np.array([(mo-inn*.03+u*.03)]),'g_hair')[0];b=np.array([.98,.62,WZ_+.10]);k=np.linspace(0,1,120)[:,None];C=a*(1-k)**2+2*k*(1-k)*np.array([.95,.10,-.75])+b*k*k;w=np.linspace(0,2*np.pi*24,120);C=C+.012*np.stack([np.cos(w),0*w,np.sin(w)],1);dp.append((tube(C,.004,6),None,G['dark'],'gloss','cord'))
    dp.append((rbox(.88,1.08,.60,.90,WZ_,WZ_+.08,.02,3),None,G['crim'],'gloss','wph'))
    P=dz[-1];q=base+quiltw(P,-.10)+her(P)+dp;o['call']=[shot2(q,CD,.0,.15,-.5,aon)];print('call',time.time()-t0,flush=True)
    pickle.dump(o,open(A_+'ward.pkl','wb'));add=lambda q,**k:np.clip(sum(q[a].astype(float)*b for a,b in k.items()),0,255).astype(np.uint8)
    cv2.imwrite(Y0D+'v/ward.png',np.concatenate([add(o['up'][0],d=1,w=1),add(o['up'][0],n=1,l=1),add(o['dz'][0],n=1,l=1),add(o['call'][0],n=1,l=1)],1)[...,::-1])
