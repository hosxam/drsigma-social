"""inside her left calf: bones, muscle, deep veins (glass leg) and the long glass body; then the vein itself, cut open, with two valves"""
import sys;sys.path[:0]=['/home/claude/px/vid/windowseat']
from cab import *
import cab
SK_=O._C['h_skinb'][0][1]
def mkm(m,rest=None):return m,rest
def tubeA(P,ra,rb,n=26):
    """tube with rest coords (cos,sin,u) for fibres"""
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);X=np.array([1.,0,0]);U=X-(T@X)[:,None]*T;U/=np.linalg.norm(U,axis=1,keepdims=True);S=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);R_=[P[i]+np.outer(ra[i]*np.cos(a),U[i])+np.outer(rb[i]*np.sin(a),S[i]) for i in range(len(P))]
    m=loft(R_);u=np.linspace(0,1,len(P));A=np.concatenate([np.stack([np.cos(a),np.sin(a),np.full(n,q)],1) for q in u]);return m,A
def bel(p,rx,rz,c=0.,pull=.0):
    """muscle belly: on contraction it shortens from below and thickens"""
    P=spl(p,64);u=np.linspace(0,1,64);f=lambda r:gaussian_filter(np.interp(u,np.linspace(0,1,len(r)),r),3.);v=u+pull*c*np.sin(np.pi*u)*.10;P=np.stack([np.interp(v,u,P[:,i]) for i in range(3)],1);g=1+.42*c*np.exp(-((u-.36)/.22)**2);return tubeA(P,f(rx)*g,f(rz)*g)
def muscles(c):
    """two calf bellies and the deep muscle behind the bones, parted in the middle so the vein shows"""
    md=bel([(.108,-.375,-.050),(.098,-.45,-.092),(.098,-.55,-.115),(.118,-.645,-.112),(.150,-.72,-.100)],[.010,.026,.030,.023,.007],[.008,.021,.026,.018,.006],c,.8)
    lt=bel([(.182,-.378,-.050),(.202,-.45,-.090),(.208,-.54,-.110),(.198,-.625,-.108),(.172,-.72,-.100)],[.010,.024,.028,.021,.007],[.008,.020,.024,.017,.006],c,.8)
    sm=bel([(.120,-.47,-.060),(.106,-.56,-.082),(.112,-.66,-.092),(.140,-.76,-.092),(.156,-.80,-.090)],[.010,.024,.026,.016,.007],[.010,.016,.018,.012,.007],c)
    sl=bel([(.196,-.47,-.066),(.214,-.56,-.084),(.206,-.66,-.094),(.182,-.76,-.092),(.166,-.80,-.090)],[.010,.022,.024,.015,.007],[.010,.016,.018,.012,.007],c)
    tn=tubeA(spl([(.160,-.700,-.104),(.162,-.76,-.098),(.166,-.81,-.092),(.170,-.86,-.090)],40),np.interp(np.linspace(0,1,40),[0,.15,1],[.003,.013,.0085]),np.linspace(.004,.007,40));return dict(md=md,lt=lt,sm=sm,sl=sl,tn=tn)
FEMV=[(.036,.105,.024),(.047,.075,.034),(.060,.045,.036),(.078,.0,.030),(.088,-.10,.020),(.098,-.20,.000),(.112,-.30,-.030),(.132,-.36,-.052),(.146,-.42,-.064)]
PTV=[(.146,-.42,-.064),(.150,-.47,-.072),(.152,-.54,-.082),(.150,-.62,-.088),(.146,-.70,-.086),(.138,-.78,-.076),(.128,-.835,-.050)]
PT2=[(.150,-.465,-.070),(.164,-.52,-.080),(.172,-.60,-.086),(.174,-.70,-.084),(.176,-.80,-.080)]
CAV=[(-.018,.44,.012),(-.020,.36,-.004),(-.018,.27,-.018),(-.012,.21,-.020),(.006,.165,-.012),(.022,.13,.008)]
def veins(c=0.,w=1.):
    o=[];
    for p,r,n in((PTV,.0088,150),(PT2,.0060,120),(FEMV,.0092,150)):
        P=spl(p,n);u=np.linspace(0,1,n);b=1+.20*np.maximum(0,np.sin(u*2*np.pi*6))**3;sq=1-.38*c*np.exp(-((P[:,1]+.56)/.09)**2);R=r*w*b*sq;o.append(tubeA(P,R,R,14)[0])
    return cat(*o)
