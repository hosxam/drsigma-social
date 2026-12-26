import film,time,numpy as np
t0=time.time();L=[]
for i in range(0,int(film.DUR*30),1):
    if i%3==0:L.append(film.frame(i/30).mean())
print('ms/frame',1000*(time.time()-t0)/len(L),'n',len(L))
