import sys,os;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
import room,body
from world import *
import world
OUT='/home/claude/px/vid/emptystore/a/';T_='/home/claude/px/vid/emptystore/t/'
def pal(n,s):P2[n][:]=hx(s)
pal('wall','0e1c22 183038 24464e 326064 447a7a 5a9490 78aca4 9cc4b8 c0d8cc deeae0 f6faf4');pal('shirt','060c22 0c1836 14264e 1e3868 2a4c84 3a629e 4e7ab4 6c96c8 92b4da bcd2ea ecf4fc');pal('trou','1c140e 2e2218 443426 5a4836 725e48 8a745c a48e74 bca890 d2c2ac e6dac8 f8f2e6')
t0=time.time();stairs(-11,12,True);o={}
def sv(k,l):o[k]=l;print(k,len(l),round(time.time()-t0),flush=True)
def tired(a):
    P=climb(1.42);P['waist']=np.array([30+3.*np.cos(a),0,0]);P['neck']=np.array([14+3*np.cos(a),0,0]);P['shL']=(-64,0,-12);P['elL']=(-36,0,0);P['shR']=(-6+2*np.cos(a),0,14);P['elR']=(-16,0,0);return P
if 'q' in sys.argv:l=[shot(climb(.3),cstair(.3),STL,open=.9),shot(tired(0),cstair(1.42),STL,open=.3,mouth=.8,brow=1.)];print(time.time()-t0)
else:
    sv('climb',[shot(climb(2*i/16),cstair(2*i/16),STL,open=.9) for i in range(16)])
    sv('tired',[shot(tired(2*np.pi*i/8),cstair(1.42),STL,k=.5+.5*np.cos(2*np.pi*i/8),open=.3,mouth=.5+.3*np.cos(2*np.pi*i/8),brow=1.) for i in range(8)])
    f=climb(1.42)
    sv('slow',[shot(mix(f,tired(0),ss_(i/5,0,1)),cstair(1.42),STL,open=.8-.5*i/5,mouth=.1*i,brow=i/5) for i in range(6)])
    pickle.dump({k:[dict(im=d['im'],pts=d['pts']) for d in v] for k,v in o.items()},open(OUT+'climb.pkl','wb'));l=o['climb'][::5]+o['tired'][::4]
cv2.imwrite(T_+'climb.png',np.concatenate([d['im'] for d in l],1)[...,::-1])
