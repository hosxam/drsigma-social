"""see-through LEFT arm: real skin mesh, bones, extensor muscles and the radial nerve on its true course. t along the humerus; angle 0 front, 90 outer side, 180 back, 270 inner side"""
from handrig import *
import handrig as HR
from geo import render,Q,loft,cat,A_,ball
import geo,time
from scipy.interpolate import CubicSpline
a_=el-B['upperarm01.L'][0];LH=np.linalg.norm(a_);a_=a_/LH;H0=B['upperarm01.L'][0]
ANT=np.array([0,0,1.]);ANT-=a_*(ANT@a_);ANT/=np.linalg.norm(ANT);LATE=np.cross(a_,ANT);LATE*=np.sign(LATE@np.array([1,1,0]))
fa=wr-el;LF=np.linalg.norm(fa);fa=fa/LF
def between(p,q):
    v=np.cross(p,q);s=np.linalg.norm(v);return rot(v/s,np.arctan2(s,p@q))
Rm=between(fa,a_);Te=aff(Rm,el)                       # straighten the elbow
tr=lambda M,p:np.asarray(p)@M[:3,:3].T+M[:3,3]
# the hand continues in line with the forearm
ub=Rm@u;Rw=between(ub,a_);W=aff(Rw,tr(Te,wr))@Te
WR=tr(Te,wr);U=a_;DO=-(W[:3,:3]@n);DO-=U*(DO@U);DO/=np.linalg.norm(DO);TH=W[:3,:3]@lat;TH-=U*(TH@U);TH-=DO*(TH@DO);TH/=np.linalg.norm(TH)
print('thumb side . front',TH@ANT,'thumb . outer',TH@LATE,'dorsum . outer',DO@LATE,'dorsum . back',-DO@ANT)
def skin():
    acc=np.zeros((len(V),3));ws=np.zeros(len(V))
    for b,w in WT.items():
        w=np.array(w);ix=w[:,0].astype(int);ww=w[:,1:2]
        M=None
        if b.endswith('.L'):
            if 'lowerarm' in b:M=Te
            elif 'wrist' in b or 'metac' in b or 'finger' in b:M=W
        q=V[ix] if M is None else tr(M,V[ix]);acc[ix]+=q*ww;ws[ix]+=ww[:,0]
    P=V.copy();k=ws>1e-6;P[k]=acc[k]/ws[k,None];used=np.unique(F);m=trimesh.Trimesh(P,F,process=False);m.remove_unreferenced_vertices();a,b=trimesh.remesh.subdivide_loop(m.vertices,m.faces,1);return trimesh.Trimesh(a*.1,b,process=False)
def spl(p,n=90):
    p=np.array(p,float);uu=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.5)];q=CubicSpline(uu,p)(np.linspace(0,uu[-1],n));d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];x=np.linspace(0,d[-1],n);return np.stack([np.interp(x,d,q[:,i]) for i in range(3)],1)
