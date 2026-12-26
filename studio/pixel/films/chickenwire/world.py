"""his house: teal sofa, walnut stairs with tiled risers, terracotta wall. one ray-traced model, him inside it"""
import sys;sys.path.insert(0,'/home/claude/px/vid/chickenwire')
from room import *
import room,math
HERE='/home/claude/px/vid/chickenwire/'
FL=-.915;TR,RI=.27,.165;SX=.74;ZW=-.92;ZS=.02
P2=dict(wall=hx('2c0e10 48181a 662624 863a30 a4523e be6c50 d28a68 e2a886 eec4a6 f6dcc6 fdf0e2'),plank=hx('180a0a 2c1410 442018 5e3022 7a422e 94583c ac704e c28c66 d6aa86 e6caac f4e6d2'),
 walnut=hx('140806 26100a 3a1a10 502818 683822 804a2e 98603e b07a54 c69872 dab898 eedac2'),teal=hx('04141c 08242e 0e3844 164e5a 206672 2e7e88 44969c 62aeb0 8ac6c4 b4dcd8 def2ee'),
 cream=hx('3a3040 584a58 786672 988486 b4a298 cabcaa dcd2be eae4d2 f6f2e6 fdfbf4 ffffff'),must=hx('2e1604 4e2a08 70420c 925c12 b2781c cc942a e0b040 eeca64 f6de90 fbeebe fffaea'),
 brass=hx('2a1406 4c280c 704216 946024 b48036 cea04c e2be68 f0d68a f8e8b0 fdf6d8 ffffff'),shirt=hx('4a4252 685e6c 887c84 a69a9a c0b6b0 d4ccc2 e4ded2 f0ece2 f8f6f0 fdfcf8 ffffff'),
 trou=hx('0a1418 101e24 182c34 223c46 2e4e5a 3e626e 527a86 6c949e 8cb0b8 b0ccd2 d8e8ea'),dark=hx('0a0a12 12121c 1c1c2a 28283a 36364c 48485e 5c5c74 74748c 9090a4 b0b0c0 d4d4de'))
HAIRS=hx('121014 1c191e 28242a 363138 484248 5c565c 747074 908c8e aeaaaa cccaca eceaea')
SKM=(P_['skin'].astype(float)*.40+P_['skindark']*.60).astype(np.uint8)
PARTS={};LAY={}
def add_(n,m,p,s='x'):O._C[n]=[(n,m)];LAY[n]=(n,'.',P2[p] if isinstance(p,str) else p,s)
add_('w_floor',BX(-4,4.,FL-.05,FL,ZW,4),'plank');add_('w_wall',BX(-6,8,FL-3,6.5,ZW-.05,ZW),'wall')
add_('w_skirt',BX(-6,SX+.02,FL,FL+.10,ZW,ZW+.02),'cream')
# sofa
sx0,sx1=-1.42,.50;SZ0,SZ1=-.80,.02;SH=FL+.41
def cush(x0,x1,y0,y1,z0,z1,r=.05,puff=.025):
    m=rbox(x0,x1,y0,y1,z0,z1,r,4);v=m.vertices.copy();cx,cz=(x0+x1)/2,(z0+z1)/2;k=np.clip(1-((v[:,0]-cx)/((x1-x0)/2))**2,0,1)*np.clip(1-((v[:,2]-cz)/((z1-z0)/2))**2,0,1);v[:,1]+=puff*k*(v[:,1]>(y0+y1)/2);return trimesh.Trimesh(v,m.faces,process=False)
def bcush(x0,x1,y0,y1,z,th,lean):
    m=rbox(x0,x1,y0,y1,z-th/2,z+th/2,.05,4);v=m.vertices.copy();cx,cy=(x0+x1)/2,(y0+y1)/2;k=np.clip(1-((v[:,0]-cx)/((x1-x0)/2))**2,0,1)*np.clip(1-((v[:,1]-cy)/((y1-y0)/2))**2,0,1);v[:,2]+=.035*k*(v[:,2]>z);v[:,2]-=lean*(v[:,1]-y0);return trimesh.Trimesh(v,m.faces,process=False)
