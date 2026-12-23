"""her sunny kitchen: marigold wall, a window on a green lawn, a white chair, a turquoise bin; always clothed, scarf on"""
import sys;sys.path.insert(0,'/home/claude/px/vid/mownlawn')
import geo as G0
G0.RAW.setdefault('foot2',None)
from ward import *
T0=time.time();HERE='/home/claude/px/vid/mownlawn/'
SK_=hx('2e100c 50221a 78402c 9a5a3e b87856 d2966e e6b48c f2ceaa fae2c8 fff2e2 ffffff')
COB=hx('060a2a 0c1446 142268 1c348c 284ab0 3c66ce 5a86e2 82a8f0 aecaf8 d8e6fd ffffff');PEA=hx('1c2440 333e60 505c82 727ea2 949fbe b2bbd4 ccd3e4 e0e5f0 f0f3f9 fbfcff ffffff')
IVO=hx('3a2c4a 5c4a6c 80708e a294ac c0b4c6 d8cfdb e8e2ea f4f0f4 fcfafc ffffff ffffff');GRA=hx('16062a 2a0e48 421a68 5c2a88 783ea6 9458c0 ae78d4 c89ce6 e0c2f4 f2e4fc ffffff')
MAR=hx('4a1e04 74340a a05010 c87018 e69024 f6ae3c fcc75c ffdc84 ffecae fff7d8 ffffff');TUR=hx('02201e 063a38 0a5654 107674 1c9894 38b8b0 66d2c8 9ae6dc caf4ee eefcfa ffffff')
WHT=hx('3a3c54 585c76 7a8098 9ca2b6 bac0ce d2d7e0 e4e8ee f2f4f8 fcfdff ffffff ffffff');TIL=hx('14283a 244256 3a6072 588290 7ca4ac a0c2c4 c0d8d6 d8e8e4 ecf4f0 fafdfb ffffff');TER=hx('2a0a0a 4a1612 70281c 963e28 b85838 d2764e e4966e f0b694 f8d6bc feeee0 ffffff')
SKY=hx('3a8ac0 4a9ace 5caada 70bae4 86c8ec 9cd4f2 b2dff6 c8e9fa dcf2fc effaff ffffff');LEA=hx('04200c 0a3a14 125a1e 1c7a28 2e9a36 4cb84a 74d064 a0e288 caf0b4 ecfadc ffffff')
FLR=-.60;BZ=-.02;ZW=-.62;WX=(.16,.88);WY=(.46,1.30)
RAW['m_slv']=shell(lambda c:isarm(c)&(c[:,1]>.105)&(c[:,1]<.60),lambda v:.007+.007*(1-ss_(v[:,1],.12,.25))-.004*ss_(v[:,1],.50,.58),10)
RAW['b_tee']=shell(lambda c:(isarm(c)&(c[:,1]>.36))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.006+.020*np.clip((.60-v[:,1])/.3,0,1),12)
def flatchest(v):
    """loose top: one smooth front"""
    v=np.asarray(v,float).copy();x,y,z=v.T;zp=np.interp(y,[-.05,.1,.3,.45,.55,.63],[.115,.118,.122,.118,.095,.06])*np.sqrt(np.clip(1-(x/.215)**2,0,1));k=(z>.0)&(np.abs(x)<.17);w=np.clip((.17-np.abs(x))/.05,0,1);v[:,2]=np.where(k,z*(1-w)+zp*w,z);return v
def bump(v,A=.215):
    v=np.asarray(v,float).copy();k=v[:,2]>-.02;w=np.exp(-((v[:,0]/.128)**2+((v[:,1]-.175)/.125)**2))*k;v[:,2]+=A*w;v[:,1]+=-.012*w;return v
