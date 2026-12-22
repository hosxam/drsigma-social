"""the traveller: a ball of cells, turning; later a bigger ball with root-like buds. never anything but cells"""
from pr3 import *
PAL=hx('4a1c08 7e360c b05a14 d88424 f0ac40 fccf6c ffe8a4 fff8dc ffffff');PL2=hx('3a0a24 6a1838 98304a c4545c e27e72 f4a88c fccfb0 ffeeda ffffff')
def fib(n,r):
    i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i;return np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)*r
def ball(sz,sc,rot,n=26,R=.72,rc=.33,buds=0,seed=1):
    s=S();s.at(rotm(rot*.35,rot,18));r=np.random.default_rng(seed)
    for i,p in enumerate(fib(n,R)):s.ell(p,(rc*r.uniform(.9,1.1),)*3,1+(i%5==0)*1,0,.02)
    if buds:
        for i,p in enumerate(fib(buds,1)):
            L=r.uniform(.06,.17);t=np.cross(p,[.3,1,.2]);s.chain([p*R,p*(R+rc+L*.5)+t*.06,p*(R+rc+L)-t*.05],[.15,.11,.085],3,0,.06);s.ell(p*(R+rc+L),(.105,)*3,3,0,.05)
    o=s.render(sz,sz,0,0,sc,4,.4);im,m=shade(o,{1:(PAL,.55,1.12),2:(PAL,.55,1.0),3:(PL2,.45,1.1)},dz=.6,edge=.09,ol=(70,26,10));return rgba(im,m)
if __name__=='__main__':
    O=dict(big=[ball(91,37,i*30,20,.68,.40) for i in range(12)],mid=[ball(45,18,i*30,16,.66,.44) for i in range(12)],sml=[ball(23,9.4,i*30,12,.62,.5) for i in range(12)],grow=[ball(171,46,i*24,34,.74,.27,30,3) for i in range(1)])
    O['grow']=[ball(171,60,14*math.sin(i/8*2*np.pi),40,.84,.24,95,3) for i in range(8)]
    pickle.dump(O,open(AD+'ball.pkl','wb'));show([O['big'][0],O['mid'][0],O['sml'][0],O['grow'][0]],'/tmp/st/ball.png',k=4)
