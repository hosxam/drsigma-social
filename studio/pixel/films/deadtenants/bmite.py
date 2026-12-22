from mite import *
import time;t=time.time();o={}
o['walk']=[mite(i/8,yaw=-20,pitch=30,w=150,h=116,ext=.325,cen=(-.004,-.005,0),bite=.5+.5*np.sin(i/8*6.283*2),aon=12,edge=.012,sm=True) for i in range(8)]
o['roll']=[mite(None,min(1,i/6),yaw=-20,pitch=30,w=170,h=152,ext=.426,cen=(-.004,0,0),spin=180*i/9,aon=12,edge=.012,sm=True) for i in range(10)]
o['big']=[mite(None if i else .1,min(1,i/8),yaw=-24,pitch=34,w=300,h=280,ext=.33,cen=(-.004,0,0),spin=180*(i/11)**1.1,aon=14) for i in range(12)]
o['twitch']=[mite(None,1-.10*(i%2)*(3-i)/2,yaw=-24,pitch=34,w=300,h=280,ext=.33,cen=(-.004,0,0),spin=180+3*np.sin(i*2.),aon=14) for i in range(4)]
o['top']=[mite(i/8,yaw=0,pitch=88,w=120,h=110,ext=.36,aon=10) for i in range(8)]
pickle.dump(o,open(HERE+'a/mite.pkl','wb'));print(time.time()-t)
show([o['walk'][0],o['walk'][3],o['roll'][3],o['roll'][9],o['top'][0]],HERE+'t/m1.png',k=2);show([o['big'][i] for i in(0,3,6,11)],HERE+'t/m2.png')
