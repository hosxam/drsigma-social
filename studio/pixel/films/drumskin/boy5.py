"""our boy (5): pale blue pyjamas with navy cuffs and small moons; hand clamps over his LEFT ear (viewer's right)"""
from boy import *
from scipy.optimize import minimize
K.KA=.60
Q['pj']=hx('0c1e3c 16345e 245084 3a70a8 5890c4 7aaeda 9cc8ea bcdcf4 d8ecfa eef8fe ffffff')
Q['quilt']=hx('2a0610 4c0c1a 741626 9c2432 c03a3e d8584e ea7c66 f4a288 fac6ae fde2d2 ffffff')
Q['nwall']=hx('0a0c2a 10143c 181e52 222a6a 2e3a84 3e4e9c 5468b2 7086c6 94a8d8 bccae8 e2e8f6')
Q['pine']=hx('1c1018 38202a 5a3438 7c4a44 9e6450 bc8060 d49c74 e6b890 f2d2b0 faead2 ffffff')
Q['glowst']=hx('6a8a3a 98b84c c4dc6c e4f09a f8fcd0')
LK_[0]=('boy',0,1,'pj','navy',True,'')
RAW['p_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.105))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.640-.035*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.017,6)
_cut_=lambda m,sel:(lambda q:(q.remove_unreferenced_vertices(),q)[1])(trimesh.Trimesh(m.vertices,m.faces[sel(m.triangles_center)],process=False))
HANDS=_cut_(RAW['h_skinc'],lambda c:isarm(c)&(c[:,1]<.145));RAW['p_hand']=HANDS
RAW['p_neck']=_cut_(RAW['k_body'],lambda c:(~isarm(c))&(c[:,1]>.58))
CRYK=0.
_hd=K.head
_x,_y,_z=K.V0.T;_ax=np.abs(_x)
EM=np.clip((_ax-.715)/.05,0,1)*(_y>6.78)*(_y<7.44)*(_z>.28)*(_z<.66)
def _head2(cry,lid,*a):
    V=_hd(max(cry,CRYK),lid,*a)
    for s in(1,-1):
        m=(_x*s>.5);w=(EM*m)[:,None];c=V[m&(EM>0)].mean(0);c[0]=V[m&(EM>0)][:,0].min()*1. if s>0 else V[m&(EM>0)][:,0].max();q=(V-c)*np.array([1.25,1.40,1.40])+c;V=V*(1-w)+q*w
    return V
K.HL['boy']=([0,20,34,46,52,60,75,90,110,140,180],[7.92,7.90,7.82,7.68,7.58,7.52,7.52,7.44,7.32,7.10,6.96])
K.head=_head2
HEM=False
def hem(P):
    """loose straight pyjama top over the hips (standing)"""
    th=np.linspace(0,2*np.pi,72,endpoint=False);R=[]
    for y in np.linspace(.30,-.17,30):
        k=ss_(y,.30,-.17);rx,rz=lp(.180,.232,k),lp(.142,.180,k);f=.006*np.sin(th*9+y*6)*k;R.append(np.stack([(rx+f)*np.sin(th),np.full(72,y),(rz+f)*np.cos(th)+.004],1))
    m=loft(R);v=np.asarray(m.vertices);P=dict(dict(sc=.60,sx=.86),**P);return (trimesh.Trimesh(P['sc']*((v*np.array([P['sx'],1,1]))@rot(*P.get('rroot',(0,0,0))).T)+np.array(P['root'],float),m.faces,process=False),v,Q['pj'],'cloth','h_shirt')
def bod5(P,legs=True):
    P=dict(P);o=[pose('p_hand',P,SKS[0],'skin','skin'),pose('p_neck',P,SKS[0],'skin','skin'),pose('p_shirt',P,Q['pj'],'cloth','h_shirt')]
    if HEM:o.append(hem(P))
    if legs:o+=[pose('h_trou',P,Q['pj'],'cloth','h_trou'),pose('h_boot',P,Q['white'],'x')]
    return o
def kid5(P,lid=0.,sm=0.,jaw=0.,cry=0.,frown=0.,legs=True,hair=True):
    global CRYK
    import boy as BB;BB.JAWK,BB.FRN=jaw,frown;CRYK=cry
    o=bod5(P,legs)+headp(P,'boy',hair=HRS[1],skin=SKS[0],lid=lid,sm=sm);BB.JAWK=BB.FRN=0.;CRYK=0.;return o
def pjpaint(d):
    """navy cuffs, collar edge, buttons and little crescent moons (rest coordinates)"""
    nm=np.array(d['names']+['']);A=d['A'];im=d['im'];h,w=im.shape[:2];b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];s=(nm[d['pid']]=='h_shirt')&~d['e'];t=(nm[d['pid']]=='h_trou')&~d['e'];x,y,z=A[...,0],A[...,1],A[...,2];arm=np.abs(x)>np.interp(y,[-.1,0,.1,.3,.45,.5],[.36,.32,.28,.205,.178,.17])
    v=.07+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];p=Q['navy'];px=1/(d['ppm']*.6)
    c=s&((arm&(y<.150))|((~arm)&(y>.618-.036*np.clip(z/.1,0,1)*np.exp(-(x/.095)**4)))|((~arm)&(z>0)&(np.abs(x)<max(.0022,px*.5))));im[c]=p[np.clip(np.floor(np.clip(v*.55+.05,0,.999)*11+b*.8),0,10).astype(int)][c]
    bt=s&(~arm)&(z>0)&(np.hypot(x-.012,((y-.02)%.115)-.057)<max(.0085,px*.9));im[bt]=(252,250,240)
    g=.092;r_=np.floor(y/g);u=((x+.5*g*(r_%2))%g)-g/2;q=(y%g)-g/2;m=(np.hypot(u,q)<.021)&~(np.hypot(u-.011,q-.006)<.017)&(np.abs(x)>.030)&(s|t)&(d['ppm']*.6*.021>2.2);m&=~c;im[m]=(np.array([250,214,96])*np.clip(v*1.5+.25,.3,1)[...,None])[m];return d
