"""him with other people, posed and clothed: day one with the doctor / on the phone at the office window / in the hospital bed / see-through (clothed) from neck to hips"""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
import ent0
from ent0 import *
import ward as WD_
T='test' in sys.argv;AO=4 if T else 12
EM=hx('04201a 083428 0e4c3a 16684c 208460 34a078 56ba92 84d2b0 b4e6d0 dcf6ea ffffff');Q['em']=EM;Q['hr']=hx('060405 0c0809 140e10 1d1518 281e21 35292c 453739 584848 6f5d5b 8a7674 aa9894')
Q['dn']=hx('080c1c 101830 1a2648 263660 34487a 465e92 5e78aa 7c96c0 a0b6d4 c6d4e6 eef4fa');SKX=SKB
CLAY=hx('14102a 201a3e 30285a 433876 584c92 7064ac 8a80c2 a69ed4 c4bee4 e0dcf2 fafaff');SAF=hx('3a1604 5e2a06 88440a b06210 d08220 e69e38 f4b85a fccf82 fee2ac fff2d4 fffcf2')
WHO['D']=dict(sk=SKH,hj=hx('2a0818 48102a 6c1c3e 902c54 b0446c c86484 dc88a0 ecacbc f6ccd6 fce6ea ffffff'),dr=U_['plum'],sc=.98,sx=.82)
WHT=hx('6a7080 8a90a0 a8aebc c2c8d2 d8dce4 e8ecf0 f4f6f8 fcfdfe ffffff ffffff ffffff');RD=hx('2c0408 500a12 7a121c a41e26 c83032 e04a42 f06c58 fa9478 fcbca0 fee0cc ffffff')
_t=RAW['h_trou'];_v=np.asarray(_t.vertices).copy();_k=ss_(_v[:,1],-.05,.03);_v[:,0]*=1-.16*_k;_v[:,2]=(_v[:,2]+.02)*(1-.27*_k)-.02;_t.vertices=_v
lerp_=lambda a,b,k:np.array(a)*(1-k)+np.array(b)*k
def move(m,R,t):return trimesh.Trimesh(np.asarray(m.vertices)@np.asarray(R).T+np.array(t),m.faces,process=False)

def _patch(im,d,p):
    """any skin that peeps through the shirt becomes shirt"""
    A=d['A'];x,y=np.abs(A[...,0]),A[...,1];k=(p=='skin')&(y>.17)&(y<.585)&((x<.20)|(y>.40));l=im[k]@np.array([.3,.59,.11]);im[k]=np.clip(l[:,None]*np.array([.42,.66,1.30])*.72,0,255).astype(np.uint8);return im
ent0.beard=_patch
import bk_set as BS
from bk_set import C_,WHITE,glasshouse,outside,plant,turn,mv
from scipy.interpolate import CubicSpline
SKX=hx('341610 5a2a1c 824630 a66444 c4825a d89e76 e8b894 f3ceae fbe2ca fff2e4 ffffff');Q['em']=hx('0c1636 14224e 1e326a 2a4688 385ca4 4c76bc 6892ce 8aaede b0cbec d6e5f7 f4f9ff');Q['hr']=hx('2a2226 382e34 4a4046 5e545a 746a70 8c8286 a69c9e c0b8b6 d8d2ce ece8e2 ffffff');Q['dn']=hx('10181e 1c2830 2a3a44 3a4e5a 4c6470 607a86 78929c 94aab2 b2c4c8 d2dee0 f0f6f6')
SCF=hx('1e0826 341040 4e1c5c 6a2c78 864092 a058aa b878c0 ce9ad4 e2bee6 f2def4 fdf4fe')
import importlib.util
def scarf_():
    src=open(HERE+'bk_face.py').read();a=src.index('def scarf');b=src.index("O._C['scf']");g={'np':np};exec(src[a:b],g);return g['scarf']()
SCM=scarf_()
def specs():
    P=[];z0=lambda x,y:float(SKN.vertices[(np.abs(SKN.vertices[:,0]-x)<.008)&(np.abs(SKN.vertices[:,1]-y)<.008),2].max())
    zb=z0(0,.806)
    for s in(-1,1):
        a=np.linspace(0,2*np.pi,25);q=[(s*.036+.0262*np.sign(np.cos(t))*abs(np.cos(t))**.65,.806+.0200*np.sign(np.sin(t))*abs(np.sin(t))**.65,zb+.004-.010*abs(np.cos(t))*(np.cos(t)*s>0)) for t in a];P+=[cyl(u,v,.0021,6) for u,v in zip(q,q[1:])];P.append(cyl((s*.0595,.811,zb-.006),(s*.079,.812,zb-.085),.0026,6))
    P.append(cyl((-.011,.810,zb+.004),(.011,.810,zb+.004),.0021,6));return cat(*P)
