"""her bathroom at night: slate tiles, one warm lamp. She slides down the wall and sits with her knees up (always clothed, scarf on)"""
import time;t0=time.time()
from bedr import *
from body import rot
which=sys.argv[1:]
SLATE=hx('0a0d18 121827 1b2437 263249 33425c 435470 566984 6d8099 8a9aae abb7c4 d2d8de')
FLR=hx('0c0a14 171422 231f31 322c42 433b54 564d67 6c627b 857a90 a197a6 beb6be dcd6d8')
VERM=hx('2a0606 4a0c08 72160c 9c2412 c4381a e2542a f27644 fa9c66 fdc08e fee0ba fff4e0')
ASHD=hx('16141c 24222c 36333e 4a4753 615d6a 7a7682 95919b b0adb4 cac7ca e0dedd f4f2ee')
PORC=hx('3a3c4c 54586a 70768a 8c94a6 a8b0be c0c8d2 d6dce2 e8ecf0 f4f6f8 ffffff ffffff')
BRS=hx('2c1404 502808 7c4410 a8641c cc8830 e4aa4c f4c974 fce0a0 fff0c8 fffae8 ffffff')
OCH=hx('2c1604 4c2a08 70420e 965e16 ba7c20 d89a30 eeb84c f8d074 fce4a2 fff2cc fffbec')
RUGP=hx('0e0a14 1c1424 2c2032 3e2c40 523a4e 684a5c 805e6c 9a7a82 b49a9c cebcb8 e8dcd4')
Z=-.42;FY=-.72;SC_=.97;SKH=hx('30120e 542418 7c3c28 a05a3c be7c58 d69a74 e8b892 f4d0ae fce4cc fff4e6 ffffff')
def bath():
    P=[(BX(-2.4,2.4,FY-.05,FY,Z-.1,2.4),None,FLR,'ftile','floor'),(BX(-2.4,2.4,FY,2.6,Z-.06,Z),None,SLATE,'tile','wall')]
    P.append((cat(BX(-2.4,2.4,.62,.665,Z,Z+.014),BX(-2.4,2.4,FY,FY+.09,Z,Z+.016)),None,VERM,'x','trim'))
    # basin on a pedestal, right
    bx=.86;P.append((cat(lathe([(.10,FY),(.085,FY+.10),(.065,-.30),(.09,-.06),(.001,-.06)],28,None,(bx,0,Z+.26)),rbox(bx-.27,bx+.27,-.08,.07,Z,Z+.46,.06,4)),None,PORC,'gloss','basin'))
    P.append((cat(cyl((bx,.07,Z+.09),(bx,.20,Z+.09),.018),cyl((bx,.19,Z+.08),(bx,.17,Z+.22),.015),*[cyl((bx+s*.10,.07,Z+.09),(bx+s*.10,.115,Z+.09),.022) for s in(-1,1)]),None,BRS,'gloss','tap'))
    P.append((lathe([(.034,0),(.040,.11),(.036,.11),(.030,.01),(.001,.01)],20,None,(bx-.19,.07,Z+.12)),None,OCH,'gloss','cup'))
    # wall lamp
    lx=.44;P.append((cat(cyl((lx,1.05,Z),(lx,1.05,Z+.03),.055),cyl((lx,1.05,Z+.03),(lx,1.05,Z+.12),.012)),None,BRS,'gloss','lbr'));P.append((ball((lx,1.07,Z+.16),(.075,.085,.075)),None,PORC,'flatc','bulb'))
    # towel on a rail, left low
    P.append((cyl((-1.22,.36,Z+.07),(-.66,.36,Z+.07),.012),None,BRS,'gloss','rail'));P.append((grid(lambda u,v:(lp(-1.14,-.76,u),lp(.372,-.18,v),Z+.085+.010*math.sin(u*26+v*2)+.006*math.sin(u*47)),60,24),None,OCH,'cloth','towel'))
    P.append((grid(lambda u,v:(.10+.95*math.cos(6.2832*u)*v,FY+.012,.55+.60*math.sin(6.2832*u)*v),90,24),None,RUGP,'rug','rug'));return P
FZ,AY=.41,-.72+.085               # ankle joint in the room
TH_=.415*SC_;SH_=.415*SC_
def legs(hy,hz):
    """hip point in the room -> thigh angle and knee angle (feet stay put)"""
    d=np.array([AY-hy,FZ-hz]);L=min(np.hypot(*d),(TH_+SH_)*.999);a=math.acos(np.clip((TH_**2+L**2-SH_**2)/(2*TH_*L),-1,1));b=math.atan2(d[1],-d[0]) # angle from down, forward +
    th=b+a;k=np.array([hy-TH_*math.cos(th),hz+TH_*math.sin(th)]);sh=math.atan2(FZ-k[1],k[0]-AY);return math.degrees(th),math.degrees(sh),k
