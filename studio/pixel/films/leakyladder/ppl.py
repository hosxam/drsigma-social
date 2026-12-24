"""the barber (always clothed), his client under a cape, the chair"""
import sys;sys.path.insert(0,'/home/claude/px/vid/leakyladder/lib')
from body import *
import body as B_
D='/home/claude/px/vid/leakyladder/';tcat=trimesh.util.concatenate
BUR=hx('0e0308 1c0610 300c1c 48142a 621c38 7c2846 963a58 b05672 cc8094 e6b4be ffffff');WSH=hx('34384e 4e5470 707896 949cb8 b4bcd2 ced4e4 e2e6f0 f0f2f8 fafbfd ffffff ffffff')
TRB=hx('080c1e 10183a 1a2856 283c74 3a5492 5070ae 6c8cc8 8eaade b4c8ee d8e4fa f6faff');SHB=hx('12040a 2a0a14 481420 6c2230 86303c a2484c b85a5c d0807c e4aca4 f4d4cc ffffff')
MNT=hx('0a2c2c 124444 1e6260 32827c 4ea298 74beb0 9ed6c8 c2e8dc def6ee f2fcf8 ffffff');OXB=hx('180608 300c0e 501616 742222 963430 b44c42 cc6c5c e0947e f0bca6 fae0d0 ffffff');CHR=hx('141a28 28324a 44526e 667894 8a9cb4 aebccc cdd8e2 e4ecf2 f4f8fa ffffff ffffff')
GRH=hx('20222c 30343f 454a57 5c626f 757c88 9097a2 aab0b9 c2c7ce d8dce0 ecEEf0 ffffff');PUR_=hx('140a24 20123a 2e1c52 44286a 623e90 7650a4 8460b2 9c78c4 b496d6 d2bce8 ece0f6')
RAW={}
_s=lambda n,sel,off,sm:RAW.__setitem__(n,shell(sel,off,sm))
_s('h_shl',lambda c:(isarm(c)&(c[:,1]>.105))|(~isarm(c)&(c[:,1]>.08)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.010,4)
_s('h_shs',lambda c:(isarm(c)&(c[:,1]>.47))|(~isarm(c)&(c[:,1]>.08)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.010,4)
_s('h_cuffb',lambda c:isarm(c)&(c[:,0]>0)&(c[:,1]>.345)&(c[:,1]<.465),.026,5)
_s('h_vst',lambda c:(~isarm(c))&(np.abs(c[:,0])<.150)&(c[:,1]>.045)&(c[:,1]<.612)&~((c[:,2]>.0)&(np.abs(c[:,0])<(c[:,1]-.40)*.42)),.021,8)
for n in('h_skinc','h_hair','h_brow','h_trou','h_boot','h_vest'):RAW[n]=O._C[n][0][1]
RAW['c_head']=shell(lambda c:(c[:,1]>.60)&(np.abs(c[:,0])<.12),0.,0)
def barber(slv='h_shl',vest=True):return [('h_skinc',TAN,'skin'),('h_hair',HAIR,'skin'),('h_brow',HAIR,'x'),('h_trou',TRB,'bone'),('h_boot',SHB,'cartilage'),(slv,WSH,'bone')]+([('h_vst',BUR,'bone')] if vest else [])
def cape():
    n=72;th=np.linspace(0,2*np.pi,n,endpoint=False);K=np.linspace(0,1,46);R=[]
    fr=np.array([(0,.632,.075),(.10,.61,.105),(.28,.53,.175),(.45,.30,.235),(.60,.165,.36),(.78,.135,.50),(.86,.06,.56),(1,-.26,.575)]);sd=np.array([(0,.632,.075),(.10,.612,.135),(.24,.578,.262),(.45,.42,.315),(.60,.24,.335),(.78,.05,.34),(.86,-.06,.34),(1,-.22,.345)]);bk=np.array([(0,.632,.085),(.10,.60,.105),(.28,.56,.145),(.45,.46,.155),(.60,.32,.14),(.78,.20,.14),(.86,.14,.14),(1,.05,.14)])
    for k in K:
        P=[]
        for a in th:
            c,s=np.cos(a),np.sin(a);wf=max(0,c)**1.3;wb=max(0,-c)**1.3;ws=1-wf-wb if wf+wb<1 else 0;p=[wf*np.interp(k,fr[:,0],fr[:,j])+wb*np.interp(k,bk[:,0],bk[:,j])+ws*np.interp(k,sd[:,0],sd[:,j]) for j in(1,2)];w=.010*k*np.sin(a*11+3*np.sin(a*2))+.006*k*np.sin(a*23);r=p[1]+w;P.append((r*s,p[0]+.006*k*np.sin(a*7),r*c-.02))
        R.append(np.array(P))
    return loft(R)
def bx(c,s,n=3):
    m=trimesh.creation.icosphere(4);v=np.asarray(m.vertices);p=8;q=np.sign(v)*np.abs(v)**(2/p);q/=(np.abs(q)**p).sum(1,keepdims=True)**(1/p);return trimesh.Trimesh(q*np.array(s)/2*1.0+np.array(c),m.faces,process=False)
def cy(c,r,h,ax=1):
    m=trimesh.creation.cylinder(r,h,sections=40)
    if ax==1:m.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]))
    if ax==0:m.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0]))
    m.apply_translation(c);return m
