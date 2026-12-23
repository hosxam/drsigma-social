"""tap on a wall, hose over the grass, an adult hand whose thumb covers the end"""
from cot import *
BRA,HOS_,RUB,WHL=70,71,72,73
PAL.update({BRA:hx('2e1a08 5e3a10 946420 c4902e e6b84a f8dc80 fff4c8 ffffff'),HOS_:hx('04261a 0a4a2e 147446 269c5e 4cc07e 8ce0a8 d0f8d8'),RUB:hx('10141c 242c3a 414c60 6a788e a0aec0 dce4ec'),WHL:hx('3a0610 701020 a81e30 d83c44 f27064 fcaa94 ffe0d0')})
SC=62.
def scr(P):P=np.array(P,float);return np.stack([(P[:,0]-150)/SC,-(P[:,1]-260)/SC,P[:,2]/SC],1)   # canvas px -> world
HP=[(92,176,14),(92,206,16),(98,236,20),(140,262,24),(206,268,20),(250,300,18),(222,344,22),(140,350,26),(60,352,30),(24,392,34),(52,424,40),(100,418,42),(152,404,42)]
def hose(S,end=True):
    from slab import cr
    C=cr(HP,150);S.tube(scr(C)*np.array([1,-1,1]),9.5/SC,HOS_,k=18);return C
def tap(S,a):
    w=lambda x,y,z=0:scr([(x,y,z)])[0]
    T=lambda P,r,m=BRA,k=16:S.tube(scr(P)*np.array([1,-1,1]),np.array(r)/SC,m,k=k)
    v,f=sbox(w(92,112,-20),(26/SC,26/SC,8/SC),n=2.2,sub_=4);addw(S,v,f,BRA)
    T([(92,112,-20),(92,112,10),(92,112,28)],[12,12,13]);T([(92,112,24),(92,126,24),(92,150,18),(92,168,14)],[13,12,10,10]);T([(92,166,14),(92,172,14),(92,178,14),(92,186,14)],[13,13.5,13.5,12]);T([(92,112,24),(92,92,24),(92,84,24),(92,74,24)],[9,9,6,6]);T([(92,98,24),(92,104,24)],[12,12])
    # wheel handle lying in the horizontal plane, spins about y
    th=np.linspace(0,2*np.pi,40);c=np.array([92,72,24.]);ring=np.stack([c[0]+25*np.cos(th),c[1]+0*th+3.0*np.cos(5*(th-a)),c[2]+25*np.sin(th)],1);T(ring,np.full(40,5.2),WHL,12)
    for j in range(5):q=a+j*2*np.pi/5;T([c,c+[12*np.cos(q),0,12*np.sin(q)],c+[25*np.cos(q),0,25*np.sin(q)]],[4.5,3.6,4.2],WHL,10)
    v,f=sbox(w(*c),(8/SC,5/SC,8/SC),n=2.2,sub_=3);addw(S,v,f,BRA)
END=scr([(152,404,42)])[0]
SC2=112.;HD_=nrm((.42,.90,0))
def close(S,k):
    """hose end in a left fist, thumb lifted 0 .. over the mouth 1"""
    r=.17;m=np.array([.10,.30,0]);C=np.array([m-HD_*x+np.array([-.10,0,0])*x*x*.25 for x in np.linspace(0,4.2,60)]);S.tube(C*np.array([1,-1,1]),r,HOS_,k=24);S.tube(np.array([m-HD_*.20,m-HD_*.1,m,m+HD_*.015])*np.array([1,-1,1]),[r*1.22]*4,BRA,k=24)
    u=nrm((.90,-.42,.05));pn=np.array([0,0,1.]);kn=m-HD_*.97+u*.20-pn*(r+.17)
    A=[nrm((.20,.95,.25)),nrm((.25,.95,.15)),nrm((.30,.95,.05))];B=[nrm((.55,.72,.36)),nrm((.80,.42,.02)),nrm((.93,-.30,-.05))];th=[nrm(a*(1-k)+b*k) for a,b in zip(A,B)]
    ahand(S,'L',kn,'metacarpal2.L',u,-pn,nrm((.86,.34,-.15)),curl=[0,58,62,66,70],sleeve=.5,thumb=th);return m
lp_=lambda a,b,k:a+(b-a)*k
def shg(S,SC=62.,R=rot(0,12),c=(0,0,0),**k):
    setdim(300,520);q=S.cast(R=R,c=c,aon=k.pop('aon',12),aol=.8*SC,scale=SC);d=shadeC(q,SC);d=shadeA(d,q,SC);pt=q['part'];v=d['v'].astype(float)/255;pid=d['pid'];n=vn(q['P']/SC*6+40,1.,3);b=light(q['N'],q['ao'],.4*n,.42,.16,.56);bh=light(q['N'],q['ao'],None,.30,.16,.56)
    for m in(BRA,HOS_,RUB,WHL):kk=pt==m;pid[kk]=m;v[kk]=(bh if m!=BRA else b)[kk]
    A=q['A'];kk=(pt==HOS_)&(np.abs(((A[...,1]*3+A[...,0]*4)%(2*np.pi))-np.pi)<.38);v[kk]*=.72
    e=edges(q['P'],q['m'],.09*SC)&(pt>=70);pid[e]=OUTL;d['v']=(np.clip(v,0,1)*255).astype(np.uint8);return d
def toC(p):q=(np.asarray(p,float))@rot(0,12).T*SC;return q[0]+150,260-q[1]
if __name__=='__main__':
    import time;t=time.time();o=dict(tap=[],grip=[],PAL=PAL,end=toC(END))
    full=len(sys.argv)<2
    for a in(np.linspace(0,2*np.pi/5,7)[:-1] if full else [0]):
        S=Scene();tap(S,a);hose(S);d=shg(S);o['tap'].append((d['pid'],d['v']))
    print(time.time()-t,flush=True)
    for k in(np.linspace(0,1,6) if full else (0,1)):
        S=Scene();close(S,k);d=shg(S,SC2,rot(12,14),(.30,-.55,0));o['grip'].append((d['pid'],d['v']))
    print(time.time()-t,o['end']);pickle.dump(o,open(OUT+'a/garden.pkl','wb')) if full else None
    L=[o['tap'][0],o['grip'][0],o['grip'][-1]];cv2.imwrite('a/t6.png',cv2.resize(np.concatenate([np.where((p!=255)[...,None],color(p,v/255.,PAL),150) for p,v in L],1)[...,::-1].astype(np.uint8),None,fx=2,fy=2,interpolation=0))
