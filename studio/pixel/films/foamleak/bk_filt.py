"""the kidney filter cut open (blood above, urine below), protein pieces, the leaking vessel, his liver, the deep calf vein, the drip bag"""
import sys;sys.path[:0]=['/home/claude/px/vid/foamleak/w']
from leg import *
import cab,leg
A_='/home/claude/px/vid/foamleak/a/';TT='/home/claude/px/vid/foamleak/t/';cab.A_=A_;cab.TT=TT
ROS=hx('2a0612 501022 7e1c34 aa3044 cc4c54 e47064 f49880 fcc0a2 fee0c8 fff4e8 ffffff')
GBM=hx('2e1a08 583410 88561c b47e2c d8a63e f0ca60 fce48e fff4c0 fffce8 ffffff ffffff')
VIO=hx('0e0824 20124a 381f76 5432a0 744cc4 966ee0 b694f2 d2bafa e8dcfe f8f2ff ffffff')
XS=(-1.22,-.40,.40,1.22)
WH=lambda g:[lp(.055,w,g) for w in(.215,.25,.20,.235)]
def blk(x0,x1,y0,y1,z0,z1,f):
    """block with waved faces : swept in z"""
    n=70;R_=[]
    for z in np.linspace(z1,z0,n):R_.append(f(z))
    return loft(R_)
def rr(x0,x1,y0,y1,r,n=9):
    P=[]
    for cx,cy,a0 in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):
        for a in np.radians(np.linspace(a0,a0+90,n)):P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return np.array(P)
def wall(g):
    W_=WH(g);ed=[-3.2]+[v for x,w in zip(XS,W_) for v in(x-w,x+w)]+[3.2];P=[];caps=[]
    for i in range(5):
        a,b=ed[2*i],ed[2*i+1];wx=lambda z,s,a=a,b=b:.028*np.sin(z*3.1+i*2+s)
        for nm,pal,y0,y1,ins,rad in(('endo',ROS,.27,.60,.0,.13),('gbm',GBM,-.02,.27,-.035,.05),('foot',VIO,-.52,-.02,.05,.20)):
            def f(z,y0=y0,y1=y1,ins=ins,rad=rad,nm=nm):
                q=rr(a+ins+wx(z,0),b-ins+wx(z,1),y0,y1,min(rad,(y1-y0)/2-.005));bump=(.10*np.exp(-((z+.75+.4*(i%2))/.30)**2)+.02*np.sin(z*4+i))*(q[:,1]>(y0+y1)/2) if nm=='endo' else -.10*np.exp(-(((q[:,0]-(a+b)/2)/((b-a)*.32))**2))*(q[:,1]<(y0+y1)/2)*(.7+.3*np.sin(z*5+i)) if nm=='foot' else 0
                return np.stack([q[:,0],q[:,1]+bump,np.full(len(q),z)],1)
            m=blk(a,b,y0,y1,-2.6,0,f);q=f(0.)+[0,0,.006];n_=len(q);m=cat(m,trimesh.Trimesh(np.concatenate([q,[q.mean(0)]]),[[j,(j+1)%n_,n_] for j in range(n_)],process=False));P.append((m,np.asarray(m.vertices),pal,'gloss' if nm!='gbm' else 'x',nm))
    # the net across each gap: whole when healthy, torn when sick
    st=[];r=np.random.default_rng(4)
    for x,w in zip(XS,W_):
        for z in np.arange(-.03,-2.5,-.13):
            cut=0 if g<.05 else lp(.0,.66,g)*r.uniform(.8,1.25)
            for sd in(-1,1):
                a=x+sd*(w+.02);b=x+sd*w*cut
                if abs(a-b)>.01:st.append(tubeA(spl([(a,.10,z),((a+b)/2,.10-.03-.05*g,z),(b,.10-.13*g*r.uniform(.2,1.4),z+.02*r.normal())],8),np.full(8,.017),np.full(8,.017),6)[0])
    P.append(V(GBM[4:],cat(*st),'x','net'));return P