xm=(sx0+sx1)/2
add_('s_body',cat(rbox(sx0,sx1,FL+.09,SH-.11,SZ0+.02,SZ1-.03,.02,3),rbox(sx0+.02,sx1-.02,FL+.12,FL+.80,SZ0-.05,SZ0+.10,.05,4),rbox(sx0-.12,sx0+.06,FL+.09,FL+.60,SZ0,SZ1,.07,4),rbox(sx1-.06,sx1+.12,FL+.09,FL+.60,SZ0,SZ1,.07,4)),'teal','bone')
add_('s_seat',cat(cush(sx0+.06,xm,SH-.13,SH,SZ0+.10,SZ1+.01),cush(xm,sx1-.06,SH-.13,SH,SZ0+.10,SZ1+.01)),'teal','bone')
add_('s_back',cat(bcush(sx0+.06,xm,SH+.0,SH+.44,SZ0+.17,.15,.10),bcush(xm,sx1-.06,SH+.0,SH+.44,SZ0+.17,.15,.10)),'teal','bone')
add_('s_leg',cat(*[cyl((x,FL,z),(x,FL+.10,z),.022) for x in(sx0,sx1) for z in(SZ0+.06,SZ1-.08)]),'brass','cartilage')
add_('s_pil',bcush(sx0+.10,sx0+.50,SH+.02,SH+.38,SZ0+.33,.12,.30),'must','bone')
_sp0=sprite
# stairs that climb to the right; N0 lets the loop run for ever
def stairs(a,b,loop=False):
    T=[];R=[];S=[]
    for k in range(a,b):
        x=SX+k*TR;y=FL+(k+1)*RI;T.append(rbox(x-.03,x+TR+.004,y-.035,y,ZW,ZS+.035,.010,2));R.append(BX(x,x+.02,y-RI,y-.034,ZW,ZS));S.append(BX(x+.02,x+TR+.02,y-RI-(2.2 if loop else (k+1)*RI),y-.034,ZW,ZS))
    add_('t_tread',cat(*T),'walnut');add_('t_ris',cat(*R),'cream');add_('t_side',cat(*S),'cream')
    p,q=(SX+a*TR,FL+a*RI+.95),(SX+b*TR,FL+b*RI+.95);add_('t_rail',cat(cyl((p[0],p[1],ZW+.09),(q[0],q[1],ZW+.09),.024),*[cyl((SX+k*TR,FL+k*RI+.95,ZW),(SX+k*TR,FL+k*RI+.93,ZW+.09),.010) for k in range(a,b,2)]),'brass','cartilage')
