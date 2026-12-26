"""nerve ending, gap, muscle sheet with its receivers; and one muscle that pulls a weight"""
import sys;sys.path.insert(0,'/home/claude/px/vid/halfsentence')
from ward import *
import time
t0=time.time();q='q' in sys.argv;AO=5 if q else 16
NB=hx('080a2c 101448 1a2068 28308e 3a48b2 5268d0 6e8ae4 90aef0 b4cef8 d8e8fe ffffff');MR=hx('1c0208 3a0610 5a0c18 7a1622 9a242e b83a3c d05850 e47c6c f2a48e fcd0ba fff0e6');AQ=hx('04201e 083834 0e564e 16786c 22a08e 3cc4ac 6adcc4 98ecd8 c4f6ea e6fcf6 ffffff');BRK=hx('120c14 201822 302632 423642 544654 685868 7c6c7c 908290 a89aa6 c0b6be dcd6da');VI=hx('1c0a40 301466 4a2290 6634b8 824ed8 9e70ea b892f4 ceb0fa e0ccfe f0e4ff ffffff');GD=hx('4a2002 7a3c04 a85c08 d08212 eca626 fcc648 ffdc78 ffecaa fff8d8 ffffff ffffff')
SP_=.40
def surf(x,z):return .15*np.abs(np.cos(np.pi*x/SP_))**.55+.035*np.sin(z*3.1+x*2)+.02*np.sin(x*5+z*7)
def sheet():return grid(lambda u,v:(lambda x,z:(x,float(surf(x,z)),z))(lp(-1.7,1.7,u),lp(-1.9,3.4,v)),360,180)
r=np.random.default_rng(5);RC=[]
for j,z in enumerate((-1.05,-.62,-.18,.26)):
    for i in range(-3,4):
        x=i*SP_
        if abs(x)<1.22:RC.append((x+r.uniform(-.02,.02),z+r.uniform(-.09,.09)+.10*(i%2)))
def rec(x,z,ok,s):
    y=float(surf(x,z));g=np.random.default_rng(s);o=[]
    for k in range(5):
        a=k*2*np.pi/5+.3;c=np.array([x+.052*np.cos(a),y,z+.052*np.sin(a)])
        if ok:o.append(cyl(c-[0,.05,0],c+[.012*np.cos(a),.15,.012*np.sin(a)],.033,12));o.append(ball(c+[.012*np.cos(a),.155,.012*np.sin(a)],(.037,.028,.037)))
        else:
            h=g.uniform(-.0,.06);o.append(cyl(c-[0,.05,0],c+[g.uniform(-.03,.03),h,g.uniform(-.03,.03)],.028,7))
            if g.random()<.5:e=c+[g.uniform(-.09,.09),.03,g.uniform(-.09,.09)];o.append(cyl(e,e+[g.uniform(-.07,.07),.02,g.uniform(-.07,.07)],.022,6))
    return cat(*o)
def bouton():
    def f(u,v):
        a=u*2*np.pi;p=v*np.pi;sy=np.cos(p);r_=np.sin(p)**.86;y=1.90-.66*sy*-1*(-1);y=1.90+.62*sy;R=1.12*r_;w=.02*np.sin(a*5+p*4)
        if sy>.55:R=max(R,.26+.0*sy)
        if v<.02:y=3.4;R=.24
        return ((R+w)*np.cos(a),y,-.35+(R*.82+w)*np.sin(a))
    m=grid(f,120,80);return cat(m,cyl((0,2.3,-.35),(0,3.6,-.35),.26,40))
ACT=[(x,z) for x in(-.72,-.36,0.,.36,.72) for z in(-.02,.28)]
def yb(x,z):q_=(x/1.12)**2+((z+.35)/.92)**2;return 1.90-.62*math.sqrt(max(0,1-q_**1.0)) if q_<1 else 1.9
def ports():return cat(*[ball((x,yb(x,z)-.0,z),(.085,.035,.085)) for x,z in ACT])
CN=camera(0,20,150,(0,1.02,0));PL=[((-1.6,2.2,2.4),3.0,.3),((.9,.9,1.4),1.6,.25)]
def lit(d):return lay(d,(.42,.40,.52),[(.40,.34,.28),(.06,.20,.28)],[1.4,1.2],dark=(14,4,22))
def nmj():
    out=[]
    for ok in(1,0):
        pr=[(sheet(),None,MR,'cloth','mus'),(bouton(),None,NB,'cloth','bou'),(ports(),None,GD,'gloss','port')]+[(rec(x,z,ok,i),None,AQ if ok else BRK,'gloss' if ok else 'x',f'r{i}') for i,(x,z) in enumerate(RC)]
        d=render(pr,CN,aon=AO,aol=.35,edge=.05,pls=PL);out.append((lit(d),d));print('nmj',ok,round(time.time()-t0),flush=True)
    (a,da),(b,db)=out;rid=np.full(a.shape[:2],-1,np.int8)
    for i in range(len(RC)):rid[cv2.dilate(((da['pid']==3+i)|(db['pid']==3+i)|(np.abs(a.astype(int)-b).sum(-1)>40)&(np.hypot(*(np.indices(rid.shape)[::-1]-proj(CN,np.array([[RC[i][0],surf(*RC[i])+.05,RC[i][1]]]))[0,:2][:,None,None]))<22)).astype(np.uint8),np.ones((3,3)))>0]=i
    top=proj(CN,np.array([(x,surf(x,z)+.17,z) for x,z in RC]))[:,:2];act=proj(CN,np.array([(x,yb(x,z)-.03,z) for x,z in ACT]))[:,:2]
    ab=[]
    for k in range(12):
        R0=rot(18,0,k*30);s=lambda p:tuple(np.array(p,float)@R0.T);pr=[(cat(cyl(s((0,-.34,0)),s((0,0,0)),.062,14),ball(s((0,-.34,0)),(.07,)*3),ball(s((0,0,0)),(.066,)*3),*[cat(cyl(s((0,0,0)),s((g*.22,.24,0)),.056,14),ball(s((g*.22,.24,0)),(.07,)*3)) for g in(-1,1)]),None,VI,'gloss','ab')];d=render(pr,camera(0,0,72,(0,0,0)),w=60,h=60,aon=6,aol=.2,edge=.05,pls=PL);ab.append(dict(im=lay(d,(.62,.56,.80),[(.30,.26,.22),(.02,.06,.16)],dark=(14,4,22)),m=d['m']))
    o=dict(A=a,B=b,m=da['m'],rid=rid,top=top,act=act,ab=ab,sky=~da['m'],mus=da['pid']==0,bou=da['pid']==1);q or save('nmj',o);return o
