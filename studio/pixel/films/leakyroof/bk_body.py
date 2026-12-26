import sys;sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from body import *
P='/home/claude/px/vid/leakyroof/'
RED_=hx('2a0410 4e0a18 7a1220 a61e28 cc3234 e24c44 f06c5a f89478 fcbca0 ffdec8 fff4ea')
SLT=hx('0c1420 162236 22334e 304766 425e80 587a9a 7498b2 98b8ca bcd4de dceaee f4fafa')
SHO=hx('3c4a5c 5a6c80 8093a6 a4b6c4 c2d0da dae4ea eef4f6 ffffff ffffff ffffff ffffff')
WHT=hx('4a5876 6a7c98 90a4ba b2c4d4 ccdae4 e0eaf0 f0f6fa ffffff ffffff ffffff ffffff')
MINT=hx('3a2a04 6e5208 a47c0c d0a414 ecc42a fadc50 ffee88 fff8c0 ffffff ffffff ffffff')
TYR=hx('08080e 12121a 1e1e28 2c2c38 3e3e4c 545464 6e6e80 9090a2 b4b4c4 d8d8e4 ffffff')
CHR=hx('2c3440 4c5866 70808e 94a4b0 b4c2ca d0dae0 e6eef2 ffffff ffffff ffffff ffffff')
SK_=P_['skin']
L=[('h_skinc','.',SK_,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',SLT,'bone'),('h_boot','.',SHO,'bone'),('h_shirt','.',RED_,'bone')]
def T3(a,b,r):return trimesh.creation.cylinder(radius=r,segment=[a,b],sections=12)
def bike():
    """side-on along z, x across; ground y=0"""
    R=.335;w0,w1=(0,R,-.50),(0,R,.52);bb=(0,.29,-.06);st=(0,.86,-.20);hd=(0,.86,.34);hl=(0,.72,.385)
    f=[T3(bb,st,.017),T3(st,hd,.016),T3(bb,hl,.019),T3(hd,hl,.021)]
    for s in(-1,1):f+=[T3((s*.05,R,-.50),(s*.02,.80,-.187),.009),T3((s*.05,R,-.50),(s*.03,.29,-.06),.010),T3((s*.045,.70,.392),(s*.05,R,.52),.012)]
    f.append(T3((-.045,.70,.392),(.045,.70,.392),.016))
    ty=[];ch=[]
    for c in(w0,w1):
        t=trimesh.creation.torus(R-.020,.021,major_sections=64,minor_sections=12);t.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0]));t.apply_translation(c);ty.append(t)
        t=trimesh.creation.torus(R-.044,.009,major_sections=64,minor_sections=8);t.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0]));t.apply_translation(c);ch.append(t);ch.append(T3((-.06,c[1],c[2]),(.06,c[1],c[2]),.020))
        for i in range(18):a=2*np.pi*i/18;ch.append(T3((.02*(-1)**i,c[1],c[2]),(0,c[1]+(R-.045)*np.cos(a),c[2]+(R-.045)*np.sin(a)),.0028))
    ch+=[T3(st,(0,.95,-.228),.013),T3((0,.86,.34),(0,1.0,.30),.013),T3((0,1.0,.30),(0,1.0,.36),.013),T3((-.27,1.02,.33),(.27,1.02,.33),.011)]
    r=trimesh.creation.annulus(.075,.095,.008,sections=40);r.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0]));r.apply_translation((-.06,.29,-.06));ch.append(r)
    ch+=[T3((-.07,.29,-.06),(-.075,.17,.05),.010),T3((.07,.29,-.06),(.075,.41,-.17),.010)]
    bk=[T3((-.27,1.02,.33),(-.16,1.02,.33),.018),T3((.27,1.02,.33),(.16,1.02,.33),.018),T3((-.13,.17,.05),(-.075,.17,.05),.018),T3((.13,.41,-.17),(.075,.41,-.17),.018)]
    q=trimesh.creation.icosphere(subdivisions=3);q.apply_scale((.075,.030,.13));q.apply_translation((0,.965,-.25));bk.append(q);q=trimesh.creation.icosphere(subdivisions=3);q.apply_scale((.028,.026,.12));q.apply_translation((0,.968,-.15));bk.append(q)
    cat=trimesh.util.concatenate;O._C['bk_f']=[('bk_f',cat(f))];O._C['bk_t']=[('bk_t',cat(ty))];O._C['bk_c']=[('bk_c',cat(ch))];O._C['bk_b']=[('bk_b',cat(bk))]
