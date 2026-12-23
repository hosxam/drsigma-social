from world import *
import world,time
t0=time.time()
def sv(n,o):pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));print(n,round(time.time()-t0),flush=True)
CLOW=dict(yaw=-9,pitch=3,ppm=92.,cen=(-.22,FL+2.22,-.4),w=300,h=520)
CMID=dict(yaw=-14,pitch=5,ppm=285.,cen=(-.20,FL+1.27,-.1),w=300,h=520)
CTWO=dict(yaw=-14,pitch=5,ppm=215.,cen=(.10,FL+1.28,0),w=300,h=520)
SZ=[1,1.09,1.18,1.28,1.38,1.49,1.6,1.72,1.85,2.0]
solid=lambda:add_('w_wall',BX(-6,8,FL-.5,8,ZW-.05,ZW),'wall')
UP=dict(shL=(-46,0,-24),elL=(-78,0,-20),twL=60,shR=(-52,0,20),elR=(-70,0,16),twR=60)
keep=lambda d:dict(im=d['im'],m=d['m'])
FRT=['l_fm','l_fb','l_rim','l_face','l_dL','l_dR']
def liftd(c,s,o,aon=10):
    d,m=liftonly(c,s,o,aon);ys,xs=np.nonzero(m);b=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));nm=np.array(d['names']+['']);p=nm[d['pid']];q=dict(im=d['im'][b],m=m[b],fr=(m&np.isin(p,FRT))[b],cab=(m&~np.isin(p,FRT))[b],x=int(xs.min()),y=int(ys.min()),s=s,o=o)
    q['dial']=[float(a) for a in pj(c,(LX,LIFT['dy'],ZW+.03))];q['dr']=LIFT['dr']*c['ppm'];q['mid']=[float(a) for a in pj(c,(LX,FL+LIFT['h']*.5,ZW))];return q
def b_bg():
    o={}
    for n,c in(('CL',CL),('MID',CMID),('TWO',CTWO)):lift(1.,0.);solid();skirt_(.46,.095) if 0 else skirt_(.40,.05);o[n]=paintw(sprw(ROOMW,c,16))['im']
    sv('bg',o);show_([o['CL'],o['MID'],o['TWO']][:1],'bg.png')
def b_lift():
    o={}
    for s in SZ:o[(s,0)]=liftd(CL,s,0.);o[(s,1)]=liftd(CL,s,1.)
    for q in(.2,.4,.6,.8):o[(1,q)]=liftd(CL,1.,q)
    sv('lift',o)
def b_liftm():
    o={}
    for q in(0,.35,.7,1.):o[('MID',q)]=liftd(CMID,1.,q);o[('TWO',q)]=liftd(CTWO,1.,q)
    for s in(1.12,1.25,1.4):o[('TWO',s,0)]=liftd(CTWO,s,0.)
    sv('liftm',o)
def b_low():
    o=[];P=stand(174,x=-.40,z=.75,neck=(-10,0,0));pr=person(P,CLOW)
    for s in(1.,1.2,1.42,1.66,1.92,2.2):d=room_(CLOW,s,.18 if s>1 else .10,12);o.append(dict(im=d['im'],dial=[float(a) for a in pj(CLOW,(LX,LIFT['dy'],ZW+.03))],dr=LIFT['dr']*92))
    ps=[person(stand(174,x=-.40,z=.75,neck=(-10-i,0,0),lean=-2-3*i),CLOW) for i in(0,1,2)]
    sv('low',dict(bg=o,man=ps));show_([comp(q['im'],ps[0]) for q in o[::2]],'low.png')
def b_hook():
    o={};X0,Z0=-.30,.42
    A=stand(174,x=X0,z=Z0);B=mix(stand(172,x=X0+.05,z=Z0+.10,lean=-16,neck=(-8,0,0),h=.775),{},0);B.update(UP);legs(B,B['root'][1],(.16,FL+AH),(-.24,FL+AH+.02))
    C_=dict(run(.08,132),**{});C_['root']=(X0+.16,C_['root'][1],Z0+.06)
    o['rec']=[person(mix(A,B,q),CL) for q in(0,.35,.7,1.)]+[person(mix(B,C_,q),CL) for q in(.4,.8)]
    o['run']=[person(dict(run(i/10,112),root=(0,run(i/10)['root'][1],0)),CL,w=260) for i in range(10)]
    o['climb']=[person(climb(i/8),CL,w=260) for i in range(0,33)]
    sv('hook',o);show_([q['im'] for q in o['rec']+o['run'][::3]+o['climb'][::8]],'hook.png')