def bib(P,pal,nm):
    def f(u,v):
        a=(u-.5)*math.radians(330);sd=abs(math.sin(a));y=lp(.648,.400+.035*sd+.010*math.sin(u*37),v);g=v**.7;Y_=[.36,.42,.48,.53,.57,.60,.63,.65]
        rx=np.interp(y,Y_,[.256,.258,.256,.250,.235,.200,.135,.092]);rz=np.interp(y,Y_,[.190,.190,.186,.176,.156,.132,.110,.098]);q_=(.010*math.sin(a*7+y*22)+.006*math.sin(a*15-y*30))*g;q=.80;return ((rx+q_)*math.copysign(sd**q,math.sin(a)),y,(rz+q_)*math.copysign(abs(math.cos(a))**q,math.cos(a))-.015)
    b=grid(f,150,44);bv=np.asarray(b.vertices,float);Z0=(0,0,0);return (trimesh.Trimesh(poser(dict(P,shL=Z0,shR=Z0,elL=Z0,elR=Z0))(bv,'b_tee'),b.faces,process=False),bv,pal,'cloth',nm)
def lap(P,ph=0.):
    """long skirt over the knees, down to the shins"""
    s_=np.linspace(0,1,70);S_=[0,.10,.42,.56,1];pth=lambda s:np.array([0,np.interp(s,S_,[.13,.03,.030,-.02,-.44]),np.interp(s,S_,[-.01,.03,.37,.445,.47])]);C=gaussian_filter(np.array([pth(s) for s in s_]),(2.5,0),mode='nearest');T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);th=np.linspace(0,2*np.pi,90,endpoint=False);R_=[]
    for i,s in enumerate(s_):
        n=np.cross(T[i],[1,0,0]);n/=np.linalg.norm(n);rx_=np.interp(s,S_,[.18,.205,.205,.205,.235]);rn=np.interp(s,S_,[.13,.118,.100,.105,.125]);f=(.012*np.sin(th*7+s*6+ph)+.007*np.sin(th*13-s*11))*min(1,s*3);R_.append(C[i]+np.outer((rx_+f)*np.sin(th),[1,0,0])+np.outer((rn+f)*np.cos(th),n))
    m=loft(R_);v=np.asarray(m.vertices);return trimesh.Trimesh(P.get('sc',1.)*(v*np.array([P.get('sx',1),1,1])@rot(*P['rroot']).T)+np.array(P['root']),m.faces,process=False),v
def lady(P,hij=COB,dr=PEA,preg=False,skn=SK_,ph=0.):
    P=dict(dict(sc=.95,sx=.80,twL=0.,twR=0.),**P);R=[pose('f_skin',P,skn,'skin','fskin'),pose('f_hijab',P,hij,'cloth','hijab'),armcut('h_skinc',P,skn,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,dr,'cloth',lambda c:c[:,1]>-9),bib(P,hij,'bib')]
    m=RAW['b_tee'];v=np.asarray(m.vertices,float);v2=flatchest(v);v2=bump(v2) if preg else v2;R.append((trimesh.Trimesh(poser(P)(v2,'b_tee'),m.faces,process=False),v,dr,'cloth','top'))
    a,b=lap(P,ph);R.append((a,b,dr,'cloth','lap'));R.append(pose('h_trou',P,dr,'cloth','trou'));R.append(pose('h_boot',P,hij,'x','shoe'));return R
