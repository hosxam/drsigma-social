import sys;sys.path.insert(0,'/home/claude/px/vid/pushedair')
from bay import *
t0=time.time();q_='q' in sys.argv;AO=3 if q_ else 11;W_=[a for a in sys.argv[1:] if a!='q'];F=[]
b0=bagm(0.);MOP=lambda c:proj(c,MO[:1])[0,:2]
def go(n,L,ops=[(.8,.25)],df=None,**k):
    f,d=shoot(L,CMB[n],ops,AO,df=df);F.append(f[0]);print(n,round(time.time()-t0),flush=True);return f
if 'hook' in W_:
    o=[];SQ=((0,0),(.5,.2),(1,.5),(.5,.5),(0,.5),(.5,.7),(1,1),(.4,1))
    for q,R in (SQ[:1]+SQ[6:7] if q_ else SQ):o.append(go('hook',P+swell(him(LY,0),R)+bagm(q)[0],[(.85,0.)])[0])
    r=dict(F=o,bag=proj(CMB['hook'],np.array([b0[1]-b0[2]*.1,b0[1],b0[1]+b0[2]*.1]))[:,:2],sw=proj(CMB['hook'],poser(LY)(np.array([[-.085,.42,.16]]),'pyj'))[0,:2],k=SQ);q_ or save('hook',r)
if 'chest' in W_:
    o=[go('chest',P+swell(him(LY,0),.85,L),[(.7,.25),(.12,.25)]) for L in((0,1) if q_ else (0,.33,.66,1))];r=dict(F=o,ear=proj(CMB['chest'],poser(LY)(np.array([[.085,.43,.12],[-.085,.43,.15]]),'pyj'))[:,:2]);q_ or save('chest',r)
if 'tap' in W_:
    o=[go('tap',P+swell(him(LY,0),1.,L),[(.45,.3)])[0] for L in((0,) if q_ else (0,1))];r=dict(F=o,ear=proj(CMB['tap'],poser(LY)(np.array([[-.085,.43,.16]]),'pyj'))[:,:2]);q_ or save('tap',r)
if 'wide' in W_:
    D=dict(root=(.0,-.01,-1.42),rroot=(0,0,0),waist=(20,0,0),neck=(16,0,0),shL=(-36,0,-4),shR=(-36,0,4),elL=(-46,0,0),elR=(-46,0,0),twL=-60.,twR=60.);o=[]
    for L in((0,) if q_ else (0,.5,1)):o.append(go('wide',P+swell(him(LY,0),L*.3,L)+medic(D)+helmet_()+drainkit(),[(.8,.1)],df=dict(o=1.,g=0.))[0])
    r=dict(F=o,bott=proj(CMB['wide'],np.array([[-.62,FL+.12,-.22]]))[0,:2]);q_ or save('wide',r)
cv2.imwrite(TT_+'b.png',np.concatenate(F,1)[...,::-1])
