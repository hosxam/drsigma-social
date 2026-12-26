"""blue tiled bathroom: his two calves (trousers rolled to the knee), the man on a stool, the bowl from above"""
import sys;sys.path[:0]=['/home/claude/px/vid/foamleak/w']
from home import *
import cab,home
A_='/home/claude/px/vid/foamleak/a/';TT='/home/claude/px/vid/foamleak/t/'
SK=hx('20090a 3c1814 5c2a1e 7e402a a05a3a be764e d49468 e6b48a f4d2b0 fceada ffffff')
PUR=hx('100820 20123e 341f60 4a3084 6446a6 8262c2 a284d8 c0a8ea dccdf6 f0e8fd ffffff')
TIL=hx('0c1c46 143066 1e4688 2c60aa 4480c6 66a0da 8cbcea b0d6f4 d2eafa ecf8fe ffffff')
NVY=hx('060a1e 0c1434 14204e 1e2e6a 2c4086 40569e 5c74b6 8094ca a8b8de d0dcf0 f4f8fe')
WHT=hx('2a3252 465076 66729a 8894b6 a8b4ce c4cee0 dae2ee eaf0f8 f6fafe ffffff ffffff')
LMN=hx('4a2604 7a450a a86a14 cc8e20 e8b034 f8cc54 fee07c fff0aa fff8d4 ffffff ffffff')
COR=hx('300812 560e1e 82182c ae283a d24248 ea6456 f68a70 fcb096 fed4c0 ffeee4 ffffff')
TS=hx('16303a 24505a 38747c 569aa0 7cbcbe a4d6d4 c8eae6 e4f6f2 f6fdfb ffffff ffffff')
_m=organ._load('skinm')[0][1];_MM=trimesh.Trimesh(np.asarray(_m.vertices,float),np.asarray(_m.faces),process=True)
def _mh():
    """lower legs with real toes (MakeHuman body, CC0), knee and ankle moved onto the rig's joints"""
    L=[l.split() for l in open('/home/claude/px/mesh/mh.obj')];V_=np.array([[float(x) for x in l[1:4]] for l in L if l and l[0]=='v']);F_=[];g=''
    for l in L:
        if not l:continue
        if l[0]=='g':g=l[1]
        if l[0]=='f' and g=='body':i=[int(z.split('/')[0])-1 for z in l[1:]];F_+=[[i[0],i[k],i[k+1]] for k in range(1,len(i)-1)]
    F_=np.array(F_);V_*=1.8/np.ptp(V_[np.unique(F_),1]);lo=V_[np.unique(F_),1].min();c=V_[F_].mean(1);m=trimesh.Trimesh(V_,F_[(c[:,0]>0)&(c[:,1]<lo+.60)&(c[:,0]<.45)],process=False);m.remove_unreferenced_vertices();v,f=trimesh.remesh.subdivide_loop(m.vertices,m.faces,2);v=v-np.array([0,v[:,1].min()+.915,0])
    at=lambda y:(lambda q:(q.min(0)+q.max(0))/2)(v[np.abs(v[:,1]-y)<.012]);a,b=at(-.80),at(-.42);w=((v[:,1]+.80)/.38).clip(-.3,1.4)[:,None];v=v+((np.array([.165,0,-.040])-a)*(1-w)+(np.array([.142,0,-.020])-b)*w)*[1,0,1]
    k=v[f][:,:,1].mean(1)<-.352;m=trimesh.Trimesh(v,f[k],process=False);m.remove_unreferenced_vertices();v,f=np.asarray(m.vertices),np.asarray(m.faces);return trimesh.Trimesh(np.concatenate([v,v*[-1,1,1]]),np.concatenate([f,f[:,::-1]+len(v)]),process=False)
_LM=_mh()
FY=float(_LM.bounds[0,1]);home.FY=FY
def mlegs(L,R,puff=0.):
    """L,R 0..1 clot calf swelling each side; puff 0..1 water in both, lowest first"""
    v=np.asarray(_LM.vertices,float).copy();n=np.asarray(_LM.vertex_normals).copy();y=v[:,1];s=v[:,0]>0;n[:,1]*=.15
    a=.0270*np.exp(-((y+.55)/.12)**2)+.010*np.exp(-((y+.74)/.07)**2);w=.0165*np.exp(-((y+.76)/.13)**2)+.013*np.exp(-((y+.55)/.13)**2);f=.010*ss_(-y,.80,.86)*np.clip(np.asarray(_LM.vertex_normals)[:,1]+.4,0,1)*ss_(v[:,2]*0-y,.80,.84)*(v[:,2]<.09)
    v+=n*(a*np.where(s,L,R)+w*puff)[:,None]+np.asarray(_LM.vertex_normals)*(f*puff)[:,None];return trimesh.Trimesh(v,_LM.faces,process=False)
