from set_ import *
import functools
OUTC=(18,8,20)
P0=sitP((0,6,0));S,I=boyscene(P0);rt=I['HD']['root'];V=I['V'];u=np.unique(F_LEG);foot=V[u][:,1].min()-.12;seat=rt[1]-.55*.9-.32
T0_=np.array([0,-foot,0.])+np.array([0,0,1.6-rt[2]]);SEAT=seat-foot;print('seat',SEAT,'root',rt+T0_)
def bench(S):
    cbox(S,-6.4,6.4,SEAT-.42,SEAT,-.2,2.9,BNC,30)
    for x in(-5.6,5.6):cbox(S,x-.25,x+.25,0,SEAT-.4,.1,2.6,BNC,20)
def ik(sh,wr,l1,l2,pole):
    d=wr-sh;L=min(np.linalg.norm(d),(l1+l2)*.995);d/=np.linalg.norm(d);a=(l1*l1+L*L-l2*l2)/(2*L);h=np.sqrt(max(0,l1*l1-a*a));p=np.array(pole,float);p-=d*(p@d);p/=np.linalg.norm(p);el=sh+d*a+p*h;return el-sh,(sh+d*L)-el
def bottle(S,tip,ax_):
    """tip at the lips, ax_ = direction from the lips to the bottom"""
    pr=np.array([(0,.13),(.0,.17),(.30,.17),(.32,.14),(.5,.16),(.85,.42),(1.0,.46),(2.2,.46),(2.3,.40),(2.32,0)]);u_=np.linspace(0,len(pr)-1,50);l=np.interp(u_,range(len(pr)),pr[:,0]);r=np.interp(u_,range(len(pr)),pr[:,1]);a=nrm(ax_);b=nrm(np.cross(a,[.2,1,.1]));c=np.cross(a,b);th=np.linspace(0,2*np.pi,40);G=tip+l[:,None,None]*a+r[:,None,None]*(np.cos(th)[None,:,None]*b+np.sin(th)[None,:,None]*c);S.grid(G*np.array([1,-1,1]),np.stack([G[...,0],G[...,1],G[...,2],np.repeat(l[:,None],40,1)],-1),BOT)
def scene(kind,lid=0.,smile=0.):
    P=dict(P0);bt=None
    if kind=='rest':P['head']=(0,-7,0)
    if kind=='up':P['head']=(3,-16,0)
    if kind in('drink','lift'):
        P['head']=(4,-10,0) if kind=='drink' else (5,2,0);_,I1=boyscene(P);HD=I1['HD'];sh=HD['upperarm01.R'];l1=np.linalg.norm(HD['lowerarm01.R']-sh);l2=np.linalg.norm(HD['wrist.R']-HD['lowerarm01.R']);hh=HD['head'];Rh=I1['RW']['head'];m=mouth(I1)
        if kind=='drink':ax_=nrm((-.62,.20,.76));tip=m+np.array([0,0,.05])
        else:ax_=nrm((-.30,-.86,.40));tip=m+np.array([-1.1,-1.5,1.5])
        g=tip+ax_*1.45;palm=nrm(np.cross(ax_,[1,0,.2]));fw=nrm((.75,.45,.35)) if kind=='drink' else nrm((.85,.15,.35));wr=g-fw*.62+np.array([-.10,-.32,-.10]);a,b=ik(sh,wr,l1,l2,(-.55,-1,-.05));P['uaR']=tuple(a);P['laR']=tuple(b);P['haR']=(tuple(fw),tuple(nrm((-.35,.1,.95))));P['curlR']=46;bt=(tip+T0_,ax_)
    S,I=boyscene(P,lid=lid,smile=smile,T=T0_*np.array([1,1,1]))
    if bt:bottle(S,*bt)
    return S,I
def mouth(I):
    v=I['V'];k=HEADV;return v[k][np.argmax((v[k]@I['RW']['head'][:,2])-6*np.abs(V0[k][:,1]-MY)-3*np.abs(V0[k][:,0]))]
