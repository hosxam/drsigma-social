"""see-through girl with her arteries; small vessels narrow by level"""
from cot import *
FP=dict(uaL=(.74,-1,.05),laL=(.52,-1,.18),haL=((.42,-1,.12),(.25,.10,1)),uaR=(-.74,-1,.05),laR=(-.52,-1,.18),haR=((-.42,-1,.12),(-.25,.10,1)),curlL=6,curlR=6,ulR=(-.20,-1,.02),llR=(-.12,-1,-.02),ulL=(.20,-1,.02),llL=(.12,-1,-.02),ftL=((.55,-.45,.7),(.1,.75,.6)),ftR=((-.55,-.45,.7),(-.1,.75,.6)),head=(0,3,0))
SCALE=39.5;CEN=(0,1.45,0);RF_=rot(0,3)
def bz(P,n=26):
    P=np.array(P,float);t=np.linspace(0,1,len(P));u=np.linspace(0,1,n)
    from scipy.interpolate import PchipInterpolator;return PchipInterpolator(t,P,axis=0)(u)
def tree(I):
    D=I['HD'];J=I['J'];T=[];a=lambda *q:np.array(q,float)
    ch=(D['upperarm01.L']+D['upperarm01.R'])/2;h=ch+a(.16,-1.05,.45);ar=ch+a(.05,-.30,.25);top=ch+a(.0,-.02,.1);pel=(D['upperleg01.L']+D['upperleg01.R'])/2+a(0,.35,.1);hd=D['head']
    def add(P,r0,r1,p0,p1,d0,n=30):C=bz(P,n);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];T.append((C,np.linspace(r0,r1,n),np.linspace(p0,p1,n),d0+L));return d0+L[-1],C
    d,_=add([h,ar+a(-.10,-.05,0),top+a(.05,.08,0),ar+a(.28,-.1,-.2),ar+a(.12,-1.3,-.2),pel],.17,.125,0,.10,0,40);dT=1.2
    for s,x in(('L',1),('R',-1)):
        sh,el,wr=D['upperarm01.'+s],D['lowerarm01.'+s],D['wrist.'+s];kn,an=D['lowerleg01.'+s],D['foot.'+s];hp=D['upperleg02.'+s]
        add([top+a(x*.06,0,0),top+a(x*.22,.45,.1),hd+a(x*.30,.25,.1),hd+a(x*.34,.95,.05),hd+a(x*.50,1.35,.05)],.085,.045,0,.05,dT)
        for q in((.72,1.25),(.22,1.50),(.62,1.55)):add([hd+a(x*.34,.95,.05),hd+a(x*(q[0]*.7+.1),(q[1]+.95)/2,.15),hd+a(x*q[0],q[1],.15)],.05,.028,0,.05,dT+1.6,16)
        d1,_=add([top+a(x*.10,-.02,0),sh+a(0,.02,.05),(sh+el)/2+a(-x*.05,0,.08),el,(el+wr)/2,wr],.095,.060,.05,.62,dT,44);mc=[J(f'finger{i}-1.{s}',BN[f'finger{i}-1.{s}'][0]) for i in range(2,6)];pal=(mc[1]+wr)/2
        add([wr,(wr*2+mc[0])/3,mc[0]*.7+wr*.3,mc[2]*.72+wr*.28,mc[3]*.7+wr*.3],.052,.036,.62,.85,d1,20)
        for i in range(1,6):b0=J(f'finger{i}-1.{s}',BN[f'finger{i}-1.{s}'][0]);add([wr*.5+b0*.5,b0,J(f'finger{i}-2.{s}'),J(f'finger{i}-3.{s}')],.036,.018,.85,1,d1+.4,16)
        d2,_=add([pel,hp+a(0,.05,.1),(hp+kn)/2+a(-x*.08,0,.08),kn+a(0,0,-.05),(kn+an)/2,an+a(0,.05,.05)],.11,.060,.10,.66,d+.2,50)
        add([kn,(kn+an)/2+a(x*.20,.1,.05),an+a(x*.10,.1,0)],.05,.035,.5,.75,d2-1.6,20)
        tb=[J(f'toe{i}-1.{s}',BN[f'toe{i}-1.{s}'][0]) for i in range(1,6)];add([an+a(0,.05,.05),(an+tb[1])/2,tb[1]*.8+an*.2,tb[4]*.75+an*.25],.052,.034,.66,.88,d2,20)
        for i in range(1,6):add([an*.35+tb[i-1]*.65,tb[i-1],J(f'toe{i}-{2 if i==1 else 3}.{s}')],.034,.018,.88,1,d2+.5,12)
        r=np.random.default_rng(5 if x>0 else 6)
        for A_,B_,p0,rad,n in((sh,el,.35,.36,5),(el,wr,.55,.30,6),(hp,kn,.40,.50,6),(kn,an,.60,.38,7)):   # skin branches
            for j in range(n):
                q=A_+(B_-A_)*(j+.6)/n;ax=nrm(B_-A_);sd=np.array([1,0,0.]) if j%2 else np.array([-1,0,0.]);sd=nrm(sd-ax*(sd@ax));m=q+sd*rad*.55+ax*.12+a(0,0,.12);e=q+sd*rad*.95+ax*(.30+.1*r.random())+a(0,0,.1);dd=dT+np.linalg.norm(q-ch);add([q,m,e],.030,.014,.75,1,dd,12);add([m,m+sd*rad*.2+ax*.24,m+sd*.10+ax*.42],.020,.012,.85,1,dd+.3,9)
    for j in range(5):
        for x in(1,-1):q=ar+a(.12,-.25-j*.42,-.1);add([q,q+a(x*.35,.10,.25),q+a(x*.72,-.05,.30),q+a(x*.92,-.22,.15)],.040,.016,.35,1,dT+.5+j*.4,14)
    return T,h