CW_=camera(0,24,104,(0,-.12,0))
def filt(g,ao,cam=CW_):
    d=render(wall(g),cam,aon=ao,aol=.45,edge=.05,pls=[((-1.6,2.6,1.6),4.2,.35),((1.2,-1.6,1.4),2.6,.3)]);nm=np.array(d['names']+['']);p=nm[d['pid']].astype(str);A=d['A'];v=d['v'];fr=A[...,2]>-.012
    n=vn(A,9,3);n2=vn(A,26,5);v=np.where(p=='gbm',v*.8+.10+.12*np.sin(A[...,1]*70+4*n)*(.6+.4*n2)+.05*(np.sin(A[...,0]*40+A[...,2]*30+6*n)>.7),v);v=np.where(p=='endo',v+.05*n2+.03*n,v);v=np.where((p=='foot'),v+.045*n2,v);v=np.where(fr&(p!='net'),v*.72+.24+.05*n2,v)
    L=[np.minimum(q*1.4,1.3) for q in d['PL']];d['v']=np.clip(.05+.72*v+.24*np.minimum(L[0],1),0,.99);im=pal_(d,d['v'])*(np.array([.70,.66,.80])+q8(L[0])*np.array([.36,.32,.20])+q8(L[1])*np.array([.34,.26,.08]))
    nuc=fr&(p=='endo');z=np.zeros_like(fr);W_=WH(g);ed=[-3.2]+[k for x,w in zip(XS,W_) for k in(x-w,x+w)]+[3.2]
    for i in range(5):
        cx=(max(-1.7,ed[2*i])+min(1.7,ed[2*i+1]))/2;z|=(((A[...,0]-cx)/min(.20,.26*(min(1.7,ed[2*i+1])-max(-1.7,ed[2*i]))))**2+((A[...,1]-.44)/.085)**2<1)
    for q_ in('endo','gbm','foot'):
        k=fr&(p==q_);D=cv2.distanceTransform(k.astype(np.uint8),cv2.DIST_L2,3);gy,gx=np.gradient(cv2.GaussianBlur(np.minimum(D,9).astype(np.float32),(0,0),1.6));l=np.clip((gx+gy)*46,-46,46);im[k]=(im[k]*(.80 if q_!='gbm' else .86)+l[k][:,None]*[1,.8,.8])
    k=nuc&z;im[k]=im[k]*np.array([.52,.34,.72]);k=fr&(p=='foot');rng=np.random.default_rng(2)
    for _ in range(46):cx,cy=rng.uniform(-1.6,1.6),rng.uniform(-.45,-.1);q=k&(np.hypot(A[...,0]-cx,A[...,1]-cy)<.022+.012*rng.uniform());im[q]=im[q]*.55+np.array([110,90,120])
    im[d['e']]=im[d['e']]*.12+np.array([16,4,18]);return dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],gap=[pt(cam,[(x,.1,-.05)])[0]+(w*cam['ppm'],) for x,w in zip(XS,W_)])
# ---------------------------------------------------------------- protein pieces
GO=hx('3a1c02 6c3a06 a0620c d08c18 f0b42c fcd454 fee88a fff6c4 fffdec ffffff ffffff');GR_=hx('02261c 064534 0c6a4c 169468 30bc84 62daa4 9af0c6 ccfae2 f0fff8 ffffff ffffff')
def lump(seed,sp):
    s=trimesh.creation.icosphere(4);v=np.asarray(s.vertices);r=np.zeros(len(v));
    for c,q in sp:
        c=np.array(c,float);b=v@c;h=b*b-c@c+q*q;r=np.maximum(r,np.where(h>0,b+np.sqrt(np.maximum(h,0)),0))
    r=np.log(np.exp(9*r)+np.exp(9*.3))/9;r*=1+.045*vn(v,3.4,seed)+.02*vn(v,9,seed+1);m=trimesh.Trimesh(v*r[:,None],s.faces,process=False);return m
ALB=lump(3,[((-.42,.22,0),.62),((.42,.22,.05),.62),((0,-.40,0),.62),((0,.1,.1),.6)]);ATH=lump(8,[((-.5,.05,0),.46),((.1,.12,0),.52),((.62,-.12,.1),.34)])
def spin(m,pal,sz,n=10,ao=8):
    o=[]
    for i in range(n):
        a=rot(i*36,i*36*1.0,i*36);q=trimesh.Trimesh(np.asarray(m.vertices)@a.T,m.faces,process=False);d=render([(q,np.asarray(m.vertices),pal,'gloss','a')],camera(0,0,sz/2.5,(0,0,0)),w=sz,h=sz,aon=ao,aol=.5,edge=.3);d['v']=np.clip(.10+.95*d['v'],0,.99);im=np.clip(pal_(d,d['v']),0,255).astype(np.uint8);k=d['m'];e=dil_(k)&~k;im[e]=(30,14,6) if pal is GO else (2,26,24);o.append((im,k|e))
    return o