BONES=[m for n,m in organ._load('knee') if n.split('VH_M_')[1] in('patella_L','tibia_L','femur_L','fibula_L')]
def stripe(d,names,n=34):
    nm=np.array(d['names']+['']);k=np.isin(nm[d['pid']],names);a=np.arctan2(d['A'][...,1],d['A'][...,0]);s=np.sin(a*n+5*np.sin(d['A'][...,2]*9));d['v']=np.where(k,d['v']-.10*(s<-.55)+.06*(s>.8),d['v'])
def calf(c,cam,aon):
    """returns bone / vein / muscle / skin layers in one picture plus glass info"""
    M=muscles(c);P=[V(K.BONEP,cat(*BONES),'x','bone'),V(K.VEIN,veins(c),'gloss','vein')]
    for k,(m,A) in M.items():P.append((m,A,K.MUSP if k!='tn' else K.CREAM,'gloss' if k=='tn' else 'x','m_'+k))
    d=render(P,cam,aon=aon,aol=.03,edge=.004);stripe(d,['m_md','m_lt','m_sm','m_sl']);d['v']=np.clip(d['v']+.05,0,.99);im=pal_(d,d['v']);im[d['e']]=(20,4,20);nm=np.array(d['names']+['']);p=nm[d['pid']];return dict(im=np.clip(im,0,255).astype(np.uint8),m=d['m'],vein=p=='vein',mus=np.char.startswith(p.astype(str),'m_'))
def skinrim(cam,parts=None,w=300,h=520,sg=1.2):
    if parts is None:v=np.asarray(SK_.vertices);k=SK_.triangles_center;m=trimesh.Trimesh(SK_.vertices,SK_.faces[(k[:,0]>.02)&(k[:,1]<-.23)],process=False);parts=[V(K.SKW,m,'x','s')]
    d=render(parts,cam,w=w,h=h,aon=1,edge=.03);nz=cv2.GaussianBlur(d['N'][...,2].astype(np.float32),(0,0),sg);return dict(m=d['m'],nz=nz.astype(np.float16),e=d['e'],v=d['v'].astype(np.float16))
CC=camera(162,3,980,(.155,-.585,-.05))
# ---------------------------------------------------------------- the vein cut open. unit = its radius
YL,YU,HV=-1.95,1.55,1.35       # hinge heights of the two valves, flap height
def RR(y,s=0.):
    r=1.+0*y
    for y0 in(YL,YU,YU+3.5,YL-3.5):r=r+.34*np.exp(-((y-y0-.60)/.50)**2)
    return r*(1-.36*s*np.exp(-((y-.3)/2.6)**4))+.03*np.sin(y*1.7)
CXV=lambda y:.10*np.sin(y*.55+.4)
def tunnel(s,th0,th1,off,y0=-5.2,y1=5.2,n=150,m=70):
    return grid(lambda u,v:(lambda y,a:(CXV(y)+(RR(y,s)+off)*math.cos(a),y,-(RR(y,s)+off)*math.sin(a)))(lp(y0,y1,u),lp(th0,th1,v)),n,m)
def leaf(y0,sd,op,s):
    """one flap: hangs from the wall, meets its partner in the middle when shut"""
    def f(u,v):
        z=u*.985;w=math.sqrt(max(0,1-z*z));yb=y0+HV*.86*z**2.6;yt=y0+HV*(1-.10*(1-op)*0);R=float(RR(np.array(lp(yb,yt,v)),s))
        a=v**(.62 if op<.5 else .8);xw=w*R;xf=lp(.015,.70*w,op);x=lp(xw,xf,1-(1-v)**lp(2.3,1.3,op));sag=-.16*(1-op)*math.sin(math.pi*min(1,v*1.7))*w;y=lp(yb,yt,v)+sag;return (CXV(y)+sd*x,y,-z*R)
    return grid(f,40,46)
def rimline(y0,sd,op,s,z=.0,r=.050):
    P=[]
    g=leaf(y0,sd,op,s).vertices[:46];return tubeA(g+[0,0,.01],np.linspace(r*1.35,r,46),np.linspace(r*1.35,r,46),10)[0]