TD=hx('4a4a5c 6e6e80 9292a2 b4b4c0 d0d0d8 e4e4ea f4f4f8 ffffff ffffff ffffff ffffff');IRN=hx('06080e 0e1220 1a2034 28304a 384262 4c587c 647298 8290b2 a4b0cc cad4e6 f4f8fe')
def muscle(k):
    """k 0 rest .. 1 full pull; hangs from a bracket, lifts an iron weight"""
    L=1.62-.50*k;Y0=2.75;o=[];nF=0
    for j,(ox,oz) in enumerate([(-.34,0),(-.17,.10),(0,.15),(.17,.10),(.34,0),(-.26,-.12),(0,-.14),(.26,-.12)]):
        def f(u,v,ox=ox,oz=oz,j=j):
            p=np.sin(np.pi*v)**.62;sp=.22+.78*p;R=(.045+.085*p)*(1+.42*k);a=u*2*np.pi;R*=1+.05*np.sin(v*150);w=.012*np.sin(v*9+j)*(1-k)+.0;return (ox*sp*(1+.34*k)+R*np.cos(a)+w,Y0-L*v,oz*sp*(1+.34*k)+R*np.sin(a))
        o.append(grid(f,22,150))
    b=Y0-L;ten=cat(*[grid(lambda u,v,s=s:(lambda R,a:(R*np.cos(a)*1.0,(Y0+.36*v if s>0 else b-.34*v),R*.6*np.sin(a)))(lp(.155,.05,v**.6),u*2*np.pi),24,14) for s in(1,-1)])
    y=b-.34;ring=cat(*[cyl((.075*np.cos(a),y-.07+.075*np.sin(a),0),(.075*np.cos(a+.45),y-.07+.075*np.sin(a+.45),0),.02,8) for a in np.arange(0,6.28,.42)]);wt=[(.10+.30*math.sin(a),-.30+.30*math.cos(a)*1.0) for a in np.linspace(0,2.35,16)]+[(.29,-.62)]
    V=[np.stack([np.full(48,rr)*np.cos(np.linspace(0,2*np.pi,48,endpoint=False)),np.full(48,y-.13+yy),rr*np.sin(np.linspace(0,2*np.pi,48,endpoint=False))],1) for rr,yy in [(.001,.0)]+wt+[(.001,-.62)]]
    return [(cat(*o),None,MR,'cloth','mus'),(ten,None,TD,'cloth','ten'),(ring,None,IRN,'gloss','ring'),(loft(V),None,IRN,'gloss','wt'),(cat(rbox(-.7,.7,Y0+.34,Y0+.50,-.2,.2,.03,3)),None,K['brass'],'gloss','bar')],y-.13-.62
def mus():
    cam=camera(-14,8,150,(0,1.62,0));o=[]
    for k in np.linspace(0,1,2 if q else 12):
        pr,y=muscle(k);d=render(pr,cam,aon=AO,aol=.3,edge=.04,pls=PL);n=d['names'];o.append(dict(im=lay(d,(.46,.43,.52),[(.40,.34,.26),(.05,.14,.24)],dark=(14,4,22)),m=d['m'],mus=d['pid']==0,by=float(proj(cam,np.array([[0,y,0]]))[0,1])));print('mus',round(time.time()-t0),flush=True)
    q or save('mus',o);return o
if __name__=='__main__':
    n=nmj();m=mus();a=n['A'].copy();a[n['sky']]=(12,30,40);b=n['B'].copy();b[n['sky']]=(12,30,40)
    for i,(x,y) in enumerate(n['top']):cv2.circle(b,(int(x),int(y)),2,(255,255,0),-1)
    A_=np.concatenate([z['im'][:60,:60] for z in n['ab'][:5]],1);c=np.zeros((520,300,3),np.uint8);c[:60]=A_;L=[a,b,c]
    for z in(m[0],m[-1]):e=z['im'].copy();e[~z['m']]=(24,20,50);L.append(e)
    cv2.imwrite(TT_+'nmj.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
