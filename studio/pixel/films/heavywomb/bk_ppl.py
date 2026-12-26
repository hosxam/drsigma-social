"""the theatre before the birth: cream tiles, forest-green drape between her head and the rest; her (rose scarf, white gown), the anaesthetist at her head; close faces; glass map of her veins"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lowtide')
import bk_bed as BB_
from bk_bed import *
from ward import hold2,doc
import ward,time
O_='/home/claude/px/vid/heavywomb/';t0=time.time();q='q' in sys.argv;n=5 if q else 13;W_A=sys.argv[1:]
ROSE=hx('2c0614 4c0e26 741c3c 9c3054 bc4a6c d46c88 e48ea4 f0b0be f8ced6 fee6ea fff8fa');GWN=hx('3a3c58 565a78 767c98 969cb4 b2b8ca cacfdc dee2ea eef0f4 fafafc ffffff ffffff')
GRN=hx('04160e 08261a 0e3c28 165438 226e4a 34885e 50a278 78bc98 a4d4ba d0eadc f4fcf8');TIL=hx('8a6a50 a08066 b8987c ccb094 dcc4a8 e6d2b8 eedec8 f4e8d8 faf2e6 fffaf2 ffffff');INKB=hx('0a1030 121a44 1c2a60 2a3e80 3c56a0 5674bc 7694d2 9ab4e4 bed0f0 dee8f8 f8fcff')
E_['vio']=ROSE;E_['gown']=GWN;PRE2=dict(root=(0,.040,-.10),rroot=(-86,0,0),hipL=(-3,0,-3),hipR=(-3,0,3),waist=(8,0,0),neck=(6,-58,-8),shL=(-2,0,-13),shR=(-2,0,13),elL=(-20,0,0),elR=(-20,0,0),sc=.97,sx=.86,twL=0.,twR=0.)
def face_pt(P,p):return poser(P)(np.array([p],float),'f_skin')[0]
def table():
    WM.BA=0;P=[(rbox(-.30,.30,MT-.10,MT,-1.10,1.05,.035,5),None,E_['dark'],'gloss','pad'),(cat(BX(-.29,.29,MT-.16,MT-.10,-1.05,1.0),BX(.30,.325,MT-.12,MT-.09,-1.0,1.0)),None,E_['steel'],'gloss','rail')]
    P.append((cat(cyl((0,MT-.16,-.1),(0,FL_+.1,-.1),.10,24),rbox(-.24,.24,FL_,FL_+.11,-.5,.4,.03,4)),None,E_['steel'],'gloss','ped'))
    def pill(u,v):x=lp(-.24,.24,u);z=lp(-1.06,-.66,v);e=(1-abs(2*u-1)**5)*(1-abs(2*v-1)**4);return (x,MT+.004+.150*max(0,e)**.6-.050*np.exp(-((x/.12)**2+((z+.86)/.12)**2))+.004*np.sin(x*50+z*30),z)
    P.append((grid(pill,60,46),None,E_['wht'],'x','pill'));return P
def theatre():
    P=[(BX(-3,3,FL_-.05,FL_,-3,3),None,E_['sea'],'floor','floor'),(BX(1.70,1.75,FL_,3.0,-3,3),None,TIL,'tile','wall'),(BX(-3,3,FL_,3.0,2.2,2.25),None,TIL,'tile','wall2'),(cat(BX(1.68,1.70,.30,.36,-3,3),BX(1.685,1.70,FL_,FL_+.12,-3,3)),None,GRN,'x','band')]
    return P
def screen_(z=-.34,x0=-.62,x1=.62,top=.34):
    """the drape: a cloth wall hung on a bar, its foot lying over her"""
    def f(u,v):
        x=lp(x0,x1,u);y=lp(top,-.42,v);k=np.clip((.12-y)/.3,0,1)*(abs(x)<.36);return (x,max(y,MT+.02) if abs(x)<.30 else y,z+.030*np.sin(x*26+1.5*np.sin(y*5))*(.35+.65*v)+.012*np.sin(x*61+y*9)+.05*k+.03*np.sin(y*7))
    return [(grid(f,130,60),None,GRN,'cloth','drape'),(cat(cyl((x0-.04,top+.008,z),(x1+.04,top+.008,z),.011),cyl((x0-.03,top,z),(x0-.03,MT-.1,z),.011),cyl((x1+.03,top,z),(x1+.03,MT-.1,z),.011)),None,E_['steel'],'gloss','bar')]
def monitor(x=1.05,z=-.22,y=.25):
    a=math.radians(-112);f=lambda p:np.array([x+p[0]*math.cos(a)+p[2]*math.sin(a),y+p[1],z-p[0]*math.sin(a)+p[2]*math.cos(a)])
    def tr(m):v=np.asarray(m.vertices);return flat(trimesh.Trimesh(np.array([f(p) for p in v]),m.faces,process=False))
    P=[(tr(rbox(-.25,.25,-.17,.17,-.03,.03,.02,3)),None,E_['dark'],'gloss','mon'),(tr(BX(-.22,.22,-.14,.14,.031,.036)),None,E_['dark'],'x','lcd'),(cat(cyl((x,FL_,z),(x,y-.2,z),.022),cyl((x-.2,FL_+.03,z),(x+.2,FL_+.03,z),.022)),None,E_['steel'],'gloss','pole')]
    return P,[f(p) for p in((-.22,.14,.037),(.22,.14,.037),(.22,-.14,.037),(-.22,-.14,.037))]
_AP={}
def anaes(look=0,b=0.):
    P=dict(root=(.60,FL_+.90,-1.02),rroot=(0,-62,0),waist=(24+1.5*b,0,0),neck=(16,look,0),shL=(-10,0,8),shR=(-20,0,8),elL=(-24,0,0),elR=(-40,0,0),sc=.98,sx=.88)
    V=ward.V_;s=V['navy'],ward.PL_['sea'];V['navy']=INKB;ward.PL_['sea']=hx('2a1238 401e52 5a2e70 764290 9058aa a874c0 be92d2 d2b2e2 e4ceee f2e6f8 fdfaff');P=hold2(P,np.array([.20,MT+.10,-.98]),'R',(-.8,-.5,.1),(0,-1,0),dn=.1,pn=.2) if not _AP else dict(P,**_AP);_AP.update({k:P[k] for k in('shR','elR','twR')});r=doc(P);V['navy'],ward.PL_['sea']=s;return r
def onmouth(k):
    """k 0 hand by her side .. 1 over her mouth"""
    P=PRE2;f=A2+'hm.pkl'
    if os.path.exists(f):M=pickle.load(open(f,'rb'))
    else:
        M=hold2(P,face_pt(P,(-.012,.690,.150)),'R',(.55,.25,-.6),face_pt(P,(0,.70,.05))-face_pt(P,(0,.70,.15)),pn=.5,dn=.15);pickle.dump(M,open(f,'wb'))
    g=lambda a,b:tuple(np.array(a)*(1-k)+np.array(b)*k);return dict(P,shR=g(P['shR'],M['shR']),elR=g(P['elR'],M['elR']),twR=M['twR']*k)
A2=O_+'a/'
CH=camera(112,24,290,(.16,.34,-.72));LP=[((-.35,1.25,-.75),1.15,.25),((.9,1.6,-.2),2.0,.2)]
def shot3(ps,cam,who,scr):
    import bk_bed as B;B.PLS_[:]=LP;d=render(ps,cam,aon=n,aol=.3,edge=.02,pls=LP);m=c=None
    for w,kw in who:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=w)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    d['ovm'],d['ovc']=m,c;o=lay(d,cam);nm=np.array(d['names']+['']);p=nm[d['pid']];r=dict(im=u8_(o['f'].astype(float)*np.array([1.06,1.0,.94])+o['s']*np.array([1.05,.92,.70])),lcd=o['lcd'],her=np.isin(p,['fskin','h_skinc'])&~d['e'],scr=proj(cam,np.array(scr))[:,:2]);print(round(time.time()-t0,1),flush=True);return r
u8_=lambda a:np.clip(a,0,255).astype(np.uint8)
if __name__=='__main__':
    if 'room' in W_A:
        M,sc=monitor();base=theatre()+table()+screen_()+M;o=[];sick=dict(o=.55,brow=-1.,mouth=.05);ok=dict(o=1.,brow=.1)
        L=[(0,ok,0,0),(.5,dict(o=.9,brow=-1.),0,0),(1,sick,12,0),(1,dict(sick,o=.12),12,1)]
        if q:L=[L[0],L[2]]
        for k,kw,lk,b in L:P=onmouth(k);P=dict(P,waist=(8+1.2*b,0,0));o.append(shot3(base+lady(P)+anaes(lk,b),CH,(('fskin',kw),('dskin',dict(o=1.,brow=-.3 if k else 0.))),sc))
        C2=camera(96,38,470,(.02,.10,-.80));P=dict(PRE2,neck=(6,-40,-10))         # nearer, from above: the end, both arms free for the wrap
        for kw in((dict(o=.8,smile=1.,brow=.3),) if q else (dict(o=.8,smile=1.,brow=.3),dict(o=.08,smile=1.,brow=.3))):o.append(shot3(base+lady(P),C2,(('fskin',kw),),sc))
        cv2.imwrite(O_+'t_room.png',cv2.resize(np.concatenate([a['im'] for a in o],1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
        if not q:pickle.dump(o,open(A2+'room.pkl','wb'))
    if 'face' in W_A:
        import bk_face as F;SK=F.SK;o={};b=F.bust(SK,ROSE,GWN,ROSE,n,yaw=12,pitch=-4,ext=.40,cen=(-.004,.722,0))
        S=[dict(o=.92,worry=1.,pale=.3,gaze=(-.1,0)),dict(o=.55,worry=1.,pale=1.,gaze=(-.1,-.1)),dict(o=.05,worry=1.,pale=1.),dict(o=.8,worry=.2,pale=.45,smile=.2),dict(o=.88,worry=0,smile=.8,flush=.3),dict(o=.06,worry=0,smile=1.,flush=.3)]
        o['her']=dict(L=F.looks(b,S),m=b['m'])
        a=F.bust(F.SKA,INKB,hx('2a1238 401e52 5a2e70 764290 9058aa a874c0 be92d2 d2b2e2 e4ceee f2e6f8 fdfaff'),INKB,n,yaw=-24,pitch=2,ext=.54,cen=(.0,.66,0));o['ana']=dict(L=F.looks(a,[dict(o=.9,gaze=(-.14,.06),worry=.3),dict(o=.9,gaze=(.05,0.),smile=.3)]),m=a['m'])
        if not q:pickle.dump(o,open(A2+'face.pkl','wb'))
        R=[]
        for k in o:
            for i in o[k]['L']:z=i.copy();z[~o[k]['m']]=(236,214,180);R.append(z)
        cv2.imwrite(O_+'t_face.png',np.concatenate(R,1)[...,::-1]);print(time.time()-t0)
    if 'map' in W_A:
        P=dict(PRE,root=(0,0,0),rroot=(0,0,0),waist=(4,0,0),neck=(6,0,0),hipL=(0,0,-4),hipR=(0,0,4),shL=(0,0,-12),shR=(0,0,12),elL=(-10,0,0),elR=(-10,0,0));CM=camera(0,0,330,(0,-.28,0));d=render(lady(P),CM,aon=n,aol=.3,edge=.03);f=poser(P);v,m=d['v'],d['m'];pal=hx('2a0e1c 40182a 5c263a 7c3a4c a0545e c47a78 e4a89a fad8c4')
        k=1-np.clip(d['N'][...,2],0,1);g=np.clip(.10+.14*v+.62*k**1.4,0,.99);im=np.zeros(m.shape+(3,));bb=np.tile(B8,(66,38))[:520,:300];im[m]=pal[np.clip(np.floor(g*8+bb*.8),0,7).astype(int)][m];ed=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[ed]=(255,214,190);im[d['e']&~ed]=(60,20,36)
        pr=lambda p,nn:proj(CM,f(np.array(p,float),nn))[:,:2];leg={}
        for s,kk in((1,'L'),(-1,'R')):leg[kk]=pr([(s*.150,-.84,0),(s*.148,-.66,0),(s*.146,-.52,0),(s*.142,-.40,0),(s*.128,-.24,0),(s*.108,-.10,0),(s*.080,.02,0),(s*.045,.095,0),(-.012,.16,0)],'h_trou');leg[kk+'2']=pr([(s*.185,-.80,0),(s*.186,-.56,0),(s*.176,-.42,0),(s*.160,-.26,0),(s*.126,-.08,0),(s*.080,.02,0)],'h_trou')
        o=dict(im=im.astype(np.uint8),m=m,leg=leg,ivc=pr([(-.012,.16,0),(-.018,.25,0),(-.018,.36,0)],'b_tee'));pickle.dump(o,open(A2+'map.pkl','wb'));cv2.imwrite(O_+'t_map.png',o['im'][...,::-1])