def chair():   # client frame: hips at the origin, front +z
    lea=tcat([bx((0,-.155,.18),(.50,.13,.52)),bx((0,.16,-.20),(.46,.56,.12)),bx((-.27,.0,.12),(.07,.05,.30)),bx((.27,.0,.12),(.07,.05,.30))]);chr_=tcat([cy((0,-.42,.12),.045,.46),cy((0,-.62,.12),.24,.05),cy((0,-.585,.12),.16,.05),bx((-.29,-.05,.14),(.03,.20,.03)),bx((.29,-.05,.14),(.03,.20,.03)),bx((-.16,-.36,.50),(.02,.34,.02)),bx((.16,-.36,.50),(.02,.34,.02)),bx((0,-.525,.60),(.40,.03,.22))]);return lea,chr_
def go(ppl,extra=(),**cam):
    LL=[]
    for i,(L_,P) in enumerate(ppl):
        f=poser(P)
        for n,p,s in L_:nn='p%d_'%i+n;m=RAW[n];O._C[nn]=[(nn,trimesh.Trimesh((poser({k:v for k,v in P.items() if k[:2]!='sh'}) if n=='h_vst' else f)(np.asarray(m.vertices,float),'h_skinc' if n=='c_head' else n),m.faces,process=False))];LL.append((nn,'.',p,s))
    for j,(m,p,s) in enumerate(extra):nn='x%d'%j;O._C[nn]=[(nn,m)];LL.append((nn,'.',p,s))
    d=sprite(LL,**cam);nm=d['names']
    for i,(L_,P) in enumerate(ppl):e=dict(d);e['names']=[n[3:].replace('c_head','h_skinc') if n.startswith('p%d_'%i) else 'zz' for n in nm];face(e,P)
    return d
def rigid(m,P):return trimesh.Trimesh((np.asarray(m.vertices)@rot(*P.get('rroot',(0,0,0))).T)+np.array(P.get('root',(0,0,0))),m.faces,process=False)
FL=-.905
CL=dict(root=(-.30,-.265,.02),rroot=(0,-38,0),hipL=(-88,0,3),hipR=(-88,0,-3),knL=(74,0,0),knR=(74,0,0),anL=(12,0,0),anR=(12,0,0),neck=(6,0,0),shL=(-34,0,-6),shR=(-34,0,6),elL=(-52,-30,0),elR=(-52,30,0))
def shop(k,aon):
    s=np.sin(k*2*np.pi);B=dict(root=(.23,0,-.20),rroot=(0,-62,0),waist=(9,0,0),neck=(20+1.5*s,-4,0),hipL=(-3,0,3),hipR=(4,0,-3),shL=(-62+3*s,0,-14),shR=(-74-4*s,0,16),elL=(-52-3*s,0,0),elR=(-40+6*s,0,0));f=poser(B)
    P=[(rigid(cape(),CL),MNT,'bone')]+[(rigid(m,CL),c,st) for m,c,st in zip(chair(),(OXB,CHR),('cartilage','cartilage'))]
    h=f(np.array([[-.375,.035,.01]]),'h_skinc')[0];d_=h-f(np.array([[-.35,.12,-.01]]),'h_skinc')[0];d_/=np.linalg.norm(d_);o=.03+.03*abs(np.cos(k*4*np.pi))
    for sg in(-1,1):
        m=trimesh.creation.box((.012,.16,.008));z=np.cross(d_,[0,0,1.]);z/=np.linalg.norm(z);dd=d_+z*sg*o*4;dd/=np.linalg.norm(dd);T=trimesh.geometry.align_vectors([0,1,0],dd);T[:3,3]=h+dd*.06;m.apply_transform(T);P.append((m,CHR,'cartilage'))
    return go([(barber(),B),([('c_head',(TAN*.55+P_['skin']*.45).astype(np.uint8),'skin'),('h_hair',GRH,'skin'),('h_brow',GRH,'x'),('h_trou',hx('101418 1c242c 2c3844 40505e 566a7a 728696 90a2b0 b0bec8 ced8de e8eef0 ffffff'),'bone'),('h_boot',hx('06080e 0c1018 141a26 1e2636 2a354a 3a4862 52637f 7284a0 9aabc2 c8d4e2 ffffff'),'cartilage')],CL)],P,cen=(-.13,-.01,.05),ext=2.02,yaw=0,pitch=6,w=300,h=430,aol=.12,aon=aon)