WINX=(-1.05,-.05);WINY=(FL+1.12,FL+2.10)
add_('w_win',cat(BX(WINX[0]-.06,WINX[1]+.06,WINY[0]-.06,WINY[0],ZW,ZW+.05),BX(WINX[0]-.06,WINX[1]+.06,WINY[1],WINY[1]+.06,ZW,ZW+.05),BX(WINX[0]-.06,WINX[0],WINY[0],WINY[1],ZW,ZW+.05),BX(WINX[1],WINX[1]+.06,WINY[0],WINY[1],ZW,ZW+.05),BX(-.565,-.535,WINY[0],WINY[1],ZW,ZW+.04)),'walnut');add_('w_sky',BX(WINX[0],WINX[1],WINY[0],WINY[1],ZW,ZW+.008),'cream')
def lathe(P,c,n=28):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([c[0]+r*np.sin(th),np.full(n,c[1]+y),c[2]+r*np.cos(th)],1) for r,y in P])
LX,LZ=-1.78,-.72
add_('l_pole',cat(cyl((LX,FL,LZ),(LX,FL+1.50,LZ),.012),lathe([(.13,0),(.13,.015),(.02,.03),(.001,.03)],(LX,FL,LZ))),'brass','cartilage');add_('l_shade',lathe([(.15,1.42),(.10,1.70)],(LX,FL,LZ)),'cream')
add_('w_rug',BX(-1.5,.72,FL,FL+.012,.10,1.15),'must')
ROOMW=['w_floor','w_wall','w_skirt','s_body','s_seat','s_back','s_leg','s_pil','w_win','w_sky','l_pole','l_shade','w_rug']
STA=['t_tread','t_ris','t_side','t_rail'];STL=['w_wall']+STA
add_('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.13))|(tors(c)&(c[:,1]>.045)&(c[:,1]<.640-.045*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.05))),.0165,5),'shirt','bone')
add_('h_coll',shell(lambda c:tors(c)&(c[:,1]>.600)&(c[:,1]<.652)&~((c[:,2]>.0)&(np.abs(c[:,0])<.016+(.652-c[:,1])*.3)),.0205,2),'shirt','x')
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.555)&~isarm(c)|(c[:,1]>.67)|(isarm(c)&(c[:,1]<.20)),0.))]
add_('w_clock',cyl((.62,FL+1.80,ZW),(.62,FL+1.80,ZW+.045),.155),'brass','cartilage');add_('w_face',cyl((.62,FL+1.80,ZW+.02),(.62,FL+1.80,ZW+.050),.132),'cream');ROOMW+=['w_clock','w_face']
add_('h_under',shell(lambda c:(isarm(c)&(c[:,1]>.15))|(tors(c)&(c[:,1]>.06)&(c[:,1]<.605)),.004),'shirt','bone')
HIM=[LAY['h_under'],('h_skinc','.',SKM,'skin'),('h_hair','.',HAIRS,'skin'),('h_brow','.',HAIRS,'x'),('h_trou','.',P2['trou'],'bone'),('h_boot','.',P2['walnut'],'bone'),LAY['h_shirt'],LAY['h_coll']]
_t=O._C['h_trou'][0][1];_v=_t.vertices.copy();_k=ss_(_v[:,1],.0,.06);_v[:,0]*=1-.12*_k;_v[:,2]=(_v[:,2]+.02)*(1-.22*_k)-.02;_t.vertices=_v
for k_ in range(1):
    fr=[BX(SX+j*2*TR+.02,SX+j*2*TR+.36,FL+j*2*RI+2.02,FL+j*2*RI+2.42,ZW,ZW+.03) for j in range(-6,7)];add_('t_frame',cat(*fr),'brass','cartilage');add_('t_pic',cat(*[BX(SX+j*2*TR+.05,SX+j*2*TR+.33,FL+j*2*RI+2.05,FL+j*2*RI+2.39,ZW+.02,ZW+.034) for j in range(-6,7)]),'cream')
STL+=['t_frame','t_pic']
_h0=poser
def leg(hipy,dz,dy):
    """ankle target relative to the hip joint, dz forward, dy (negative) down -> hip, knee, ankle degrees"""
    d=min(math.hypot(dz,dy),.826);k=math.pi-math.acos(max(-1,min(1,(2*.4165**2-d*d)/(2*.4165**2))));a=math.atan2(dz,-dy);h=-(a+k/2);return np.degrees([h,k,-(h+k)])