def tiles(d):
    nm=np.array(d['names']+['']);p=nm[d['pid']].astype(str);A=d['A'];v=d['v']
    def gr(a,b,s,w=.05):
        fa=np.abs(a/s-np.round(a/s));fb=np.abs(b/s-np.round(b/s));c=vn(np.stack([np.floor(a/s+.5*0),np.floor(b/s),0*a],-1),1.7,5);return np.minimum(fa,fb)<w,c,(a/s-np.floor(a/s)<.16)|(b/s-np.floor(b/s)>.84)
    k=p=='wall';g,c,hl=gr(A[...,0],A[...,1],.115);v=np.where(k,v+.05*c+.05*hl-.17*g,v);k=p=='side';g,c,hl=gr(A[...,2],A[...,1],.115);v=np.where(k,v+.05*c+.05*hl-.17*g,v)
    k=p=='floor';g,c,hl=gr(A[...,0],A[...,2],.16,.03);ch=(np.floor(A[...,0]/.16)+np.floor(A[...,2]/.16))%2;v=np.where(k,v*.55+.32*ch+.03*c-.10*g+.02,v)
    k=p=='mat';v=np.where(k,v+.10*(np.sin(A[...,2]*150)>0)-.05*(np.sin(A[...,0]*120+3*np.sin(A[...,2]*60))>.3),v);d['v']=np.clip(v,0,.99)
def lb(d):
    tiles(d);e=d['e'];L=[np.minimum(p*g,1.3) for p,g in zip(d['PL'],(1.4,1.5,1.4,0))];a=pal_(d,.13+.68*d['v']+.20*np.minimum(L[0],1)+.08*L[1]);a=a*(np.array([.56,.60,.74])+q8(L[0])*np.array([.52,.47,.36])+q8(L[1])*np.array([.34,.26,.12])+q8(L[2])*np.array([.16,.24,.40]));a[e]=a[e]*.12+np.array([8,8,24]);a[~d['m']]=(20,30,70);nm=np.array(d['names']+['']);p=nm[d['pid']].astype(str)
    return dict(im=np.clip(a,0,255).astype(np.uint8),m=d['m'],sky=np.zeros_like(d['m']),p=np.select([(p=='legs')&(d['X'][...,0]>0),p=='legs',p=='water',p=='inner'],[1,2,3,4],0).astype(np.uint8))
home.lith=lb
def room(back=1.05,side=None,mat=True):
    P=[V(TIL,BX(-3,3,FY,2.5,back,back+.07),'wall','wall') if back>0 else V(TIL,BX(-3,3,FY,2.5,back-.07,back),'wall','wall'),V(NVY,BX(-3,3,FY-.05,FY,-4,4),'x','floor')]
    zz=back-.03*np.sign(back);P.append(V(COR,BX(-3,3,FY+.60,FY+.66,min(zz,back),max(zz,back)),'x','band'));P.append(V(WHT,BX(-3,3,FY,FY+.07,min(zz,back),max(zz,back)),'x','rail'))
    if mat:P.append(V(LMN,rbox(-.36,.36,FY-.01,FY+.012,-.26,.30,.02,5),'rug','mat'))
    return P
def rolls(L,R,puff,oneside=None):
    v=np.asarray(mlegs(0,0).vertices);P=[]
    for sd in(1,-1):
        q=v[v[:,0]*sd>0];c=lambda y,i,q=q:float((lambda a:(a.min()+a.max())/2)(q[np.abs(q[:,1]-min(y,-.372))<.012][:,i]));xs={}
        X=lambda y,sd=sd,c=c:xs.setdefault((sd,round(y,3)),c(y,0));Z=lambda y,sd=sd,c=c:xs.setdefault((sd,9,round(y,3)),c(y,2));t,r=rolled(X,Z,sd);P+=[V(PUR,t,'cloth','trou'),V(PUR[2:],r,'cloth','roll')]
    return P