def bundles(s):
    """muscle on both sides: thick bundles that swell inwards"""
    P=[];r=np.random.default_rng(3)
    for sd in(-1,1):
        for i,(x,z,w) in enumerate(((1.98,-.10,.50),(2.02,-1.0,.55),(2.86,-.25,.52),(2.9,-1.2,.6),(3.7,-.2,.55))):
            y=np.linspace(-5.4,5.4,90);g=np.exp(-((y-.3)/2.7)**4);X=sd*(x+.20*np.maximum(0,RR(y)-1)-.42*s*g*(1 if i<2 else .8 if i<4 else .6)+.05*np.sin(y*.9+i))+CXV(y);P.append(tubeA(np.stack([X,y,z+0*y],1),w*(1+.16*s*g)*(1+.05*np.sin(y*1.3+i*2)),w*(1+.10*s*g),30))
    return P
ROSE=hx('1c0614 380e24 5c1a34 842c42 a84452 c66466 de8a80 f0b0a0 fad2c0 fff0e4 ffffff');IVO=hx('4a2436 7a4656 a87078 cc9c98 e6c4b8 f6e0d2 fff4ea ffffff');ADV=hx('0c1838 162a58 24427c 385ea0 547ec0 7a9ed6 a4c0e8 cadcf6 ecf4ff ffffff')
BRK=hx('1a040c 340a14 581420 822630 a83c3e c85a50 e07e6a f2a68c fccdb4 ffeadc ffffff')
def vein(s,oL,oU,cam,aon,w=300,h=520):
    B_=bundles(s);P=[V(ROSE,tunnel(s,0,math.pi,0),'x','lin')]
    P.append(V(ADV,tunnel(s,-.0,math.pi,.36),'cloth','adv'))
    for sd in(0,1):      # cut face of the wall: lining, muscle coat, outer coat
        a=0 if sd==0 else math.pi;g=grid(lambda u,v:(lambda y:(CXV(y)+(RR(y,s)+.36*v)*math.cos(a),y,.0))(lp(-5.2,5.2,u)),150,14);v=np.asarray(g.vertices);y=np.repeat(np.linspace(-5.2,5.2,150),14);A=np.stack([np.tile(np.linspace(0,1,14),150),y,0*y],1);P.append((g,A,ADV,'x','cut%d'%sd))
    for y0,o in((YL,oL),(YU,oU),(YU+3.5,oU),(YL-3.5,oL)):
        for sd in(-1,1):P+=[V(IVO,leaf(y0,sd,o,s),'x','leaf'),V(IVO,rimline(y0,sd,o,s),'gloss','rim')]
    for j,(m,A) in enumerate(B_):P.append((m,A,BRK,'x','mus%d'%j))
    P.append(V(ROSE[:3],BX(-9,9,-6,6,-3.2,-3.),'x','back'))
    d=render(P,cam,w=w,h=h,aon=aon,aol=.9,edge=.10);nm=np.array(d['names']+['']);p=nm[d['pid']].astype(str);A=d['A'];v=d['v'].copy()
    stripe(d,['mus%d'%j for j in range(10)],16);v=d['v'];k=np.char.startswith(p,'cut');u=A[...,0];wv=np.sin(u*30+1.6*np.sin(A[...,1]*2.1));v=np.where(k,.50+.14*wv*(u>.22)+.25*(u<.12)+.08*np.sin(A[...,1]*9)*(u<.12),v)
    k2=p=='lin';v=np.where(k2,v*.62-.02+.05*np.sin(A[...,1]*7+2*np.sin(A[...,0]*3)),v);d['v']=np.clip(v,0,.99);im=pal_(d,d['v']).astype(float);kk=k&(u<.16);q=ramp_(d['v'],hx('7a3c50 a8606c d08c8c eab4a8 fadacc fff4ea'));im[kk]=q[kk]
    g=k&((np.abs(u-.16)<.03)|(np.abs(u-.60)<.03));im[g]=im[g]*.45;back=p=='back';im[back]=np.array([18,10,34]);im[d['e']]=im[d['e']]*.12+np.array([12,2,16]);fr=np.isin(p,['rim']);return dict(im=np.clip(im,0,255).astype(np.uint8),fr=fr|(cv2.dilate(fr.astype(np.uint8),np.ones((3,3)))>0)&d['e'],lum=(p=='lin')|(p=='leaf')|fr,leaf=(p=='leaf')|fr)