def legs(P,rooty,L,R,flatL=0,flatR=0):
    """L,R = (forward, height) of the ankles in root frame"""
    for s,(dz,y),f in(('L',L,flatL),('R',R,flatR)):h,k,a=leg(0,dz,y-rooty);P['hip'+s]=(h,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(a+f,0,0)
    return P
AH=.085
ln_s=lambda x,y:y-(FL+(x-SX)/TR*RI)
def paintw(d,mode='day'):
    """patterns from world position, then light"""
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];N_=nm[d['pid']];h,w=x.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=im.astype(float)@np.array([.3,.59,.11])/255
    def rep(k,pal,v):q=pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+bb*.7),0,len(pal)-1).astype(int)];im[k]=q[k]
    k=N_=='t_ris'                                          # zellige risers
    a=((z/.082)%1)-.5;b=(((y-FL)%RI)/.082%1)-.5;r=np.hypot(a,b);th=np.arctan2(b,a);st=r<.30+.10*np.cos(th*8);v=np.clip(g*1.15,.1,1)
    im[k]=(np.array([238,226,200])*v[...,None])[k];q=k&st;im[q]=(np.array([24,112,132])*v[...,None]*1.2).clip(0,255)[q];q=k&(r<.13);im[q]=(np.array([232,150,48])*v[...,None]*1.1).clip(0,255)[q];q=k&((np.abs(a)>.45)|(np.abs(b)>.45));im[q]=(np.array([120,72,60])*v[...,None])[q]
    k=N_=='t_side';u=(x-SX)%TR;im[k]=(im[k]*np.array([.80,.78,.86])).astype(np.uint8);ln=y-(FL+(x-SX)/TR*RI);q=k&(np.abs(ln+.17)<.007);im[q]=(im[q]*.62).astype(np.uint8);q=k&(np.abs(ln+.185)<.006);im[q]=np.minimum(255,im[q]*1.25).astype(np.uint8)
    k=(N_=='t_tread')|(N_=='w_floor');gr=np.where(N_=='w_floor',np.sin(z*150+3*np.sin(x*4.1+np.floor(z/.13)*2.3)),np.sin(z*230+3*np.sin(x*9)));im[k]=np.clip(im[k]*(1+.07*gr[k])[:,None],0,255).astype(np.uint8);q=(N_=='w_floor')&(((z/.13)%1<.05)|((((x+np.floor(z/.13)*.37)/.95)%1<.008)));im[q]=(im[q]*.5).astype(np.uint8)
    k=N_=='w_wall'                                          # stencil along the wall, plaster grain
    n=vn(X*np.array([1,1,0]),38,5);im[k]=np.clip(im[k]*(1+.035*n[k])[:,None],0,255).astype(np.uint8);im[k]=(im[k]*.86).astype(np.uint8)
    if d.get('loop'):ln=y-(FL+(x-SX)/TR*RI)-1.34;c=((x/ (TR/2))%1)-.5
    else:ln=y-(FL+2.32);c=((x/.135)%1)-.5
    r=np.hypot(c*.135,ln);q=k&(((r<.040)&(r>.026))|(r<.012)|(np.abs(np.abs(ln)-.062)<.006));im[q]=np.clip(im[q]*np.array([.50,.66,.80])+np.array([6,30,40]),0,255).astype(np.uint8)
    k=N_=='t_pic';a=((x-SX-.02)%(2*TR))-.17;b=y-(FL+2.22)-np.floor((x-SX-.02)/(2*TR))*2*RI;q=np.where((b>.02+.05*np.sin(a*22))[...,None],[236,196,132],[58,112,120]);q=np.where((((a-.05)**2+(b-.09)**2)<.0016)[...,None],[232,96,52],q);q=np.where((b<-.05+.03*np.sin(a*30+1))[...,None],[34,62,84],q);q=np.where(((np.abs(a)>.115)|(np.abs(b)>.145))[...,None],[240,230,208],q);im[k]=np.clip(q*(g*1.25)[...,None],0,255).astype(np.uint8)[k]
    k=(N_=='t_side')&(ln_s(x,y)<-.24);a=((x/.135)%1)-.5;b=((ln_s(x,y)+.36)/.135);m=np.abs(a)+np.abs(b);q=k&(m<.40);im[q]=np.clip(np.array([30,112,128])*(g*1.5)[...,None],0,255).astype(np.uint8)[q];q=k&(m<.17);im[q]=np.clip(np.array([228,150,56])*(g*1.4)[...,None],0,255).astype(np.uint8)[q];q=k&(np.abs(np.abs(b)-.62)<.05);im[q]=(im[q]*.55).astype(np.uint8)
    k=N_=='w_rug';a=((x/.22)%1)-.5;b=((z/.22)%1)-.5;m=np.abs(a)+np.abs(b);col=np.where((m<.18)[...,None],[226,170,70],np.where((m<.36)[...,None],[150,44,42],np.where((m<.44)[...,None],[238,220,190],[26,84,98])));e=(np.abs(x+.39)>1.03)|(np.abs(z-.625)>.46);col=np.where(e[...,None],[130,34,40],col);im[k]=np.clip(col*(g*1.25)[...,None]*(1+.10*np.sin(x*420)*np.sin(z*420))[...,None],0,255).astype(np.uint8)[k]
    k=N_=='s_pil';a=(x*7+y*7)%1;q=k&(a<.18);im[q]=np.clip(im[q]*np.array([.62,.44,.4]),0,255).astype(np.uint8)
    k=np.isin(N_,['s_body','s_seat','s_back']);t_=np.sin((x+z)*520)*np.sin(y*520+z*300);im[k]=np.clip(im[k]*(1+.05*t_[k])[:,None],0,255).astype(np.uint8)
    # window: carved lattice, sun or moon behind it
    k=N_=='w_sky';a=((x/.125)%1)-.5;b=((y/.125)%1)-.5;r=np.hypot(a,b);th=np.arctan2(b,a);lat=(np.abs(r-.40-.07*np.cos(th*8))<.075)|(np.abs(np.abs(a)-np.abs(b))<.05)&(r>.2)
    sk=np.array([255,226,160]) if mode=='day' else np.array([34,52,110]);s2=np.array([255,246,214]) if mode=='day' else np.array([70,98,170]);f=np.clip((y-WINY[0])/(WINY[1]-WINY[0])+bb*.5,0,1)[...,None];im[k]=(sk*(1-f)+s2*f)[k].astype(np.uint8);q=k&lat;im[q]=(92,44,28) if mode=='day' else (22,14,30)
    k=N_=='l_shade';im[k]=np.clip(im[k]*(np.array([1.1,.95,.68]) if mode=='day' else np.array([.55,.5,.6])),0,255).astype(np.uint8)
    # light
    F=im.astype(float)
    if mode=='day':
        sh=.90+.0*x;G=np.ones(3)*1.13
        if not d.get('loop'):
            # sun patch: window projected along the sun direction onto whatever is there
            wx=x-(z-ZW)*(.55);wy=y+(z-ZW)*.95;ins=(wx>WINX[0])&(wx<WINX[1])&(wy>WINY[0])&(wy<WINY[1])&(z>ZW+.02);a=((wx/.125)%1)-.5;b=((wy/.125)%1)-.5;r=np.hypot(a,b);th=np.arctan2(b,a);la=(np.abs(r-.40-.07*np.cos(th*8))<.075);hm=np.char.startswith(N_.astype(str),'h_');s=(ins&~la&~hm&(np.abs(wx+.55)>.02))[...,None];ux=(x-.20-(y-FL)*.12)/.62;uy=(y-FL-.62)/.86;ins2=(N_=='w_wall')&(ux>0)&(ux<1)&(uy>0)&(uy<1);a=((ux*5)%1)-.5;b=((uy*7)%1)-.5;r=np.hypot(a,b);th=np.arctan2(b,a);l2=np.abs(r-.40-.07*np.cos(th*8))<.085;s=s+(ins2&~l2&(np.abs(ux-.5)>.03))[...,None]*.9;F=F*(G+s*np.array([.42,.30,.10]))
        else:F=F*(G+.16*np.exp(-((y-FL-(x-SX)/TR*RI-1.1)/.8)**2)[...,None]*np.array([1.1,.8,.4]))
    else:
        g_=np.array([.30,.40,.74])*1.05;wx=x-(z-ZW)*.35;wy=y+(z-ZW)*.8;ins=((wx>WINX[0])&(wx<WINX[1])&(wy>WINY[0])&(wy<WINY[1])&(z>ZW+.02))[...,None];F=F*(g_+ins*np.array([.10,.18,.30]));hm=np.char.startswith(N_.astype(str),'h_');F[hm]*=1.22;hm=np.isin(N_,['h_skinc','h_hair','h_brow']);F[hm]=F[hm]*np.array([1.7,1.35,1.05]);k=N_=='w_sky';F[k]=im[k]
    d['im']=np.clip(F,0,255).astype(np.uint8);return d
