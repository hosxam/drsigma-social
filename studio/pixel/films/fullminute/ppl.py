"""our two year old on her mother's lap, the doctor on a stool, the room with the balloon wall. People come from vid/honeycrust (imported), the seated loose dress is new."""
import sys;sys.path[:0]=['/home/claude/px/vid/honeycrust']
from girl import *
import girl as GG
import cls as CL_,khead as KH
ME='/home/claude/px/vid/fullminute/';CL_.S2=.170;SC=.52
GG.SMK=0.;GG.FRK=.35
Q.update(lil=hx('1c0c3a 2c1656 40247a 58369c 744eba 9270d2 ae92e2 c8b4ee dfd2f7 f0e9fc ffffff'),apr=hx('5a2414 7e3a1e a2542c c0703c d88c50 e8a66a f2bc84 f8cf9e fcdfb8 feedd2 fff8ea'),forest=hx('04140c 08261a 0e3a28 165038 22684a 34805e 50997a 7ab49a a6ceba d0e6da f2faf6'),sun_=hx('5a3004 8a4e08 b87010 dc941c f2b430 fccc54 ffdf86 ffeeb4 fff8dc ffffff ffffff'),berry=hx('2a0616 460c26 681638 8c244e b03866 cc5682 e07ca0 eea4be f8cad8 fde6ee ffffff'))
LK_.clear();LK_.append(('girl',0,1,'lil','navy',True,'sun_'));GG.SKS[0][:]=hx('461a14 72301e 9e4c32 c26c48 dc8e64 eeae84 f8caa2 ffe0be fff2de')
JW=0.;_h0=K.head
def _hd(*a):K.JAW=JW;r=_h0(*a);K.JAW=0.;return r
K.head=_hd
RAW['h_trouk']=CL_._cut_(RAW['h_trou'],lambda c:c[:,1]<-.50)
# sweep: centre (y,z), lateral radius, thickness, tilt of the ring normal (0 = up, 90 = forward)
SW=np.array([(.560,-.015,.140,.088,0),(.52,-.012,.178,.118,0),(.44,-.010,.194,.146,0),(.32,-.004,.208,.160,0),(.20,.004,.222,.174,0),(.10,.016,.240,.182,8),(.03,.050,.262,.176,30),(-.015,.125,.280,.158,62),(-.03,.23,.292,.142,86),(-.030,.34,.300,.150,90),(-.040,.450,.308,.150,106),(-.10,.545,.314,.135,146),(-.21,.585,.322,.125,172),(-.31,.592,.332,.122,178)])
def dress(P,k=0.):
    """one loose dress from yoke to hem, bent over the lap; k = breath: the tummy lifts the cloth"""
    n=110;s=np.r_[0,np.cumsum(np.hypot(*np.diff(SW[:,:2],axis=0).T))];u=np.linspace(0,s[-1],n);th=np.linspace(0,2*np.pi,96,endpoint=False);f=lambda j:gaussian_filter(np.interp(u,s,SW[:,j]),2.,mode='nearest');y,z,rx,rt,ti=[f(j) for j in range(5)];ti=np.radians(ti);R_=[];A=[]
    for i in range(n):
        lo=float(ss_(np.array(u[i]),.42,.85));fo=(.014*np.sin(th*7+.6)+.007*np.sin(th*13+u[i]*9))*lo;b=k*.088*np.exp(-((u[i]-.375)/.115)**2)*np.clip(np.cos(th),0,1)**1.3+k*.026*np.exp(-((u[i]-.17)/.1)**2)*np.clip(np.cos(th),0,1)
        a=(rx[i]+fo+k*.010*np.exp(-((u[i]-.36)/.12)**2))*np.sin(th);w=(rt[i]+fo*.8)*np.cos(th)+b;R_.append(np.stack([a,y[i]+w*np.sin(ti[i]),z[i]+w*np.cos(ti[i])],1));A.append(np.stack([th,np.full(96,u[i]),np.cos(th)],1))
    m=loft(R_);v=np.asarray(m.vertices);A=np.concatenate(A);A=np.r_[A,np.zeros((len(v)-len(A),3))] if len(A)<len(v) else A[:len(v)];R0=rot(*P.get('rroot',(0,0,0)));q=P['sc']*((v*np.array([P['sx'],1,1]))@R0.T)+np.array(P['root'],float)
    return trimesh.Trimesh(q,m.faces,process=False),A,Q['lil'],'cloth','dress'
def shin(P):
    a=RAW['h_trou'];RAW['h_trou']=RAW['h_trouk'];r=pose('h_trou',P,Q['navy'],'cloth');RAW['h_trou']=a;return r
def girl2(P,k=0.,lid=0.):
    P=dict(dict(sc=SC,sx=.90),**P);sk=SKS[0];return [pose('k_arm',P,sk,'skin','skin'),pose('h_boot',P,Q['white'],'x'),pose('c_shirt',P,Q['lil'],'cloth','h_shirt'),dress(P,k),pose('h_trou',P,Q['navy'],'cloth') if 0 else shin(P)]+headp(P,'girl',lid,0.,hair=HRS[1],skin=sk,tie=Q['sun_'])