def room_():
    P=[];b=[];g=.30
    for i in range(-9,10):
        for k in range(-3,9):b.append((BX(i*g+.006,(i+1)*g-.006,FLR-.02,FLR,k*g+.006,(k+1)*g-.006),(i+k)%2))
    P+=[(BX(-3,3,FLR-.06,FLR-.006,ZW,2.6),None,P2['dark'],'x','grout'),(cat(*[m for m,q in b if q]),None,TER,'gloss','t1'),(cat(*[m for m,q in b if not q]),None,WHT,'gloss','t2')]
    P.append((cat(BX(-3,WX[0],.22,3,ZW-.10,ZW),BX(WX[1],3,.22,3,ZW-.10,ZW),BX(WX[0],WX[1],.22,WY[0],ZW-.10,ZW),BX(WX[0],WX[1],WY[1],3,ZW-.10,ZW)),None,MAR,'wall','wall'))
    P.append((BX(-3,3,FLR,.22,ZW-.10,ZW-.004),None,P2['dark'],'x','dgap'));z=.147
    P.append((cat(*[rbox(i*z+.004+(z/2 if j%2 else 0),(i+1)*z-.004+(z/2 if j%2 else 0),FLR+.10+j*.0725+.003,FLR+.10+(j+1)*.0725-.003,ZW-.02,ZW+.008,.006,1) for i in range(-34,20) for j in range(10)]),None,TUR,'gloss','dado'));P.append((cat(BX(-3,3,.205,.235,ZW,ZW+.02),BX(-3,3,FLR,FLR+.10,ZW,ZW+.016)),None,WHT,'x','trim'))
    cx=(WX[0]+WX[1])/2;P.append((cat(BX(WX[0]-.05,WX[0],WY[0]-.05,WY[1]+.05,ZW-.06,ZW+.03),BX(WX[1],WX[1]+.05,WY[0]-.05,WY[1]+.05,ZW-.06,ZW+.03),BX(WX[0]-.05,WX[1]+.05,WY[1],WY[1]+.05,ZW-.06,ZW+.03),rbox(WX[0]-.09,WX[1]+.09,WY[0]-.05,WY[0],ZW-.06,ZW+.10,.012,2),BX(cx-.013,cx+.013,WY[0],WY[1],ZW-.07,ZW-.03),BX(WX[0],WX[1],.99,1.012,ZW-.07,ZW-.03)),None,WHT,'x','win'))
    P.append((BX(-2,4,-1,3,-2.6,-2.55),None,SKY,'flatc','sky'));P.append((grid(lambda u,v:(lp(-1.4,3.4,u),.56+.10*math.sin(u*5+1)-.30*v,-2.5+1.7*v),60,20),None,LEA,'cloth','garden'));P.append((cat(*[ball((x,y,-2.2),(r,r*.9,r)) for x,y,r in((.62,.92,.20),(.86,.86,.16),(1.7,.88,.24),(2.02,.80,.18))]),None,LEA,'cloth','bush'))
    # pot with grass on the sill
    px=WX[1]-.17;P.append((lathe([(.001,0),(.045,0),(.058,.09),(.062,.09),(.062,.105),(.05,.105),(.05,.09),(.001,.09)],28,None,(px,WY[0],ZW+.035)),None,TER,'x','pot'));r=np.random.default_rng(3);lv=[]
    for i in range(46):
        a=r.uniform(0,6.28);q=r.uniform(0,.042);L=r.uniform(.09,.15);bn=r.uniform(-.03,.03);x0,z0=px+q*math.cos(a),ZW+.035+q*math.sin(a);lv.append(cyl((x0,WY[0]+.09,z0),(x0+bn,WY[0]+.09+L,z0+.3*bn),.0045,5))
    P.append((cat(*lv),None,LEA,'x','grass'));return P
def chair():
    x=0;s=-.11;P=[(rbox(-.23,.23,s-.045,s,-.24,.22,.02,4),None,WHT,'gloss','seat')];P.append((cat(*[cyl((a*.20,s-.03,.18),(a*.215,FLR,.20),.016) for a in(-1,1)],*[cyl((a*.20,.52,-.27),(a*.205,FLR,-.22),.017) for a in(-1,1)],*[cyl((-.20,y,-.255),(.20,y,-.255),.013) for y in(.10,.28,.50)],*[cyl((a*.07,.12,-.255),(a*.07,.50,-.262),.010) for a in(-1.7,-.6,.6,1.7)]),None,WHT,'gloss','legs'));return P
