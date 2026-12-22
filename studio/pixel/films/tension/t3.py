from geo import *
import pickle
c=dict(CP,aon=16)
F=sprite(MAN,**c);N=sprite(MAN,**dict(w=300,h=520,ext=.40,cen=(-.0,.70,0),yaw=22,pitch=0,aon=8));pickle.dump([{k:v for k,v in d.items() if k!='pix'} for d in(F,N)],open('t3.pkl','wb'))
fr=[('cage','ribback|ribfront|vert|stern|clav','bone','bone'),('cage','cart|disc','cart','cartilage'),('lung','(?i)segment','lung','lung')]
B=sprite(fr,**CC);show([F,face(F),N,face(N,.5,mouth=1),B],D_+'t.png',k=1.25)
