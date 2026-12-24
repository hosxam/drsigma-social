from bset import *
CD=camera(-6,22,345,(-.03,.36,0));PH=(-.235,DY,.10);FO=(.02,DY,.24)
base_=room()+lamp(LAMP)+mug((.36,DY,.22))
def nurse_(P,mouth=0.,**k):r,P=W('N',P);return hj([q for q in r if not q[4].startswith('shoe')]),P
NP=base('N',root=(.0,.0,-.36),neck=(12,-6,0),waist=(4,0,0),shL=(2,0,-12),elL=(-24,0,0),shR=(2,0,12),elR=(-14,0,0))
_,cr=phone(PH);print('cradle',cr)
rel=lambda p:tuple((np.array(p)-np.array(NP['root'])))
N0=hands_(NP,L=(rel((.20,DY+.03,-.16)),(-.2,-.1,1.),(0,-1,0)))
N1=hands_(N0,R=(rel(cr+np.array([0,.045,0])),(.1,-.25,1.),(0,-1,.0)))
NM_=hands_(N0,R=((-.20,.40,.34),(.45,.75,.45),(.5,.3,-.8)))
N2=hands_(N0,R=((-.135,.690,.085),(.15,.95,-.05),(.90,.0,.3)))
f1={}
def lerpP(A,B,k):return {q:(tuple(np.array(A[q],float)*(1-k)+np.array(B[q],float)*k) if np.ndim(A[q]) else float(A[q])*(1-k)+float(B[q])*k) for q in A}
def cord(end,sag=.0):a=np.array([PH[0]-.13,DY+.03,PH[2]+.02]);e=np.array(end);return (coil([a,a+[-.09,-.04,.12],(a+e)/2+[-.10,-.12-sag,.16],e+[-.03,-.10,.05],e],.0125,.0045,30),None,G_['crim'],'gloss','cord')
def still(ang,dh=(0,0,0),rh=(0,0,0),P=N0,face={}):
    ph,c=phone(PH,dh=dh,rh=rh);n,_=nurse_(P);return shot(base_+ph+folder(ang,FO,-8)+[cord(c+np.array([-.14,-.02,.0])+np.array(dh))]+n,CD,(('fskinN',dict(dict(brow=-.1),**face)),))
if __name__=='__main__':
    if T:
        o=[still(35,(0,.03,0),(0,0,6)),still(0)]
    else:o=[]
    def lift(k,m=0.,gz=0.,ang=0):
        P=lerpP(N1,NM_,k*2) if k<.5 else lerpP(NM_,N2,k*2-1);n,Q_=nurse_(dict(P,neck=(12-8*k,-6,-5*k)));g=hpt(Q_,'R');s=1.4;c=g*(1-k)+0
        A0=cr;A1=np.array(g)+np.array([.030,.005,.012]);off0=cr-hpt(N1,'R');p=g+off0*(1-k)+np.array([.044,-.035,.030])*k
        R0=rot(0,0,0);from scipy.spatial.transform import Rotation as Ro,Slerp
        R1=np.stack([np.array([-.22,.93,-.32]),np.array([-.95,-.25,-.1]),np.array([0,0,1.])],1);u,_,v=np.linalg.svd(R1);R1=u@v
        if np.linalg.det(R1)<0:R1[:,2]*=-1
        R=Slerp([0,1],Ro.from_matrix(np.stack([R0,R1])))(k).as_matrix();h=mv(hset(1.4*(1-k)+1.12*k),R,p);e=p+R@np.array([-.13,-.02,0]);ph,_=phone(PH,hs=False)
        return shot(base_+ph+[(h,None,G_['crim'],'gloss','hs'),cord(e,.10*k)]+folder(ang,FO,-8)+n,CD,(('fskinN',dict(brow=-.25,mouth=m,gaze=gz)),))
    if T:o+=[lift(0),lift(.5),lift(1.)];pic('desk',[q['im'] for q in o],1.3);sys.exit()
    D={};D['cov']=[still(a,(0,.022*(i%2),0),(0,0,(5,-4,5,-4,4)[i])) for i,a in enumerate((46,30,14,5,0))];D['ring']=[still(0,(0,.024,0),(0,0,5)),still(0,(0,.016,0),(0,0,-6))];D['rest']=still(0);D['restc']=[still(a,(0,.02*(i%2),0),(0,0,4*(i%2))) for i,a in enumerate((9,22))];print(time.time()-t0,flush=True)
    D['lift']=[lift(k) for k in(0,.2,.42,.64,.84,1.)];D['talk']=[lift(1.,m,g) for m,g in((.45,0),(0,-.004))]
    q=D['rest'];D['pt']={k:proj(CD,np.array([p]))[0,:2] for k,p in dict(phone=cr,lock=np.array(FO)+[.20,.05,.01],face=(0,.74,-.25)).items()}
    for k,v in D.items():
        if k=='pt':continue
        D[k]=[slim(x) for x in v] if isinstance(v,list) else slim(v,'name')
    save('desk',D);pic('desk',[D['cov'][0]['im'],D['rest']['im'],D['lift'][2]['im'],D['talk'][0]['im']],1.3)