def bin_(x,z,op=0.,sc=1.):
    r=.13*sc;h=.36*sc;a=math.radians(-78*op);b=lathe([(.001,.004),(r*.86,.004),(r*.90,.02),(r,h),(r*1.05,h),(r*1.05,h+.018*sc),(r*.93,h+.018*sc),(r*.93,h-.02),(r*.84,.05),(.001,.05)],44,None,(x,FLR,z));l=lathe([(r*1.05,0),(r*1.05,.016*sc),(r*.8,.05*sc),(r*.3,.066*sc),(.001,.068*sc)],44);v=np.asarray(l.vertices)-[0,0,-r*1.05];c,s_=math.cos(a),math.sin(a);v=np.stack([v[:,0],v[:,1]*c-v[:,2]*s_,v[:,1]*s_+v[:,2]*c],1)+[x,FLR+h+.02*sc,z-r*1.05]
    return [(b,None,TUR,'gloss','bin'),(trimesh.Trimesh(v,l.faces,process=False),None,WHT,'gloss','lid'),(cat(rbox(x-.03*sc,x+.03*sc,FLR+.012,FLR+.028,z+r*.8,z+r*1.35,.006,2)),None,WHT,'gloss','ped')]
SIT=dict(root=(0,-.115+.10,BZ-.02),rroot=(0,0,0),hipL=(-86,0,-3),hipR=(-86,0,3),knL=(80,0,0),knR=(80,0,0),anL=(4,0,0),anR=(4,0,0),waist=(2,0,0),neck=(4,0,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-46,0,0),elR=(-46,0,0),sc=.95,sx=.80)
PL0=[((-1.7,2.4,2.2),2.7,.32),((.55,1.05,-.55),1.3,.22),((1.9,1.2,1.7),2.2,.4)]
def day(d):
    e=d['e'];L=d['PL'];a=pal_(d,.12+.72*d['v']+.20*np.minimum(L[0]*1.3,1))*(np.array((.52,.52,.66))+q8(np.minimum(L[0]*1.35,1.2))*np.array((.52,.46,.30))+q8(np.minimum(L[1]*1.2,1.))*np.array((.26,.24,.10))+q8(np.minimum(L[2],1.))*np.array((.10,.09,.12)))
    nm=np.array(d['names']+['']);p=nm[d['pid']];i=[j for j,n in enumerate(d['names']) if n=='bib']
    if i:
        k=np.isin(p,['top','m_slv'])&(d['A'][...,1]>.43+.012*np.sin(d['A'][...,2]*60));q=dict(d,pid=np.where(k,i[0],d['pid']));q.pop('ovm',None);b=pal_(q,.12+.72*d['v']+.20*np.minimum(L[0]*1.3,1))*(np.array((.52,.52,.66))+q8(np.minimum(L[0]*1.35,1.2))*np.array((.52,.46,.30)));a[k]=b[k];c=k|(p=='bib');e=e&~(c&np.roll(c,1,0)&np.roll(c,-1,0)&np.roll(c,1,1)&np.roll(c,-1,1))
        t=k&~(np.roll(c,-1,0)&np.roll(c,-2,0));a[t]*=.4
    a=np.where(e[...,None],a,(a-120)*1.20+132);k=np.isin(p,['sky','garden','bush']);a[k]=np.clip(a[k]*1.25+18,0,255);a[e]=a[e]*.10+np.array([16,8,24])
    return dict(im=np.clip(a,0,255).astype(np.uint8),her=np.isin(p,['fskin','hijab','h_skinc','m_slv','bib','top','lap','trou','shoe']),chair=np.isin(p,['seat','legs']))
def go(parts,cam,aon=11,**kw):
    d=render(parts,cam,aon=aon,aol=.3,edge=.02,pls=PL0)
    if 'fskin' in d['names']:paint(d,**dict(dict(o=1.,mouth=0.,brow=0.,who='fskin',bd=False,gaze=0.,gy=0.),**kw))
    return day(d)