dil_=lambda m:cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0
# ---------------------------------------------------------------- a small vessel lying across, front half cut away
def vessel(ao):
    R=lambda x:.80+.05*np.sin(x*1.3)
    tun=grid(lambda u,v:(lambda x,a:(x,R(x)*math.cos(a)+.06*math.sin(x*.9),-R(x)*math.sin(a)))(lp(-2.2,2.2,u),lp(0,math.pi,v)),150,60);P=[(tun,np.stack([np.repeat(np.linspace(-2.2,2.2,150),60),np.tile(np.linspace(0,math.pi,60),150),np.zeros(9000)],1),ROS,'x','lin')]
    for sd,a in((0,0),(1,math.pi)):
        for j in range(9 if sd else 9):      # cut cells of the wall, small gaps between them
            x0=-2.32+j*.52+.13*sd;xs=np.linspace(x0+.022,x0+.498,26);u=np.linspace(0,1,26);h=.075+.075*np.sin(np.pi*u)**.6;sg=1 if a==0 else -1;Y=sg*R(xs)+.06*np.sin(xs*.9);C_=np.stack([xs,Y+sg*.05,0*xs],1);m,A=tubeA(C_,h,np.full(26,.07)*np.sin(np.pi*np.clip(u,.03,.97))**.4,18);P.append((m,A,ROS[1:],'gloss','cut'))
    d=render(P,camera(0,5,88,(0,0,0)),aon=ao,aol=.5,edge=.05,pls=[((-1.6,1.6,1.8),3.4,.4)]);nm=np.array(d['names']+['']);p=nm[d['pid']].astype(str);A=d['A'];v=d['v']
    wy=A[...,1]*1.9+.16*np.sin(A[...,0]*4.2)+.10*vn(A,2.,8);u=A[...,0]*1.25+.5*(np.floor(wy)%2)+.18*np.sin(A[...,1]*5+A[...,0]);g=(np.abs(u-np.round(u))<.03)|(np.abs(wy-np.round(wy))<.045);v=np.where(p=='lin',v*.62+.0-.10*g+.05*vn(A,6,3),v);d['v']=np.clip(v+.10*d['PL'][0],0,.99);im=pal_(d,d['v']);n_=(p=='cut')&(((A[...,2]-.5)/.19)**2+(A[...,0]/.6)**2<1);im[n_]=im[n_]*np.array([.5,.34,.7]);im[d['e']]=im[d['e']]*.15+np.array([16,2,14]);return dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],lum=p=='lin')
# ---------------------------------------------------------------- the drip bag
CLR=hx('10262e 224048 3c626a 5c868c 82aaae a8caca cce4e2 e6f4f2 f8fefd ffffff ffffff')
def bag(ao):
    L=rbox(-.30,.30,-.42,.48,-.10,.10,.095,6);v=np.asarray(L.vertices).copy();v[:,2]*=1-.45*np.clip((v[:,1]-.1)/.4,0,1);v[:,0]*=1-.10*np.clip((-.2-v[:,1])/.25,0,1);L=trimesh.Trimesh(v,L.faces,process=False)
    P=[(L,v,CLR,'gloss','bag'),V(CLR[2:],rbox(-.31,.31,.44,.52,-.03,.03,.02,3),'gloss','top'),V(K.CREAM,rbox(-.22,.22,-.12,.22,.078,.106,.012,4),'x','lab'),V(K.STL,cat(cyl((0,.80,0),(0,1.6,0),.022),trimesh.Trimesh(np.asarray((t_:=trimesh.creation.torus(.055,.014,40,10)).vertices)+[0,.545,0],t_.faces,process=False),cyl((0,.54,0),(0,.82,0),.012)),'gloss','hk')]
    P.append(V(CLR,cat(cyl((0,-.42,0),(0,-.54,0),.035),cyl((0,-1.02,0),(0,-3,0),.022)),'gloss','tub'));P.append(V(CLR,cyl((0,-.52,0),(0,-1.02,0),.075,40),'gloss','cham'))
    d=render(P,camera(-9,2,205,(0,-.28,0)),aon=ao,aol=.3,edge=.02,pls=[((-1.4,1.4,1.8),2.6,.4)]);nm=np.array(d['names']+['']);p=nm[d['pid']].astype(str);A=d['A'];d['v']=np.clip(d['v']*.9+.12*d['PL'][0]+.03,0,.99);im=pal_(d,d['v']);im[d['e']]=im[d['e']]*.12+np.array([6,10,20]);return dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],p=np.select([p=='bag',p=='lab',p=='cham',p=='tub'],[1,2,3,4],0).astype(np.uint8),A=A.astype(np.float16),v=d['v'].astype(np.float16))
