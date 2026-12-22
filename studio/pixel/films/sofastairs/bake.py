from world import *
import world
def sv(n,o):pickle.dump(o,open(HERE+f'a/{n}.pkl','wb'));print(n,len(o),round(time.time()-t0),flush=True);cv2.imwrite(HERE+f'tmp/b_{n}.png',np.concatenate([d['im'] for d in o[::max(1,len(o)//7)]],1)[...,::-1])
t0=time.time();R_=ROOMW+STA
PAIN=dict(open=.45,mouth=.35,brow=1.)
def b_climb():stairs(-11,12,True);return [shot(climb(2*i/20),cstair(2*i/20),STL,open=.8) for i in range(20)]
def hurtP(q):
    """0 foot in the air .. 1 doubled over, hand on the breastbone"""
    p=lp_(1.35,2.06,ss_(q,0,.34));P=climb(p);a=ss_(q,.30,.72);b=ss_(q,.36,1.)
    P=mix(P,dict(P,**KLA),a);P['waist']=np.array([lp_(P['waist'][0],33,b),0,0]);P['neck']=np.array([lp_(-6,16,b),0,0]);return P
def b_hurt():
    stairs(-11,12,True);o=[]
    for i in range(16):q=i/15;o.append(shot(hurtP(q),cstair(1.75),STL,open=lp_(.9,.3,ss_(q,.3,.5)),mouth=.7*ss_(q,.3,.5),brow=ss_(q,.3,.5)))
    for i in range(6):a=2*np.pi*i/6;P=hurtP(1);P['waist']=P['waist']+np.array([2.6*np.cos(a)-2.6,0,0]);o.append(shot(P,cstair(1.75),STL,k=.5+.5*np.cos(a),open=.3,mouth=.5+.3*np.cos(a),brow=1.))
    return o
def b_drop():
    stairs(0,8);o=[]
    for i in range(14):
        k=(i/13);A_=mix(dict(SWL,**KLA),dict(LAPL,**KLA),k);o.append(shot(dict(seat(k=k),**A_),CSO,R_,open=.45,mouth=.5,brow=1.))
    for i in range(8):k=ss_(i/7,0,1);o.append(shot(dict(seat(k=1),**mix(dict(LAPL,**KLA),dict(LAPL,**LAPR),k)),CSO,R_,open=lp_(.45,.9,k),mouth=.5*(1-k),brow=1-k))
    return o
def b_sit():
    stairs(0,8);o=[]
    for i in range(6):a=2*np.pi*i/6;P=dict(seat(k=1),**LAPL,**LAPR);P['waist']=(-7+1.2*np.cos(a),0,0);P['neck']=(7+1.5*np.sin(a),0,0);o.append(shot(P,CSO,R_,k=.5+.5*np.cos(a),open=.9))
    return o
def b_talk():
    stairs(0,8);o=[]
    for i in range(4):P=dict(seat(k=1),**LAPL,**KLA);P['neck']=(2+4*(i%2),34,0);o.append(shot(P,CSO,R_,open=.8,mouth=(.7,.1,.5,.2)[i],brow=.0))
    return o
CNI=dict(CSO,ext=1.80,cen=(-.70,FL+.86,-.25))
def b_lie():
    stairs(0,8);o=[]
    RL=dict(shR=(10,0,16),elR=(-70,40,-60))
    for i in range(4):a=2*np.pi*i/4;P=lie(2*np.sin(a));P.update(LAPR0);o.append(shot(P,CNI,R_,'night',k=.5+.5*np.cos(a),open=0.))
    for i in range(6):q=i/5;P=mix(dict(lie(),**LAPR0),lie(),ss_(q,0,1));P['waist']=np.array([lp_(16,26,q),0,0]);P['neck']=np.array([lp_(14,26,q),0,0]);o.append(shot(P,CNI,R_,'night',open=q,mouth=.6*q,brow=q))
    for i in range(4):a=2*np.pi*i/4;P=lie(3*np.sin(a));P['waist']=(26+2*np.cos(a),0,0);P['neck']=(26,0,0);o.append(shot(P,CNI,R_,'night',k=.5+.5*np.cos(a),open=.9,mouth=.6+.2*np.cos(a),brow=1.))
    return o
LAPR0=dict(shR=(10,0,12),elR=(-24,0,0),twR=85)
def b_go():
    world.NOLOOP=True;stairs(0,8);o=[]
    for i in range(9):k=1-i/8;o.append(shot(dict(seat(k=k),**mix(dict(SWL,**RELR),dict(LAPL,**LAPR),k)),CSO,R_,open=.9))
    a=dict(seat(k=0),**SWL,**RELR);b=climb(-.72)
    for i in range(1,9):
        q=i/9;P=mix(a,b,ss_(q,0,1));ph=q*2*np.pi;y=P['root'][1]-.01;P['root'][1]=y;legs(P,y,(.17*np.sin(ph),FL+AH+.07*max(0,np.cos(ph))),(-.17*np.sin(ph),FL+AH+.07*max(0,-np.cos(ph))));o.append(shot(P,CSO,R_,open=.9))
    for i in range(9):o.append(shot(climb(-.72+.71*i/8),CSO,R_,open=.9))
    world.NOLOOP=False;return o
def b_bust():
    stairs(-11,12,True);o=[]
    for i in range(6):
        a=2*np.pi*i/6;P=hurtP(1);P['rroot']=(0,34,0);P['waist']=(8+1.6*np.cos(a),0,0);P['neck']=(5,0,4+2*np.sin(a));r=P['root'];P['shL']=(6,0,-16);P['elL']=(-30,0,0);P['twL']=85;o.append(shot(P,dict(CSW,yaw=-10,pitch=3,ext=1.25,cen=(r[0]+.03,r[1]+.52,r[2]),w=300,h=520),STL,k=.5+.5*np.cos(a),aon=16,open=.5+.1*np.cos(a),mouth=.45+.25*np.cos(a),brow=1.))
    return o
if __name__=='__main__':
    for n in sys.argv[1:]:sv(n,globals()['b_'+n]())
