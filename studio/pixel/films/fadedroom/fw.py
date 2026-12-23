"""his living room, seen as his inner world: green wall, mustard chair, the TV in the corner. everything ray traced once, coloured per object later"""
import sys,os;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/fadedroom']
from room import *
import room,math,inspect,pickle,time
O=room.O
HERE='/home/claude/px/vid/fadedroom/'
s_=inspect.getsource(room.paint).replace('def paint(d,P,','def paint(d,P,SM=0.,').replace('q=y-.7345;','q=y-.7345-SM*(.0080*(np.abs(x)/w)**1.7-.0022);').replace('b*.86','b*BD').replace('np.abs(y-.736)','np.abs(y-.736-SM*(.010*(np.abs(x)/.02)**1.7-.003))')
exec(s_)
BD=.42;FL=-.915;ZW=-1.02;lp_=lambda a,b,k:a+(b-a)*k
C_=dict(wall=hx('08201e 0e302c 16443c 205a4e 2c7260 3c8a72 54a286 74b89c 9ccfb6 c8e6d4 eef8f0'),plank=hx('180a0a 2c1410 442018 5e3022 7a422e 94583c ac704e c28c66 d6aa86 e6caac f4e6d2'),
 must=hx('2e1604 4e2a08 70420c 925c12 b2781c cc942a e0b040 eeca64 f6de90 fbeebe fffaea'),walnut=hx('140806 26100a 3a1a10 502818 683822 804a2e 98603e b07a54 c69872 dab898 eedac2'),
 cream=hx('3a3040 584a58 786672 988486 b4a298 cabcaa dcd2be eae4d2 f6f2e6 fdfbf4 ffffff'),crim=hx('2a0410 480a1c 6c1228 901c34 b42c42 d04452 e4666a f28e88 fab6aa fddcd2 fff4ee'),
 navy=hx('060a1c 0c1430 142048 1e3062 2a4280 38589e 4c72b8 6a90ce 92b2e0 c0d4f0 eef4fc'),plum=hx('160822 2a1238 401e54 582c70 72408c 8c58a6 a676bc be98d0 d6bce2 eadef2 fbf6fe'),
 brass=hx('2a1406 4c280c 704216 946024 b48036 cea04c e2be68 f0d68a f8e8b0 fdf6d8 ffffff'),dark=hx('0a0a12 12121c 1c1c2a 28283a 36364c 48485e 5c5c74 74748c 9090a4 b0b0c0 d4d4de'),
 leaf=hx('04180c 0a2a14 124220 1c5c2c 2a783a 3e944a 5cb060 82c87e aadea2 d2f0ca f4fcf0'),coral=hx('300c04 541a0a 7c2c12 a4421e c85c30 e47a48 f49a68 fcba90 ffd6ba ffecde ffffff'),
 sky=hx('061a30 0a2c4c 10426c 1a5c8e 2878ae 3e94c8 5eb0dc 88caea b2e0f4 d8f0fa f8fdff'),white=hx('3a4258 58607a 78809a 98a0b6 b6bccc ccd2de dee2ea ecf0f4 f8fafc ffffff ffffff'),
 red=hx('2a0408 500a10 7c121a a81c26 d02c34 e8504e f47c74 fca89c ffd0c6 ffeae4 ffffff'),lemon=hx('3a2c04 5e4808 8a6c0c b8920e dcb41a f4d034 fce460 fff094 fff8c4 fffce8 ffffff'),food=hx('200a04 381408 54220e 723416 904a22 ac6434 c4824e d8a274 e8c4a0 f4e0ca fff8ee'))
LAY={}
def add_(n,m,p,s='x'):O._C[n]=[(n,m)];LAY[n]=(n,'.',C_[p] if isinstance(p,str) else p,s)
def loc(m,c,az):
    m=m.copy();m.vertices=np.asarray(m.vertices)@rot(0,az,0).T+np.array(c,float);return m