SPC=specs()
def him_(P,tr='dn',shirt='em',scarf=True,gl=True):
    h=man(P,shirt,tr,SKX,'hr');f=poser(P)
    def col(u,v_):
        a=u*2*math.pi;sd,cs=math.sin(a),math.cos(a);y=lp(.640,.535,v_)-.012*cs*(1-v_);Y_=[.53,.565,.595,.62,.65];rx=np.interp(y,Y_,[.212,.180,.128,.088,.074]);rz=np.interp(y,Y_,[.150,.134,.112,.094,.082]);q=.9;return (rx*math.copysign(abs(sd)**q,sd),y,rz*math.copysign(abs(cs)**q,cs)-.014)
    b=grid(col,90,18);v=np.asarray(b.vertices);h.append((trimesh.Trimesh(f(v,'h_shirt'),b.faces,process=False),v,Q[shirt],'cloth','shirt'))
    if scarf:v=np.asarray(SCM.vertices);h.append((trimesh.Trimesh(f(v,'h_shirt'),SCM.faces,process=False),v,SCF,'cloth','scarf'))
    if gl:v=np.asarray(SPC.vertices);h.append((trimesh.Trimesh(f(v,'h_skinc'),SPC.faces,process=False),None,BS.P_BLK,'x','specs'))
    return h
def can(g,tilt,ry):
    """a watering can hanging from the hand at g"""
    b=[turn([(.001,-.30),(.085,-.30),(.092,-.28),(.092,-.13),(.075,-.11),(.03,-.105)],n=32)];a=np.linspace(np.pi*.98,.02,16);h=[(.085*math.cos(q)*1.0,-.12+.12*math.sin(q),0) for q in a];b+=[cyl(u,v,.010,8) for u,v in zip(h,h[1:])];sp=[(.08,-.26,0),(.17,-.20,0),(.25,-.10,0)];b+=[cyl(u,v,.016,10) for u,v in zip(sp,sp[1:])];b.append(cyl((.245,-.108,0),(.275,-.072,0),.034,16));m=cat(*b);R_=rot(0,ry,0)@rot(0,0,-tilt);T_=lambda p:np.asarray(p)@R_.T+g
    return (trimesh.Trimesh(T_(m.vertices),m.faces,process=False),None,C_['yel'],'gloss','can'),T_(np.array([[.28,-.07,0]]))[0]
CW=camera(-6,5,262,(.14,.33,0))
def front_bench():
    P=[(cat(*[rbox(.16,1.6,-.13,-.10,.12+k*.11,.12+k*.11+.095,.008,2) for k in range(5)]),None,C_['wood'],'wood','bench2'),(cat(*[BX(x-.025,x+.025,FL_,-.13,z-.025,z+.025) for x in(.24,1.2) for z in(.16,.62)]),None,C_['wood'],'x','bl2')]
    for i,(x,z,k,s) in enumerate(((.42,.40,0,1.15),(.68,.30,2,1.0),(.92,.42,0,1.1))):P+=plant(x,-.10,z,k,s,i+30)
    return P
def finish_(q,cam,seed=3):
    k=~q['m'];q['im'][k]=outside(seed=seed)[k];return q
def work():
    bg=glasshouse(z=-1.35)+front_bench();o=[]
    HP=dict(root=(-.16,0,.10),rroot=(0,46,0),neck=(16,-4,0),waist=(4,0,0),sc=1.,sx=.92,twL=0.,twR=0.,shL=(4,0,-9),elL=(-16,0,0),shR=(0,0,8),elR=(-30,0,0))
    LO=hands_(HP,R=((-.10,.30,.40),(.25,-.35,.9),(.9,.0,.2)));HI=hands_(HP,R=((-.08,.36,.42),(.25,-.25,.9),(.9,.1,.2)))
    for k in((1.,) if T else (0.,.5,1.)):
        P={q:(tuple(lerp_(LO[q],HI[q],k)) if np.ndim(LO[q]) else float(LO[q])*(1-k)+float(HI[q])*k) for q in LO};g=hpt(P,'R');c,tip=can(g+np.array([-.015,.015,.01]),8+34*k,-40)
        q=shot(bg+him_(P)+[c],CW,(('skin',dict(brow=.25,mouth=0.,gy=-.0)),),aon=AO,g=(1.25,1.0));q=finish_(q,CW);q['tip']=proj(CW,tip[None])[0,:2];o.append(q);print('work',k,time.time()-t0,flush=True)
    return o
