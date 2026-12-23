from dad import *
HK=camera(-24,5,330,(-.42,.60,-.8));K=kitch();P=dict(ST,root=(-.66,FL0+.87,-.58),rroot=(0,66,0));P1=ik(P,'L',(-.36,.0,-.98),(.75,-.1,-.6),(0,-1,0))
def glass(c,tilt=0):
    m=lathe([(.001,0),(.026,0),(.024,.03),(.031,.085),(.029,.085),(.022,.032),(.001,.012)],20);t=lathe([(.001,.012),(.0215,.03),(.0265,.066),(.001,.066)],20);R0=rot(0,0,-tilt);T=lambda a:trimesh.Trimesh(np.asarray(a.vertices)@R0.T+np.array(c),a.faces,process=False);return [(T(m),None,PC['oran'],'gloss','glass'),(T(t),None,PC['red'],'gloss','tea')]
FW=np.array([math.sin(math.radians(66)),0,math.cos(math.radians(66))])   # where he faces
SD=np.array([FW[2],0,-FW[0]])                                            # his left
rt=np.array(P['root'])
def at(f,l,y):q=rt+FW*f+SD*l;return (q[0],y,q[2])
HF=reach(dict(DD,**dict(P,neck=(-8,0,0),waist=(3,0,0))),(0.0,.862,.105),'L',across=(FW[0]*.2-SD[0]*.9,.35,FW[2]*.2-SD[2]*.9))
TK=ik(dict(P,neck=(-8,0,0)),'R',at(.26,-.05,.60),tuple(FW*.55+SD*.5+np.array([0,.55,0])));TL=ik(P,'R',at(.36,-.10,.28),tuple(FW*.8+SD*.5))
KY=ik(dict(P,neck=(8,0,0)),'R',at(.36,-.06,.50),tuple(FW*.8+SD*.3+np.array([0,.3,0])))
SH=ik(ik(dict(P,neck=(2,-22,10)),'R',at(.22,-.34,.22),tuple(FW*.6-SD*.7),(0,1,0)),'L',at(.22,.30,.22),tuple(FW*.6+SD*.6),(0,1,0))
hp=lambda q,s='R':hpt(dict(DD,**q),s)
L=[(18,P1,dict(),[]),(48,P1,dict(),[]),(74,dict(P1,neck=(5,0,0)),dict(brow=.8),[]),(76,dict(P1,neck=(-14,0,0),waist=(2,0,0)),dict(o=0.,brow=-1.),[]),(48,dict(mix(P1,HF,.5),neck=(-18,0,0),waist=(0,0,0)),dict(o=0.,brow=-1.,mouth=.3),[]),
 (30,HF,dict(o=0.,brow=-1.,mouth=.15),[]),(26,dict(HF,neck=(-2,-12,0)),dict(o=.6,brow=-.4),[]),(24,SH,dict(o=1.,brow=.8),[]),
 (0,TL,dict(o=1.,brow=.3),glass(hp(TL)+np.array([0,-.01,0]))),(0,TK,dict(o=0.,brow=.4),glass(hp(TK)+np.array([0,.0,0]),30)),
 (22,KY,dict(o=.8,brow=.7),keys_(hp(KY)+np.array([0,-.02,0]))),(22,dict(KY,neck=(-4,-16,0)),dict(o=1.,brow=.9),keys_(hp(KY)+np.array([0,-.02,0]))),(48,dict(KY,neck=(-6,-10,0)),dict(o=1.,brow=.9),keys_(hp(KY)+np.array([0,-.02,0])))]
if __name__=='__main__':
    sel=[int(a) for a in sys.argv[1:]] or range(len(L));f=A_+'hook.pkl';O_=pickle.load(open(f,'rb')) if os.path.exists(f) else {}
    for i in sel:
        a,p,fc,ex=L[i];OFF=np.array([.055,0,-.015]);p=dict(p,root=tuple(np.array(p['root'],float)+OFF));ex=[(trimesh.Trimesh(np.asarray(m.vertices)+OFF,m.faces,process=False),r_,p_,s_,n_) for m,r_,p_,s_,n_ in ex];o=shotk(K+cdoor(a)+dad(p)+ex,HK,w=400,aon=9,faces=[('skin',fc)]);d=np.array([[0,.86,.11]]);fp=poser(dict(DD,**p))(d,'f_skin')[0];o['fore']=tuple(proj(HK,np.array([fp]),400,520)[0,:2]);kk=proj(HK,np.array([hp(p)]),400,520)[0,:2];o['hand']=tuple(kk);O_[i]=o;print(i,round(time.time()-t0,1),o['fore'],flush=True)
    dump('hook',O_);showim([O_[i] for i in sel],'t/hk.png',.75 if len(sel)>4 else 1.4)
