"""the stairwell: periwinkle wall, pale stone steps with a dark nosing, oak rail, tall window with morning light"""
import sys;sys.path.insert(0,'/home/claude/px/vid/squeezedcord')
from sq_room import *
import math
HERE='/home/claude/px/vid/squeezedcord/';FL=-.915;TR,RI=.29,.165;SX=.42;ZW=-.98;ZS=.10;AH=.085;ZM=-.44
P2=dict(wall=hx('12142c 1c2244 28325e 38467a 4c5e96 647ab0 8096c6 9cb0d8 bacae8 d8e2f4 f2f6fc'),dado=hx('0c0c1e 14142e 1e1e42 2a2a58 383a70 4a4e8a 6066a2 7c82ba 9ca2d0 c0c6e4 e6e8f6'),stone=hx('2a2a38 44445a 62627a 80809a 9c9cb2 b6b6c6 ccccd6 dedee4 ececf0 f8f8fa ffffff'),
 nose=hx('14060a 260c12 3e141c 5a1e26 782a32 963a40 b05054 c87072 dc9896 ecc2be faeae6'),oak=hx('2a1206 48200a 6a3210 8c481a ac6228 c87e3c dc9c58 ecba7c f6d6a4 fdeccc ffffff'),floor=hx('101222 1a1e34 282e4a 384062 4c567c 646f96 8089ae 9ea6c4 bec4d8 dce0ea f6f8fc'),
 frame=hx('3a4058 565e7a 747e9a 949eb6 b0b8cc c8cede dadfea e8ebf2 f4f6fa ffffff ffffff'),green=hx('021812 04281c 083c2a 0e543a 166e4c 228a60 3aa67a 60c098 92d8ba c4ecdc f0fcf6'),shirt=hx('4a4a5e 666880 84869c a2a4b6 bcbecc d0d2dc e0e2e8 ecedf2 f6f7fa ffffff ffffff'),
 trou=hx('0a0c18 12162a 1c223e 282f54 363f6a 485280 5e6896 7a84ac 9ca4c4 c0c6dc e6e8f2'),shoe=hx('0a060a 140c14 20141e 2e1e2a 3e2a38 523a48 6a4e5c 846876 a08894 c0aeb6 e4dade'),pot=hx('2a0c0a 481612 6a241a 8c3626 ac4c34 c86648 dc8662 ecaa88 f6ccb2 fde8da ffffff'),leaf=hx('04140c 082414 0e381e 16502a 226a36 328646 4aa25a 6cbe76 98d69a c6ecc4 f0fcee'),steel=hx('10141e 1c2432 2e3a4c 445468 5e7086 7a8ea4 98aabe b6c6d4 d2dee6 ecf2f6 ffffff'))
HAIRS=hx('2a282e 3c3a42 524f58 6a6872 84828c 9e9ca4 b6b5bc cccbd0 dedee2 eeeef0 ffffff');BROW=hx('18161a 201e24 2a282e 34323a 403e46 4e4c54 5c5a62 6c6a72 7e7c84 929098 a8a6ae')
SKM=(P_['skin'].astype(float)*.46+P_['skindark']*.54).astype(np.uint8)
LAY={}
def add_(n,m,p,s='x'):O._C[n]=[(n,m)];LAY[n]=(n,'.',P2[p] if isinstance(p,str) else p,s)
add_('w_floor',BX(-4,4.,FL-.05,FL,ZW,4),'floor');add_('w_wall',BX(-6,8,FL-3,6.5,ZW-.05,ZW),'wall')
_n=9;T=[];R=[];S=[];N_=[]
for k in range(_n):
    x=SX+k*TR;y=FL+(k+1)*RI;T.append(BX(x-.02,x+TR+.004,y-.035,y,ZW,ZS+.02));N_.append(rbox(x-.028,x+.018,y-.032,y+.004,ZW,ZS+.026,.008,2));R.append(BX(x,x+.02,y-RI,y-.034,ZW,ZS));S.append(BX(x+.02,x+TR+.02,y-RI-k*RI,y-.034,ZW,ZS))