def basket(x,z):
    """laundry basket and a rolled towel"""
    P=[V(LMN[1:],loft([np.stack([x+r*np.cos(a),np.full(60,y),z+r*np.sin(a)],1) for y,r in((FY,.10),(FY+.02,.125),(FY+.40,.15),(FY+.42,.158),(FY+.44,.15),(FY+.40,.135))for a in[np.linspace(0,2*np.pi,60,endpoint=False)]]),'rug','bsk')];P.append(V(COR,rbox(x-.10,x+.12,FY+.36,FY+.50,z-.09,z+.10,.05,4),'cloth','towl'));return P
def tub():
    """end of the bath behind him"""
    return [V(WHT,rbox(-1.6,-.24,FY+.05,FY+.56,.44,1.02,.09,5),'gloss','tub'),V(TS[1:],rbox(-.62,-.40,FY+.22,FY+.60,.395,.52,.03,5),'cloth','twl')]
PF=[((-1.4,1.4,2.2),2.7,.35),((1.7,1.0,1.4),1.6,.25),((-.6,1.4,-.4),1.2,.25),((9,9,9),.01,0.)]
def view_(L,R,puff,cam,ao,front=False,extra=(),mat=True):
    P=[V(SK,mlegs(L,R,puff),'skin','legs')]+rolls(L,R,puff)+(room(-.55,mat=mat) if front else room(mat=mat)+basket(.50,.62)+tub())+list(extra)
    return shotx(P,cam,[],ao,pls=PF if front else PLB,lt=lb)
CBK=camera(180,6,395,(.0,-.56,0.));CFR=camera(-14,17,470,(.0,-.66,.03));CSD=camera(128,6,760,(.15,-.56,-.04))
# ------------------------------------------------------------ the man
def mparts(P,k=0.):
    P=dict(dict(sc=1.,sx=.92,twL=0.,twR=0.),**P);f=poser(P);R=[q for q in man_(P,blanket=False,top=COR,skin=SK) if q[4] not in('shoeD','trouD')]
    m=mlegs(k,0);v=np.asarray(m.vertices);R.append((trimesh.Trimesh(f(v,'h_trou'),m.faces,process=False),v,SK,'skin','legsD'))
    m=RAW['h_trou'];v=np.asarray(m.vertices,float)+np.asarray(m.vertex_normals)*.012;c=m.triangles_center[:,1]>-.385;t=trimesh.Trimesh(v,m.faces[c],process=False);t.remove_unreferenced_vertices();v=np.asarray(t.vertices);R.append((trimesh.Trimesh(f(v,'h_trou'),t.faces,process=False),v,PUR,'cloth','trouD'))
    for q in rolls(0,0,0):
        if q[4]=='roll':v=np.asarray(q[0].vertices,float);R.append((trimesh.Trimesh(f(v,'h_trou'),q[0].faces,process=False),v,PUR[2:],'cloth','rollD'))
    return R
SB=dict(sc=1.,sx=.92,twL=0.,twR=0.,root=(0,-.385,0),rroot=(0,0,0),hipL=(-74,0,-9),hipR=(-84,0,9),knL=(56,0,0),knR=(82,0,0),anL=(12,0,0),anR=(0,0,0),waist=(16,0,-3),neck=(20,-6,0),shL=(-24,0,-4),shR=(-24,0,4),elL=(-46,-22,0),elR=(-46,22,0))
CM=camera(-26,10,268,(.02,-.10,.10))
def stool():
    return [V(WHT,cat(rbox(-.24,.24,-.485,-.425,-.24,.20,.03,5)),'gloss','st'),V(TS,cat(*[cyl((x,-.48,z),(x*1.15,FY,z*1.15),.016) for x in(-.19,.19) for z in(-.19,.15)]),'gloss','stl')]
def mposes():
    f=A_+'mpos.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    kn=lambda s:poser(SB)(np.array([[s*.14,-.34,.075]]),'h_trou')[0]
    a=ik(SB,kn(1)+[0,.045,-.02],'L',(-.1,-.35,1),(0,-1,.1),key='l');a=ik(a,kn(-1)+[0,.045,-.02],'R',(.1,-.35,1),(0,-1,.1),key='r')
    b=dict(a,waist=(6,0,0),neck=(-4,-4,0));h=poser(b)(np.array([[.01,.44,.15],[.01,.44,.25]]),'b_tee');b=ik(b,h[0]+(h[1]-h[0])*.32,'R',(1,.18,.15),h[0]-h[1],key='c');o=(a,b);pickle.dump(o,open(f,'wb'));return o
