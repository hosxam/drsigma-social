"""bathroom, the man on the floor (fully clothed), cook's bare hand, big red button, pan, capsule"""
from props import *
import time
T0=time.time();T_='/home/claude/px/vid/buffetclock/t/'
def dump(n,o):pickle.dump(o,open(A_+n+'.pkl','wb'));print(n,round(time.time()-T0,1),flush=True)
def keep(d):return dict(im=d['im'],su=d['su'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],X=d['X'].astype(np.float16),A=d['A'].astype(np.float16))
SH=hx('3a4260 565f7c 747d98 949cb2 b2b9c8 cbd0da dee1e6 ecedee f7f6f3 ffffff ffffff')
TRO=hx('0c1226 141d3a 20304e 2e4262 405878 567090 708aa6 92a8be b6c6d4 dae4ec f8fafc')
FQ['wh']=hx('30465a 4a6276 6a8292 8ea4b0 aec0c8 c8d6da dce6e8 ecf2f2 f8fbfa ffffff ffffff')
FL_=-.86
KN=dict(root=(0,-.40,0),rroot=(0,90,0),knL=(92,0,0),knR=(92,0,0),hipL=(-14,0,-4),hipR=(-14,0,4),anL=(40,0,0),anR=(40,0,0))
def pose_(q,k):
    """q breathing phase, k = 0 upright on his knees .. 1 folded over"""
    s=math.sin(6.283*q)
    a=dict(KN,waist=(26+2*s,0,0),neck=(16,0,0),shL=(-14,0,-14),shR=(-14,0,14),elL=(-66,-44,0),elR=(-66,44,0))
    b=dict(KN,root=(-.02,-.44,0),hipL=(-26,0,-4),hipR=(-26,0,4),knL=(104,0,0),knR=(104,0,0),waist=(48+3*s,0,0),neck=(18+3*s,0,0),shL=(-14,0,-16),shR=(-12,0,16),elL=(-70,-50,0),elR=(-72,50,0))
    return mix(a,b,k)
_v=np.asarray(RAW['h_trou'].vertices).copy();_k=1-.16*ss_(_v[:,1],-.05,.02);_v[:,0]*=_k;_v[:,2]=(_v[:,2]+.01)*_k-.01;RAW['h_trou']=trimesh.Trimesh(_v,RAW['h_trou'].faces,process=False)
def dude(P):return [pose('h_skinc',P,SKM,'skin','skin'),pose('h_hair',P,Q['hairp'],'hair','hair'),pose('h_brow',P,Q['hairp'],'x','brow'),pose('h_trou',P,TRO,'cloth'),pose('h_boot',P,Q['shoe'],'x'),pose('h_shirt',P,SH,'cloth')]
def toilet(x,z):
    b=lathe([(0,.0),(.12,.0),(.125,.03),(.095,.12),(.10,.20),(.155,.30),(.185,.365),(.19,.385),(.0,.386)],60,1.18,1.);seat=lathe([(.12,.392),(.19,.390),(.20,.402),(.19,.414),(.12,.410),(.12,.392)],60,1.18,1.);lid=cat(seat,mv(mv(lathe([(0,0),(.185,.0),(.195,.010),(.185,.020),(0,.022)],60,1.18,1.),(-.20,0,0)),(.215,.42,0),(0,0,-84)));tank=rbox(.20,.38,.36,.78,-.19,.19,.02,4);top=rbox(.185,.395,.78,.815,-.205,.205,.012,4)
    f=lambda m:mv(m,(x,FL_,z));return [(f(cat(b)),None,FQ['wh'],'gloss','pan'),(f(lid),None,FQ['china'],'gloss','lid'),(f(cat(tank,top)),None,FQ['wh'],'gloss','tank'),(f(ball((.17,.70,.195),(.03,.010,.010))),None,FQ['sil'],'gloss','lever')]
def room():
    P=[(BX(-2.2,2.2,FL_-.05,FL_,-1.,2.),None,FQ['wh'],'x','floor'),(BX(-2.2,2.2,FL_,2.6,-.62,-.55),None,FQ['wh'],'x','wall')]
    P+=[(BX(-2.2,2.2,.06,.10,-.56,-.53),None,Q['terra'],'gloss','rail')]
    P+=toilet(.56,-.12)
    # basin, mirror, towel
    P+=[(rbox(-1.0,-.42,-.10,.02,-.55,-.16,.03,4),None,FQ['wh'],'gloss','basin'),(cyl((-.71,-.10,-.38),(-.71,FL_,-.38),.07,30),None,FQ['wh'],'gloss','ped'),(cat(cyl((-.71,.02,-.48),(-.71,.16,-.48),.014),cyl((-.71,.16,-.48),(-.71,.14,-.36),.014)),None,FQ['sil'],'gloss','tap')]
    P+=[(cyl((-.71,.62,-.56),(-.71,.62,-.53),.27,50),None,FQ['sil'],'gloss','mir'),(cyl((-.71,.62,-.535),(-.71,.62,-.525),.24,50),None,TRO,'x','glass')]
    tw=grid(lambda u,v:(.30+.30*u+.010*np.sin(v*3),.46-.52*v,-.50+.014*np.sin(u*19)*(.3+v)),40,20);P+=[(tw,None,Q['terra'],'cloth','towel'),(cyl((.24,.465,-.50),(.66,.465,-.50),.012),None,FQ['sil'],'gloss','bar')]
    P+=[(rbox(-.52,.40,FL_,FL_+.025,-.10,.62,.012,4),None,Q['terra'],'rice','mat')]
    return P
