from pers import *
import time;t=time.time()
P=dict(ST,neck=(6,0,0));kw=dict(w=300,h=520,ext=.66,cen=(-.045,.10,0),yaw=18,pitch=4,aon=8)
I=[]
for A,n in((0,None),(1.,'R')):
    d=fig(P,A,noarm=n,**kw);I.append((paint(d,'A'),d['m']));print(time.time()-t)
d=fig(P,1.,w=300,h=420,ext=1.95,cen=(0,.018,.02),yaw=20,pitch=4,aon=8);im=small(d,paint(d,'A'),P);I.append((im,d['m']))
d=fig(P,.0,w=300,h=420,ext=1.95,cen=(0,.018,.02),yaw=60,pitch=4,aon=8);im=small(d,paint(d,'B'),P);I.append((im,d['m']));see(I,'t1.png');print(time.time()-t)
