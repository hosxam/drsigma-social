"""an old apartment-block lobby: jade tiles, brass lift, black and cream floor, a stair with a rust runner. one ray-traced model"""
import sys;sys.path.insert(0,'/home/claude/px/vid/biggerdoor')
from room import *
import room,math
HERE='/home/claude/px/vid/biggerdoor/'
FL=-.915;ZW=-.92;TR,RI=.27,.17;SX=.80;ZS=.05;LX=-.42;AH=.085
lp_=lambda a,b,k:a+(b-a)*k
P2=dict(wall=hx('06201e 0a302c 10443c 1a5a4e 287262 3c8a76 58a28a 7cbaa2 a6d2bc d0e8d8 f0faf2'),brass=hx('241004 44240a 6a3e12 925e1e b8822e d8a444 eec264 f8da90 fdecbe fff8e4 ffffff'),
 marb=hx('08080e 10101a 1a1a28 262638 36364a 4a4a60 64647c 84849c a8a8bc d0d0dc f4f4f8'),cream=hx('3a3040 584a58 786672 988486 b4a298 cabcaa dcd2be eae4d2 f6f2e6 fdfbf4 ffffff'),
 wal=hx('140806 26100a 3a1a10 502818 683822 804a2e 98603e b07a54 c69872 dab898 eedac2'),rust=hx('240606 420c0a 641610 882418 aa3622 c84c30 de6846 ee8a66 f8b092 fdd4c0 fff0e8'),
 coral=hx('34080e 58101a 801c26 a82e32 cc4640 e4644e f28464 faa684 fec8aa ffe4d2 fff8f0'),trou=hx('060a18 0c1226 141c38 1e294c 2a3862 3a4a7a 4e6092 687aaa 8898c2 b0bcd8 dce2f0'),
 shoe=hx('140806 2a120a 42200f 5c3018 784426 945c38 ae7850 c6966e dab492 ecd2ba faf0e4'),glass=hx('14100a 3a2a10 6a4c18 a07a2c d0a848 f0cc70 fce49c fff2c8 fffae8 ffffff ffffff'),
 leaf=hx('04160e 082818 0e3e24 185832 267442 3a9054 56aa68 7cc284 a4d6a4 ccead0 f0faf0'),dad=hx('1a1408 30260e 4a3c18 665626 847238 a08e50 b8a86c cec08c e0d6ae f0ead0 fbf8ec'),
 pit=hx('050408 0a0810 120e1a 1c1626 282034 382e46 4c405a 645672 80728e a496ae ccc2d4'))
HAIRD=hx('060407 09070a 0d0a0e 120e12 181318 20191e 2a2126 362b30 453840 584a52 6e5e66')
HAIRG=hx('121014 1c191e 28242a 363138 484248 5c565c 747074 908c8e aeaaaa cccaca eceaea')
SKM=(P_['skin'].astype(float)*.46+P_['skindark']*.54).astype(np.uint8)
LAY={}
def add_(n,m,p,s='x'):O._C[n]=[(n,m)];LAY[n]=(n,'.',P2[p] if isinstance(p,str) else p,s)
def lathe(P,c,n=28):
    th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([c[0]+r*np.sin(th),np.full(n,c[1]+y),c[2]+r*np.cos(th)],1) for r,y in P])
def fan(cx,cy,r0,r1,z0,z1,a0=0,a1=math.pi,n=40):
    """half-ring slab"""
    V=[];F=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for r,z in((r0,z0),(r1,z0),(r1,z1),(r0,z1)):V.append((cx+r*math.cos(a),cy+r*math.sin(a),z))
    for i in range(n):
        for j in range(4):a,b=i*4+j,i*4+(j+1)%4;F+=[[a,b,a+4],[b,b+4,a+4]]
    return flat(trimesh.Trimesh(np.array(V),np.array(F),process=False))