def hand_src():
    SRC=open('/home/claude/px/mesh/hand.py').read().split("if __na"+"me__")[0]
    def hand(curl,spr):
        s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",SRC);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
    return hand
def norm(m,I):
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()}
def pan():
    b=lathe([(0,.010),(.150,.012),(.175,.030),(.190,.085),(.196,.086),(.183,.025),(.155,.0),(0,0)],90);h=rbox(.185,.62,.066,.088,-.020,.020,.010,4)
    import bk_food as F
    return [(b,None,TRO,'gloss','pan'),(h,None,GQ['ink'],'gloss','handle')]+F.put3(F.olivier(56,7,.158,.022,.030),(0,.022,0))
def button(k):
    y=.05-.034*k;return [(rbox(-.20,.20,-.05,.0,-.17,.17,.022,5),None,FQ['sil'],'gloss','plate'),(lathe([(.150,0),(.158,.006),(.152,.024),(.136,.026),(.132,0)],80),None,GQ['gold'],'gloss','ring'),(lathe([(.128,.0),(.130,y-.01)]+[(.130*np.cos(a),y+.050*np.sin(a)) for a in np.linspace(0,np.pi/2,26)],80),None,FQ['red'],'gloss','btn')]
def stripes(d):
    k=np.array([n=='h_shirt' for n in d['names']]+[False])[d['pid']]&(~d['e']);y=d['A'][...,1];z=k&((y%.052)<.020);z&=(y<.60)
    for q in('im','su'):l=(d[q]@np.array([.3,.59,.11]))/255.;d[q][z]=(np.array([44,66,128])*(.35+.85*l[...,None])).clip(0,255).astype(np.uint8)[z]
    return d
if __name__=='__main__':
    w=sys.argv[1:];RC=camera(-14,15,206,(.06,-.18,0))
    if 'test' in w:
        o=[]
        for a in((0,0),(0,1)):
            P=pose_(*a);d=faceit(render(dude(P)+room(),RC,aon=8,aol=.25,edge=.015),open_=0.,mouth=.2);o.append((d['im'],None))
        show(o,T_+'bath.png',2)
    if 'bath' in w:
        o=[]
        KS=[(0,0),(0,.35),(0,.75)]+[(i/6,1) for i in range(6)]
        for a in KS:
            P=pose_(*a);d=faceit(render(dude(P)+room(),RC,aon=14,aol=.25,edge=.015),open_=0.,mouth=.2);d=stripes(d);e=keep(d);e['belly']=proj(RC,poser(P)(np.array([[0,.12,.10]]),'h_shirt')[0]).tolist();o.append({k:e[k] for k in('im','m','pid','names','A','belly')} if len(o)>0 else e)
        for e in o[1:]:e.pop('A')
        dump('bath',o)
    if 'hand' in w:
        m,Jn=norm(*hand_src()({2:(24,30,14),3:(34,38,18),4:(44,46,22),5:(52,50,26),1:(16,14,10)},{2:4,3:0,4:-3,5:-6,1:-26}));s=.185;tip=np.mean([Jn[f][3] for f in(2,3)],0)
        a_=np.linspace(0,2*np.pi,40,endpoint=False);arm=np.asarray(m.vertices);R_=[]
        for y in np.linspace(-1.05,-5.2,18):
            q=arm[np.abs(arm[:,1]-max(y,-1.6))<.12];cc=(q.max(0)+q.min(0))/2;ex=(q.max(0)-q.min(0))/2;f=.05+.02*np.sin(a_*5+y*6);R_.append(np.stack([cc[0]+(ex[0]+f)*np.sin(a_),np.full(40,y),cc[2]+(ex[2]+f)*np.cos(a_)],1))
        sl=loft(R_);k=np.asarray(m.vertices)[m.faces][:,:,1].min(1)>-1.3;h=trimesh.Trimesh(m.vertices,m.faces[k],process=False)
        out=[]
        for ang in([(-190,-30,0)] if 'final' in w else [(-175,24,0),(-175,150,0),(-200,200,0),(-190,-30,0),(-160,180,0)]):
            f=lambda M_:mv(mv(M_,-tip),(0,0,0),(0,0,0),s)
            RM=rot(ang[0],0,0)@rot(0,ang[1],0);g=lambda M_:trimesh.Trimesh((np.asarray(M_.vertices)-tip)*s@RM.T,M_.faces,process=False)
            C_=camera(0,38,560,(0,.20,-.10));d=render([(g(h),None,SKM,'skin','hand'),(g(sl),None,FQ['wh'],'cloth','sleeve')],C_,w=300,h=420,aon=18,aol=.08,edge=.008);out.append(dict(im=d['im'],m=d['m'],tip=proj(C_,np.zeros(3),300,420)[:2].tolist()))
        show([(d['im'],d['m']) for d in out],T_+'hand.png',1)
        if 'final' in w:dump('hand',out[0])

    if 'props' in w:
        o={}
        C_=camera(0,26,560,(.05,.05,0));d=render(pan(),C_,w=420,h=260,aon=18,aol=.1,edge=.008);o['pan']=dict(im=d['im'],m=d['m'],c=proj(C_,np.array([0,.03,0]),420,260)[:2].tolist())
        for i,k in enumerate((0,.5,1)):
            d=render(button(k),camera(0,42,520,(0,.0,0)),w=240,h=220,aon=14,aol=.1,edge=.008);o['btn%d'%i]=dict(im=d['im'],m=d['m'])
        dump('props',o);show([(o[k]['im'],o[k]['m']) for k in o],T_+'props.png',1)