add_('t_tread',cat(*T),'stone');add_('t_nose',cat(*N_),'nose','cartilage');add_('t_ris',cat(*R),'stone');add_('t_side',cat(*S),'dado')
RAILY=lambda x:FL+.93+max(0.,x-SX)/TR*RI
RZ=ZW+.10
add_('t_rail',cat(cyl((SX-.62,FL+.93,RZ),(SX,FL+.93,RZ),.026),cyl((SX,FL+.93,RZ),(SX+_n*TR,FL+.93+_n*RI,RZ),.026)),'oak','cartilage')
add_('t_brk',cat(*[cyl((x,RAILY(x)-.02,RZ),(x,RAILY(x)-.07,ZW),.010) for x in np.arange(SX-.5,SX+2.4,.55)]),'steel','cartilage')
WX=(-1.10,-.38);WY=(FL+.98,FL+2.7)
add_('w_win',cat(BX(WX[0]-.07,WX[1]+.07,WY[0]-.07,WY[0],ZW,ZW+.07),BX(WX[0]-.05,WX[0],WY[0],WY[1],ZW,ZW+.05),BX(WX[1],WX[1]+.05,WY[0],WY[1],ZW,ZW+.05),BX(-.755,-.725,WY[0],WY[1],ZW,ZW+.035),*[BX(WX[0],WX[1],y,y+.028,ZW,ZW+.03) for y in(WY[0]+.45,WY[0]+.95,WY[0]+1.45)]),'frame')
add_('w_sky',BX(WX[0],WX[1],WY[0],WY[1],ZW,ZW+.008),'frame')
def lathe(P,c,n=28):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([c[0]+r*np.sin(th),np.full(n,c[1]+y),c[2]+r*np.cos(th)],1) for r,y in P])
PX,PZ=-.92,-.70;add_('l_pot',lathe([(.11,0),(.16,.30),(.175,.30),(.175,.35),(.15,.35),(.14,.31),(.001,.31)],(PX,FL,PZ)),'pot')
r_=np.random.default_rng(4);lv=[]
for i in range(26):
    A=r_.uniform(0,6.28);Lf=r_.uniform(.45,.85);b=r_.uniform(.10,.40);w_=r_.uniform(.028,.045)
    def f(u,v,a=A,L=Lf,b=b,w_=w_):rr=b*u**1.6;yy=FL+.31+u*L*(1-.35*u*b);s=(v-.5)*2*w_*np.sin(np.pi*min(1,u*.97+.03))**.8;return (PX+rr*np.cos(a)-s*np.sin(a),yy+.25*abs(s),PZ+rr*np.sin(a)+s*np.cos(a))
    lv.append(grid(f,14,5))
add_('l_leaf',cat(*lv),'leaf','bone')
ROOMW=['w_floor','w_wall','w_win','w_sky','l_pot','l_leaf','t_tread','t_nose','t_ris','t_side','t_rail','t_brk']
# clothes : white shirt, open green cardigan, navy trousers, dark shoes
FRT=lambda c:tors(c)&(c[:,2]>.02)&(np.abs(c[:,0])<.105)
add_('h_under',shell(lambda c:FRT(c)&(c[:,1]>.05)&(c[:,1]<.625),.011,1),'shirt','bone')
add_('h_und2',shell(lambda c:~FRT(c)&((isarm(c)&(c[:,1]>.15))|(tors(c)&(c[:,1]>.05)&(c[:,1]<.625))),.008),'green','bone')
VEE=lambda c:(c[:,2]>.0)&(np.abs(c[:,0])<.014+np.clip(c[:,1]-.30,0,1)*.24)
add_('h_shirt',shell(lambda c:((isarm(c)&(c[:,1]>.10))|(tors(c)&(c[:,1]>.03)&(c[:,1]<.640)))&~(VEE(c)&tors(c)),.0205,5),'green','bone')
add_('h_coll',shell(lambda c:tors(c)&(c[:,1]>.610)&(c[:,1]<.655)&~((c[:,2]>.0)&(np.abs(c[:,0])<.012+(.655-c[:,1])*.25)),.0205,2),'shirt','x')
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.585)&~isarm(c)|(c[:,1]>.67)|(isarm(c)&(c[:,1]<.18)),0.))]
HIM=[LAY['h_under'],LAY['h_und2'],('h_skinc','.',SKM,'skin'),('h_hair','.',HAIRS,'skin'),('h_brow','.',HAIRS,'x'),('h_trou','.',P2['trou'],'bone'),('h_boot','.',P2['shoe'],'bone'),LAY['h_shirt'],LAY['h_coll']]
_t=O._C['h_trou'][0][1];_v=_t.vertices.copy();_k=ss_(_v[:,1],.0,.06);_v[:,0]*=1-.12*_k;_v[:,2]=(_v[:,2]+.02)*(1-.22*_k)-.02;_t.vertices=_v
def leg(dz,dy):
    d=min(math.hypot(dz,dy),.826);k=math.pi-math.acos(max(-1,min(1,(2*.4165**2-d*d)/(2*.4165**2))));a=math.atan2(dz,-dy);h=-(a+k/2);return np.degrees([h,k,-(h+k)])