LIFT={}
def lift(s=1.,o=0.,w=None):
    """s = height factor, o = how far the leaves are open. sets the meshes"""
    hw=.46*(1+.30*(s-1)) if w is None else w;h=2.08*s;y1=FL+h;x0,x1=LX-hw,LX+hw;f=.05+.045*s
    LIFT.update(s=s,o=o,hw=hw,h=h,y1=y1,f=f,dy=y1+f*1.9,dr=min(.34,.25+.06*s) if s<1.2 else .25*s**.8)
    add_('w_wall',cat(BX(-6,x0,FL-.5,8,ZW-.05,ZW),BX(x1,8,FL-.5,8,ZW-.05,ZW),BX(x0,x1,y1,8,ZW-.05,ZW)),'wall')
    fr=[];z=ZW
    for k,(a,b) in enumerate(((0,.55),(.55,1.05),(1.05,1.6))):
        d=.085-.024*k;fr.append((BX(x0-b*f,x0-a*f,FL,y1+b*f,z,z+d),BX(x1+a*f,x1+b*f,FL,y1+b*f,z,z+d),BX(x0-a*f,x1+a*f,y1+a*f,y1+b*f,z,z+d)))
    add_('l_fm',cat(*fr[0],*fr[2]),'marb','cartilage');add_('l_fb',cat(*fr[1]),'brass','cartilage')
    R=LIFT['dr'];cy=LIFT['dy']
    add_('l_rim',cat(fan(LX,cy,R,R+.035*s,z,z+.07),fan(LX,cy,R+.06*s,R+.075*s,z,z+.04),BX(LX-R-.10*s,LX+R+.10*s,cy-.035,cy,z,z+.08),*[BX(LX+q*R*1.0-.02*s,LX+q*R*1.0+.02*s,cy+R*.0,cy+R*1.32*(1-abs(q)*.55)+.0,z-.02,z+.02) for q in()]),'brass','cartilage')
    add_('l_face',fan(LX,cy,.001,R,z,z+.03),'cream')
    g=hw*o*.96;zd=ZW-.05
    add_('l_dL',BX(x0-.02-g,LX-g-.004,FL,y1+.01,zd-.035,zd),'brass','cartilage');add_('l_dR',BX(LX+g+.004,x1+.02+g,FL,y1+.01,zd-.035,zd),'brass','cartilage')
    zb=ZW-1.25;add_('l_cab',cat(BX(x0-.05,x1+.05,FL-.05,y1+.3,zb-.04,zb),BX(x0-.09,x0-.05,FL-.05,y1+.3,zb,zd-.04),BX(x1+.05,x1+.09,FL-.05,y1+.3,zb,zd-.04)),'wal','x')
    add_('l_cfl',BX(x0-.05,x1+.05,FL-.05,FL,zb,ZW),'rust');add_('l_ccl',BX(x0-.05,x1+.05,y1+.02,y1+.05,zb,zd-.04),'cream')
    add_('l_rail2',cat(cyl((x0,FL+.95,zb+.07),(x1,FL+.95,zb+.07),.018),cyl((x0+.12,FL+.95,zb),(x0+.12,FL+.95,zb+.07),.01),cyl((x1-.12,FL+.95,zb),(x1-.12,FL+.95,zb+.07),.01)),'brass','cartilage')
    add_('l_btn',cat(rbox(x1+f*1.6+.07,x1+f*1.6+.15,FL+1.02,FL+1.22,ZW,ZW+.02,.008,2)),'brass','cartilage')