S,I=build(FP);TR,HEART=tree(I)
def px(p):q=(np.asarray(p,float)-np.array(CEN))@RF_.T*SCALE;return q[...,0]+150,260-q[...,1]
if __name__=='__main__':
    import time;t=time.time();setdim(300,520)
    q=S.cast(R=RF_,c=(CEN[0],-CEN[1],0),aon=10,aol=SCALE*.8,scale=SCALE);d=shadeT(q,SCALE);lum=(tintT(d)@np.array([.3,.59,.11]));lum[d['pid']==OUTL]=0
    o=dict(m=q['m'],lum=lum.astype(np.uint8),fr=(np.clip(1-q['N'][...,2],0,1)*255).astype(np.uint8),ln=(d['pid']==OUTL),v=[],heart=px(HEART),brain=px(I['J']('head',[0,7.75,0])),lv=[])
    for lv in np.linspace(0,1,7):
        Q=Scene()
        for C,r,p,dd in TR:
            rr=np.maximum(r*(1-.70*lv*ss(p,.25,.8))*1.12,.013);n=len(C);Q.tube(C*np.array([1,-1,1]),rr,1,k=8);Q.A[-1][:,2]=np.repeat(p,9);Q.A[-1][:,3]=np.repeat(dd,9)
        z=Q.cast(R=RF_,c=(CEN[0],-CEN[1],0),aon=0,scale=SCALE);b=light(z['N'],np.ones((520,300)),None,.35,.14,.60);o['lv'].append(dict(m=z['m'],v=(np.clip(b,0,1)*255).astype(np.uint8),p=(np.clip(z['A'][...,2],0,1)*255).astype(np.uint8),d=(np.clip(z['A'][...,3]*20,0,255)).astype(np.uint8)))
    pickle.dump(o,open(OUT+'a/fig.pkl','wb'));print(time.time()-t)
    im=np.full((520,300,3),20,np.uint8);l=o['lv'][0];f=o['fr']/255.;im[o['m']]=np.clip(np.stack([20+60*f,50+150*f,80+140*f],-1)+o['lum'][...,None]*.12,0,255).astype(np.uint8)[o['m']];a=im.copy()
    for w,l in((im,o['lv'][0]),(a,o['lv'][6])):w[l['m']]=np.stack([l['v'],l['v']//4,l['v']//4],-1)[l['m']]
    cv2.imwrite('a/t5.png',cv2.resize(np.concatenate([im,a],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