def lathe(P,c=(0,0,0),n=28):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([c[0]+r*np.sin(th),np.full(n,c[1]+y),c[2]+r*np.cos(th)],1) for r,y in P])
def ball(c,r,s=(1,1,1)):m=trimesh.creation.icosphere(subdivisions=3,radius=r);m.vertices=m.vertices*np.array(s)+np.array(c,float);return m
def cush(x0,x1,y0,y1,z0,z1,r=.05,puff=.025):
    m=rbox(x0,x1,y0,y1,z0,z1,r,4);v=m.vertices.copy();cx,cz=(x0+x1)/2,(z0+z1)/2;k=np.clip(1-((v[:,0]-cx)/((x1-x0)/2))**2,0,1)*np.clip(1-((v[:,2]-cz)/((z1-z0)/2))**2,0,1);v[:,1]+=puff*k*(v[:,1]>(y0+y1)/2);return trimesh.Trimesh(v,m.faces,process=False)
def bcush(x0,x1,y0,y1,z,th,lean):
    m=rbox(x0,x1,y0,y1,z-th/2,z+th/2,.05,4);v=m.vertices.copy();cx,cy=(x0+x1)/2,(y0+y1)/2;k=np.clip(1-((v[:,0]-cx)/((x1-x0)/2))**2,0,1)*np.clip(1-((v[:,1]-cy)/((y1-y0)/2))**2,0,1);v[:,2]+=.035*k*(v[:,2]>z);v[:,2]-=lean*(v[:,1]-y0);return trimesh.Trimesh(v,m.faces,process=False)
SH=FL+.41
# armchair, local frame: seat centre at 0, looking to +z
def armchair(c,az,p='must',n='a'):
    w=.31;f=lambda m:loc(m,(c[0],0,c[1]),az)
    add_(n+'_body',f(cat(rbox(-w,w,FL+.09,SH-.10,-.40,.09,.03,3),bcush(-w-.02,w+.02,FL+.12,FL+.98,-.44,.15,.16),rbox(-w-.13,-w+.02,FL+.09,FL+.60,-.42,.12,.07,4),rbox(w-.02,w+.13,FL+.09,FL+.60,-.42,.12,.07,4))),p,'bone')
    add_(n+'_seat',f(cat(cush(-w+.02,w-.02,SH-.13,SH,-.36,.13),bcush(-w+.03,w-.03,SH+.0,SH+.46,-.33,.12,.16))),p,'bone')
    add_(n+'_leg',f(cat(*[cyl((x,FL,z),(x,FL+.11,z),.02) for x in(-w-.04,w+.04) for z in(-.34,.05)])),'walnut','cartilage')
    return [n+'_body',n+'_seat',n+'_leg']
def woodchair(c,az,n='k'):
    f=lambda m:loc(m,(c[0],0,c[1]),az);R=[rbox(-.21,.21,SH-.04,SH-.005,-.22,.20,.015,3)]+[cyl((x,FL,z),(x*.9,SH-.02,z*.9),.017) for x in(-.19,.19) for z in(-.20,.17)]+[cyl((x,SH-.03,-.20),(x,FL+.90,-.25),.017) for x in(-.19,.19)]+[rbox(-.21,.21,y,y+.055,-.255,-.225,.01,2) for y in(FL+.62,FL+.74,FL+.86)]
    add_(n+'_ch',f(cat(*R)),'walnut','cartilage');return [n+'_ch']