LFT=['l_fm','l_fb','l_rim','l_face','l_dL','l_dR','l_cab','l_cfl','l_ccl','l_rail2','l_btn']
# ------------------------------------------------ the fixed room
add_('w_floor',BX(-6,8,FL-.05,FL,ZW-.0,5),'marb','x')
def skirt_(hw,f):add_('w_skirt',cat(BX(-6,LX-hw-1.6*f,FL,FL+.12,ZW,ZW+.025),BX(LX+hw+1.6*f,SX,FL,FL+.12,ZW,ZW+.025)),'marb','cartilage')
N0=9
add_('t_tread',cat(*[rbox(SX+k*TR-.03,SX+(k+1)*TR+.004,FL+(k+1)*RI-.032,FL+(k+1)*RI,ZW,ZS+.03,.010,2) for k in range(N0)]),'marb','cartilage')
add_('t_ris',cat(*[BX(SX+k*TR,SX+k*TR+.02,FL+k*RI,FL+(k+1)*RI-.03,ZW,ZS) for k in range(N0)]),'cream')
add_('t_run',cat(*[cat(rbox(SX+k*TR-.036,SX+(k+1)*TR+.004,FL+(k+1)*RI-.036,FL+(k+1)*RI+.010,ZW+.16,ZS-.14,.008,2),BX(SX+k*TR-.008,SX+k*TR+.02,FL+k*RI,FL+(k+1)*RI-.03,ZW+.16,ZS-.14)) for k in range(N0)]),'rust','bone')
add_('t_side',cat(*[BX(SX+k*TR+.02,SX+(k+1)*TR+.02,FL,FL+(k+1)*RI-.03,ZW,ZS) for k in range(N0)]),'wall')
_ry=lambda k:FL+k*RI+.95
add_('t_rail',cat(cyl((SX-.10,_ry(-.37),ZW+.09),(SX+N0*TR,_ry(N0),ZW+.09),.024),*[cyl((SX+k*TR,_ry(k),ZW),(SX+k*TR,_ry(k)-.02,ZW+.09),.010) for k in range(0,N0,2)],lathe([(.07,0),(.07,.04),(.035,.07),(.03,.95),(.055,.99),(.07,1.05),(.05,1.11),(.001,1.13)],(SX-.07,FL,ZS-.02),24)),'brass','cartilage')
SCX=.42
add_('w_sc',cat(*[fan(SCX,FL+1.86,.03+.03*i,.045+.03*i+.012,ZW,ZW+.07-.012*i,math.pi*.12,math.pi*.88) for i in range(5)],rbox(SCX-.035,SCX+.035,FL+1.62,FL+1.88,ZW,ZW+.07,.015,2)),'brass','cartilage')
add_('w_scg',fan(SCX,FL+1.86,.02,.20,ZW,ZW+.03,math.pi*.14,math.pi*.86),'glass')
def palm(cx,cz):
    b=[]
    for i in range(13):
        a=i*2.4;L=.42+.10*math.sin(i*1.7);up=.40+.16*math.cos(i*2.1);P=[]
        for u in np.linspace(0,1,14):r=L*u;y=FL+.42+up*math.sin(u*2.2)*.9;w=.050*math.sin(math.pi*min(1,u*1.02+.03))**.6+.002;d=np.array([math.sin(a),math.cos(a)]);n=np.array([d[1],-d[0]]);c=np.array([cx,cz])+d*r;P.append([(c[0]-n[0]*w,y-.018,c[1]-n[1]*w),(c[0],y,c[1]),(c[0]+n[0]*w,y-.018,c[1]+n[1]*w)])
        V=np.array(P).reshape(-1,3);F=[]
        for j in range(13):
            for q in(0,1):e=j*3+q;F+=[[e,e+1,e+3],[e+1,e+4,e+3]]
        b.append(trimesh.Trimesh(V,np.array(F),process=False))
    return cat(*b)
