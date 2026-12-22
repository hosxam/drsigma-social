from cast import *
t0=time.time();o={}
def q8(d,cm):
    v=d['view'];sc='s_screen' if cm is SC else 'r_screen';p=[]
    pts=[(1.07,1.335,-.58),(1.07,1.335,.06),(1.07,.975,-.58),(1.07,.975,.06)] if cm is SC else [(MO[0],MO[3],WZ+.162),(MO[1],MO[3],WZ+.162),(MO[0],MO[2],WZ+.162),(MO[1],MO[2],WZ+.162)]
    q=(np.array(pts)-v['c'])@v['R'].T;d['scr']=np.stack([q[:,0]*v['s']+150,260-q[:,1]*v['s']],1);d.pop('pid');d.pop('names');d.pop('P',0);d.pop('m');return d
def pt(cm,P,x):
    R=O.nview(cm['yaw'],cm['pitch'],0);q=(poser(P)(np.array([x,x],float),'h_skinc')[0]-np.array(cm['cen']))@R.T;s=520/cm['ext'];return (q[0]*s+150,260-q[1]*s)
setbed(BA);N=6;PT={}
P=dict(SITP)
Pb=dict(P,neck=(12,0,0));tg=poser(Pb)(np.array([SP(.075),SP(.075)]),'h_syb')[0]+np.array((-.025,-.07,.02));B=hand_target(Pb,'R',tg)
o['sit']=[q8(shot(1,dict(P,neck=(16,2*math.sin(i*1.05),1.5*math.cos(i*1.05))) if 0 else dict(P,neck=(16,3*np.sin(i*1.05),0)),.5-.5*np.cos(i*1.05),mouth=[.1,.7,.3,.9,.2,.6][i],open=1.),FC) for i in range(N)]
bl=[]
for i in range(4):
    syr([.006,.010,.015,.020][i]);b=dict(B,neck=(12+[0,1.2,0,-1][i],0,0));bl.append(b)
    o.setdefault('blow',[]).append(q8(shot(1,b,.9,extra=SYR,brow=.8,open=.45),FC));o.setdefault('blowc',[]).append(q8(shot(1,b,.9,extra=SYR,brow=.9,open=[.5,.35,.5,.4][i],cm=CB),CB))
o['talk']=[q8(shot(1,dict(P,neck=(14,5*np.sin(i*1.05),2*np.cos(i*1.05))),.5-.5*np.cos(i*1.05),cm=CL1,mouth=[.1,.8,.3,1.,.2,.7][i],open=1.),CL1) for i in range(N)]
S=dict(SITP,waist=(52,0,-9),neck=(30,0,-26),shL=(6,0,-20),shR=(6,0,16),elL=(-14,0,0),elR=(-14,0,0))
sw=lambda i,n:dict(S,neck=(30+3*np.sin(i*2*np.pi/n),7*np.sin(i*2*np.pi/n+1),-26+5*np.sin(i*2*np.pi/n)))
o['slump']=[q8(shot(2,sw(i,N),.5-.5*np.cos(i*1.05),open=[.4,.45,.3,.2,.35,.4][i],mouth=.35),FC) for i in range(N)]
o['slumpc']=[q8(shot(2,sw(i,N),.5-.5*np.cos(i*1.05),open=[.45,.5,.35,.15,.35,.45][i],mouth=[.3,.4,.5,.4,.3,.2][i],cm=CL1),CL1) for i in range(N)]
o['sedc']=[q8(shot(2,sw(i*.4,N),.5*(i%2),open=[.25,.12,0,0][i],mouth=.25,cm=CL1),CL1) for i in range(4)]
o['sed']=[q8(shot(2,sw(0,N),.5-.5*np.cos(i*1.57),open=0,mouth=.25),FC) for i in range(4)]
J_=dict(S,waist=(64,0,-4),neck=(-22,0,-10),shL=(-8,0,-40),shR=(-8,0,38),elL=(-62,0,0),elR=(-62,0,0))
o['jolt']=[q8(shot(2,mix(S,J_,k),k*1.5,open=0,mouth=.5),FC) for k in(.35,1.,.6,.25)]
for n,cm,p in(('neckF',FC,S),('neckC',CL1,S)):PT[n]=pt(cm,p,(-.05,.60,.075))
PT['carC']=pt(CL1,S,(.045,.665,.035));PT['chC']=pt(CL1,P,(.01,.45,.12));PT['chF']=pt(FC,P,(.01,.45,.12))
print(time.time()-t0,PT)
# strain done: flat, legs up
FL_=dict(rroot=(-90,0,0),waist=(3,0,0),neck=(6,0,0),hipL=(-2,0,-3),hipR=(-2,0,3),shL=(4,0,-14),shR=(4,0,14),elL=(-12,0,0),elR=(-12,0,0));UP=dict(FL_,hipL=(-46,0,-3),hipR=(-46,0,3))
NP=dict(root=(.60,.02,.66),rroot=(0,-90,0),waist=(10,0,0),neck=(16,0,0),shL=(-20,0,-12),shR=(-20,0,12),elL=(-40,0,0),elR=(-40,0,0));v=SKN.vertices
def hold(Q):
    f=poser(Q);n=NP
    for sd,s in(('L',1),('R',-1)):
        k=(np.abs(v[:,1]+.70)<.02)&(v[:,0]*s>0);z=f(v[k],'h_skinc').mean(0);n=hand_target(n,'R' if sd=='L' else 'L',z+np.array([.05,-.05,0]))
    return n
n0=hold(FL_);n1=hold(UP);fr=[]
for i,k in enumerate((0,.3,.65,1.)):setbed(lp_(BA,3,k));fr.append(q8(duo(mix(mix(P,{},0),FL_,k),n0,cm=SC,open=.7),SC))
for k in(.25,.5,.75,1.):n=hold(mix(FL_,UP,k));fr.append(q8(duo(mix(FL_,UP,k),n,cm=SC,open=.7),SC))
for k in(.5,1.):fr.append(q8(duo(UP,n,k,cm=SC,open=.2),SC))
o['legs']=fr;o['PT']=PT;pickle.dump(o,open(A_+'men.pkl','wb'));print(time.time()-t0)
c=lambda L:np.concatenate([x['im'] for x in L],1)
r=[c(o['sit'][:2]+o['blow'][:1]+o['slump'][:1]+o['jolt'][:2]+o['sed'][:1]),c(o['blowc'][1:2]+o['talk'][1:2]+o['jolt'][2:4]+o['slumpc'][:2]+o['sedc'][2:3]),c([fr[i] for i in(0,1,3,4,5,7,9)])]
cv2.imwrite('/tmp/ts/m.png',np.concatenate(r,0)[...,::-1])