def tube(P,r,k=12,flat=None):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;a=np.cross(T,np.array([.31,.2,.93]));a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9;b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));th=np.linspace(0,2*np.pi,k,endpoint=False);R=[P[i]+r[i]*(np.cos(th)[:,None]*a[i]+np.sin(th)[:,None]*b[i]) for i in range(len(P))];R=[np.repeat(P[:1],k,0)]+R+[np.repeat(P[-1:],k,0)];return loft(R)
cyl_=lambda t,ph,r:H0+a_*LH*t+r*(np.cos(np.radians(ph))*ANT+np.sin(np.radians(ph))*LATE)
# ------------------------------------------------ nerve
SPT=.985
TRK=[(.30,6.25,-.10),(.72,5.80,-.05),(1.12,5.30,.02),tuple(cyl_(.10,262,.44)),tuple(cyl_(.22,250,.27)),tuple(cyl_(.33,222,.165)),tuple(cyl_(.45,186,.150)),tuple(cyl_(.57,142,.150)),tuple(cyl_(.69,100,.165)),tuple(cyl_(.81,64,.20)),tuple(cyl_(.92,50,.25)),tuple(cyl_(SPT,50,.26))]
fo=lambda s,t=0,d=0,l=0,f=0:el+a_*LF*s+TH*t+DO*d+LATE*l+ANT*f
hn=lambda p,t=0,d=0:WR+U*p+TH*t+DO*d
SPL_=np.array(TRK[-1])
JB=lambda f,j:tr(W,B[f'finger{f}-{j}.L'][0]);TIP=lambda f:tr(W,B[f'finger{f}-3.L'][1])
DP=lambda f:-(W[:3,:3]@n) if f>1 else W[:3,:3]@(-(n*.72-lat*.69))
SUP=[SPL_,fo(.14,.05,.02,.22,.16),fo(.32,.26,.05),fo(.52,.28,.07),fo(.70,.24,.14),fo(.84,.17,.21),fo(.97,.15,.23),hn(.18,.17,.22)]
E1=hn(.18,.17,.22);th1,ix1,md1=JB(1,2),JB(2,1),JB(3,1)
BRS=[[E1,(E1+th1)/2+DP(1)*.10,th1+DP(1)*.13,JB(1,3)+DP(1)*.11],[E1,hn(.45,.16,.20),(ix1*.5+hn(.5,.2,.2)*.5)+TH*.10+DO*.05,ix1+TH*.10+DO*.13,JB(2,2)+TH*.07+DO*.10],[E1,hn(.45,.10,.21),(ix1+md1)/2*.6+hn(.45,.10,.22)*.4+DO*.04,(ix1+md1)/2+DO*.15,JB(3,2)+TH*.07+DO*.10]]
PIN=[SPL_,fo(.08,.02,.0,.27,.06),fo(.16,0,.06,.24,-.12),fo(.28,-.02,.24),fo(.48,-.02,.235),fo(.70,.0,.20),fo(.90,.0,.17)]
NV=[spl(TRK,170),spl(SUP,120)]+[spl(b,60) for b in BRS]+[spl(PIN,100)]
def nerve():
    out=[];L0=[np.linalg.norm(np.diff(p,axis=0),axis=1).sum() for p in NV];base=[0,L0[0]]+[L0[0]+L0[1]]*3+[L0[0]]
    for i,(p,r0,r1) in enumerate(zip(NV,(.062,.040,.026,.026,.026,.042),(.054,.032,.014,.014,.014,.020))):
        m=tube(p,np.linspace(r0,r1,len(p)),12);k=len(p);u_=np.r_[0,np.linspace(0,1,k),1];rs=np.zeros((len(m.vertices),3));rs[:,0]=np.repeat(base[i]+u_*L0[i],12);rs[:,1]=i;out.append((m,rs))
    return trimesh.util.concatenate([o[0] for o in out]),np.concatenate([o[1] for o in out]),L0
# ------------------------------------------------ bones
def ring(c,x,y,rx,ry,ox=0,oy=0,k=28,p=1.):
    th=np.linspace(0,2*np.pi,k,endpoint=False);sg=lambda q:np.sign(q)*np.abs(q)**p;return c+x*(ox+rx*sg(np.cos(th)))[:,None]+y*(oy+ry*sg(np.sin(th)))[:,None]
def humerus():
    ts=np.linspace(-.02,1.0,90);I=lambda k,v:np.interp(ts,k,v);rL=I([-.02,.02,.08,.15,.24,.40,.44,.50,.70,.82,.92,.97,1.0,1.025],[.05,.17,.205,.165,.122,.128,.138,.115,.115,.155,.30,.315,.10,.08]);rA=I([-.02,.02,.08,.15,.24,.5,.75,.9,.97,1.0,1.025],[.05,.17,.19,.155,.120,.112,.100,.085,.105,.105,.04]);oL=I([0,.08,.2,.4,.44,.5,.9,1],[.03,.03,0,.0,.014,0,-.02,-.02]);R=[]
    for t,x,y,o in zip(ts,rL,rA,oL):
        r=ring(H0+a_*LH*t,LATE,ANT,x,y,o,0)
        if .2<t<.85:                       # the spiral groove under the nerve
            c=H0+a_*LH*t;i=np.argmin(np.abs((NV[0]-H0)@a_-LH*t));d=np.linalg.norm(r-NV[0][i],axis=1);r=r-(r-c)*(.20*np.exp(-(d/.10)**2))[:,None]
        R.append(r)
    hd=ball(tuple(H0+a_*LH*.045-LATE*.135+ANT*-.02),(.225,)*3);cp=ball(tuple(H0+a_*LH*1.0+LATE*.13+ANT*.03),(.125,)*3);tc=trimesh.creation.cylinder(radius=.115,segment=[H0+a_*LH*1.0-LATE*.02,H0+a_*LH*1.0-LATE*.21],sections=24);me=ball(tuple(H0+a_*LH*.945-LATE*.30-ANT*.02),(.09,.10,.08));return cat(loft(R),hd,cp,tc,me)
def longb(p,q,r,ra,rb,bow=0,bd=None,n_=40):
    x=np.linspace(0,1,n_)[:,None];P=p*(1-x)+q*x
    if bd is not None:P=P+bd*(np.sin(np.pi*x)*bow)
    s=x[:,0];rr=r*(1-.12*np.sin(np.pi*s))+(ra-r)*np.exp(-(s/.09)**2)+(rb-r)*np.exp(-((1-s)/.10)**2);rr[0]*=.6;rr[-1]*=.6;return tube(P,rr,14)