PX,PZ=-1.32,-.55
add_('p_leaf',palm(PX,PZ),'leaf','bone');add_('p_pot',lathe([(.001,0),(.13,0),(.17,.20),(.19,.38),(.205,.40),(.205,.43),(.17,.43),(.16,.40),(.001,.40)],(PX,FL,PZ),30),'brass','cartilage')
ROOMW=['w_floor','w_wall','w_skirt','w_sc','w_scg','p_leaf','p_pot','t_tread','t_ris','t_run','t_side','t_rail']
# ------------------------------------------------ people
def hood(sel,off,s=4):return shell(sel,off,s)
add_('h_shirt',shell(lambda c:(isarm(c)&(c[:,1]>.10))|(tors(c)&(c[:,1]>.035)&(c[:,1]<.640-.045*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.05))),.0185,6),'coral','bone')
add_('h_coll',shell(lambda c:tors(c)&(c[:,1]>.598)&(c[:,1]<.655),.0225,3),'coral','x')
add_('h_hem',shell(lambda c:(tors(c)&(c[:,1]>.030)&(c[:,1]<.065))|(isarm(c)&(c[:,1]>.095)&(c[:,1]<.125)),.0235,3),'coral','x')
O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.555)&~isarm(c)|(c[:,1]>.67)|(isarm(c)&(c[:,1]<.18)),0.))]
add_('h_under',shell(lambda c:(isarm(c)&(c[:,1]>.12))|(tors(c)&(c[:,1]>.05)&(c[:,1]<.605)),.004),'coral','bone')
def loose():
    """the jumper hangs straight at the back instead of hugging him"""
    s0=np.asarray(O._C['h_shirt'][0][1].vertices);t0=~isarm(s0)&(s0[:,2]<0)&(np.abs(s0[:,0])<.14);ys=np.linspace(.055,.34,30);zb=np.array([s0[t0&(np.abs(s0[:,1]-y)<.012),2].min() for y in ys]);zb=gaussian_filter(np.minimum(zb,np.interp(ys,[.055,.34],[zb[:6].min(),zb[-1]])),2,mode='nearest')
    for n,off in(('h_shirt',0),('h_hem',-.005),('h_under',.012)):
        m=O._C[n][0][1];v=np.asarray(m.vertices).copy();x,y,z=v.T;k=(~isarm(v))&(z<.02)&(np.abs(x)<.21);w=ss_(y,.32,.20)*ss_(z,.02,-.03)*k;zt=(np.interp(y,ys,zb)+off)*np.sqrt(np.clip(1-(x/.215)**2*.80,.1,1));v[:,2]=z*(1-w)+zt*w;m.vertices=v
loose()
_t=O._C['h_trou'][0][1];_v=_t.vertices.copy();_k=ss_(_v[:,1],.0,.06);_v[:,0]*=1-.12*_k;_v[:,2]=(_v[:,2]+.02)*(1-.22*_k)-.02;_t.vertices=_v
def who(sh,tr,hair,skin,shoe='shoe'):
    sh=P2[sh] if isinstance(sh,str) else sh;tr=P2[tr] if isinstance(tr,str) else tr
    return [('h_under','.',sh,'bone'),('h_skinc','.',skin,'skin'),('h_hair','.',hair,'skin'),('h_brow','.',hair,'x'),('h_trou','.',tr,'bone'),('h_boot','.',P2[shoe],'bone'),('h_shirt','.',sh,'bone'),('h_hem','.',sh,'x')]
HIM=who('coral','trou',HAIRD,SKM);DAD=who('dad','wal',HAIRG,(P_['skin'].astype(float)*.56+P_['skindark']*.44).astype(np.uint8))
def leg(dz,dy):
    d=min(math.hypot(dz,dy),.826);k=math.pi-math.acos(max(-1,min(1,(2*.4165**2-d*d)/(2*.4165**2))));a=math.atan2(dz,-dy);h=-(a+k/2);return np.degrees([h,k,-(h+k)])
