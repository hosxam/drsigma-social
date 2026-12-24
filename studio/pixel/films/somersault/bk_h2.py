"""baked hands: 'd' the pair for the cloth dome (big, dorsal, resting), 'r' the pair round the cut-away, one sprite for every 8 degrees of arm direction"""
import sys;sys.path.insert(0,'/home/claude/px/vid/somersault')
from bk_hands import *
import hands as HH
A=sys.argv[1:] if __name__=='__main__' else []
def one(p,mir,roll,ppu,pitch=30,n=300,aon=14):
    # arm points away from the centre: roll turns the picture; anchor = middle knuckle
    a=np.radians(roll);d=shot(*p,mir=mir,yaw=180,pitch=pitch,roll=roll,w=n,h=n,ext=n/ppu,cen=(0,.62,0),aon=aon);im=np.dstack([d['im'],d['m']*255]).astype(np.uint8);return dict(im=im,k=d['J'][3][0],tip=d['J'][3][3])
if 'q' in A:
    o=[one(SOFT,1,r,59,aon=5) for r in(0,90,-90,180)]+[one(SOFT,-1,45,59,aon=5),one(SOFT,1,45,92,24,aon=5),one(OPEN,-1,-45,92,20,aon=5)];print([(x['k'],x['tip']) for x in o]);show([x['im'] for x in o],HERE+'t/h2.png',bg=(150,80,50),k=.8)
if 'r' in A:
    O={}
    for nm,mir,a0,a1 in(('head',1,56,176),('bot',-1,-64,32)):
        for a in range(a0,a1+1,8):O[nm,a]=one(SOFT,mir,a+90,59)
    pickle.dump(O,open(HERE+'a/rh.pkl','wb'))