def shot(P,cm,layers,mode='day',k=0.,aon=14,**f):
    d=sprite([LAY[n] if isinstance(n,str) else n for n in layers]+(HIM if P else []),deform=chest(P,k) if P else None,aol=.12,aon=aon,**cm)
    d['loop']='s_body' not in layers
    if P:
        n=d['names'];paint(d,P,beard=f.pop('beard',False),**f)
    paintw(d,mode);v=d['view'];o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),names=d['names'],view=v)
    if P:
        g=poser(P);pt=lambda q,n:[float(a) for a in d['pix'](g(np.array([q],float),n)[0])];o['pts']=dict(clock=[float(a_) for a_ in d['pix'](np.array([(.62,FL+1.80,ZW+.05)]))[0]] if 0 else [float(np.ravel(a_)[0]) for a_ in d['pix'](np.array([.62,FL+1.80,ZW+.05]))],chest=pt((.012,.44,.12),'h_shirt'),jaw=pt((.0,.700,.075),'h_skinc'),arm=pt((.262,.36,.03),'h_shirt'),head=pt((0,.78,.05),'h_skinc'),heart=pt((.02,.47,.08),'h_shirt'))
    return o
def mx(a,b,k):return mix(a,b,k)
from arms import KLA,LAPL,LAPR
KLA0=dict(shR=(-30,0,16),elR=(-128,42,-74));SWL=dict(shL=(4,0,-10),elL=(-22,0,0),twL=85);RELR=dict(shR=(4,0,10),elR=(-22,0,0),twR=85)
HOLD=dict(shR=(-34,0,14),elR=(-96,38,-60),shL=(-34,0,-14),elL=(-60,-20,20))
NOLOOP=False
def climb(p,hurt=0.):
    """p in steps. returns pose, world root"""
    k=math.floor(p);q=p-k;e=q*q*(3-2*q);A=lambda j:(SX+(j+.42)*TR,FL+(j+1)*RI+AH)     # ankle on tread j
    hx_=SX+(k-.02+q*1.0)*TR+.02;hy=FL+k*RI+AH+.775+RI*e-.012*math.sin(math.pi*q)
    a0,a1=A(k-1),A(k+1);w=e;sw=(lp_(a0[0],a1[0],w)-.03*math.sin(math.pi*q),lp_(a0[1],a1[1],ss_(q,.0,.72))+.05*math.sin(math.pi*q));sw=(sw[0],max(sw[1],FL+AH+(.04*math.sin(math.pi*q) if k<0 else 0) if NOLOOP else -9));st=A(k);sw_=(sw[0]-hx_,sw[1]);st_=(st[0]-hx_,st[1]);L,R=(st_,sw_) if k%2==0 else (sw_,st_)
    P=dict(rroot=(0,90,0),root=(hx_,hy,-.42),waist=(15+3*math.sin(2*math.pi*q),0,0),neck=(-6,0,0));legs(P,hy,L,R,flatL=0 if k%2==0 else 24*math.sin(math.pi*q)*(q<.6),flatR=0 if k%2 else 24*math.sin(math.pi*q)*(q<.6))
    s=math.cos(math.pi*p);P.update(shL=(4-24*s,0,-9),shR=(4+24*s,0,9),elL=(-38,0,0),elR=(-38,0,0),twL=85,twR=85);return P