def legs(P,rooty,L,R,fL=0,fR=0):
    for s,(dz,y),f in(('L',L,fL),('R',R,fR)):h,k,a=leg(dz,y-rooty);P['hip'+s]=(h,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(a+f,0,0)
    return P
SW=dict(shL=(4,0,-9),elL=(-16,0,0),twL=85,shR=(4,0,9),elR=(-16,0,0),twR=85)
def stand(yaw=0,lean=0,neck=(4,0,0),h=.797,arms=None,x=0,z=0,sp=.03):
    P=dict(rroot=(0,yaw,0),root=(x,FL+AH+h,z),waist=(lean,0,0),neck=neck);P.update(SW if arms is None else arms);return legs(P,P['root'][1],(sp,FL+AH),(-sp,FL+AH))
def run(ph,yaw=90,A=.30,h=.755,lean=14,fast=1.):
    """ph in cycles"""
    a=ph*2*math.pi;P=dict(rroot=(0,yaw,0),root=(0,FL+AH+h+.018*math.cos(2*a),0),waist=(lean,0,0),neck=(-lean*.6,0,0));f=lambda q:(A*math.sin(q),FL+AH+.17*fast*max(0,math.cos(q))+.015);legs(P,P['root'][1],f(a),f(a+math.pi),24*max(0,-math.sin(a)),24*max(0,math.sin(a)))
    s=math.sin(a);P.update(shL=(4+30*s,0,-9),shR=(4-30*s,0,9),elL=(-52*fast-8,0,0),elR=(-52*fast-8,0,0),twL=85,twR=85);return P
def climb(p):
    """p in steps; world position on the stair"""
    k=math.floor(p);q=p-k;e=q*q*(3-2*q);A=lambda j:(SX+(j+.42)*TR,FL+(j+1)*RI+AH if j>=0 else FL+AH);hx_=SX+(k+q)*TR;hy=lp_(A(k)[1],A(k+1)[1],e)+.765-.012*math.sin(math.pi*q)-(.06 if k>=0 else 0)*0
    a0,a1=A(k-1),A(k+1);sw=(lp_(a0[0],a1[0],e)-.03*math.sin(math.pi*q),lp_(a0[1],a1[1],ss_(q,.0,.72))+.05*math.sin(math.pi*q));st=A(k);sw_=(sw[0]-hx_,sw[1]);st_=(st[0]-hx_,st[1]);L,R=(st_,sw_) if k%2==0 else (sw_,st_)
    P=dict(rroot=(0,90,0),root=(hx_,hy,-.42),waist=(15,0,0),neck=(-6,0,0));legs(P,hy,L,R,0 if k%2==0 else 24*math.sin(math.pi*q)*(q<.6),0 if k%2 else 24*math.sin(math.pi*q)*(q<.6));s=math.cos(math.pi*p);P.update(shL=(4-24*s,0,-9),shR=(4+24*s,0,9),elL=(-38,0,0),elR=(-38,0,0),twL=85,twR=85);return P
# ------------------------------------------------ paint
def rep(im,k,pal,v,bb):q=pal[np.clip(np.floor(np.clip(v,0,.999)*len(pal)+bb*.7),0,len(pal)-1).astype(int)];im[k]=q[k]
def paintw(d,red=0.):
    """tiles, checker, engraving, light: everything from world position"""
    nm=np.array(d['names']+['']);X=d['P'].astype(float);x,y,z=X[...,0],X[...,1],X[...,2];im=d['im'];N_=nm[d['pid']];h,w=x.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];g=im.astype(float)@np.array([.3,.59,.11])/255;L=LIFT;px=1/d['view']['s'];lw=max(.004,px*.55)
    n=vn(X,30,5);n2=vn(X*np.array([1,1,1]),7,9)
    # floor: checker on the diagonal, veined marble
    k=N_=='w_floor';u,v=(x+z)/.46,(x-z)/.46;c=(np.floor(u)+np.floor(v))%2;ve=np.abs(vn(X*np.array([1,1,1.]),6,3)+.5*vn(X,15,4));vv=.62+.07*n2-.30*(ve<.05);e=(np.abs(u-np.round(u))<lw/.46)|(np.abs(v-np.round(v))<lw/.46);ao_=np.clip(g*3.4,.35,1)
    rep(im,k&(c>0),P2['cream'],vv*ao_+.10,bb);rep(im,k&(c<1),P2['marb'],(.23+.05*n2+.22*(ve<.045))*ao_+.02,bb);q=k&e;im[q]=(im[q]*.6).astype(np.uint8)
    # wall: tiles below, fluted plaster above, brass bands
    k=N_=='w_wall';T_=FL+1.42;tw,th=.11,.22;r_=np.floor((y-FL)/th);a=((x/tw+.5*(r_%2))%1)-.5;b=(((y-FL)/th)%1)-.5;til=k&(y<T_);gl=.10*(a<-.30)*(b>.0)-.10*(a>.34)+.07*vn(np.stack([np.floor(x/tw+.5*(r_%2)),r_,0*x],-1),1.3,2);rep(im,til,P2['wall'],g*1.02+gl+.02,bb);q=til&((np.abs(a)>.5-lw/tw*1.0)|(np.abs(b)>.5-lw/th*1.0));im[q]=(im[q]*.52).astype(np.uint8)
    up=k&(y>=T_);fl_=((x/.15)%1);rep(im,up,P2['wall'],g*.74+.05*np.cos(fl_*2*np.pi)-.02+.02*n,bb);q=up&(fl_<lw/.15*1.2);im[q]=(im[q]*.72).astype(np.uint8)
    for yy,t in((T_,.022),(T_+.07,.009)):q=k&(np.abs(y-yy)<max(t,lw));rep(im,q,P2['brass'],.60+.25*(y-yy)/t*.8+.08*n,bb);q=k&(np.abs(y-yy+t+lw)<lw);im[q]=(im[q]*.45).astype(np.uint8)
    # deco fans in the upper wall
    cx=((x-.0)/.60);fx=(cx-np.round(cx))*.60;ln=y-(T_+.62);r=np.hypot(fx,ln);an=np.degrees(np.arctan2(ln,fx));q=up&(r<.21)&(ln>0)&((np.abs((an%22.5)-11.25)>11.25-np.degrees(lw/np.maximum(r,.02)))|(np.abs(r-.205)<lw));rep(im,q,P2['brass'],.52+.1*n,bb)
    # stair
    k=N_=='t_side';ln=y-(FL+(x-SX)/TR*RI);rep(im,k,P2['wall'],g*.95,bb);q=k&(np.abs(ln+.11)<.012);rep(im,q,P2['brass'],.6+0*x,bb);a=((x/.20)%1)-.5;b=(ln+.32)/.20;m=np.abs(a)+np.abs(b);q=k&(np.abs(m-.42)<lw/.12)&(ln<-.18);rep(im,q,P2['brass'],.55+0*x,bb)
    k=N_=='t_run';q=k&((np.abs(z-(ZW+.20))<.012)|(np.abs(z-(ZS-.18))<.012));rep(im,q,P2['brass'],.62+0*x,bb);t_=np.sin(x*420)*np.sin((z+y)*420);im[k]=np.clip(im[k]*(1+.10*t_[k])[:,None],0,255).astype(np.uint8)
    # lift leaves: a sunburst engraved across both, a raised border
    k=(N_=='l_dL')|(N_=='l_dR')
    if k.any():
        sg=np.where(N_=='l_dL',-1,1);gx=x-LX-sg*L['hw']*L['o']*.96;H_=L['h'];W_=L['hw'];cy=FL+H_*.42;dy=(y-cy)/L['s'];dx=gx/(W_/.46);r=np.hypot(dx,dy);an=np.degrees(np.arctan2(dy,dx));v=.44+.10*np.cos((y-FL)/H_*5)+.10*np.sin(gx*9+y*1.1)+.03*n
        ray=np.floor((an+360)/7.5)%2;ins=(np.abs(dx)<.40)&(y>FL+.10*L['s'])&(y<FL+H_-.10*L['s']);v=np.where(ins&(r>.17),v+.13*ray-.06,v);v=np.where(ins&(r<.17),v+.16,v);rep(im,k,P2['brass'],v*np.clip(g*2.2,.55,1.),bb)
        for q,c in(((np.abs(r-.17)<lw)&ins,.40),((np.abs(r-.10)<lw)&ins,.5),(ins&(r>.17)&(np.abs(((an+360)%7.5)-3.75)>3.75-np.degrees(lw*.8/np.maximum(r,.05))),.50),((np.abs(np.abs(dx)-.40)<lw)&(y>FL+.09*L['s'])&(y<FL+H_-.09*L['s']),.42),((np.abs(y-FL-.10*L['s'])<lw)&(np.abs(dx)<.40),.42),((np.abs(y-FL-H_+.10*L['s'])<lw)&(np.abs(dx)<.40),.42)):q=k&q;im[q]=(im[q]*c).astype(np.uint8)
        q=k&(np.abs(gx)<max(.006,px*.6));im[q]=(24,10,6)
    k=N_=='l_face'
    if k.any():
        r=np.hypot(x-LX,y-L['dy'])/L['dr'];an=np.degrees(np.arctan2(y-L['dy'],x-LX));rep(im,k,P2['cream'],.80-.25*r**3,bb);q=k&(r>.62)&(r<.86);f=np.clip(1-an/180,0,1);col=np.where((f<.34)[...,None],[60,164,120],np.where((f<.67)[...,None],[226,160,46],[206,52,46]));im[q]=(col*(.80+.25*(bb>.5))[...,None]).clip(0,255).astype(np.uint8)[q];q=k&(r>.58)&(np.abs((an%22.5)-11.25)>11.25-np.degrees(lw*1.1/np.maximum(r*L['dr'],.02)));im[q]=(40,26,30)
    # the cab: panelled walnut and a ceiling lamp
    k=(N_=='l_cab')
    if k.any():
        zb=ZW-1.25;t=(y-FL)/L['h'];side=np.abs(x-LX)>L['hw']+.03;u=np.where(side,(z-zb)/.42,(x-LX)/(L['hw']*.66)+.5);e=np.minimum(np.abs(u-np.round(u)),1)<.045;v=.26+.20*np.clip(t,0,1)**1.3+.05*np.sin(y*60+3*np.sin(x*9))*.4+.05*n-.10*side;v=np.where((t>.86)|(np.abs(t-.44)<.012),v+.12,v);rep(im,k,P2['wal'],v,bb);q=k&e&(t<.86);im[q]=(im[q]*.55).astype(np.uint8)
        q=k&~side&(t>.50)&(t<.82)&(np.abs(x-LX)<L['hw']*.62);m=.30+.35*((x-LX)*.8+(t-.66)*1.6+.5)+.10*(np.abs(((x-LX)*1.2+t*1.5)%.5-.25)<.05);rep(im,q,hx('0c1a22 183038 2a4a52 446a70 6a9092 9abab4 cce0d4 f0f8ee'),m,bb)
    k=N_=='l_ccl';im[k]=(255,238,190)
    k=N_=='w_scg';im[k]=np.clip(im[k]*1.1+np.array([40,26,8]),0,255).astype(np.uint8);q=k&(np.abs((np.degrees(np.arctan2(y-FL-1.86,x-SCX))%18)-9)>7.6);im[q]=(190,130,60)
    # light: warm from the sconce, cooler away
    F=im.astype(float);G=lambda p,r:np.exp(-((X-np.array(p))**2).sum(-1)/(2*r*r))[...,None];s=G((SCX,FL+1.98,ZW+.15),.55);ca=np.isin(N_,['l_cab','l_cfl','l_rail2'])[...,None]
    sp=np.exp(-(((x-LX)/ (L['hw']*1.0))**2+((z-ZW-.2)/.75)**2))[...,None]*(N_=='w_floor')[...,None]*L['o'];F=F*(np.array([.80,.86,.92])+s*np.array([.75,.50,.15])+sp*np.array([.55,.35,.05]));F=np.where(ca,F*np.array([1.32,1.10,.86]),F);k=np.isin(N_,['w_scg','l_ccl']);F[k]=im[k]
    d['im']=np.clip(F,0,255).astype(np.uint8);return d
