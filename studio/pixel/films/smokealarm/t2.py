from room import *
C=camera(-10,6,420,(-.05,.42,-.3));o=[]
B0=dict(SIT,shR=(-12.7,0,17),elR=(-91,84,0))
for tw in(-90,-45,0,45,90,135,180):
    d=render(him(dict(B0,twR=tw)),C,w=230,h=230,aon=5,pls=[((-.5,1.2,1.),2.,.3)]*3);L=lights(d,amb=(1,1,1));o.append((L['n'],d['m']))
show(o,'/tmp/sm/h.png',1)