# ------------------------------------------------------------ the bowl
CT=camera(0,63,560,(0,.02,.02))
def egg(r,y,z0=0.,n=96,fr=1.22):a=np.linspace(0,2*np.pi,n,endpoint=False);z=np.sin(a);return np.stack([r*np.cos(a)*(1-.10*np.maximum(0,z)),np.full(n,y),z0+r*np.where(z>0,z*fr,z*1.02)],1)
WY=-.105
def bowl(ao):
    P=[V(NVY,BX(-2,2,-.44,-.40,-2,2),'x','floor')]
    P.append(V(WHT,loft([egg(r,y,z) for r,y,z in((.11,-.40,-.05),(.115,-.34,-.04),(.15,-.16,-.01),(.196,-.05,0),(.206,-.012,0),(.203,.0,0),(.19,.004,0),(.165,.002,0),(.158,-.008,0))]),'gloss','rim'))
    P.append(V(WHT,loft([egg(r,y,z) for r,y,z in((.158,-.008,0),(.166,-.024,0),(.160,-.05,0),(.142,-.09,0),(.120,-.125,0),(.085,-.16,.0),(.05,-.20,.0),(.01,-.21,0))]),'gloss','inner'))
    s=lambda r0,r1,y0,y1:loft([egg(r,y) for r,y in((r0,y0),(r0-.004,(y0+y1)/2),(r0+.006,y1-.003),((r0+r1)/2,y1+.004),(r1-.006,y1-.003),(r1+.003,(y0+y1)/2),(r1,y0),(r0,y0))])
    P.append(V(LMN,s(.158,.212,.010,.034),'gloss','seat'))
    lid=trimesh.creation.icosphere(1);q=egg(.212,0.);q2=np.stack([q[:,0],.05+(q[:,2]+.21)*1.0,-.235-.02*(q[:,2]+.21)],1);cc=q2.mean(0);L_=[]
    for sg in(0,1):L_.append(loft([cc+(q2-cc)*k+[0,0,.012*sg+d] for k,d in((1.,0),(.97,.006),(.9,.004),(.5,.002),(.01,.002))]))
    P.append(V(LMN,cat(*L_),'gloss','lid'));P.append(V(WHT,cat(rbox(-.21,.21,-.12,.46,-.44,-.262,.03,5)),'gloss','tank'));P.append(V(TS,cat(*[cyl((x,.022,-.222),(x+.04,.022,-.222),.014) for x in(-.09,.05)]),'gloss','hng'))
    P.append(V(COR,rbox(-.62,.62,-.402,-.385,.16,.9,.008,4),'rug','mat'));o=shotx(P,CT,[],ao,pls=[((-.9,1.3,.5),1.5,.3),((.9,1.2,.2),1.0,.2),((0,.6,0),.3,.2),((9,9,9),.01,0.)],lt=lb);o['wat']=pt(CT,[(0,WY,0)])[0];return o
def job(n,L,k=1.4):dump(n,L);prev(n,L if isinstance(L,list) else [L],k)
cab.A_=A_;cab.TT=TT
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao=4 if q else 12
    if 'bowl' in A:job('bowl',[bowl(ao)],2)
    if 'back' in A:job('back',[view_(*x,CBK,ao) for x in((1.4,0,0),(0,0,1.),(0,0,0))],1.4)
    if 'front' in A:job('front',[view_(0,0,k,CFR,ao,True) for k in((0,1) if q else np.linspace(0,1,6))],1)
    if 'side' in A:job('side',[view_(1.25,0,0,CSD,ao)],2)
    if 'man' in A:
        a,b=mposes();rm=room(-.75)+[V(WHT,rbox(.42,1.4,FY+.05,FY+.56,-.72,-.02,.09,5),'gloss','tub'),V(TS[1:],rbox(.50,.74,FY+.22,FY+.60,-.10,.02,.03,5),'cloth','twl')]+stool()
        L=[shotx(rm+mparts(P,1.4),CM,[],ao,pls=PF,lt=lb,man=u) for P,u in((a,(.9,0.,0.)),(dict(b,waist=(8,0,0)),(1.,.5,0.)),(dict(b,waist=(3,0,0),neck=(-7,-4,0)),(1.,.8,0.)))];f=poser(a);L[0]['kid']=pt(CM,f(np.array([[.065,.20,-.03],[-.065,.19,-.03]]),'b_tee'));L[0]['calf']=pt(CM,f(np.array([[.155,-.56,-.03]]),'h_trou'));job('man',L,1.6)