def smile_paint(d,P,open=1.,mouth=0.,brow=0.,smile=0.,gaze=0.):
    """room.paint without beard, then a soft smile when asked"""
    b=d['im'].copy();paint(d,P,open=open,mouth=mouth,brow=brow,beard=False)
    if smile>0 and 1/d['view']['s']<.0040:
        g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j;X=d['P'].astype(float);X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));X=inv(X,rot(*g('neck')),np.array(J['neck']));nm=np.array(d['names']+['']);sk=(nm[d['pid']]=='h_skinc')&(X[...,2]>.03);x,y=X[...,0],X[...,1];px=1/d['view']['s']
        k=sk&(np.abs(x)<.031)&(y<.746)&(y>.716);d['im'][k]=b[k];w=.029;u=np.clip(1-(x/w)**2,0,1);q=y-.7345+.002-.0085*smile*(x/w)**2;k=sk&(np.abs(x)<w)&(q<.0050*u)&(q>-.0085*u);d['im'][k]=(178,92,80);k=sk&(np.abs(x)<w*1.03)&(np.abs(q)<max(.0014,px*.5));d['im'][k]=(56,14,18)
        for s in(-1,1):k=sk&(np.abs(np.hypot(x-s*.018,(y-.738))-.024)<max(.0010,px*.4))&(x*s>.030)&(y>.735)&(y<.757);d['im'][k]=(d['im'][k]*.68).astype(np.uint8)
    return d