def still():
    """before: he stands with his head low among the same plants"""
    bg=glasshouse(z=-1.35)+front_bench();HP=dict(root=(-.12,0,.05),rroot=(0,14,0),neck=(24,4,0),waist=(3,0,0),sc=1.,sx=.92,twL=0.,twR=0.,shL=(2,0,-8),elL=(-14,0,0),shR=(2,0,8),elR=(-14,0,0));o=[]
    for k in((0,) if T else (0,1)):
        P=dict(HP,neck=(24+3*k,4-10*k,0));q=shot(bg+him_(P,scarf=False),CW,(('skin',dict(brow=-.2,mouth=0.,o=.7)),),aon=AO,g=(.9,.8));q=finish_(q,CW);h=poser(P)(np.array([[0,.80,.0]]),'h_skinc');q['head']=proj(CW,h)[0,:2];o.append(q);print('still',k,time.time()-t0,flush=True)
    return o
WHO['D']=dict(sk=SKH,hj=C_['mint'],dr=U_['burg'],sc=.98,sx=.82)
CD=camera(-4,4,300,(.10,.46,0))
def clinic_():
    CR_=hx('4a2c1c 70462e 966446 b88462 d2a280 e4bc9c f0d0b4 f8e2cc fdf0e2 ffffff ffffff')
    P=[(BX(-2.2,2.2,FL_-.05,FL_,ZW,2.),None,C_['gravel'],'floor','floor'),(BX(-2.2,2.2,.16,2.4,ZW-.06,ZW),None,CR_,'wall','wall'),(BX(-2.2,2.2,FL_,.16,ZW-.06,ZW),None,C_['mint'],'wall','dado'),(BX(-2.2,2.2,.14,.19,ZW,ZW+.025),None,WHITE,'x','rail')]
    P.append((rbox(-.62,.30,.84,1.42,ZW,ZW+.03,.02,3),None,C_['wood'],'x','frame'));P.append((BX(-.58,.26,.88,1.38,ZW+.03,ZW+.034),None,WHITE,'x','board'))
    P.append((cat(BX(.62,1.4,.66,.70,ZW,ZW+.24)),None,WHITE,'x','shelf'));P+=plant(.80,.70,ZW+.13,0,.8,2);P+=plant(1.02,.70,ZW+.13,1,.7,1);return P
def give():
    """the doctor takes the box back"""
    bg=clinic_();o=[];HP=dict(root=(-.24,-.02,-.02),rroot=(0,30,0),neck=(4,8,0),waist=(0,0,0),sc=1.,sx=.90,twL=0.,twR=0.,shL=(2,0,-9),elL=(-18,0,0),shR=(0,0,9),elR=(-18,0,0));h=him_(HP)
    for k in((0.,) if T else (0.,.35,.7,1.)):
        DP=base('D',root=(.42,-.02,.10),rroot=(0,-62,0),neck=(6-3*k,6,0),waist=(4-4*k,0,0),shL=(2,0,-12),elL=(-22,0,0),shR=(2,0,12),elR=(-14,0,0));R0=rot(*DP['rroot']);tg=lerp_((.06,.42,.32),(.235,.23,.27),k);DP=hands_(DP,R=(tuple((tg-np.array(DP['root']))@R0),(-.2,.5,.85),(-.9,.3,-.3)))
        d,_=doctor(DP);g=hpt(DP,'R');bx=rbox(-.082,.082,-.050,.050,-.022,.022,.006,3);st=BX(-.083,.083,-.046,-.026,-.0235,.0235);R=rot(-6,8,10);c=g+np.array([-.030,.045,.035]);ps=[(move(bx,R,c),None,C_['white'],'x','dbox'),(move(st,R,c),None,C_['mint'],'x','dstr')]
        q=shot(bg+h+d+ps,CD,(('skin',dict(brow=.2,mouth=0.)),('fskinD',dict(brow=.2,mouth=.35*(k in(.35,)) ))),aon=AO,g=(1.05,.95));q['board']=proj(CD,np.array([(-.58,1.38,ZW+.034),(.26,1.38,ZW+.034),(.26,.88,ZW+.034),(-.58,.88,ZW+.034)]))[:,:2];nm=np.array([1]);q['z']=None;o.append(q);print('give',k,time.time()-t0,flush=True)
    return o
