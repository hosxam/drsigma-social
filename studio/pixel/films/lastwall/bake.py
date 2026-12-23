from body import *
import time
z3=np.zeros(3)
def L(a,b,k):return {i:np.array(a.get(i,z3),float)*(1-k)+np.array(b.get(i,z3),float)*k for i in set(a)|set(b)}
osc=lambda a,b,n:[L(a,b,.5-.5*np.cos(2*np.pi*i/n)) for i in range(n)]
ST=dict(shL=(4,0,-13),shR=(4,0,13),elL=(-14,0,0),elR=(-14,0,0),neck=(4,0,0))
WK=dict(waist=(10,0,0),neck=(16,0,0),shL=(-38,0,-6),shR=(-38,0,6),elL=(-34,0,0),elR=(-34,0,0),knL=(6,0,0),knR=(4,0,0),hipL=(-4,0,0))
WK2=dict(WK,waist=(13,0,1),neck=(19,0,2),shL=(-34,0,-6),shR=(-34,0,6))
DZ=dict(rroot=(0,0,-3),waist=(6,0,-6),neck=(20,0,-14),shL=(-26,0,-16),shR=(-6,0,22),elL=(-20,0,0),elR=(-24,0,0),knL=(16,0,0),knR=(6,0,0),hipL=(-10,0,0),hipR=(2,0,0))
DZ2=dict(rroot=(0,0,4),waist=(14,0,7),neck=(28,0,10),shL=(-18,0,-26),shR=(-20,0,12),elL=(-30,0,0),elR=(-14,0,0),knL=(8,0,0),knR=(18,0,0),hipL=(-4,0,0),hipR=(-10,0,0))
full=dict(cen=(0,.018,.04),ext=1.9,w=300,h=420,pitch=4,aol=.1,aon=16)
def S(La,P,ground=1,mk=None,**k):
    P=dict(P)
    if ground:
        r=np.array(P.get('root',z3),float);f=poser(P);lo=f(np.asarray(O._C['h_boot'][0][1].vertices,float),'h_boot')[:,1].min();r[1]-=lo+.915;P['root']=r
    d=fin(sprite(La,deform=poser(P,mk),**k),P);f=poser(P);v=SKN.vertices;o=[]
    for s in(1,-1):
        q=v[(v[:,0]*s>.30)&(v[:,1]<.0)&(v[:,1]>-.10)&(np.abs(v[:,0])>armb(v[:,1]))];o.append(d['pix'](f(np.asarray(q),'h_glov')).__class__ and tuple(float(x.mean()) for x in d['pix'](f(np.asarray(q),'h_glov'))))
    d['hand']=o;d['face']=tuple(float(x) for x in d['pix'](f(np.array([[0,.74,.10]]),'h_hair')[0]));d['chest']=tuple(float(x) for x in d['pix'](f(np.array([[0,.42,.03]]),'h_shirt')[0]));return d
G=man();MT=man(cov=BLUE,beard=None,sk=P_['skin'],vest=None);BS=man(cov=WHIT,tr=GREY,beard=None,gear_=None,glove=None,sk=P_['skin'],hair=GREY,vest=NAVY)
LUNG=[('lung','.','lung','lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')]
def neckmask(v,n):   # pulled down, hanging on the chest
    c=np.array([0,.735,.08]);return (v-c)@rot(-30).T+c+np.array([0,-.155,.012])
hd=dict(ground=0,cen=(0,.755,.015),ext=.36,w=300,h=520,aol=.03,aon=16,pitch=0)
B={}
B['work']=lambda:[S(G,p,yaw=64,**full) for p in osc(WK,WK2,8)]
B['lung_w']=lambda:[sprite(LUNG,yaw=64,deform=poser(dict(WK,root=(0,ROOT(WK),0))),**dict(full,aol=.03))]
B['dizzy']=lambda:[S(G,p,yaw=54,**full) for p in osc(DZ,DZ2,12)]
B['stand']=lambda:[S(G,p,yaw=44,**full) for p in osc(ST,dict(ST,waist=(2,0,0),neck=(0,0,0),shL=(2,0,-15),shR=(2,0,15)),8)]
B['mate']=lambda:[S(MT,p,yaw=-46,**full) for p in osc(ST,dict(ST,waist=(5,0,0),neck=(12,0,3)),6)]
B['mated']=lambda:[S(MT,p,yaw=-46,**full) for p in osc(DZ,DZ2,12)]
BP=dict(ST,shR=(-30,0,4),elR=(-74,0,0),neck=(2,0,0));B['boss']=lambda:[S(BS,p,yaw=-40,**full) for p in osc(BP,dict(BP,shR=(-34,0,4),elR=(-72,0,0),neck=(8,0,3)),6)]
B['head']=lambda:[S(G,dict(neck=(6+3*np.cos(2*np.pi*i/8),0,6*np.sin(2*np.pi*i/8))),yaw=34,**hd) for i in range(8)]
B['front']=lambda:[S(G,{},yaw=0,**dict(hd,ext=.40,cen=(0,.745,.015)))]
B['edge']=lambda:[S(man(gear_='g'),{},yaw=58,**dict(hd,cen=(.03,.745,.05),ext=.30))]
B['fresh']=lambda:[S(man(strap=False),p,mk=neckmask,yaw=30,**dict(hd,cen=(0,.56,.02),ext=.88,aol=.05)) for p in osc(dict(ST,neck=(-2,0,0)),dict(ST,neck=(-13,0,0),waist=(-3,0,0)),8)]
gh=dict(cen=(0,.60,.03),ext=.86,w=300,h=520,yaw=0,pitch=0)
B['ghost']=lambda:[S(G,{},ground=0,aol=.05,aon=16,**gh),sprite(LUNG+[('larynx','.','cart','cartilage')],aol=.03,**gh)]
B['mask']=lambda:[sprite([q for q in gearL() if 'strap' not in q[0]],cen=(0,.735,.06),ext=.17,yaw=25,pitch=0,w=150,h=130,aol=.02)]
def ROOT(P):f=poser(P);return -(f(np.asarray(O._C['h_boot'][0][1].vertices,float),'h_boot')[:,1].min()+.915)
if __name__=='__main__':
    al=[]
    for k in(sys.argv[1:] or B):
        t=time.time();d=B[k]();al+=[d[0],d[len(d)//2]] if len(d)>3 else d;d=[{a:b for a,b in x.items() if a in('im','m','view','hand','face','chest')} for x in d]
        pickle.dump(d,open(HERE+f'a_{k}.pkl','wb'));print(k,len(d),round(time.time()-t,1),{a:d[0].get(a) for a in('hand','face','chest')},flush=True)
    show(al,HERE+'t3.png',k=1)