def dots(d):
    """white balloons on the lilac cloth"""
    nm=np.array(d['names']+['']);A=d['A'];s=(nm[d['pid']]=='dress')&~d['e'];X=A[...,0]/(2*np.pi)*16;Yy=A[...,1]/.092;r=np.floor(Yy);X=X+.5*(r%2);fx=(X-np.floor(X)-.5)*.082;fy=(Yy-r-.5)*.092;v=.15+.40*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.35*d['ac'];h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];q=Q['white'];im=d['im']
    k=s&(np.hypot(fx,fy+.004)<.0165);im[k]=q[np.clip(np.floor(np.clip(v,0,.999)*11+b*.8),0,10).astype(int)][k];k=s&(np.abs(fx)<.0028)&(fy>.012)&(fy<.030);im[k]=(214,200,240);return d
YK=-6;MR=np.array([.05,-.41,-.22]);GR=MR+np.array([-.015,.118,.215])
MP0=dict(LAP,rroot=(0,2,0),root=tuple(MR),waist=(3,0,0),neck=(17,0,3),hipL=(-84,0,-9),hipR=(-84,0,9),knL=(80,0,0),knR=(80,0,0),sc=.95,sx=.86)
GP0=dict(rroot=(0,YK,0),root=tuple(GR),sc=SC,sx=.90,hipL=(-84,0,-6),hipR=(-84,0,6),knL=(80,0,0),knR=(80,0,0),waist=(0,0,0),neck=(6,4,0),shL=(-16,0,-14),shR=(-16,0,14),elL=(-50,-20,0),elR=(-50,20,0),twL=60,twR=-60)
def solve_(P,s,target,x0,reach=(.355,.03,.0)):
    from scipy.optimize import minimize
    sd='L' if s>0 else 'R';g=lambda a:dict(P,**{'sh'+sd:(a[0],0,s*a[1]),'el'+sd:(a[2],s*a[3],0)});w=lambda a:poser(g(a))(np.array([[s*reach[0],reach[1],reach[2]]]*2),'h_skinc')[0]
    r=minimize(lambda a:900*((w(a)-target)**2).sum()+.00006*((a-np.array(x0))**2).sum(),x0,method='Nelder-Mead',options=dict(maxiter=1500));print(sd,r.x.round(0),round(r.fun,3));return g(r.x)
def loc(P,q):return P['sc']*((np.array(q)*np.array([P['sx'],1,1]))@rot(*P.get('rroot',(0,0,0))).T)+np.array(P['root'],float)
def lap(G_=None,M_=None):
    g=dict(GP0,**(G_ or {}));m=dict(MP0,twL=85,twR=-85,**(M_ or {}))
    for s in(1,-1):g=solve_(g,s,loc(g,(s*.135,.150,.33)),(-20,4,-55,-20))
    for s in(1,-1):m=solve_(m,s,loc(g,(s*.300,.045,.17)),(-20,0,-55,-45))
    return g,m
def armch(x,z,yw=0,c='berry'):
    R0=rot(0,yw,0);T=np.array([x,0,z]);f=lambda m:trimesh.Trimesh(m.vertices@R0.T+T,m.faces,process=False);S=-.50
    return [(f(cat(rbox(-.30,.30,S-.16,S+.02,-.20,.36,.06,5),rbox(-.38,.38,S-.10,S+.80,-.36,-.17,.10,5),rbox(-.47,-.29,S-.24,S+.20,-.26,.36,.08,5),rbox(.29,.47,S-.24,S+.20,-.26,.36,.08,5),rbox(-.40,.40,S-.27,S-.12,-.28,.34,.04,4))),None,Q[c],'cloth','chair'),(f(cat(*[cyl((a,S-.24,b),(a*1.05,FL,b*1.1),.026) for a in(-.38,.38) for b in(-.26,.30)])),None,Q['wood'],'wood','legs')]
ZW=-.82
def room(chair='berry',wall='apr',stool=True):
    P=[(BX(-2.2,2.,FL,2.4,ZW-.05,ZW),None,Q[wall],'x','wall' if stool else 'hwall'),(BX(-2.2,2.,FL-.05,FL,ZW,2.6),None,Q['wood'],'wood','floor'),(cat(BX(-2.2,2.,FL,FL+.62,ZW,ZW+.018),BX(-2.2,2.,FL+.62,FL+.66,ZW,ZW+.035),*[BX(x,x+.02,FL,FL+.62,ZW,ZW+.026) for x in np.arange(-2.2,2.,.30)]),None,Q['ivory'],'x','wains')]
    P.append((flat(cyl((-.15,FL,.25),(-.15,FL+.014,.25),1.0,60)),None,Q['navy'],'cloth','rug'));P.append((flat(cyl((-.15,FL+.004,.25),(-.15,FL+.022,.25),.84,60)),None,Q['lil'],'cloth','rug2'))
    if not stool:return P+armch(MR[0],MR[2]+.02,0,chair)
    # stool for the doctor, low table with blocks
    P.append((rbox(-1.02,-.60,-.56,-.46,-.02,.36,.045,5),None,Q['navy'],'cloth','stool'));P.append((cat(cyl((-.81,-.56,.17),(-.81,FL+.08,.17),.03),*[cyl((-.81,FL+.07,.17),(-.81+.24*math.cos(a),FL+.03,.17+.24*math.sin(a)),.016) for a in np.arange(5)*1.257]),None,Q['steel'],'gloss','post'))
    return P+armch(MR[0],MR[2]+.02,0,chair)
