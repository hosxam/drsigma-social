"""brown skin: the lower lid is eased down, tiny bleeding spots on the pink lining"""
from arm import *
from ppl import Man
EM=Man('eyeR');SD=hx('140806 24100c 381a12 50281a 683824 824a30 9c6040 b47a56 cc9874 e0b696 f0d4ba')
def _base():
    im=EM.face(open=(1.02,1.02),pup=(2.2,2.2),gaze=(.4,1.9),brow=.3).copy();L=(im.astype(float)@np.array([.3,.59,.11]))/255;d=im.astype(int);sat=d[...,0]-d[...,2]
    bx=EM.box(-36.5-16.2,-36.5+16.2,800,818);X,Y=EM.X,EM.Y;u=(X+36.5)/15.2*-1;v=Y-808.5;a=np.clip(1-np.abs(u)**2.3,0,1);up=1.1*u+(-3.3+9.3*1.02)*a**.8;lo=1.1*u-4.0*a**.9;inn=(np.abs(u)<1)&(v<up)&(v>lo)
    keep=inn|((np.abs(u)<1.12)&(np.abs(v-up)<1.)&(L<.2))
    b=np.tile(B8,(66,38))[:H,:W];o=im.copy();k=~keep;o[k]=SD[np.clip(np.floor(np.clip(L*.92-.17,0,.99)*11+b*.8),0,10).astype(int)][k];dk=k&(L<.17);o[dk]=hx('080406 100809 1c0f10 2e1a18 402620')[np.clip(np.floor(L*26+b*1.2),0,4).astype(int)][dk];return o,inn,u,v,lo,a
BASE,INN,EU,EV,ELO,EA=_base();S_MM=EM.s/1000
def _bake(k):
    """k 0..1 pull"""
    pull=k*9.5*EA**.55            # mm the lid margin travels
    dn=np.clip((ELO-EV),-50,99)     # mm below the resting margin
    w=np.where(dn>0,np.exp(-np.maximum(dn-pull,0)/11.),0);sh=pull*w;im=BASE.copy()
    # skin under the lid slides down
    src=(Y_-(sh*S_MM)).astype(np.float32);z=cv2.remap(BASE,X_.astype(np.float32),src,0,borderMode=cv2.BORDER_REPLICATE);m=dn>pull;im[m]=z[m]
    ex=(dn>=0)&(dn<=pull)&(np.abs(EU)<1)&(pull>.4)
    q=np.where(pull>.2,dn/np.maximum(pull,.2),0)                 # 0 eyeball side .. 1 lid margin
    n=N2*.5+N1*.3
    v=.62-.10*EU+.05*n-.55*np.exp(-((q-.30)/.075)**2)+.10*np.exp(-((q-.62)/.16)**2);pk=ramp(np.clip(v,0,.99),hx('4e0e1c 80202e ac3a44 cc5c5e e4827c f4a89c fccabc ffe8de'),.7);sc=ramp(np.clip(.80-.7*q-.1*np.abs(EU)+.02*n,0,.99),hx('8a5a60 b48c8c d8bcb4 ece0d6 fcf6ee'),.7)
    im[ex]=np.where((q<.24)[...,None],sc,pk)[ex]
    if k>.05:z=(np.abs(EU)<.97)&(np.abs(dn)<.75);im[z]=sc[z]
    r=np.random.default_rng(5)
    if k>.3:                      # little vessels of the lining run up from the margin
        yy=lambda uu,qq:None
        for i in range(26):
            u0=r.uniform(-.86,.86);u1=u0+r.uniform(-.10,.10);P=[]
            for j in range(9):
                qq=.96-j/8*(.42+.02*(i%9));uu=lp(u0,u1,j/8)+.03*math.sin(j*.7+i);x=(-36.5-uu*15.2-EM.c[0]*1000)*S_MM+W/2;a_=max(0,1-abs(uu)**2.3);lo=1.1*uu-4*a_**.9;pl=k*9.5*a_**.55;Yy=808.5+lo-qq*pl;P.append((x,H/2-(Yy-EM.c[1]*1000)*S_MM))
            g=np.zeros((H,W),np.uint8);cv2.polylines(g,[np.round(P).astype(np.int32)],False,1);im[(g>0)&ex]=(172,38,50) if i%3 else (140,24,40)
        sp=[(-.55,.62,2.6),(-.30,.74,1.9),(-.12,.55,3.0),(.08,.78,1.7),(.22,.60,2.4),(.44,.70,2.9),(.60,.55,1.6),(-.70,.72,1.5),(.02,.92,1.5),(-.42,.48,1.5),(.33,.46,1.6),(-.22,.88,1.4),(.52,.86,1.5),(.14,.44,1.4),(-.62,.90,1.3),(.72,.74,1.4)]
        for uu,qq,s in sp:
            x=(-36.5-uu*15.2-EM.c[0]*1000)*S_MM+W/2;a_=max(0,1-abs(uu)**2.3);lo=1.1*uu-4*a_**.9;pl=k*9.5*a_**.55;y=H/2-(808.5+lo-qq*pl-EM.c[1]*1000)*S_MM;d=np.hypot(X_-x,Y_-y);im[(d<s+.5)&ex]=(104,10,40);im[(d<s*.55)&ex]=(58,4,26)
    # wet lid margin with lashes
    mg=(np.abs(EU)<1.0)&(np.abs(dn-pull-.5)<.62);im[mg]=ramp(np.clip(.55-.2*EU+.1*n,0,.99),hx('5a2a24 8a4a3c b87460 dca48c f4d0bc'),.6)[mg];e=(np.abs(EU)<1.0)&(np.abs(dn-pull+.25)<.26)&(k>.05);im[e]=(255,226,214)
    I=Image.fromarray(im);D=ImageDraw.Draw(I)
    for i in range(24):
        uu=-.86+i*1.76/23;x=(-36.5-uu*15.2-EM.c[0]*1000)*S_MM+W/2;a_=max(0,1-abs(uu)**2.3);lo=1.1*uu-4*a_**.9;pl=k*9.5*a_**.55;y=H/2-(808.5+lo-pl-1.0-EM.c[1]*1000)*S_MM;D.line((x,y,x-uu*7+math.sin(i*2.3)*2,y+6+2.*math.sin(i*1.7)),fill=(12,6,8))
    im=np.array(I);x0=int(W/2);return im