def bed():
    WD_.V_.update(cur=C_['coral'],apri=hx('183840 265058 366a70 4a848a 62a0a2 7eb8b8 9cced0 badede d6ecea ecf6f4 ffffff'),dado=C_['mint'],floor=C_['gravel']);base_=WD_.ward()+WD_.hbed()
    PR=dict(PRP,root=(0,.035,-.10),sc=1.,sx=.92,twL=0.,twR=0.,shR=(4,0,13),elR=(-20,0,0),shL=(4,0,-13),elL=(-18,0,0),neck=(12,-46,4));GN=hx('2c4a3c 3e6450 547e68 6e9a82 8ab49c a8ccb6 c4dece dcece2 eef6f0 fbfefc ffffff');hr0=Q['hr'];Q['hr']=hx('0c090c 141014 1e181c 2a2327 383034 48404a 5c545c 746c72 90888a aea6a4 d0cac4');h=him_(PR,scarf=False);Q['hr']=hr0;h=[(m,v,GN if n in('h_shirt','shirt') else p,s,n) for m,v,p,s,n in h]
    bl=grid(lambda u,v:(lp(-.40,.40,u),MT+.085+.22*math.exp(-((u-.5)/.30)**4)*(1-.35*v)+.010*math.sin(u*22+v*9)-.16*abs(2*u-1)**7,lp(-.10,1.0,v)),70,60);bl=(bl,None,C_['vio'],'cloth','blank')
    C=camera(62,15,228,(.36,.52,-.36));f=poser(PR);w=f(np.array([[.375,.12,.03]]),'h_skinc')[0];pts=np.array([(.55,1.28,-.90),(.545,1.0,-.88),(.50,.62,-.62),(.44,.34,-.30),tuple(w)]);cs=CubicSpline(np.linspace(0,1,5),pts)(np.linspace(0,1,40));tb=(cat(*[cyl(a,b,.006,6) for a,b in zip(cs,cs[1:])]),None,WHITE,'x','line')
    q=WD_.shot(base_+h+[bl,tb],C,aon=AO,faces=(('skin',dict(brow=.1,mouth=0.,bd=False)),));q['line']=proj(C,cs)[:,:2];q['bag']=proj(C,np.array([(.55,1.42,-.90)]))[0,:2];print('bed',time.time()-t0,flush=True);return q
def glass():
    S_=860.;h=1000;cy=.42;P=man(dict(sc=1.,sx=1.,shL=(0,0,-5),shR=(0,0,5)),'em','dn',SKX,'hr');d=render(P,dict(R=nview(0,0),c=np.array([0,cy,0.]),ppm=S_),w=300,h=h,aon=AO,aol=.3,edge=.02);nm=np.array(d['names']+[''])[d['pid']];o=dict(v=d['v'].astype(np.float32),m=d['m'],e=d['e'],S=S_,cy=cy,names=d['names'],pid=d['pid'].astype(np.int8))
    cam=dict(ext=h/S_,cen=(0,cy,0),w=300,h=h,yaw=0,pitch=0,aol=.03,aon=AO,edge=.02);g=lambda q:{k:q[k] for k in('im','m')}
    o['pel']=g(sprite([('pelvis','.','bone','bone')],**cam));o['lar']=g(sprite([('trachea','.','cart','cartilage'),('larynx','.','cart','cartilage')],**cam));o['org']=g(sprite([('lung','.','lung','lung'),('liver','.','liver','lobe')],**cam));print('glass',time.time()-t0,flush=True);return o
if __name__=='__main__':
    for k in [a for a in sys.argv[1:] if a!='test']:
        o=globals()[k]();pickle.dump(o,open(A_+k+('_t' if T else '')+'.pkl','wb'))
        if k=='glass':a=(o['v']*200).astype(np.uint8)[...,None].repeat(3,2);[a.__setitem__(o[q]['m'],o[q]['im'][o[q]['m']]) for q in('pel','org','lar')]
        elif k=='bed':a=WD_.flatv(o)
        else:a=np.concatenate([q['im'] for q in o],1)
        cv2.imwrite(HERE+'t/'+k+'.png',cv2.resize(a[...,::-1],None,fx=2,fy=2,interpolation=0) if k!='glass' else a[...,::-1])