def pose_(u,waist=8,neck=8,sway=0,**kw):
    """u 0 = half standing against the wall, 1 = on the floor"""
    hy=lp(-.10,FY+.10,u);hz=lp(Z+.17,Z+.17,u);th,sh,k=legs(hy,hz);P=dict(sc=SC_,sx=.86,root=(0,hy,hz),rroot=(0,0,0),waist=(waist,0,sway),neck=(neck,0,sway),shL=(-20,0,-14),shR=(-20,0,14),elL=(-60,0,0),elR=(-60,0,0),knee=k)
    for s in 'LR':P['hip'+s]=(-th,0,-5 if s=='L' else 5);P['kn'+s]=(th-sh,0,0);P['an'+s]=(sh,0,0)
    return dict(P,**kw)
def krobe(P,ph=0.):
    """long dress over raised knees: one loft along hip -> knees -> ankles"""
    hy,hz=P['root'][1:];k=P['knee'];s_=np.linspace(0,1,84);N=110
    pts=np.array([[hy+.20,hz-.01],[hy+.05,hz+.0],[lp(hy,k[0],.45),lp(hz,k[1],.45)],[k[0]-.01,k[1]-.02],[lp(k[0],AY,.45)+.0,lp(k[1],FZ,.45)+.01],[AY+.03,FZ-.0]]);S_=[0,.13,.38,.60,.80,1.]
    C=np.stack([np.interp(s_,S_,pts[:,0]),np.interp(s_,S_,pts[:,1])],1);C=gaussian_filter(C,(2.6,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,N,endpoint=False);R_=[]
    for i,s in enumerate(s_):
        n=np.array([T[i,1],-T[i,0]]);n=n if n@np.array([.6,.8])>0 or s<.05 else n;rx=np.interp(s,[0,.13,.38,.60,.8,1],[.180,.215,.212,.200,.212,.245]);rf=np.interp(s,[0,.13,.38,.60,.8,1],[.135,.125,.098,.092,.095,.120]);w=min(1,s*4)
        f=(.012*np.sin(th*7+s*7+ph)+.007*np.sin(th*13-s*11))*w;c=np.cos(th);groove=-.030*np.exp(-(np.sin(th)/.22)**2)*(c>0)*np.interp(s,[.1,.35,.65,1],[0,1,1,.4])
        X=(rx+f)*np.sign(np.sin(th))*np.abs(np.sin(th))**.86;q=(rf+f)*np.sign(c)*np.abs(c)**.86+groove;R_.append(np.stack([X,C[i,0]-T[i,1]*0+(-T[i,1])*-q*0+n[0]*-q*-1*0+ (T[i,1])*q*1.,C[i,1]-T[i,0]*q],1))
    m=loft(R_);v=np.asarray(m.vertices);return trimesh.Trimesh(np.maximum(v,[-9,FY+.006,Z+.004]),m.faces,process=False),v
def her(P,ph=0.):
    R=[pose('f_skin',P,SKH,'skin','fskin'),pose('f_hijab',P,VERM,'cloth','hijab'),armcut('h_skinc',P,SKH,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,ASHD,'cloth',lambda c:c[:,1]>-9)]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);R.append((trimesh.Trimesh(poser(P)(v,'b_tee'),m.faces,process=False),v,ASHD,'cloth','top'))
    def bib(u,v):
        a=(u-.5)*math.radians(330);sd=abs(math.sin(a));y=lp(.648,.415+.035*sd+.010*math.sin(u*37),v);g=v**.7;Y_=[.36,.42,.48,.53,.57,.60,.63,.65]
        rx=np.interp(y,Y_,[.296,.298,.298,.296,.280,.225,.140,.092]);rz=np.interp(y,Y_,[.190,.190,.188,.178,.158,.132,.110,.098]);f=(.010*math.sin(a*7+y*22)+.006*math.sin(a*15-y*30))*g;q=.80;return ((rx+f)*math.copysign(sd**q,math.sin(a)),y,(rz+f)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.015)
    b=grid(bib,150,44);bv=np.asarray(b.vertices,float);Z0=(0,0,0);R.append((trimesh.Trimesh(poser(dict(P,shL=Z0,shR=Z0,elL=Z0,elR=Z0))(bv,'b_tee'),b.faces,process=False),bv,VERM,'cloth','bib'))
    m_,v=krobe(P,ph);R+=[(m_,v,ASHD,'cloth','robe'),pose('h_boot',P,OCH,'cloth','shoe')];return R
def arms_(P,u):
    """arms wrap the belly, above the thighs"""
    f=poser(P);c=f(np.array([[0,.17,.155]]),'b_tee')[0]
    P=hold(P,c+np.array([-.045,.015,.01]),'L',dn=.5,down=(-1,-.10,.05));return hold(P,c+np.array([.050,.06,.035]),'R',dn=.5,down=(1,-.10,.05))