CHR=(-.42,-.36);AZ=52
ACH=armchair(CHR,AZ)
FCH=(.36,.06);FAZ=-62;WCH=woodchair(FCH,FAZ)
add_('w_floor',BX(-4,4.,FL-.05,FL,ZW,4),'plank');add_('w_wall',BX(-6,8,FL-3,6.5,ZW-.05,ZW),'wall');add_('w_skirt',BX(-6,8,FL,FL+.11,ZW,ZW+.025),'cream')
add_('w_rug',lathe([(.001,FL+.014),(.86,FL+.014),(.88,FL+.002)],(.05,0,.22),64),'plum')
# TV in the corner
TVC=(.70,-.58);TAZ=-34;tv=lambda m:loc(m,(TVC[0],0,TVC[1]),TAZ);TY0,TY1,TW=FL+.62,FL+1.12,.43
add_('t_cons',tv(cat(rbox(-.50,.50,FL+.14,FL+.52,-.20,.18,.015,2),*[cyl((x,FL,z),(x,FL+.15,z),.018) for x in(-.44,.44) for z in(-.14,.12)])),'walnut','cartilage')
add_('t_door',tv(cat(rbox(-.47,-.01,FL+.17,FL+.49,.175,.195,.01,2),rbox(.01,.47,FL+.17,FL+.49,.175,.195,.01,2))),'cream','cartilage')
add_('t_set',tv(cat(rbox(-TW-.03,TW+.03,TY0-.03,TY1+.03,-.02,.03,.012,2),rbox(-.05,.05,FL+.52,TY0,-.02,.02,.01,1),rbox(-.18,.18,FL+.515,FL+.535,-.09,.09,.008,1))),'dark','cartilage')
add_('t_scr',tv(BX(-TW,TW,TY0,TY1,.028,.032)),'dark')
TVQ=[np.array(tv(trimesh.Trimesh([[x,y,.032]]*3,[[0,1,2]],process=False)).vertices[0]) for x,y in((-TW,TY1),(TW,TY1),(TW,TY0),(-TW,TY0))]
# lamp behind the chair
LX,LZ=-.70,-.86
add_('l_pole',cat(cyl((LX,FL,LZ),(LX,FL+1.42,LZ),.012),lathe([(.13,0),(.13,.015),(.02,.03),(.001,.03)],(LX,FL,LZ))),'brass','cartilage');add_('l_shade',lathe([(.17,1.34),(.11,1.62)],(LX,FL,LZ)),'cream')
# window with evening sky, curtains
WX=(-.40,.24);WY=(FL+1.18,FL+2.02)
add_('w_win',cat(BX(WX[0]-.05,WX[1]+.05,WY[0]-.07,WY[0],ZW,ZW+.07),BX(WX[0]-.05,WX[1]+.05,WY[1],WY[1]+.05,ZW,ZW+.05),BX(WX[0]-.05,WX[0],WY[0],WY[1],ZW,ZW+.05),BX(WX[1],WX[1]+.05,WY[0],WY[1],ZW,ZW+.05),BX(-.095,-.065,WY[0],WY[1],ZW,ZW+.04),BX(WX[0],WX[1],WY[0]+.50,WY[0]+.53,ZW,ZW+.04)),'cream');add_('w_sky',BX(WX[0],WX[1],WY[0],WY[1],ZW,ZW+.008),'sky')
def curt(x0,x1):return grid(lambda u,v:(lp_(x0,x1,u),lp_(FL+.95,WY[1]+.12,v),ZW+.115+.022*np.sin(u*34+.4*np.sin(v*5))*(1.15-.4*v)),90,10)
add_('w_cur',cat(curt(WX[0]-.20,WX[0]+.10),curt(WX[1]-.10,WX[1]+.20)),'coral','bone');add_('w_rod',cyl((WX[0]-.26,WY[1]+.14,ZW+.12),(WX[1]+.26,WY[1]+.14,ZW+.12),.013),'brass','cartilage')
# shelf, radio, plant, scarf, picture
add_('p_shelf',rbox(.52,1.22,FL+1.46,FL+1.49,ZW,ZW+.22,.008,2),'walnut','cartilage')
RD=(.55,.83);add_('p_radio',cat(rbox(RD[0],RD[1],FL+1.495,FL+1.675,ZW+.05,ZW+.16,.02,3)),'red','cartilage')
add_('p_knob',cat(cyl((.77,FL+1.555,ZW+.16),(.77,FL+1.555,ZW+.178),.022),cyl((.62,FL+1.575,ZW+.16),(.62,FL+1.575,ZW+.166),.052),cyl((.79,FL+1.68,ZW+.1),(.85,FL+1.90,ZW+.1),.004)),'cream','cartilage')
add_('p_pot',lathe([(.05,0),(.075,.13),(.082,.13),(.082,.155),(.06,.155),(.001,.14)],(1.00,FL+1.49,ZW+.12)),'coral','cartilage')
def leaves(c,n,s,seed):
    r=np.random.default_rng(seed);M=[]
    for i in range(n):
        a=2*np.pi*i/n+r.uniform(-.2,.2);L=s*r.uniform(.7,1.15);e=r.uniform(.3,1.35)
        def f(u,v,a=a,L=L,e=e):
            w=.20*L*np.sin(np.pi*min(1,u*1.02))**.8*(v-.5)*2;d=u*L;x=d*np.cos(e-.9*u);y=d*np.sin(e)-.35*L*u*u;return (c[0]+x*np.cos(a)-w*np.sin(a),c[1]+y+abs(v-.5)*.10*L*np.sin(np.pi*u),c[2]+(x*np.sin(a)+w*np.cos(a))*.8)
        M.append(grid(f,14,7))
    return cat(*M)
