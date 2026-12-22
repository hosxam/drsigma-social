from kit import *
import people;from people import Man
P=Man('bust')
o=[P.face(open=(1,1)),P.face(open=(.45,.4),pup=(1.2,1.2)),P.face(open=(0,0),pale=.5),P.face(open=(1,1),mouth=.8,pain=1,brow=-.5),P.face(open=(1.1,1.1),mouth=.5,smile=.5)]
for a in o:a[~P.m]=(20,30,50)
cv2.imwrite('/tmp/nx_3.png',np.concatenate(o,1)[...,::-1])