F_=A_+'eye.pkl'
if os.path.exists(F_) and '-b' not in sys.argv:EF=pickle.load(open(F_,'rb'))
else:EF=[_bake(i/12) for i in range(13)];pickle.dump(EF,open(F_,'wb'))
HP=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb')) if not os.path.exists(A_+'pt.pkl') else pickle.load(open(A_+'pt.pkl','rb'))
def _gl():
    d=HP['point'] if 'point' in HP else HP;im=d['im'].copy();m=d['m'];h,w=m.shape;L=(im.astype(float)@np.array([.3,.59,.11]))/255;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im[m]=GLOVE[np.clip(np.floor(np.clip(L*.82-.03,0,.99)*9+b*.7),0,8).astype(int)][m];im[m&(L<.16)]=(2,20,28);return im,m,d['tip']
PG,PM,PT_=_gl()
CXE=(-36.5-EM.c[0]*1000)*S_MM+W/2;CYE=H/2-(808.5-EM.c[1]*1000)*S_MM
def finger(im,x,y,sc=1.5,rot=-58):
    h,w=PM.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);p=A@np.array([PT_[0],PT_[1],1]);X,Y=x-p[0]+w/2,y-p[1]+h/2;B=A.copy();B[0,2]+=X-w/2+8;B[1,2]+=Y-h/2+10;m=cv2.warpAffine(PM.astype(np.uint8),B,(W,H),flags=0)>0;im[m&(DM<.7)]=(im[m&(DM<.7)]*.4).astype(np.uint8);put(im,PG,PM,X,Y,sc,rot)
def eye(t,k):
    im=EF[int(round(cl(k)*12))].copy();f=ss(k,0,.12);y=CYE+(4.0+9.5*k)*S_MM+5+(1-f)*0;finger(im,CXE-2,y+5+1*math.sin(t*5));return im
if __name__=='__main__':
    print(CXE,CYE,S_MM);o=[view(eye(1.,k),150,270,1.12)[0] for k in(0,.5,1)];cv2.imwrite('/tmp/gr/eye.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.8,fy=1.8,interpolation=0))
