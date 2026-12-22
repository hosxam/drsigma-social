from ik import *
def sv(tgt,tw,fd,wz):
    tgt=np.array(tgt);fd=np.array(fd,float);fd/=np.linalg.norm(fd);el=ej
    def ev(q):f=poser(dict(shR=(q[0],0,q[1]),elR=(q[2],q[3],q[4]),twR=tw));return f(np.array([wr,tip,pc,el+ax*.06]),'h_skinc')
    def L(q):
        a=ev(q);d=a[1]-a[0];d/=np.linalg.norm(d);return ((a[2]-tgt)**2).sum()*60+.02*(1-d@fd)+20*max(0,wz-a[0,2])**2+20*max(0,.10-a[3,2])**2+2e-6*(q[1]**2+q[4]**2)
    b=min((minimize(L,x,method='Nelder-Mead',options=dict(maxiter=6000,xatol=.01,fatol=1e-9)) for x in((-35,10,-80,60,0),(-40,-10,-70,90,0),(-30,20,-95,70,0))),key=lambda r:r.fun);print(tw,b.fun,b.x.round(1).tolist(),ev(b.x).round(3).tolist());return b.x
C=camera(-14,8,420,(-.05,.42,-.3));o=[]
for tw,z in((-45,.175),(-60,.175),(-75,.175),(-60,.165)):
    q=sv((.0,.46,z),tw,(.8,.5,-.1),.165);d=render(him(dict(SIT,shR=(q[0],0,q[1]),elR=(q[2],q[3],q[4]),twR=tw)),C,w=230,h=230,aon=5,pls=[((-.5,1.2,1.),1.2,.3)]*3);L=lights(d,amb=(.8,.8,.8));o.append((L['n'],d['m']))
show(o,'/tmp/sm/h.png',2)