def legs(P,hy,L,R,fL=0,fR=0):
    for s,(dz,y),f in(('L',L,fL),('R',R,fR)):h,k,a=leg(dz,y-hy);P['hip'+s]=(h,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(a+f,0,0)
    return P
HX=SX-.27
from json import load as _jl
ARM=_jl(open(HERE+'a/arm.json')) if os.path.exists(HERE+'a/arm.json') else {}
def lift(q,sag=0.,br=0.,lean=0.):
    """q 0 standing, 1 = foot at the edge of the first step. R = the near leg. left hand on the rail"""
    hy=FL+AH+.812-.016*q-.03*sag;P=dict(rroot=(0,90,0),root=(HX,hy,ZM),waist=(9+7*q+8*sag+lean+br,0,0),neck=(8+6*q+10*sag-br,0,0))
    R=(.05+.025*q,FL+AH+(RI-.004)*q);legs(P,hy,(-.04,FL+AH),R,0,13*q)
    P.update(shR=(2+10*q,0,7),elR=(-26-10*q,0,0),twR=85);P.update({k:v for k,v in ARM.items()});return P
def paintw(d,mode='day'):
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];N_=nm[d['pid']];h,w=x.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    k=N_=='w_wall';n=vn(X*np.array([1,1,0]),34,5);im[k]=np.clip(im[k]*(1+.03*n[k])[:,None],0,255).astype(np.uint8)
    ln=y-(FL+.62+np.maximum(0,x-SX+.10)/TR*RI);q=k&(ln<0);im[q]=(im[q]*np.array([.52,.46,.72])).astype(np.uint8);q=k&(np.abs(ln)<.012);im[q]=(222,226,240);q=k&(np.abs(ln+.045)<.004);im[q]=(150,158,196)
    a=((x/.15)%1)-.5;b=((y/.15)%1)-.5;r=np.abs(a)+np.abs(b);q=k&(ln>.02)&(np.abs(r-.36)<.035);im[q]=np.clip(im[q]*.90,0,255).astype(np.uint8);q=k&(ln>.02)&(r<.07);im[q]=np.clip(im[q]*1.12+4,0,255).astype(np.uint8)
    k=np.isin(N_,['t_tread','t_ris']);n=vn(X,150,8);im[k]=np.clip(im[k]*(1+.10*(n[k]>.55)-.10*(n[k]<-.6))[:,None],0,255).astype(np.uint8);k=N_=='t_ris';im[k]=(im[k]*np.array([.80,.80,.92])).astype(np.uint8)
    k=N_=='w_floor';c=((np.floor(x/.30)+np.floor(z/.30))%2);im[k]=np.clip(im*np.where(c[...,None]>0,[1.18,1.14,1.05],[.62,.64,.86]),0,255).astype(np.uint8)[k];q=k&((((x/.30)%1)<.03)|(((z/.30)%1)<.03));im[q]=(im[q]*.6).astype(np.uint8)
    k=N_=='t_rail';im[k]=np.clip(im[k]*(1+.09*np.sin(y*420+x*60))[k][:,None],0,255).astype(np.uint8)
    k=N_=='w_sky';f=np.clip((y-WY[0])/(WY[1]-WY[0])+bb*.25-.12,0,.99);pal=hx('ffe2a0 ffd08a f8b88a d8a8b4 a8a8d0 8cb0e0') if mode=='day' else hx('2a3460 26305a 222a52 1e264a 1a2242 161c3a');im[k]=pal[(f*6).astype(int)][k];hr=WY[0]+.32+.05*np.sin(x*9)+.06*(np.floor(x*11)%3);q=k&(y<hr);im[q]=(122,96,134) if mode=='day' else (18,20,44)
    F=im.astype(float)
    if mode=='day':
        # morning sun: window thrown onto wall and floor
        wx=x-(z-ZW)*.55;wy=y+(z-ZW)*.90;mu=(np.abs(wx+.74)>.02)&(((wy-WY[0])%.50)>.03);ins=(wx>WX[0])&(wx<WX[1])&(wy>WY[0])&(wy<WY[1])&(z>ZW+.02)&mu&~np.char.startswith(N_.astype(str),'h_')
        ux=(x+.10-(y-FL-1.1)*.22)/.62;uy=(y-FL-1.02)/1.15;i2=(N_=='w_wall')&(ux>0)&(ux<1)&(uy>0)&(uy<1)&(np.abs(ux-.5)>.03)&(((uy*3)%1)>.05);F=F*(np.array([1.04,1.04,1.08])+(ins*1.+i2*.9)[...,None]*np.array([.46,.30,-.02]))
        hm=np.char.startswith(N_.astype(str),'h_');F[hm]=F[hm]*np.array([1.14,1.08,1.02])
    else:
        F=(F@np.array([.3,.59,.11]))[...,None]*.45+F*.55;F=F*np.array([.50,.54,.74]);hm=np.char.startswith(N_.astype(str),'h_');F[hm]*=1.35
    d['im']=np.clip(F,0,255).astype(np.uint8);return d