def bones():
    o=[humerus()]
    o.append(longb(fo(-.005,0,0,.14,.03),fo(.97,.13,.02),.088,.140,.175,.10,TH*.4+LATE*.6));      # radius
    o.append(longb(fo(-.10,0,0,-.05,-.13),fo(.965,-.16,.05),.080,.165,.10,.05,-ANT));o.append(ball(tuple(fo(-.07,0,0,-.05,-.12)),(.15,.15,.15)))                # ulna
    r=np.random.default_rng(2)
    for p,t,s in((.13,.17,.10),(.12,.02,.105),(.13,-.13,.095),(.17,-.20,.07),(.30,.24,.09),(.30,.12,.085),(.31,-.01,.105),(.30,-.15,.095)):o.append(ball(tuple(hn(p,t,.03)),(s*1.32,s*1.38,s*1.2)))
    for f in range(1,6):
        d=DP(f)*.015;js=[JB(f,1),JB(f,2),JB(f,3),TIP(f)]
        if f>1:o.append(longb(hn(.42,{2:.19,3:.03,4:-.10,5:-.21}[f],.04),js[0]+d,.052,.085,.088))
        for j in range(3):
            q=js[j+1] if j<2 else js[2]+(js[3]-js[2])*.82;o.append(longb(js[j]+d+(js[j+1]-js[j])*.04,q+d-(js[j+1]-js[j])*.04,.045-.006*j+(.010 if f==1 else 0),.074-.010*j,.066-.012*j))
    # collar bone and shoulder blade
    o.append(tube(spl([(.12,5.55,.62),(.55,5.72,.74),(1.05,5.80,.42),(1.50,5.72,.10)],30),np.interp(np.linspace(0,1,30),[0,.15,.8,1],[.12,.085,.075,.10]),12))
    gl=H0-LATE*.36+a_*.08;cor=[gl+np.array([-.10,.22,-.05]),np.array([.55,5.35,-.62]),np.array([.62,3.75,-.70]),gl+np.array([-.12,-.30,-.08])]
    G=[]
    for i in range(15):
        v=i/14;A1=cor[0]*(1-v)+cor[3]*v;A2=cor[1]*(1-v)+cor[2]*v
        if v>.5:A1=A1*(1-(v-.5)*1.7)+(cor[2]+np.array([.12,.1,.02]))*(v-.5)*1.7
        G.append((A1,A2))
    R=[]
    for A1,A2 in G:
        w=np.linspace(0,1,9)[:,None];mid=A1*(1-w)+A2*w+np.array([0,0,-.07])*np.sin(np.pi*w);th_=.035;R.append(np.concatenate([mid+[0,0,th_],mid[::-1]-[0,0,th_]]))
    o.append(loft(R));o.append(ball(tuple(gl),(.13,.24,.17)))
    o.append(tube(spl([(.60,5.02,-.74),(1.0,5.35,-.72),(1.40,5.62,-.40),(1.72,5.70,-.08),(1.80,5.62,.12)],30),np.linspace(.05,.10,30),12));o.append(tube(spl([gl+np.array([-.05,.25,.02]),gl+np.array([.0,.40,.30]),gl+np.array([.18,.30,.42])],16),.07,10))
    return cat(*o)
def muscles():
    """wrist and finger extensors: from the outer elbow to the back of the hand"""
    o=[];org=cyl_(.955,105,.30);Z=[]
    for i,(tt,dd,end,r) in enumerate([(.20,.20,[hn(.10,.13,.17),hn(.46,.17,.13)],.115),(.09,.26,[hn(.10,.06,.19),hn(.46,.03,.14)],.115),(-.03,.27,[hn(.10,.0,.20)],.135),(-.17,.21,[hn(.10,-.17,.16),hn(.46,-.22,.10)],.105)]):
        p=[org+a_*.05*i-DO*0+(-ANT)*.03*i,fo(.12,tt*.8,dd+.02,.05),fo(.30,tt,dd),fo(.52,tt*.9,dd*.86),fo(.72,tt*.7,dd*.72),fo(.92,tt*.6,dd*.66)]+end;P=spl(p,80);s=np.linspace(0,1,80);rr=np.interp(s,[0,.10,.30,.45,.62,.70,1],[.04,.085,r,r*.86,.045,.030,.026]);o.append(tube(P,rr,12));Z.append(s)
        if i==2:
            for f in(2,3,4,5):
                q=JB(f,1);o.append(tube(spl([hn(.10,.0,.20),hn(.45,{2:.12,3:.03,4:-.05,5:-.12}[f],.17),q+DP(f)*.115,(q+JB(f,2))/2+DP(f)*.095,JB(f,2)+DP(f)*.085],40),.022,8));Z.append(np.ones(40))
    rs=np.concatenate([np.repeat(np.r_[z[0],z,z[-1]],12 if len(z)==80 else 8) for z in Z]);R=np.zeros((len(rs),3));R[:,0]=rs;return cat(*o),R
