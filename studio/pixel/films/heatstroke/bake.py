from body import *
import time
def L(a,b,k):
    ks=set(a)|set(b);z=np.zeros(3);return {i:np.array(a.get(i,z),float)*(1-k)+np.array(b.get(i,z),float)*k for i in ks}
def seq(kf,ts):
    o=[]
    for t in ts:
        for (a,p),(b,q) in zip(kf,kf[1:]):
            if t<=b:k=(t-a)/(b-a);o.append(L(p,q,k*k*(3-2*k)));break
        else:o.append(kf[-1][1])
    return o
ST=dict(shL=(4,0,-13),shR=(4,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(6,0,0))
SW=dict(rroot=(0,0,-3),waist=(8,0,-5),neck=(22,0,-8),shL=(-10,0,-8),shR=(-4,0,18),elL=(-18,0,0),elR=(-10,0,0),hipL=(-8,0,0),hipR=(-4,0,0),knL=(14,0,0),knR=(8,0,0),root=(0,-.008,0))
BU=dict(root=(0,-.20,.02),rroot=(0,0,-2),waist=(24,0,-4),neck=(4,0,-6),hipL=(-44,0,0),hipR=(-36,0,0),knL=(86,0,0),knR=(78,0,0),anL=(-20,0,0),anR=(-20,0,0),shL=(-38,0,16),shR=(-30,0,-14),elL=(-50,0,0),elR=(-40,0,0))
KD=dict(root=(0,-.445,.03),waist=(34,0,-2),neck=(26,0,0),hipL=(0,0,0),hipR=(0,0,0),knL=(88,0,0),knR=(88,0,0),anL=(50,0,0),anR=(50,0,0),shL=(-46,0,-6),shR=(-40,0,8),elL=(-24,0,0),elR=(-24,0,0))
KN=dict(root=(0,-.43,0),waist=(16,0,3),neck=(24,0,5),knL=(88,0,0),knR=(88,0,0),anL=(50,0,0),anR=(50,0,0),shL=(-14,0,-12),shR=(-14,0,12),elL=(-22,0,0),elR=(-22,0,0))
KN2=L(KN,dict(KN,waist=(20,0,-3),neck=(29,0,-5)),1)
SIT=dict(root=(0,-.73,0),waist=(-2,0,2),neck=(14,0,0),hipL=(-108,0,-6),hipR=(-100,0,6),knL=(82,0,0),knR=(70,0,0),anL=(-6,0,0),anR=(-4,0,0),shL=(26,0,-4),shR=(26,0,4),elL=(-6,0,0),elR=(-6,0,0))
SIT2=dict(SIT,waist=(1,0,-1),neck=(20,0,-4))
full=dict(ground=1,cen=(0,.018,.04),ext=1.9,w=300,h=420,pitch=4,aol=.1,aon=20)
_sp=sprite
def sprite(L_,**k):
    P=k.pop('pose',None)
    if P is None:return _sp(L_,**k)
    if k.pop('ground',0):
        P=dict(P);r=np.array(P.get('root',(0,0,0)),float);f=poser(P);lo=min(f(np.asarray(O._C[n][0][1].vertices,float),n)[:,1].min() for n in('h_boot','h_trou'));r[1]-=lo+.915;P['root']=r
    return face(_sp(L_,deform=poser(P),**k),P)
B={}
B['fall']=lambda:[sprite(CLOTH,yaw=48,pose=p,**full) for p in seq([(0,ST),(.3,SW),(.62,BU),(.85,KD),(1.15,KN)],np.linspace(0,1.15,22))]
B['kneel']=lambda:[sprite(CLOTH,yaw=48,pose=L(KN,KN2,.5-.5*np.cos(2*np.pi*i/10)),**full) for i in range(10)]
B['kneelb']=lambda:[sprite(BARE,yaw=48,pose=L(KN,KN2,.5-.5*np.cos(2*np.pi*i/10)),**full) for i in range(10)]
B['stand']=lambda:[sprite(CLOTH,yaw=48,pose=L(ST,SW,.35-.35*np.cos(2*np.pi*i/10)),**full) for i in range(10)]
B['sit']=lambda:[sprite(BARE,yaw=62,pose=L(SIT,SIT2,.5-.5*np.cos(2*np.pi*i/8)),**dict(full,ground=0,cen=(0,-.47,.12),ext=1.4,w=280,h=336)) for i in range(8)]
B['headh']=lambda:[sprite(CLOTH,yaw=26,pitch=0,cen=(0,.72,.0),ext=.50,w=300,h=520,aol=.03,aon=20,pose=dict(ST,neck=(8+5*np.cos(2*np.pi*i/8),0,7*np.sin(2*np.pi*i/8)))) for i in range(8)]
B['face']=lambda:[sprite(BARE,yaw=24,pitch=0,cen=(0,.755,.0),ext=.42,w=300,h=520,aol=.03,aon=20,pose={})]
B['tubm']=lambda:[sprite(BARE,yaw=20,pitch=6,cen=(0,.70,.0),ext=.52,w=270,h=300,aol=.03,aon=20,pose=dict(shL=(0,0,-10),shR=(0,0,10),neck=(4+3*np.cos(2*np.pi*i/8),0,4*np.sin(2*np.pi*i/8)))) for i in range(8)]
gh=dict(cen=(.0,.754,.0375),ext=.46,w=300,h=520,yaw=90,pitch=0,aol=.03)
B['ghost']=lambda:[sprite([('h_skinb','.',SK,'skin')],**gh)]
B['brain']=lambda:[sprite([('brain','.','brain','brain')],**dict(gh,aol=.012)),sprite([('brain','.','dead','brain')],**dict(gh,aol=.012))]
lv=dict(cen=(-.035,.315,.03),ext=.36,w=300,h=520,yaw=-6,aol=.05)
B['liver']=lambda:[sprite([('liver','lobe|seg',p,'lobe')],**lv) for p in('liver','dead')]
B['helm']=lambda:[sprite([('h_helm','.',YELW,'cartilage')],cen=(0,.88,0),ext=.5,yaw=48,w=110,h=110)]
B['vest']=lambda:[sprite([('h_vest','.',VEST,'bone'),('h_strip','.',SILV,'x')],cen=(0,.35,0),ext=.75,yaw=48,w=166,h=166)]
B['ghosth']=lambda:[sprite([('h_helm','.',YELW,'cartilage')],**gh)]
if __name__=='__main__':
    import os
    for k in(sys.argv[1:] or B):
        t=time.time();d=B[k]();d=[{a:b for a,b in x.items() if a in('im','m','view')} for x in d]
        pickle.dump(d,open(HERE+f'a_{k}.pkl','wb'));print(k,len(d),round(time.time()-t,1),flush=True)
