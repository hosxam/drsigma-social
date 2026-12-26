from scene import *
import room as RM
t=time.time();o=[]
A=sys.argv[1:]
if 'k' in A:
    P=sit();d=snap_(P,CKN,CLN,open=.8);paintc(d);lightw(d,(.86,.86,.92),(.5,.4,.2),(.6,1.,.8));o.append(d['im'])
    P=sit(44);d=snap_(P,CKN,CLN,him('vio',HR2,P_['skin'],'olive','jean'),open=1.,beard=False);paintc(d,'plas');lightw(d,(.86,.86,.92),(.5,.4,.2),(.6,1.,.8));o.append(d['im']);print(time.time()-t)
if 'b' in A:
    P,a,u=blowP(.0);hd=solve(-1,P,a+u*.155+np.array([-.02,-.035,.02]),(.55,.45,-.5),(.5,.75,.4),(-60,0,20,-110,0,0,40),n=4)
    P.update(hd);M=tubeset(a,u)
    for n,m,p in zip(('x_a','x_b','x_c'),M,('shoe','blue','lamp')):add_(n,m,p,'cartilage')
    d=snap_(P,CBL,['x_a','x_b','x_c'],open=.8,k=1.,mouth=.0);o.append(d['im']);print(time.time()-t)
if 'w' in A:
    for P in(dict(RM.S1),dict(RM.SI)):
        d=sprite(ROOM+him(),deform=chest(P,0),aol=.1,aon=12,**RM.CW);paint(d,P,beard=True);d['im']=RM.light(d,'day');o.append(d['im'])
if 'f' in A:
    P=dict(shL=(0,0,4),shR=(0,0,-4),elL=(-14,0,0),elR=(-14,0,0),twL=60.,twR=60.);cm=dict(yaw=0,pitch=2,ext=2.05,cen=(0,-.0,0),w=300,h=520);d=snap_(P,cm,[],open=.8);o.append(d['im']);i=inside(P,cm);a=(d['im']*.3).astype(np.uint8);a[i['b'][1]]=i['b'][0][i['b'][1]];a[i['n'][1]]=i['n'][0][i['n'][1]];o.append(a)
print(time.time()-t)
cv2.imwrite(HERE+'tmp/t2.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.25,fy=1.25,interpolation=0))