BONE=hx('2a2018 4c3e2e 746048 9a8464 bca684 d6c4a0 e8dcbc f4ecd4 fcf8ea ffffff ffffff');MUS=hx('24060c 460c14 6e161c 942628 b83c36 d25848 e67c62 f4a484 fcc8ac ffe4d4 ffffff');GOLDP=hx('3a1c04 6c3a08 9c5e10 cc861c ecac30 fccc50 ffe27c fff0ac fffad8 ffffff ffffff')
def camth(th,cen,ppm):
    t=np.radians(th);d=np.cos(t)*ANT+np.sin(t)*LATE;d/=np.linalg.norm(d);up=-a_;return dict(R=np.stack([np.cross(up,d),up,d]),c=np.asarray(cen)*.1,ppm=ppm)
SC=lambda m:trimesh.Trimesh(np.asarray(m.vertices)*.1,m.faces,process=False)
def shoot(th,cen,ppm,ps,aon=10,w=300,h=520):
    cm=camth(th,cen,ppm);o=dict(th=th)
    d=render([(ps['skin'],None,BONE,'x','s')],cm,w,h,aon=1,aol=.05);zf=d['z'].astype(float);o['skin']=dict(m=d['m'],z=np.where(d['m'],zf,-9).astype(np.float16),nz=np.clip(d['N'][...,2],0,1).astype(np.float16))
    d=render([(ps['bone'],None,BONE,'skin','b')],cm,w,h,aon=aon,aol=.05,edge=.006);o['bone']=dict(im=d['im'],m=d['m'],z=d['z'].astype(np.float16))
    d=render([(ps['nerve'],ps['nr'],GOLDP,'gloss','n')],cm,w,h,aon=2,aol=.03,edge=.004,line=(50,22,4));o['nerve']=dict(m=d['m'],z=d['z'].astype(np.float16),v=np.clip(d['v'],0,.99).astype(np.float16),e=d['e'],u=d['A'][...,0].astype(np.float16),b=np.round(d['A'][...,1]).astype(np.int8))
    d=render([(ps['mus'],ps['mr'],MUS,'gloss','m')],cm,w,h,aon=4,aol=.03,edge=.004);o['mus']=dict(im=d['im'],m=d['m'],z=d['z'].astype(np.float16),s=d['A'][...,0].astype(np.float16));return o
def parts():
    nv,nr,L0=nerve();ms,mr=muscles();return dict(skin=skin(),bone=SC(bones()),nerve=SC(nv),nr=nr,mus=SC(ms),mr=mr),L0
CEN_F=H0+a_*(LH+LF+1.2)*.47;CEN_H=H0+a_*LH*.50
def comp(o,mus=0,bg=(10,16,34)):
    im=np.full(o['bone']['im'].shape,bg,np.uint8);s=o['skin'];k=s['m'];v=(1-s['nz'])**1.5;im[k]=(np.array([14,34,70])+v[k][:,None]*np.array([80,150,190])).clip(0,255)
    b=o['bone'];im[b['m']]=(b['im'][b['m']]*.75).astype(np.uint8);z=np.where(b['m'],b['z'],-9)
    if mus:m=o['mus'];k=m['m']&(m['z']>z);im[k]=m['im'][k]
    q=o['nerve'];k=q['m'];front=k&(q['z']>z);im[front]=GOLDP[(q['v'][front]*10).astype(int)];im[front&q['e']]=(50,22,4);h_=k&~front;im[h_]=(im[h_]*.8+np.array([60,40,0])*.5).astype(np.uint8);return im
if __name__=='__main__':
    t0=time.time();ps,L0=parts();print('L0',L0,time.time()-t0)
    if sys.argv[1]=='test':
        os.chdir('/home/claude/px');o=[shoot(th,CEN_F,640,ps,3) for th in(0,60,90,135,180)];cv2.imwrite(A_+'t2.png',np.concatenate([comp(x,i in(2,3)) for i,x in enumerate(o)],1)[...,::-1])
        o=[shoot(th,CEN_H,1500,ps,3) for th in(0,90,140,180,220)];cv2.imwrite(A_+'t3.png',np.concatenate([comp(x) for x in o],1)[...,::-1]);print(time.time()-t0)
    else:
        P=dict(L0=L0)
        for nm,c,p in(('full',CEN_F,640),('hum',CEN_H,1500)):
            P[nm]=[shoot(th,c,p,ps,10) for th in (range(70,186,5) if nm=='full' else range(0,186,5))];print(nm,time.time()-t0,flush=True)
        pickle.dump(P,open(A_+'arm.pkl','wb'))