def shot(P,cm,layers=None,mode='day',k=0.,aon=12,him=None,wall=True,**f):
    d=sprite([LAY[n] if isinstance(n,str) else n for n in(ROOMW if layers is None else layers)]+((him or HIM) if P else []),deform=chest(P,k) if P else None,aol=.12,aon=aon,**cm)
    if P:paint(d,P,**dict(dict(beard=True,open=.8),**f))
    if wall:paintw(d,mode)
    d['nm']=np.array(d['names']+[''])[d['pid']];hm=np.char.startswith(d['nm'].astype(str),'h_');o=dict(im=d['im'],m=d['m'],him=hm,trou=np.isin(d['nm'],['h_trou','h_boot']),view=d['view'])
    if P:
        g=poser(P);pt=lambda q,n='h_trou':[float(np.ravel(a)[0]) for a in d['pix'](g(np.array([q],float),n)[0])]
        o['pts']=dict(back=pt((.0,.30,-.115)),t8=pt((0,.475,-.075)),top=pt((0,.70,-.02)),con=pt((0,.30,-.055)),sac=pt((0,.10,-.05)),**{a+s:pt((m*q[0],q[1],q[2])) for s,m in(('L',1),('R',-1)) for a,q in dict(h=(.085,-.02,-.02),k=(.135,-.415,-.01),f=(.165,-.80,-.03),t=(.17,-.88,.07)).items()},cord=[pt((0.,yy,zz)) for yy,zz in _CORD],head=pt((0,.78,.05),'h_skinc'))
    return o
import sec as _S
_CORD=[(float(_S.CV[i,0]),float(_S.CV[i,1])) for i in np.linspace(np.searchsorted(_S.CV[:,0],.284),np.searchsorted(_S.CV[:,0],.72),16).astype(int)]
CW_=dict(yaw=-20,pitch=8,ext=2.22,cen=(SX-.16,FL+.93,ZM),w=300,h=520);CF=dict(yaw=-20,pitch=10,ext=1.02,cen=(SX-.06,FL+.33,ZM+.1),w=300,h=520)
def dump(n,o):pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));print(n,flush=True)
def pic(n,o):cv2.imwrite(HERE+f't/{n}.png',np.concatenate([d['im'] for d in o],1)[...,::-1])

def b_lift():
    dump('lift',[shot(lift(i/11,sag=i/11*.5),CW_) for i in range(12)]);dump('idle',[shot(lift(0,br=1.3*math.cos(2*math.pi*i/5)),CW_,k=.5+.5*math.cos(2*math.pi*i/5)) for i in range(5)])
def b_foot():dump('foot',[shot(lift(i/11,sag=i/11*.5),CF) for i in range(12)])
def b_bust():
    o=[]
    for i in range(5):
        a=2*math.pi*i/5;P=lift(0);P.update(rroot=(0,14,0),root=(-.05,FL+AH+.812,-.30),waist=(4+1.0*math.cos(a),0,0),neck=(3-1.0*math.cos(a),4+1.5*math.sin(a),0),shL=(0,0,-13),elL=(-14,0,0),shR=(0,0,13),elR=(-14,0,0));r=P['root'];o.append(shot(P,dict(yaw=-8,pitch=2,ext=1.02,cen=(r[0],r[1]+.57,r[2]),w=300,h=520),aon=16,open=.75 if i<4 else .7,k=.5+.5*math.cos(a)))
    dump('bust',o);return o
def wheel(c,r,z):
    o=[trimesh.creation.torus(major_radius=r,minor_radius=.017,major_sections=48,minor_sections=8).apply_translation((c[0],c[1],z)),trimesh.creation.torus(major_radius=r-.045,minor_radius=.008,major_sections=48,minor_sections=8).apply_translation((c[0],c[1],z+.035*np.sign(z-ZM)))]
    o+=[cyl((c[0],c[1],z),(c[0]+r*math.cos(a),c[1]+r*math.sin(a),z),.0045) for a in np.linspace(0,2*np.pi,14,endpoint=False)]+[cyl((c[0],c[1],z-.03),(c[0],c[1],z+.03),.022)];return o