def shot5(parts,cam,w=300,h=520,f=None,aon=14,edge=.012,aol=.22,line=(16,8,30)):
    d=shot(parts,cam,w,h,i=0,f=f,aon=aon,edge=edge,aol=aol,line=line);d=pjpaint(d)
    if (f or {}).get('jaw',0)>.12 or (f or {}).get('cry',0)>.3:d=mouthsafe(d,(f or {}).get('jaw',0))
    return d
def mouthsafe(d,jaw):
    """one clean open mouth: dark, tongue below, a small row of milk teeth on top"""
    I=d['ins']&d['m']
    if I.sum()<6:return d
    ys,xs=np.nonzero(I);cy,cx=np.median(ys),np.median(xs);r=max(6,d['ppm']*S2*.60*.42);k=(np.abs(xs-cx)<r)&(np.abs(ys-cy)<r);p=np.stack([xs[k],ys[k]],1).astype(np.int32);h=cv2.convexHull(p);im=np.ascontiguousarray(d['im']).astype(np.uint8);M=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(M,[h],1);M=M>0;o=(cv2.dilate(M.astype(np.uint8),np.ones((3,3)))>0)&~M;y0,y1=np.nonzero(M)[0].min(),np.nonzero(M)[0].max();H_=y1-y0+1;Y=np.mgrid[0:im.shape[0],0:im.shape[1]][0];top=np.where(M.any(0),M.argmax(0),0)[None];w=np.ptp(np.nonzero(M)[1])+1;X=np.mgrid[0:im.shape[0],0:im.shape[1]][1];c=np.nonzero(M)[1].mean()
    im[o]=(150,62,58);im[M]=(66,10,22);tq=y0+H_*(.62+.16*np.abs((X-c)/(w/2))**2);im[M&(Y>tq)]=(206,84,92);im[M&(Y>tq)&(Y<tq+1)]=(236,128,128)
    if H_>=6:t=M&(Y-top<max(1,round(H_*.18)))&(np.abs(X-c)<w*.34);im[t]=(250,240,224)
    d['im']=im;return d
EAR=lambda P,s=1,out=.0:tow(P,np.array([[s*(1.00+out),7.12,.34]]))[0]
def pt(P,q,n):P=dict(dict(sc=.60,sx=.86),**P);return poser(P)(np.array([q,q],float),n)[0]
_h=np.asarray(HANDS.vertices);_h=_h[_h[:,0]>0];_hp=_h[(_h[:,1]>.005)&(_h[:,1]<.07)];PC=_hp.mean(0);_u,_s,_vt=np.linalg.svd(_hp-PC);PN=_vt[2]*np.sign(_vt[2][2]);FT=_h[_h[:,1]<_h[:,1].min()+.02].mean(0)
def solve(P,s,target,x0,face_=None,up=None,el=None,w=(900,60,40,60)):
    """arm s: palm centre to target; palm normal along face_, fingers along up, elbow near el"""
    sd='L' if s>0 else 'R';mr=np.array([s,1,1]);nn=lambda v:np.array(v,float)/np.linalg.norm(v)
    def mk(a):A=dict(P);A['sh'+sd]=(a[0],0,s*a[1]);A['el'+sd]=(a[2],s*a[3],s*a[4]);A['tw'+sd]=s*a[5];return A
    P_e=dict(dict(sc=.60,sx=.86));rest=np.array([PC,PC+PN*.05,FT,(.295,.31,-.03)])*mr
    def f(a):
        q=poser(dict(P_e,**mk(a)))(rest,'h_skinc');h=q[0];c=w[0]*((h-target)**2).sum()+.00001*((a-np.array(x0))**2).sum()+.0004*max(0,abs(a[5])-95)
        if face_ is not None:c+=.05*(1-nn(q[1]-h)@nn(face_))
        if up is not None:c+=.05*(1-nn(q[2]-h)@nn(up))
        if el is not None:c+=w[3]*((q[3]-el)**2).sum()
        return c
    B=None
    for tw in(0,60,-60):
        x=np.array(x0,float);x[5]=tw;r=minimize(f,x,method='Nelder-Mead',options=dict(maxiter=1600,maxfev=1600))
        if B is None or r.fun<B.fun:B=r
    print(sd,B.x.round(1),round(float(B.fun),4),flush=True);return mk(B.x)

def lidline(im,P,cam,cry=0.,w=300,h=520):
    """lash line of shut eyes, drawn from the reshaped head"""
    for sd in(1,-1):
        a=np.linspace(-1,1,17);x=sd*.366+a*.185;y=7.175-(.050*(1-a*a) if cry<.4 else -.028*(1-a*a));z=1.42-.25*np.clip(np.abs(x)-.30,0,1)-.06*a*a;q=proj(cam,tow(P,np.stack([x,y,z],1)),w,h);n=1
        p=np.round(q[:,:2]).astype(np.int32);cv2.polylines(im,[p],False,(48,16,18),n)
    return im