def walk(p):
    a=2*np.pi*p;P=dict(neck=(4,0,0),waist=(3,0,1.5*np.sin(a)))
    for s,f in(('L',a),('R',a+np.pi)):
        h=-24*np.sin(f)+2;sw=max(0,np.cos(f));k=6+50*sw**1.4;P['hip'+s]=(h-k*.22,0,0);P['kn'+s]=(k,0,0);P['an'+s]=(-(h-k*.22)-k+(8*np.sin(f+2.6) if np.cos(f)<0 else 10*sw),0,0);P['sh'+s]=(20*np.sin(f),0,-11 if s=='L' else 11);P['el'+s]=(-22-10*np.sin(-f),0,0)
    return P
STP=dict(shL=(0,0,-13),shR=(0,0,13),elL=(-8,0,0),elR=(-8,0,0))
def slim(d):return dict(im=d['im'],m=d['m'])
def bake(aon,n1,n2):
    import time;t=time.time();o={}
    o['shop']=[slim(shop(i/n1,aon)) for i in range(n1)];print('shop',time.time()-t,flush=True)
    W=[]
    for i in range(n2):
        P=walk(i/n2);d=go([(barber(),P)],cen=(0,.0,0),ext=2.02,yaw=-62,pitch=3,w=240,h=430,aol=.12,aon=aon);f=poser(P);v=f(np.asarray(RAW['h_boot'].vertices),'h_boot');e=slim(d);e['low']=float(d['pix'](v)[1].max());
        J_=[f(np.array([q]),'h_trou')[0] for q in((.17,-.80,-.04),(.15,-.60,-.05),(.14,-.42,-.05),(.11,-.20,-.02),(.09,.02,.02))];e['leg']=[tuple(float(x) for x in np.array(d['pix'](q))) for q in J_];W.append(e)
    o['walk']=W;print('walk',time.time()-t,flush=True)
    d=go([(barber(),STP)],cen=(0,.0,0),ext=2.02,yaw=14,pitch=3,w=270,h=430,aol=.12,aon=aon);e=slim(d);R=[(.175,-.84,-.03),(.165,-.72,-.045),(.155,-.60,-.05),(.14,-.42,-.045),(.115,-.20,-.01),(.085,.02,.03),(.05,.10,.0),(.016,.17,-.02),(-.012,.26,-.02),(-.018,.40,.0),(-.010,.47,.03)];e['route']=[tuple(float(x) for x in d['pix'](q)) for q in R];o['stand']=e
    A=dict(STP,shL=(-34,0,-30),elL=(-46,0,0));L_=barber('h_shs')+[('h_cuffb',PUR_,'bone')]
    o['arm']=[]
    for off in(0,.6,1.):
        f=poser(A);sv=np.asarray(RAW['h_skinc'].vertices,float);k=isarm(sv)&(sv[:,0]>.24)&(sv[:,1]>.35)&(sv[:,1]<.45);a0=sv[k];b0=f(a0,'h_skinc');ca,cb=a0.mean(0),b0.mean(0);U_,_,Vt=np.linalg.svd((a0-ca).T@(b0-cb));Rk=(Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U_.T))])@U_.T);k2=isarm(sv)&(sv[:,0]>.12)&(np.abs(sv[:,1]-.41)<.012);c0=(sv[k2].max(0)+sv[k2].min(0))/2;ax=np.array([.11,-.245,0]);ax/=np.linalg.norm(ax);e1=np.array([ax[1],-ax[0],0])*-1;e2=np.array([0,0,1.]);R_=[]
        for z in np.linspace(-1,1,26):
            r=1+(.10+.16*off)*(1-abs(z)**4)**.5;th=np.linspace(0,2*np.pi,48,endpoint=False);R_.append(c0+ax*z*.055+(np.cos(th)[:,None]*e1*.067+np.sin(th)[:,None]*e2*.074)*(r+.012*np.sin(th*7+z*3)[:,None]))
        m=loft(R_);m=trimesh.Trimesh((np.asarray(m.vertices)-ca)@Rk.T+cb,m.faces,process=False);Lx=barber('h_shs')
        d=go([(Lx,A)],[(m,PUR_,'bone')],cen=(.27,.36,.06),ext=.52,yaw=8,pitch=4,w=300,h=280,aol=.06,aon=aon,edge=.002);e=slim(d);f=poser(A);e['cuff']=tuple(float(x) for x in d['pix'](f(np.array([[.262,.405,.03]]),'h_skinc')[0]));o['arm'].append(e)
    print('all',time.time()-t,flush=True);return o
if __name__=='__main__':
    T_=sys.argv[1]=='test';o=bake(5 if T_ else 16,2 if T_ else 8,2 if T_ else 12)
    if not T_:pickle.dump(o,open(D+'a/ppl.pkl','wb'))
    r=[]
    for d in o['shop'][:3]+o['walk'][:3]+[o['stand']]+o['arm'][::2]:
        a=d['im'].copy();a[~d['m']]=(110,110,110);
        for q in d.get('route',[])+d.get('leg',[]):cv2.circle(a,(int(q[0]),int(q[1])),3,(255,0,0),-1)
        r.append(np.pad(a,((0,430-a.shape[0]),(0,4),(0,0))))
    cv2.imwrite(D+'t/pp.png',np.concatenate(r,1)[...,::-1])