bike();BK=[('bk_f','.',MINT,'cartilage'),('bk_t','.',TYR,'x'),('bk_c','.',CHR,'cartilage'),('bk_b','.',TYR,'x')]
TIE=dict(root=(0,-.42,0),rroot=(0,0,0),hipL=(-97,0,0),knL=(99,0,0),anL=(0,0,0),hipR=(4,0,0),knR=(94,0,0),anR=(38,0,0),waist=(66,0,0),neck=(6,0,0),shL=(-66,0,-24),shR=(-76,0,15),elL=(-8,0,0),elR=(-10,0,0))
FLY=dict(root=(0,0,0),rroot=(78,0,0),hipL=(18,0,0),knL=(38,0,0),hipR=(-28,0,0),knR=(62,0,0),anL=(30,0,0),anR=(30,0,0),waist=(8,0,0),neck=(-16,0,0),shL=(-140,0,-12),shR=(-122,0,14),elL=(-24,0,0),elR=(-30,0,0))
def dress(d,P):
    im=d['im'];b=cv2.medianBlur(im,9).astype(int);r=(im[...,0].astype(int)>im[...,2]+25);bl=b[...,2].astype(int)>b[...,0]+18;k=r&bl&d['m'];im[k]=b[k]
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j
    X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']))
    nm=np.array(d['names']+['']);sk=nm[d['pid']]=='h_skinc';x,y,z=X[...,0],X[...,1],X[...,2];top=np.interp(z,[-.02,.020,.036,.060,.085,.11],[.795,.795,.768,.752,.7445,.7440]);k=sk&(y<top)&(y>.685)&(z>.021-.9*np.clip(.768-y,0,.05))&(np.abs(x)<.09)&~((np.hypot(x/.026,(y-.7285)/.007)<1)&(z>.09));L_=(im@np.array([.3,.59,.11]))/255.;im[k]=HAIR[np.clip((L_*.6*11+1).astype(int),0,8)][k]
    return d
def dmp(n,ds):pickle.dump([{k:v for k,v in d.items() if k in('im','m','view')} for d in ds],open(P+'a/%s.pkl'%n,'wb'))
sh=[]
t=[]
for i,(w,ne) in enumerate(((68,6),(71,8),(74,10))):
    p=dict(TIE,waist=(w,0,0),neck=(ne,0,0),shL=(-66-(w-66),0,-24),shR=(-76-(w-66),0,15));t.append(dress(face(sprite(L,cen=(0,-.36,.17),ext=1.42,yaw=66,pitch=4,w=330,h=360,aol=.1,deform=poser(p)),p),p))
dmp('tie',t);sh+=t[:1]
f=sprite(L+[('h_helm','.',WHT,'cartilage')],cen=(0,0,.15),ext=2.1,yaw=74,pitch=4,w=300,h=300,aol=.1,deform=poser(FLY));dress(f,FLY);dmp('fly',[f]);sh.append(f)
b=sprite(BK,cen=(0,.56,0),ext=1.25,yaw=78,pitch=4,w=330,h=240,aol=.1);dmp('bike',[b]);sh.append(b)
b=sprite(BK,cen=(0,.56,0),ext=1.25*1.5,yaw=78,pitch=4,w=220,h=160,aol=.1);dmp('bikes',[b])
show(sh,P+'t/body.png',(190,200,190))