def b_chair():
    x0=SX-.80;SY=FL+.50;from sq_arms import LAPL,LAPR
    W=[];M=[]
    for q in(-1,1):
        z=ZM+q*.27;W+=wheel((x0-.04,FL+.31),.30,z)[:2];M+=wheel((x0-.04,FL+.31),.30,z)[2:];W.append(trimesh.creation.torus(major_radius=.062,minor_radius=.02,major_sections=24,minor_sections=8).apply_translation((x0+.40,FL+.082,ZM+q*.20)))
        z=ZM+q*.225;M+=[cyl((x0-.20,FL+.30,z),(x0-.23,SY+.44,z),.012),cyl((x0-.23,SY+.42,z),(x0-.33,SY+.43,z),.014),cyl((x0-.22,SY-.03,z),(x0+.24,SY-.03,z),.012),cyl((x0+.24,SY-.03,z),(x0+.26,SY+.20,z),.011),cyl((x0-.22,SY+.20,z),(x0+.26,SY+.20,z),.016),cyl((x0+.24,SY-.03,z),(x0+.44,FL+.12,z),.012),cyl((x0+.28,SY-.10,z),(x0+.40,FL+.15,z),.010)]
    add_('q_tyre',cat(*W),'shoe','cartilage');add_('q_fr',cat(*M),'steel','cartilage');add_('q_seat',cat(rbox(x0-.21,x0+.25,SY-.045,SY,ZM-.215,ZM+.215,.018,3),rbox(x0-.245,x0-.205,SY+.02,SY+.44,ZM-.215,ZM+.215,.015,3),rbox(x0+.40,x0+.60,FL+.10,FL+.125,ZM-.17,ZM+.17,.01,2)),'nose','x')
    o=[]
    for i in range(4):
        a=2*math.pi*i/4;y=SY+.105;P=dict(rroot=(0,90,0),root=(x0-.10,y,ZM),waist=(-2+1.2*math.cos(a),0,0),neck=(8+1.2*math.sin(a),0,0));legs(P,y,(.50,FL+.125+AH-.0),(.50,FL+.125+AH-.0));P.update(LAPL);P.update(LAPR);o.append(shot(P,dict(CW_,cen=(SX-.34,FL+.83,ZM),ext=2.15),ROOMW+['q_tyre','q_fr','q_seat'],'dusk',k=.5+.5*math.cos(a),open=.6))
    dump('chair',o);return o
def b_mri():
    a=np.linspace(0,2*np.pi,80,endpoint=False);sq=lambda r,p:(np.sign(np.cos(a))*np.abs(np.cos(a))**p*r,np.sign(np.sin(a))*np.abs(np.sin(a))**p*r);R=[]
    for r,z,p in((.42,-.62,1.),(.42,.44,1.),(.46,.54,1.),(.56,.60,.95),(.92,.56,.60),(1.0,.48,.56),(1.0,-.60,.56),(.92,-.68,.60),(.42,-.68,1.)):x,y=sq(r,p);R.append(np.stack([x,y+.05,np.full(80,z)],1))
    add_('q_gan',loft(R),'frame','cartilage');add_('q_rin',loft([np.stack([sq(r,1.)[0],sq(r,1.)[1]+.05,np.full(80,z)],1) for r,z in((.455,.545),(.50,.588),(.53,.596),(.51,.60),(.455,.555))]),'green','x')
    add_('q_ped',rbox(-.20,.20,-.95,-.27,.95,1.75,.05,4),'frame','x');o=[];under=[('h_shirt','.',P2['frame'],'bone') if q[0]=='h_shirt' else ('h_und2','.',P2['frame'],'bone') if q[0]=='h_und2' else q for q in HIM]
    for z in np.linspace(1.75,.42,10):
        P=dict(rroot=(-90,0,0),root=(0,-.09,z),neck=(6,0,0),shL=(0,0,-10),shR=(0,0,10),elL=(-6,0,0),elR=(-6,0,0));add_('q_tab',rbox(-.24,.24,-.27,-.20,z-1.0,z+1.0,.03,4),'green')
        o.append(shot(P,dict(yaw=-36,pitch=20,w=300,h=520,ext=2.95,cen=(.05,-.12,.62)),['q_gan','q_rin','q_ped','q_tab'],him=under,wall=False,aon=10,open=.0))
    dump('mri',o);return o
if __name__=='__main__':
    for n in sys.argv[1:]:t0=time.time();r=globals()['b_'+n]();print(n,time.time()-t0,flush=True);pic('b_'+n,(r or [])[::4] or [np and dict(im=np.zeros((9,9,3),np.uint8))])