# ------------------------------------------------ cameras
CL=dict(yaw=-11,pitch=8,ppm=118.,cen=(.38,FL+1.80,-.4),w=470,h=560)
def kw(c):return dict(yaw=c['yaw'],pitch=c['pitch'],ext=c['h']/c['ppm'],cen=c['cen'],w=c['w'],h=c['h'])
def pj(c,q):q=(np.asarray(q,float)-np.array(c['cen']))@nview(c['yaw'],c['pitch']).T;return (q[...,0]*c['ppm']+c['w']/2,c['h']/2-q[...,1]*c['ppm'])
def sprw(names,c,aon=12,**k):return sprite([LAY[n] if isinstance(n,str) else n for n in names],aol=.16,aon=aon,**dict(kw(c),**k))
def room_(c,s=1.,o=0.,aon=14,names=None):
    lift(s,o);skirt_(LIFT['hw'],LIFT['f']);d=paintw(sprw((names or ROOMW)+LFT,c,aon));return d
def liftonly(c,s,o,aon=10):
    """only the lift, wall used to hide what is behind it"""
    lift(s,o);d=paintw(sprw(['w_wall','w_floor']+LFT,c,aon));nm=np.array(d['names']+['']);p=nm[d['pid']];m=d['m']&~np.isin(p,['w_wall','w_floor']);return d,m