DP=dict(LAP,rroot=(0,36,0),root=(-.80,-.40,.12),waist=(15,0,0),neck=(2,16,0),hipL=(-84,0,-9),hipR=(-84,0,9),knL=(80,0,0),knR=(80,0,0),sc=.95,sx=.86,shL=(-26,0,-6),shR=(-26,0,6),elL=(-46,-24,0),elR=(-46,24,0))
_dk=[loc(DP,(s*.12,.125,.235)) for s in(1,-1)]
def doctor():
    global DP
    if 'twL' not in DP:
        DP=dict(DP,twL=60,twR=-60)
        for s,q in zip((1,-1),_dk):DP=solve_(DP,s,q,(-30,0,-40,-20))
    return [(a,b,(Q['navy'] if n=='h_trou' else p),s,n) for a,b,p,s,n in seated(DP,'cobalt','coat')]
def mom(P,k=0):return [(a,b,p,s,('m_'+n if n in('h_trou','h_boot') else n)) for a,b,p,s,n in seated(P,'sun_','emer')]
BAL=[(-.265,.585,.095,'sky'),(.36,.60,.085,'coral'),(-1.62,.62,.15,'berry'),(-1.22,1.02,.19,'sky'),(-.80,.66,.13,'sun_'),(-.56,1.12,.17,'lil'),(-.02,.98,.14,'emer'),(.42,1.10,.18,'berry'),(.70,.62,.12,'sky'),(-1.5,1.34,.12,'sun_'),(.10,1.42,.13,'coral')]
def mural(d):
    """hot-air balloons and clouds painted on the wall"""
    nm=np.array(d['names']+['']);k0=(nm[d['pid']]=='wall')&~d['e'];X=d['X'];im=d['im'];h,w=k0.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];ac=d['ac'];pq=lambda k,p,v:im.__setitem__(k,p[np.clip(np.floor(np.clip(v,0,.999)*11+b*.8),0,10).astype(int)][k])
    for cx,cy,r in((-1.36,.60,.13),(-.62,.90,.11),(.22,.72,.12),(.76,.95,.14),(-1.0,1.36,.15)):
        k=np.zeros_like(k0)
        for a,e,q in((-1,.0,.6),(0,.25,.85),(1,.0,.65),(.4,-.1,.6)):k|=np.hypot(X[...,0]-cx-a*r,(X[...,1]-cy-e*r)*1.15)<r*q
        pq(k&k0,Q['ivory'],.62+.25*ac+(X[...,1]-cy)*.8)
    for cx,cy,r,p in BAL:
        x=(X[...,0]-cx)/r;y=(X[...,1]-cy)/r;wd=np.where(y>-.2,np.sqrt(np.clip(1-y*y,0,1)),np.clip(.98-.62*(-.2-y),0,1));k=k0&(np.abs(x)<wd)&(y<1)&(y>-1.25);u=x/np.maximum(wd,.05);st=np.floor((np.arcsin(np.clip(u,-1,1))/np.pi+.5)*7).astype(int)%2
        sh=.38+.30*ac-.20*x+.14*y;pq(k&(st==0),Q[p],sh);pq(k&(st==1),Q['ivory'],sh+.14);rp=k0&(y<=-1.25)&(y>-1.62)&(np.abs(np.abs(x)-.26)<max(.03,.6/d['ppm']/r));im[rp]=(96,54,40);bk=k0&(y<=-1.6)&(y>-1.95)&(np.abs(x)<.28);pq(bk,Q['wood'],.4+.3*ac+.2*(np.sin(x*30)*np.sin(y*30)>0))
        e=k&~(np.roll(k,1,0)&np.roll(k,-1,0)&np.roll(k,1,1)&np.roll(k,-1,1));im[e]=im[e]*.45
    return d
def rend(parts,cam,lid=0.,aon=16,gaze=(0,0),red=.9,jaw=0.,o=.52,worry=.45,w=300,edge=.014):
    d=shot(parts,cam,w=w,i=0,f=dict(lid=lid,red=red,gaze=gaze,jaw=jaw),aon=aon,edge=edge);dots(d);mural(d)
    if jaw>.05:mouthin(d,jaw)
    nm=np.array(d['names']+[''])
    if (nm[d['pid']]=='fskin').any():mface(d,o,worry,(.0,-.25))
    return d
HC=camera(-4,7,392,(.03,-.02,0));WC=camera(6,9,212,(-.32,-.02,0));TC=camera(-10,5,640,tuple(GR+np.array([0,.19,.1])))