def b_mid():
    o={};T=lambda a,le=0,nk=(4,0,0),**k:stand(a,x=.02,z=.38,lean=le,neck=nk,**k)
    F=dict(c=CMID,w=300,h=520,dy=.30)
    o['turn']=[person(T(lp_(176,18,ss_(i/8,0,1)),lp_(-10,3,i/8),(lp_(-6,10,i/8),lp_(0,-10,math.sin(math.pi*i/8)),0)),open=1.,brow=1.,mouth=.35,**F) for i in range(9)]
    o['fear']=[person(T(150,-6-1.5*math.cos(i*math.pi/2),(-6,46,0),arms=UP),open=1.25,brow=1.,mouth=.5+.2*math.cos(i*math.pi/2),k=.5+.5*math.cos(i*math.pi/2),**F) for i in range(4)]
    o['calm']=[person(T(18,3-2.5*(.5-.5*math.cos(i*math.pi/4)),(6-9*(.5-.5*math.cos(i*math.pi/4)),-4,2)),open=(1.,.7,.3,0.,0.,0.,.3,.7)[i],smile=.8,k=.5-.5*math.cos(i*math.pi/4),**F) for i in range(8)]
    sv('mid',o);show_([q['im'] for q in o['turn'][::2]+o['fear'][:1]+o['calm'][::3]],'mid.png')
def b_dad():
    o={};F=dict(c=CTWO,w=300,h=520,dy=.30)
    o['son']=[person(stand(34,x=-.22,z=.25,neck=(16+2*math.cos(i*math.pi/2),10,0)),open=.8,brow=.5,k=.5+.5*math.cos(i*math.pi/2),**F) for i in range(4)]
    HOLD=dict(shR=(-44,0,10),elR=(-34,20,-20),twR=20,shL=(4,0,-9),elL=(-16,0,0),twL=85)
    o['dad']=[person(dict(stand(-30,x=.46,z=.18,neck=(6+3*(i%2),(-4,2,-2,4)[i],0),arms=HOLD)),L=DAD,open=.85,mouth=0.,smile=(.9,.6,.8,.5)[i],k=.3,**F) for i in range(4)]
    sv('dad',o);show_([o['son'][0]['im'],o['dad'][0]['im'],o['dad'][2]['im']],'dad.png')
def b_expo():
    o={};br=lambda i,n=4:.5+.5*math.cos(2*math.pi*i/n)
    o['near']=[person(stand(158,x=-.34,z=.36,neck=(0,-6,0),lean=1-2*br(i)),CL,k=br(i)) for i in range(4)]
    o['brace']=[person(stand(158,x=-.34,z=.36,neck=(2,-10,0),lean=-7-2*br(i),arms=dict(shL=(-14,0,-12),elL=(-62,0,-6),twL=70,shR=(-14,0,12),elR=(-62,0,6),twR=70)),CL,k=br(i)) for i in range(4)]
    o['cab']=[person(stand(4,x=-.42,z=ZW-.62,neck=(4,3*(i-1),0),lean=1-2*br(i)),CL,k=br(i),open=1.) for i in range(4)]
    o['cabm']=[person(stand(2,x=-.42,z=ZW-.62,neck=(3-3*br(i),2,0),lean=1-2*br(i)),dict(CMID,ppm=285.),w=300,h=520,dy=.30,k=br(i),open=op,brow=b,mouth=m,smile=s) for i,(op,b,m,s) in enumerate(((1.1,1.,.4,0),(1.1,.8,.3,0),(1.,.2,.0,.2),(.8,0,0,.8)))]
    o['walk']=[person(dict(run(i/10,178,A=.17,h=.79,lean=2,fast=.35),root=(-.34,run(i/10,A=.17,h=.79)['root'][1],0)),CL) for i in range(10)]
    sv('expo',o);show_([o['near'][0]['im'],o['brace'][0]['im'],o['cab'][0]['im'],o['walk'][3]['im'],o['cabm'][0]['im'],o['cabm'][3]['im']],'expo.png') if 0 else None
if __name__=='__main__':
    for n in sys.argv[1:]:globals()['b_'+n]()
