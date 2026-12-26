import sys;sys.path.insert(0,'/home/claude/px/vid/pushedair')
from ch import *
t0=time.time();sv=lambda n,o:(pickle.dump(o,open(A_+n+'.pkl','wb'),4),print(n,round(time.time()-t0),flush=True))
w=sys.argv[1:]
KS=lambda j:(min(.95,.95*(j/8)),(j/8)**1.25)
QC=dict(w=300,h=520,ext=.50,cen=(-.004,.495,0),yaw=18,pitch=5,aon=8)
if 'Q' in w:
    o={'back':[],'front':[],'rl':[],'ll':[],'dia':[],'air':[],'ijv':[],'ht':[]}
    for b in(0,.5,1.):l=layers(QC,0,0,b,0,only=('back','front'));o['back'].append(l['back']);o['front'].append(l['front'])
    for j in range(9):
        k,s=KS(j);A,B=layers(QC,k,s,0,s,only=('rl','ll','dia','air','ijv')),layers(QC,k,s,1.,s,only=('rl','ll'))
        for n in('rl','ll'):o[n].append((A[n],B[n]))
        for n in('dia','air','ijv'):o[n].append(A[n])
        o['ht'].append([layers(QC,k,s,0,s,ph=i/6,only=('ht',))['ht'] for i in range(6)]);print(j,round(time.time()-t0),flush=True)
    H0=LV[cKDTree(LV).query(np.array([[-.092,.505,.045]]))[1]];o['hole']=[pr(QC,shift(rlung(H0,KS(j)[0],.3),KS(j)[1]*.55,'air'))[0] for j in range(9)]
    tr=np.array([[0,.690,.030],[0,.66,.026],[0,.63,.018],[0,.60,.008],[0,.575,-.002],[-.012,.552,-.006],[-.032,.530,-.008],[-.050,.518,.004]]);o['tr']=[pr(QC,shift(tr,KS(j)[1],'air')) for j in range(9)]
    o['mal']={i:pr(QC,cage(np.array([1.62]),y,.012)[0]*np.array([-1,1,1])) for i,y in((4,.500),(5,.476),(6,.452))};sv('Q',o)
if 'Z' in w:
    C=dict(w=300,h=520,ext=.235,cen=(.004,.500,.02),yaw=14,pitch=-4,aon=7);s=.6;o=layers(C,.85,s,0,s,only=('back','rl','ll','air','dia'));o['ht']=[[layers(C,1,s,0,q,ph=i/6,pin=p,only=('ht',))['ht'] for i in range(6)] for q,p in((.05,.0),(.2,.45),(.4,.9),(.75,1.),(1.,1.))]
    V=hrt.V0;v=V[np.unique(hrt.F0[hrt.M0==4])]
    pa=lambda f,ys:pr(C,shift(np.array([v[f(v)][np.abs(v[f(v)][:,1]-y)<.006].mean(0) for y in ys]),s,'heart'))
    o['svc']=pa(lambda v:(v[:,0]<-.008)&(v[:,0]>-.042),np.linspace(.572,.505,8));o['ivc']=pa(lambda v:v[:,0]<-.002,np.linspace(.385,.452,8));sv('Z',o)
if 'M' in w:
    C=dict(w=300,h=260,ext=.40,cen=(0,.505,0),yaw=0,pitch=0,aon=7);o=[]
    for i in range(6):
        b=i/5*2.4;l=layers(C,0,0,b,0,ph=.2);o.append(l);print('M',i,flush=True)
    sv('M',dict(F=o,tr=pr(C,np.array([[0,.69,.03],[0,.63,.018],[0,.575,0]]))))
if 'V' in w:
    C=dict(w=300,h=520,ext=.40,cen=(-.05,.478,-.005),yaw=66,pitch=4,aon=8);o={}
    for n,k,s in(('bad',.95,1.),('ok',.2,.1)):o[n]=layers(C,k,s,0,s,only=('back','front','rl','dia'))
    R={i:ribc(i) for i in range(3,9)};o['rib']={i:pr(C,R[i][0][(R[i][1]>.9)&(R[i][1]<2.5)]) for i in R};o['mal']={i:pr(C,R[i][0][np.argmin(np.abs(R[i][1]-1.55))]) for i in R};sv('V',o)