HEADV=np.unique(FB[(V0[FB].mean(1)[:,1]>6.0)]);
fz=V0[HEADV];mid=np.abs(fz[:,0])<.06;o=np.argsort(-fz[mid][:,1])
print('profile',[(round(a,2),round(b,2)) for a,b in fz[mid][o][:,1:]if b>.6][::2][:40])
MY=float(sys.argv[2]) if len(sys.argv)>2 else 6.61
def shoot(kind,sc,c,w=300,h=520,aon=12,**k):
    """boy + his bottle, over an empty ground"""
    S,I=scene(kind,k.get('lid',0),k.get('smile',0));setdim(w,h);q=S.cast(R=RU,c=(c[0],-c[1],c[2]),w=w,h=h,aon=aon,aol=1.*sc,scale=sc);d=shadeK(q,sc,0,**k);kk=(q['part']==1)&(d['pid']==HOOD)&(q['A'][...,3]<.62)&(np.isin(np.round(q['A'][...,0]),(0,3))|(np.abs(q['P'][...,0])<1.3*sc));d['pid'][kk]=SHO;a=rgbk(d,0);k_=q['part']==BOT;v=light(q['N'],q['ao'],None,.45,.22,.56);L=q['A'][...,3];p=np.full(k_.shape,BOT);p[(L<.33)]=CAPB;p[(L>1.35)&(L<1.75)]=HCRM;im=color(p,np.clip(v,0,.99),PAL);a['im'][k_]=im[k_];a['m']|=k_;e=k_&edges(q['P'],q['m'],.12*sc);a['im'][e]=(16,8,20);return dict(im=a['im'],m=a['m'],L=np.where(k_,L,-1).astype(np.float16)),I
def ground(sc,c,w=300,h=520,aon=20):
    S=Scene();hall(S);bench(S);q=castU(S,sc,c,w,h,aon);pid,v=shadeR(q,sc);return color(pid,v,PAL)
CB=np.array([0,7.0,1.5]);SB=46.

def jug(sc,n=1):
    S=Scene();jugmesh(S);w,h=int(2.2*sc+8),int(2.5*sc+8);setdim(w,h);q=S.cast(R=RU,c=(.12,-1.0,0),w=w,h=h,aon=16,aol=2*sc,scale=sc);v=light(q['N'],q['ao'],None,.45,.20,.56);e=edges(q['P'],q['m'],.12*sc);o=(cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0)&~q['m']
    return dict(v=np.clip(v,0,.99).astype(np.float32),y=q['A'][...,1].astype(np.float32),x=q['A'][...,0].astype(np.float32),part=np.where(q['part']==JUG,1,np.where(q['part']==BRS,2,0)).astype(np.uint8),e=(e|o),base=tuple(float(a) for a in ((np.array([0,0,.0])-[.12,1.0,0])@RU.T*sc*[1,-1,1]+[w/2,h/2,0])[:2]))
if __name__=='__main__':
    w=sys.argv[1]
    if w=='t':
        g=ground(SB,CB,aon=8);r=[]
        for k in('rest','up','drink'):a,_=shoot(k,SB,CB,aon=6);b=g.copy();b[a['m']]=a['im'][a['m']];r.append(b)
        cv2.imwrite('w/t.png',cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0));tick('t')
    else:
        o=dict(bgW=ground(SCU,CU),bgB=ground(SB,CB));tick('bg')
        for n,sc,c in(('W',SCU,CU),('B',SB,CB)):
            for k in('rest','up','lift','drink'):
                for l in((0,1) if k in('rest','up') else (0,)):o[k+n+('b' if l else '')]=shoot(k,sc,c,lid=l)[0]
            o['jx'+n]=[tuple(pu((x,SHY,SHZ),sc,c)) for x in JC];o['hook'+n]=tuple(pu((3.25,14.4,-1.),sc,c));tick(n)
        o['jugW']=jug(SCU*JK);o['jugB']=jug(SB*JK);o['jugL']=jug(78.);H_=[]
        for i in range(28):
            S=Scene();a=i/28*360;helmet(S,rot(28,12,0)@rot(0,0,0)@axr([.25,0,1.],-a));s=150;setdim(s,s);q=S.cast(R=np.eye(3),c=(0,0,0),w=s,h=s,aon=14,aol=50,scale=48);p=np.where(q['part']<0,255,q['part']);v=light(q['N'],q['ao'],None,.2,.2,.56);shadeH(q,48,p,v);im=color(p,np.clip(v,0,.99),PAL);m=q['m'];ol=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[ol]=OUTC;H_.append(dict(im=im,m=m|ol,b=int(np.nonzero((m|ol).any(1))[0].max())))
        o['hel']=H_;tick('hel');pickle.dump(o,open('a/hall.pkl','wb'))