def person(P,c,L=None,w=230,h=290,aon=14,k=0.,dy=0.,face=True,extra=(),**f):
    """sprite centred on the root; at = where the centre lands on the scene canvas"""
    r=np.array(P['root'],float);cen=(r[0],r[1]+.06+dy,r[2]);cc=dict(c,cen=cen,w=w,h=h);d=sprite((L or HIM)+[LAY[e] if isinstance(e,str) else e for e in extra],deform=chest(P,k),aol=.10,aon=aon,**kw(cc))
    if face:smile_paint(d,P,**f)
    nm=np.array(d['names']+['']);kn=np.isin(nm[d['pid']],['h_shirt','h_coll','h_hem']);x=d['P'];g=np.sin(x[...,1]*330);
    if c['ppm']>200:d['im'][kn]=np.clip(d['im'][kn]*(1+.09*g[kn])[:,None],0,255).astype(np.uint8)
    fp=poser(P);X,Y=pj(c,cen);q=dict(im=d['im'],m=d['m'],at=(float(X),float(Y)),foot=[float(a) for a in pj(c,(r[0],FL,r[2]))]);
    for n,z,nn in(('head',(0,.80,.05),'h_hair'),('heart',(.02,.46,.10),'h_shirt')):v=fp(np.array([z],float),nn)[0];a,b=pj(cc,v);q[n]=(float(a-w/2),float(b-h/2))
    return q
def show_(ds,f,k=1):cv2.imwrite(HERE+'tmp/'+f,cv2.resize(np.concatenate(ds,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def comp(bg,*ps):
    im=bg.copy()
    for p in ps:
        h,w=p['m'].shape;x,y=int(round(p['at'][0]-w/2)),int(round(p['at'][1]-h/2));x0,y0,x1,y1=max(0,x),max(0,y),min(im.shape[1],x+w),min(im.shape[0],y+h);m=p['m'][y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][m]=p['im'][y0-y:y1-y,x0-x:x1-x][m]
    return im
if __name__=='__main__':
    import time;t0=time.time();a=room_(CL,1.,0.);print('room',time.time()-t0,flush=True);b=room_(CL,1.7,.55);print(time.time()-t0,flush=True)
    m1=person(stand(172,x=.0,z=.45),CL);m2=person(dict(run(.12),root=(.5,run(.12)['root'][1],-.1)),CL);m3=person(climb(2.4),CL);print(time.time()-t0)
    show_([comp(a['im'],m1,m3),comp(b['im'],m2)],'w.png',1)