PLS=[((.44,1.02,Z+.32),1.05,.25),((-1.2,1.7,1.8),2.0,.35),((-.35,.02,1.9),2.1,.40)]
CW=camera(-24,13,232,(-.13,-.02,-.05))
def lay(d):
    e=d['e'];A,B_,F_=d['PL'][0]*1.5,d['PL'][1]*1.35,d['PL'][2]*1.2;L=np.minimum(.8*A+.7*F_+.8*B_,1.4);nm=np.array(d['names']+['']);p=nm[d['pid']]
    a=pal_(d,.03+.70*d['v']+.24*np.minimum(L,1))*(np.array((.27,.30,.46))+q8(np.minimum(A,1.2))*np.array((.95,.52,.22))+q8(np.minimum(B_,1.1))*np.array((.20,.29,.42))+q8(np.minimum(F_,1.1))*np.array((.30,.25,.24)))
    k=np.isin(p,['top','m_slv'])&(d['A'][...,1]>.455);i=[j for j,n in enumerate(d['names']) if n=='bib']
    if i and k.any():                      # the cape covers both shoulders
        q=dict(d,pid=np.where(k,i[0],d['pid']));q.pop('ovm',None);b=pal_(q,.03+.70*d['v']+.24*np.minimum(L,1))*(np.array((.27,.30,.46))+q8(np.minimum(A,1.2))*np.array((.95,.52,.22))+q8(np.minimum(B_,1.1))*np.array((.20,.29,.42))+q8(np.minimum(F_,1.1))*np.array((.30,.25,.24)));a[k]=b[k]
        n=np.roll(p,1,0);e=e&~(k&(np.roll(k|(p=='bib'),1,0)&np.roll(k|(p=='bib'),-1,0)&np.roll(k|(p=='bib'),1,1)&np.roll(k|(p=='bib'),-1,1)))
    a[e]=a[e]*.12+np.array([6,5,16]);k=p=='fskin';a[k]=np.clip(a[k]*np.array([1.32,1.16,1.0])+np.array([26,12,4]),0,250);a[e]=np.minimum(a[e],24);k=p=='bulb';a[k]=(255,238,190);return dict(im=np.clip(a,0,255).astype(np.uint8),her=np.isin(p,['fskin','hijab','h_skinc','m_slv','top','bib','robe','shoe']))
def shot(P,e=1.,mouth=0.,brow=-1.,gaze=0.,gy=0.,aon=12,ph=0.):
    d=render(BASE+her(P,ph),CW,aon=aon,aol=.3,edge=.02,pls=PLS);paint(d,o=e,mouth=mouth,brow=brow,who='fskin',bd=False,gaze=gaze,gy=gy);return lay(d)
if __name__=='__main__':
    BASE=bath()
    KEY=[(0,4,2,0),(.30,8,6,2),(.62,14,12,3),(.88,20,18,4),(1.,18,16,3),(1.,24,24,1),(1.,16,8,-3),(1.,21,20,2)]
    KEY=[(0,4,2,0),(1.,18,16,3),(1.,25,25,1),(1.,16,6,-3)]
    if 'pose' in which:pickle.dump([arms_(pose_(u,w,n,s),u) for u,w,n,s in KEY],open(A_+'pose.pkl','wb'))
    PO=pickle.load(open(A_+'pose.pkl','rb'));S_=[];o=[]
    def blend(a,b,k,u):
        w=[lp(np.array(a[q],float),np.array(b[q],float),k) for q in('waist','neck')];P=pose_(u,w[0][0],w[1][0],w[0][2])
        for q in('shL','shR','elL','elR'):P[q]=tuple(lp(np.array(a[q],float),np.array(b[q],float),k))
        for q in('twL','twR'):P[q]=lp(a[q],b[q],k)
        return P
    for i in range(10):q=i/9;S_.append(shot(blend(PO[0],PO[1],q,q),lp(1,.5,q),lp(.5,.9,q),aon=14));print(i,time.time()-t0,flush=True)
    o=[shot(blend(PO[1],PO[2],k,1),e,m,aon=14) for k,e,m in((0,.1,.9),(.33,.1,.7),(.66,.1,.8),(1,.1,.4))]
    q=[shot(blend(PO[1],PO[3],k,1),e,m,b,aon=14) for k,e,m,b in((.6,.9,.1,-1.),(.8,1.,.1,-.8),(1.,1.,.0,-.6),(1.,.1,.0,-.6))]
    lamp=proj(CW,np.array([[.44,1.07,Z+.16]]))[0,:2].tolist();pickle.dump(dict(slide=S_,curl=o,calm=q,lamp=lamp),open(A_+'room.pkl','wb'))
    cv2.imwrite(HERE+'t/r.png',cv2.resize(np.concatenate([np.concatenate([x['im'][:470] for x in(S_[0],S_[3],S_[6],S_[9],o[0])],1),np.concatenate([x['im'][:470] for x in(o[2],o[3],q[0],q[2],q[3])],1)])[...,::-1],None,fx=1,fy=1,interpolation=0))