def sh(L,f,k=1.4):cv2.imwrite(HERE+f,cv2.resize(np.concatenate([o['im'] for o in L],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
CW=camera(-20,11,222,(-.05,.24,0));CP=camera(-62,8,290,(.02,.34,.16))
def lapd(P,side,x,z,y=.075):
    """a hand resting on the lap"""
    s=1 if side=='L' else -1;return hold2(P,np.array([x,y,z]),side,(-s*.45,-.10,1.),(0,-1,0))
if __name__=='__main__':
    A=sys.argv[1:];f=A_+'pose.pkl';M=lambda a,b,k:mix(a,b,k)
    if 'pose' in A:
        old=pickle.load(open(f,'rb')) if os.path.exists(f) else None
        if old:N_,S1,S2,_=old
        else:N_=lapd(lapd(SIT,'L',.09,.30),'R',-.09,.30)
        if not old:
            S1=dict(SIT,root=(-.035,-.115+.112,BZ+.01),rroot=(0,14,7),waist=(9,-10,-10),neck=(8,-8,-6),hipL=(-84,0,3),hipR=(-86,0,9));S1=lapd(lapd(S1,'L',.12,.24,.09),'R',-.12,.26,.08)
            S2=dict(SIT,root=(.045,-.115+.112,BZ+.0),rroot=(0,-14,-7),waist=(12,10,10),neck=(10,10,6),hipL=(-86,0,-9),hipR=(-84,0,-3));S2=lapd(lapd(S2,'L',.13,.26,.08),'R',-.10,.24,.09)
        PR_=dict(SIT,waist=(-2,0,0),neck=(12,0,0));bl=lambda y:poser(PR_)(bump(np.array([[-.01,y,.12]])),'b_tee')[0]
        PR_=hold2(PR_,bl(.28)+[0,.030,.012],'R',(1,-.05,.25),(0,-1,-.5));PR_=hold2(PR_,bl(.09)+[.02,-.005,.035],'L',(-1,-.12,.2),(0,.3,-1))
        pickle.dump((N_,S1,S2,PR_),open(f,'wb'));print('pose',time.time()-T0,flush=True)
    N_,S1,S2,PR_=pickle.load(open(f,'rb'));base=room_()+chair()
    if 'q' in A:sh([go(base+bin_(-.56,.02)+lady(N_),CW,5),go(base+bin_(-.56,.02)+lady(S1),CW,5,brow=-1.),go(base+bin_(-.56,.02)+lady(S2),CW,5,brow=-1.),go(base+lady(PR_,IVO,GRA,True),CP,5,brow=.1)],'t/k.png');print(time.time()-T0)
    if 'all' in A:
        o={};B_=base+bin_(-.56,.02);seq_=[(N_,0,.1,0),(N_,0,.05,0),(M(N_,S1,.35),0,1.,-.4),(M(N_,S1,.75),0,1.,-.9),(S1,0,1.,-1.),(M(S1,S2,.33),0,.5,-1.),(M(S1,S2,.67),0,.9,-1.),(S2,0,1.,-1.),(M(S2,S1,.4),0,1.,-1.)]
        o['sit']=[]
        for i,(P,_,e,b) in enumerate(seq_):o['sit'].append(go(B_+lady(P,ph=i*.4),CW,12,o=1. if i==0 else e,brow=b));print(i,time.time()-T0,flush=True)
        o['preg']=[go(base+lady(PR_,IVO,GRA,True),CP,12,o=e,brow=.1) for e in(1.,.05)];pickle.dump(o,open(A_+'kit.pkl','wb'));sh(o['sit'][::2]+o['preg'][:1],'t/k.png',1.);print(time.time()-T0)

    if 'preg' in A:o=pickle.load(open(A_+'kit.pkl','rb'));o['preg']=[go(base+lady(PR_,IVO,GRA,True),CP,12,o=e,brow=.1) for e in(1.,.05)];pickle.dump(o,open(A_+'kit.pkl','wb'));sh(o['preg'],'t/k2.png',1.5)