def ramp_(v,p):b=np.tile(B8,(v.shape[0]//8+1,v.shape[1]//8+1))[:v.shape[0],:v.shape[1]];return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)]
CV=camera(0,8,60,(0,.0,0));CV2=camera(0,8,138,(-.38,YU+1.02,0))
SEQ=[(0,.42,.42),(.35,.12,.72),(.70,0,1.),(1,0,1.),(.62,0,.45),(.25,.35,0),(0,.95,0),(0,.62,.0)]
def pv(n,L,k=1.4):cv2.imwrite(TT+n+'.png',cv2.resize(np.concatenate(L,1)[...,::-1],None,fx=k,fy=k,interpolation=0))
def glassbody(aon):
    """her in the seat from the side as glass: bones, heart place, the long vein from calf to heart"""
    P=dict(DEF,**dict(PO_['H'],root=(0,MTC+.095,-.10),rroot=(0,0,0),neck=(4,0,0)));cam=camera(-72,3,262,(0,.205,.10));f=poser(P);body=[q for q in seated(P)];r=skinrim(cam,body,sg=1.6);R=[]
    for n,ms in(('knb',[m for _,m in organ._C['knb']]),('pel',[m for n,m in organ._load('pelvis') if re.search('(?i)compact|sacrum|coccyx',n)]),('ver',[m for n,m in organ._C['cage'] if re.search('vert|disc|rib|stern|clav',n)])):m=cat(*ms);v=np.asarray(m.vertices,float);R.append(V(K.BONEP,trimesh.Trimesh(f(v,'b_tee'),m.faces,process=False),'x',n))
    b=render(R,cam,aon=aon,aol=.05,edge=.012);path=np.concatenate([np.array(PTV)[::-1],np.array(FEMV)[::-1][1:],np.array(CAV)[::-1]]);W_=spl(path,240);q=proj(cam,f(W_,'b_tee'));s=render([V(K.SEATC,q0[0],'cloth','s') for q0 in seat(0,0)]+[(q0[0],None,q0[2],q0[3],q0[4]) for q0 in base((-.2,.2),0)],cam,aon=aon,edge=.02)
    h=f(np.array([[.008,.49,.03]]),'b_tee')[0];return dict(rim=r,bone=dict(im=b['im'],m=b['m']),seat=dict(im=s['im'],m=s['m']),path=q[:,:2].astype(np.float32),heart=pt(cam,[h])[0])
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;ao=4 if q else 14;PO_=poses()
    if 't' in A:
        a=calf(0,CC,4);b=calf(1,CC,4);r=skinrim(CC);L=[]
        for x in(a,b):i=x['im'].copy();i[~x['m']]=(20,20,50);k=r['m']&~x['m'];i[k]=(np.array([60,90,160])*(1.1-np.clip(r['nz'][k],0,1))[:,None]).astype(np.uint8)+20;L.append(i)
        L+=[vein(*SEQ[0],CV,4)['im'],vein(*SEQ[3],CV,4)['im'],vein(0,.3,.3,CV2,4)['im']];pv('leg',L);print(time.time()-t0)
    if 'vein' in A:
        L=[vein(*x,CV,ao) for x in SEQ];dump('vein',L);pv('vein',[x['im'] for x in L[::2]],1);o=[vein(0,x,x,CV2,ao) for x in(.34,.24)];dump('macro',o);pv('macro',[x['im'] for x in o],2)
    if 'calf' in A:
        L=[calf(c,CC,ao) for c in(0,.25,.5,.75,1.)];o=dict(L=L,rim=skinrim(CC),ptv=pt(CC,spl(PTV,80)),fem=pt(CC,spl(FEMV,60)[30:]));dump('calf',o);pv('calf',[x['im'] for x in L[::2]])
    if 'body' in A:
        o=glassbody(ao);dump('body',o);a=np.full((520,300,3),40,np.uint8);k=o['rim']['m'];a[k]=(200*(1-o['rim']['nz'][k])[:,None]+40).clip(0,255).astype(np.uint8);k=o['bone']['m'];a[k]=o['bone']['im'][k];cv2.polylines(a,[o['path'].astype(np.int32)],False,(90,120,255),3);cv2.circle(a,tuple(int(x) for x in o['heart']),8,(255,0,0),2);b=o['seat']['im'].copy();pv('body',[a,b],2)
