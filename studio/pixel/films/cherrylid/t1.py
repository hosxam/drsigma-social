from ik import *
f=dict(cry=.10,lid=-.1,jaw=.35)
o=[]
G,M=arms(GP,MP);G.update(twL=100,twR=-100);M.update(twL=80,twR=-80)
CC=camera(-4,4,980,tuple(toworld(G,np.array([[0,7.0,.6]]))[0]+np.array([0,-.03,0])))
for cam in(MC,CC):
    d=render(mom(M)+kid4(G,**f),cam,aon=18,aol=.25,edge=.02 if cam is not CC else .008);d=mface(d);d=paintk(d,gaze=(.05,0),**f);d=mouthin(d,.4) if cam is CC else d;r=LT(d);o.append((lamp(r['im'],d['X'],d['m']),r['m']))
show(o,A_+'../ref/r.png',2);print(time.time()-t0)