def seat(x=.12,k=1.,az=10):
    """k 0 standing before the sofa .. 1 sitting; feet stay"""
    e=k;ry=az;zf=.19;y=lp_(FL+AH+.80,SH+.095,ss_(k,.0,1.));zh=lp_(.16,-.30,ss_(k,.05,.95));P=dict(rroot=(0,ry,0),root=(x,y,zh),waist=(34*math.sin(math.pi*min(1,k*1.05))**1.2-7*ss_(k,.6,1.),0,0),neck=(8-10*math.sin(math.pi*k),0,0));legs(P,y,(zf-zh+.03,FL+AH),(zf-zh-.01,FL+AH));return P
def lie(b=0):
    P=dict(rroot=(-80,90,0),root=(-.30,SH+.105,-.38),waist=(16,0,0),neck=(14,0,-4+b),hipL=(-22,0,0),hipR=(-6,0,0),knL=(40,0,0),knR=(12,0,0),shL=(4,0,-14),elL=(-12,0,0),**KLA);return P
CSW=dict(yaw=-24,pitch=9,w=300,h=520)
def cstair(p,ext=2.35):return dict(CSW,ext=ext,cen=(SX+(p+.35)*TR,FL+(p+1)*RI+.86,-.42))
CSO=dict(yaw=-14,pitch=11,ext=2.55,cen=(.36,FL+.93,-.25),w=300,h=520)
if __name__=='__main__':
    t0=time.time();A=sys.argv[1:];o=[]
    stairs(-11,9,True);o.append(shot(climb(0.0),cstair(0),STL));print(time.time()-t0);o.append(shot(climb(.5),cstair(.5),STL));o.append(shot(dict(climb(1.0),**KLA),cstair(1.),STL))
    stairs(0,7);R_=ROOMW+STA
    o.append(shot(dict(seat(k=.0),**SWL,**RELR),CSO,R_));o.append(shot(dict(seat(k=.5),**SWL,**KLA),CSO,R_));o.append(shot(dict(seat(k=1.),**LAPL,**LAPR),CSO,R_));print(time.time()-t0);o.append(shot(lie(),dict(CSO,ext=1.75,cen=(-.50,FL+.80,-.25)),R_,'night',open=0.))
    cv2.imwrite(HERE+'tmp/w.png',np.concatenate([d['im'] for d in o],1)[...,::-1])