def liver(ao):
    d=organ.sprite([('liver','.','liver','lobe')],w=300,h=300,ext=.215,cen=(-.038,.365,.01),yaw=-6,pitch=6,aon=ao);return {k:v for k,v in d.items() if k!='pix'}
def go(n,o,k=2):
    dump(n,o);L=o if isinstance(o,list) else [o];r=[]
    for a in L:
        i,m=(a if isinstance(a,tuple) else (a['im'],a.get('m',a['im'].any(-1))));b=i.copy();b[~m]=(40,34,66);r.append(b)
    cv2.imwrite(TT+n+'.png',cv2.resize(np.concatenate(r,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao=4 if q else 14
    if 'filt' in A:go('filt',[filt(g,ao) for g in((0,1) if q else np.linspace(0,1,7))],1.4)
    if 'fclose' in A:
        cam=camera(20,15,190,(.42,-.02,-.2));o=filt(1.,ao,cam);o['path']=[[pt(cam,[(x,y,-.12)])[0] for y in np.linspace(1.5,-1.6,40)] for x in XS];go('fclose',o)
    if 'tab' in A:
        m=trimesh.creation.cylinder(radius=1.,height=.42,sections=80).subdivide().subdivide().subdivide();v=np.asarray(m.vertices)[:,[0,2,1]].copy();r=np.hypot(v[:,0],v[:,2]);v[:,1]*=1-.35*np.clip(r-.72,0,1)/.28;v[:,1]-=.10*(np.abs(v[:,0])<.05)*(v[:,1]>0);m=trimesh.Trimesh(v,m.faces,process=False)
        d=render([(m,v,K.CREAM,'x','t')],camera(24,38,46,(0,0,0)),w=110,h=110,aon=ao,aol=.4,edge=.1);i=pal_(d,np.clip(d['v']*1.05+.08,0,.99));i[d['e']]=(30,20,40);go('tab',(np.clip(i,0,255).astype(np.uint8),d['m']),4)
    if 'mol' in A:
        o=dict(alb=spin(ALB,GO,38),albL=spin(ALB,GO,60),ath=spin(ATH,GR_,30),athL=spin(ATH,GR_,96));dump('mol',o);cv2.imwrite(TT+'mol.png',cv2.resize(np.concatenate([np.pad(i,((0,96-i.shape[0]),(0,4),(0,0))) for k in o for i,_ in o[k][:3]],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
    if 'ves' in A:go('ves',vessel(ao))
    if 'bag' in A:go('bag',bag(ao))
    if 'liv' in A:go('liv',liver(ao+8))
    if 'vein' in A:
        leg.ROSE=hx('0c0820 1c1040 341c62 52307e 724896 9466ac b48ac4 d2b2da ead6ec f8f0fa ffffff');leg.ADV=hx('04201e 0a3a36 145a52 24806e 3ea68c 66c6a8 96dec4 c4f0de e8fcf4 ffffff')
        go('macro',[vein(0,x,x,camera(0,8,138,(.38,YU+1.02,0)),ao) for x in(.34,.24)],2)
    if 'calf' in A:
        o=dict(L=calf(0,CC,ao),rim=skinrim(CC),ptv=pt(CC,spl(PTV,80)),fem=pt(CC,spl(FEMV,60)[30:]));dump('calf',o);cv2.imwrite(TT+'calf.png',o['L']['im'][...,::-1])
