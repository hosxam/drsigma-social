from sp_poses import *
sn=lambda i,n:.5-.5*np.cos(2*np.pi*i/n)
B={}
def lie():
    o=[]
    for i in range(5):
        k=i/4;G2=duvet(-.36,k);O._C['b_duv']=[('b_duv',G2)];O._C['b_fold']=[('b_fold',foldf(-.36,k))];o.append(shoot(WIDE+DUV+MAN,LY,CW,k=k,open=0,modes=('night','day') if i==0 else ('night',)))
    return o
B['lie']=lie
B['act']=lambda:[shoot(WUD+MAN,p,CW,open=0 if i<3 else 1.,aon=12) for i,p in enumerate(seq([(0,S1),(.3,SIT_),(.62,CR),(1,ST)],np.linspace(0,1,8))+seq([(0,WU),(.42,KK),(.6,KK),(1,ST)],np.linspace(0,1,8)))]
UPA=dict(SIT_,shL=(-150,0,-26),shR=(-150,0,26),elL=(-30,0,0),elR=(-30,0,0),neck=(-14,0,0),waist=(50,0,0))
B['wake']=lambda:[shoot(WUD+MAN,p,CW,open=1.,modes=('day',),aon=12) for p in seq([(0,S1),(.4,SIT_),(.85,UPA),(1,dict(UPA,neck=(-18,0,6)))],np.linspace(0,1,8))]
def pov():
    o=[]
    for k in(0,.5,1):
        O._C['b_duvu']=[('b_duvu',duvet(-.95,k))];o.append(shoot(POVU+COAT,None,CP,modes=('night','lamp')))
    return o
B['pov']=pov
def shadow():
    o=[]
    for i in range(6):
        P=dict(root=(-.56,.28,1.66),rroot=(0,186,0),neck=(8,0,-9+3*i),shL=(0,0,-6-2*sn(i,6)),shR=(0,0,6+2*sn(i,6)),waist=(4,0,-1+.4*i))
        f=poser(dict(P,root=(0,0,0)));T=np.array(P['root']);d=sprite([(a,b,'coat' and PL['dark'],'x') for a,b,_,_ in MAN],deform=lambda v,n:f(v,n)*np.array([1.18,1.17,1.1])+T,aon=2,**CP);v=d['view'];z=((d['P']-v['c'])@v['R'].T)[...,2].astype(np.float32);z[~d['m']]=-99;o.append(dict(m=d['m'],z=z))
    return o
B['shadow']=shadow
KEEP=lambda d:{k:d[k] for k in('im','m','view')}
GP=dict(LY,neck=(4,0,0),shL=(2,0,-10),shR=(2,0,10))
STEM='medulla|pons|inferior_olive|midbrain_tegmentum|cerebral_peduncle|hindbrain|colliculus'
def top():
    f=poser(GP);o={};HD=lambda v,n:f(v,'h_hair');sk=[m for m in MAN if m[0]!='h_brow']
    o['bed']=shoot(B1+BED_,None,CT,aon=14);o['skin']=KEEP(sprite(sk,deform=f,aon=14,**CT));o['brain']=KEEP(sprite([('brain','.','brain','brain')],deform=HD,aol=.012,aon=16,**CT));o['stem']=KEEP(sprite([('brain',STEM,'nerve','smooth')],deform=HD,aol=.02,aon=10,**CT));o['cord']=KEEP(sprite([('cord','.','nerve','smooth')],deform=lambda v,n:f(v,'x'),aol=.02,aon=8,**CT))
    def sw(k):
        def g(v,n):
            v=v.copy();w=np.clip((.60-v[:,1])/.18,0,1);v[:,1]-=.022*k*w;v[:,0]*=1+.07*k*w;return f(v,'x')
        return g
    o['lung']=[KEEP(sprite([('lung','.','lung','lung')],deform=sw(k),aon=12,**CT)) for k in np.linspace(0,1,6)]
    pts={'cord':[(0,.80,0),(0,.70,-.03),(0,.55,-.05),(0,.35,-.05),(0,.13,-.04)]}
    for s,a in((1,'L'),(-1,'R')):
        pts['arm'+a]=[(0,.665,-.03),(.07*s,.66,0),(.185*s,.565,0),(.295*s,.31,0),(.355*s,.09,0),(.39*s,-.04,0)];pts['leg'+a]=[(0,.14,-.04),(.05*s,.05,0),(.105*s,-.06,0),(.14*s,-.415,0),(.165*s,-.76,0),(.175*s,-.87,.03)]
        pts['phr'+a]=[(0,.70,-.03),(.035*s,.62,0),(.05*s,.50,.0),(.075*s,.395,0)];pts['eye'+a]=[(0,.80,0),(.022*s,.825,.03),(.0365*s,.8085,.08)]
    V=nview(0,90);o['pt']={k:np.array([(lambda q:(q[0]*245+150,260-q[1]*245))((f(np.array([p],float),'x' if k[:3]!='eye' else 'h_hair')[0]-np.array(CT['cen']))@V.T) for p in v]) for k,v in pts.items()}
    return o
B['top']=top
GH=dict(cen=(0,.735,.020),ext=.56,w=300,h=520,yaw=90,pitch=0,aol=.03,aon=18)
def side():
    o={};O._C['h_sk0']=[('h_sk0',shell(lambda c:c[:,1]>.2,0.))];o['skin']=KEEP(sprite([('h_sk0','.','skin','skin'),('h_hair','.',HR,'skin')],**GH));o['brain']=KEEP(sprite([('brain','.','brain','brain')],**dict(GH,aol=.012)));o['stem']=KEEP(sprite([('brain',STEM,'nerve','smooth')],**dict(GH,aol=.02)));o['cord']=KEEP(sprite([('cord','.','nerve','smooth')],**GH))
    c=dict(cen=(0,.742,.012),ext=.235,w=300,h=520,yaw=90,pitch=0,aon=22,aol=.014,edge=.002);d=sprite([('brain','^(?!.*('+STEM+')).*$','brain','brain'),('brain',STEM,'nerve','smooth'),('cord','.','nerve','smooth')],**c);nm=np.array(d['names']+['']);p=nm[d['pid']];o['close']=dict(KEEP(d),st=np.array([bool(re.search(STEM,x)) or 'cord' in x for x in p.ravel()]).reshape(p.shape)&d['m'])
    return o
B['side']=side
if __name__=='__main__':
    for k in(sys.argv[1:] or B):sv(k,B[k]())