add_('p_leaf',leaves((1.00,FL+1.63,ZW+.13),17,.24,3),'leaf','bone')
add_('p_scarf',grid(lambda u,v:(lp_(.48,1.20,u),FL+2.05+.052*(v-.5)*2-.09*(1-(2*u-1)**2),ZW+.03+.006*np.sin(u*60)),120,8),'crim','bone')
# coffee table with his plate, a glass and a book
TBC=(.42,.50);TBH=FL+.40
add_('c_tab',cat(lathe([(.001,TBH),(.27,TBH),(.275,TBH-.012),(.26,TBH-.03),(.001,TBH-.03)],(TBC[0],0,TBC[1]),48),*[cyl((TBC[0]+.2*math.cos(a),FL,TBC[1]+.2*math.sin(a)),(TBC[0]+.15*math.cos(a),TBH-.02,TBC[1]+.15*math.sin(a)),.014) for a in(.5,2.6,4.7)]),'walnut','cartilage')
add_('c_plate',lathe([(.001,.012),(.07,.012),(.115,.03),(.118,.026),(.07,.002),(.001,.002)],(TBC[0]-.06,TBH,TBC[1]),40),'white','cartilage')
r_=np.random.default_rng(2);add_('c_rice',grid(lambda u,v:(TBC[0]-.06+.075*u*np.cos(6.2832*v),TBH+.014+.045*(1-u**2)+.004*np.sin(u*40+v*70),TBC[1]+.075*u*np.sin(6.2832*v)),16,40),'lemon','bone')
add_('c_tom',cat(*[ball((TBC[0]-.06+.062*math.cos(a),TBH+.035,TBC[1]+.062*math.sin(a)),.019) for a in(.4,1.2,2.1)]),'red','cartilage')
add_('c_herb',leaves((TBC[0]-.06,TBH+.05,TBC[1]),9,.055,5),'leaf','bone')
add_('c_glass',lathe([(.028,.0),(.034,.11),(.030,.11),(.026,.085),(.001,.085)],(TBC[0]+.15,TBH,TBC[1]-.05)),'coral','cartilage')
TAB=['c_tab','c_plate','c_rice','c_tom','c_herb','c_glass']
ROOMW=['w_floor','w_wall','w_skirt','w_rug','t_cons','t_door','t_set','t_scr','l_pole','l_shade','w_win','w_sky','w_cur','w_rod','p_shelf','p_radio','p_knob','p_pot','p_leaf','p_scarf']+ACH
# ---- clothes
tors=lambda c:~isarm(c);necks=lambda c:((c[:,0]/.074)**2+((c[:,2]+.015)/.085)**2<1)&(c[:,1]>.585)|((c[:,1]>.635)&(c[:,2]>.035))
top=lambda c:(c[:,1]>.17)&(c[:,1]<.70)&~necks(c)&~(isarm(c)&(c[:,1]<.14))
O._C['h_skinc']=[('h_skinc',shell(lambda c:~top(c)&((c[:,1]>.40)|isarm(c)|(c[:,1]<-.2)),0.))]
def reg(n,m):O._C[n]=[(n,m)]
reg('h_under',shell(top,.0025))
reg('h_long',shell(lambda c:(isarm(c)&(c[:,1]>.10))|(tors(c)&(c[:,1]>.03)&(c[:,1]<.70)&~necks(c)),.0155,5))
reg('h_coll',shell(lambda c:(c[:,1]>.575)&(c[:,1]<.70)&~necks(c)&((c[:,0]/.092)**2+((c[:,2]+.015)/.103)**2<1),.0175,2))
reg('h_coat',shell(lambda c:(isarm(c)&(c[:,1]>.11))|(tors(c)&(c[:,1]>-.06)&(c[:,1]<.70)&~necks(c)&~((c[:,2]>0)&(np.abs(c[:,0])<.012+.16*np.clip(c[:,1]-.34,0,1)))),.026,5))
_t=O._C['h_trou'][0][1];_v=_t.vertices.copy();_k=ss_(_v[:,1],.0,.06);_v[:,0]*=1-.12*_k;_v[:,2]=(_v[:,2]+.02)*(1-.22*_k)-.02;_t.vertices=_v
SKM=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8);SKF=(P_['skin'].astype(float)*.30+P_['skindark']*.70).astype(np.uint8);SKD=P_['skin']
def who(sk,shirt,trou,coat=None,boot='cream',pre='h_'):
    L=[('h_skinc','.',sk,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_under','.',C_[shirt],'smooth'),('h_trou','.',C_[trou],'bone'),('h_boot','.',C_[boot],'bone'),('h_long','.',C_[shirt],'bone'),('h_coll','.',C_[shirt],'x')]
    if coat:L[-1]=('h_coat','.',C_[coat],'bone')
    if pre=='h_':return L
    o=[]
    for n,a,b,c in L:O._C[pre+n[2:]]=[(pre+n[2:],O._C[n][0][1])];o.append((pre+n[2:],a,b,c))
    return o
HIM=who(SKM,'crim','navy');FRI=who(SKF,'sky','walnut',pre='f_');DOC=who(SKD,'plum','dark','white',boot='walnut',pre='f_')
# ---- poses
def leg(hipy,dz,dy):
    d=min(math.hypot(dz,dy),.826);k=math.pi-math.acos(max(-1,min(1,(2*.4165**2-d*d)/(2*.4165**2))));a=math.atan2(dz,-dy);h=-(a+k/2);return np.degrees([h,k,-(h+k)])
AH=.085
def sit(c,az,waist=8,neck=20,ny=0.,nr=0.,b=0.,feet=(.36,.28),dz=0.,**k):
    y=SH+.100;zh=-.20+dz;q=rot(0,az,0)@np.array([0,0,zh]);P=dict(rroot=(0,az,0),root=(c[0]+q[0],y,c[1]+q[2]),waist=(waist+b,0,0),neck=(neck-b*.6,ny,nr))
    for s,f in(('L',feet[0]),('R',feet[1])):h,kn,a=leg(0,f-zh,FL+AH-y);P['hip'+s]=(h,0,0);P['kn'+s]=(kn,0,0);P['an'+s]=(a,0,0)
    P.update(LAPL);P.update(LAPR);P.update(k);return P
from arms import KLA,LAPL,LAPR
SLUMP=lambda b=0.,**k:sit(CHR,AZ,**dict(dict(waist=15,neck=24,b=b),**k))
def pmap(d,v,g):
    return lambda q,n:[float(np.ravel(a)[0]) for a in d['pix'](g(np.array([q],float),n)[0])]
def cast2(layers,cm,P=None,F=None,Lh=None,Lf=None,k=0.,fk=0.,ff={},aon=14,aol=.12,**f):
    """trace room + him (h_) + second person (f_). returns im, m, pid, names, z free sprite + points"""
    gh=chest(P,k) if P else None;gf=chest(F,fk) if F else None
    def dfm(v,n):
        if n[:2]=='h_':return gh(v,n)
        if n[:2]=='f_':return gf(v,'h_'+n[2:])
        return v
    d=sprite([LAY[n] if isinstance(n,str) else n for n in layers]+((Lh or HIM) if P else [])+((Lf or FRI) if F else []),deform=dfm,aol=aol,aon=aon,**cm);nm=d['names']
    if P:paint(d,P,**dict(dict(open=.45,beard=True,SM=-.35,brow=-.7),**f))
    if F:d['names']=['h_'+n[2:] if n[:2]=='f_' else 'x_'+n for n in nm];paint(d,F,**dict(dict(open=.85,beard=False,SM=.15,brow=-.2),**ff));d['names']=nm
    detail(d);o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=nm,view=d['view'],pts={})
    X=lambda q:[float(np.ravel(a)[0]) for a in d['pix'](np.array(q,float))]
    o['pts'].update(tv=[X(q) for q in TVQ],lamp=X((LX,FL+1.48,LZ)),radio=X((.69,FL+1.6,ZW+.1)),plate=X((TBC[0]-.06,TBH+.03,TBC[1])))
    for nm_,p in(('h',P),('f',F)):
        if p:g=poser(p);o['pts'].update({nm_+a:[float(np.ravel(b)[0]) for b in d['pix'](g(np.array([q],float),n)[0])] for a,q,n in(('head',(0,.80,.05),'h_hair'),('chest',(0,.45,.12),'h_long'),('shL',(.185,.56,0),'h_long'),('shR',(-.185,.56,0),'h_long'))})
    return o
def detail(d):
    """patterns from world position; colours stay full, light and loss of colour happen in the film"""
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];N_=nm[d['pid']];g=im.astype(float)@np.array([.3,.59,.11])/255
    k=N_=='w_floor';gr=np.sin(z*150+3*np.sin(x*4.1+np.floor(z/.13)*2.3));im[k]=np.clip(im[k]*(1+.07*gr[k])[:,None],0,255).astype(np.uint8);q=k&(((z/.13)%1<.05)|((((x+np.floor(z/.13)*.37)/.95)%1<.008)));im[q]=(im[q]*.5).astype(np.uint8)
    k=N_=='w_wall';n=vn(X*np.array([1,1,0]),38,5);a=((x/.17)%1)-.5;b=(((y+.5*.24*(np.floor(x/.17)%2))/.24)%1)-.5;lf=(np.abs(a)<.17*np.clip(1-(b/.34)**2,0,1)**.8)&(np.abs(b)<.34);im[k]=np.clip(im[k]*(.80+.03*n[k])[:,None],0,255).astype(np.uint8);q=k&lf;im[q]=np.clip(im[q]*1.20+np.array([10,14,4]),0,255).astype(np.uint8);q=k&lf&(np.abs(a)<.02);im[q]=(im[q]*.7).astype(np.uint8);q=k&(np.abs(a)<.012)&~lf;im[q]=(im[q]*.88).astype(np.uint8)
    k=N_=='w_rug';r=np.hypot(x-.05,z-.22);th=np.arctan2(z-.22,x-.05);col=np.array([116,58,140.])*np.ones(3);w=r+.018*np.cos(th*16)
    c=np.zeros(im.shape);c[:]=(120,60,146);c[(w>.20)&(w<.26)]=(242,190,84);c[(w>.36)&(w<.50)]=(214,72,96);c[(w>.42)&(w<.44)]=(250,226,190);c[(w>.62)&(w<.66)]=(242,190,84);c[w>.76]=(66,34,104);c[(w<.09)]=(214,72,96);t_=1+.10*np.sin(x*430)*np.sin(z*430);im[k]=np.clip(c*(g*1.75)[...,None]*t_[...,None],0,255).astype(np.uint8)[k]
    k=N_=='w_sky';f=np.clip((y-WY[0])/(WY[1]-WY[0]),0,1);h,w_=x.shape;bb=np.tile(B8+.5,(h//8+1,w_//8+1))[:h,:w_];S=hx('ffd27a ffb066 f88a66 d86a7a 9a5a94 5e5298 3a4690');im[k]=S[np.clip((f*6.2+bb*.9).astype(int),0,6)][k]
    q=k&(y<WY[0]+.16+.10*(np.floor(x/.11)%3)*.8+.05*np.sin(np.floor(x/.11)*5));im[q]=(44,34,74);q=q&(((x/.022)%1<.4)&((y/.04)%1<.4)&(np.sin(np.floor(x/.022)*12.9+np.floor(y/.04)*78.2)>.15));im[q]=(255,214,120)
    k=N_=='p_scarf';q=k&(((x/.146)%1)<.5);im[q]=np.clip(np.array([250,206,70])*(g*2.3)[...,None],0,255).astype(np.uint8)[q]
    k=N_=='p_radio';q=k&(x>RD[0]+.018)&(x<RD[0]+.122)&(y>FL+1.515)&(y<FL+1.65)&((y/.016)%1<.4);im[q]=(im[q]*.4).astype(np.uint8);q=k&(x>.72)&(x<.815)&(y>FL+1.605)&(y<FL+1.65);im[q]=(255,226,150);q=q&(np.abs(x-.775)<.004);im[q]=(200,40,40)
    k=N_=='o_pin';a=(x+.37)/.21;b=(y-FL-1.665)/.175;q=np.where((b>.1+.3*np.sin(a*2.2))[...,None],[250,196,110],[70,140,150]);q=np.where((((a-.35)**2+(b-.62)**2)<.035)[...,None],[236,92,60],q);q=np.where((b<-.35+.2*np.sin(a*4+1))[...,None],[40,84,110],q);q=np.where(((np.abs(a)>.80)|(np.abs(b)>.76))[...,None],[244,236,214],q);im[k]=q[k]
    k=N_=='o_wall';im[k]=np.clip(im[k]*np.array([.93,.84,1.1]),0,255).astype(np.uint8)
    k=N_=='b_bl';a=((x/.12)%1)-.5;b=((z/.12)%1)-.5;m=np.abs(a)+np.abs(b);q=k&(m<.16);im[q]=np.clip(np.array([242,190,84])*(g*2.)[...,None],0,255).astype(np.uint8)[q]
    k=N_=='l_shade';im[k]=np.clip(im[k]*np.array([1.05,.93,.72]),0,255).astype(np.uint8)
    k=np.char.endswith(N_.astype(str),'_body')|np.char.endswith(N_.astype(str),'_seat');t_=np.sin((x+z)*520)*np.sin(y*520+z*300);im[k]=np.clip(im[k]*(1+.05*t_[k])[:,None],0,255).astype(np.uint8)
    k=N_=='c_rice';n=np.random.default_rng(1).random(x.shape);im[k&(n<.25)]=(255,250,214);im[k&(n>.88)]=(228,140,30)
CWID=dict(yaw=-10,pitch=11,ext=3.22,cen=(.13,FL+1.20,-.3),w=300,h=520)
if __name__=='__main__':
    t0=time.time();S=dict(w=200,h=346)
    o=[cast2(ROOMW+TAB,dict(CWID,**S),SLUMP(),aon=8),cast2(ROOMW+TAB,dict(CWID,**S),sit(CHR,AZ,waist=16,neck=-10,dz=.08,shL=(-98,0,-10),elL=(-62,0,0),shR=(-92,0,12),elR=(-74,0,0)),aon=8,open=1.,mouth=.9,brow=0,SM=1.),cast2(ROOMW+WCH,dict(CWID,**S),SLUMP(),sit(FCH,FAZ,waist=16,neck=6),aon=8)];print(time.time()-t0)
    cv2.imwrite(HERE+'tmp/w.png',cv2.resize(np.concatenate([d['im'] for d in o],1)[...,::-1],None,fx=2.4,fy=2.4,interpolation=0))
