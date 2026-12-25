"""grandfather (green cardigan, white beard, round glasses), three quiet children, daughter; living room"""
from who import *
import geo,body as BD
ME='/home/claude/px/vid/sofachildren/'
Q.update(card=hx('04180f 0a2a1a 12402a 1c583a 28704c 388a60 50a478 72be94 9ad6b4 c6ecd4 ecfcf2'),plumS=hx('140622 240e3a 381a56 4e2872 663a8e 8050a8 9a6cc0 b48cd4 ceaee6 e4d0f4 f8eefe'),apr=hx('4a2418 6e3a26 945238 b86e4c d48a62 e6a67e f2c09c f8d6b8 fce6d2 fef4e8 fffcf6'),
 slip=hx('200810 3a1020 581a32 782848 963a5e b05274 c67290 d896ae e8bccc f4dce6 fcf4f8'),silv=hx('3a3a48 565664 727280 8e8e9a a8a8b4 c0c0ca d4d4dc e4e4ea f2f2f6 fcfcfe ffffff'),brass=hx('2a1404 4a2608 723e0e 9a5a18 be7c26 da9e3a eebe58 f8d884 fdecb6 fff8e0 ffffff'),dat=hx('100406 1e080a 300e10 481818 622422 7e3630 9c4e42 ba6e5c d6968072'[:-2]+' ecc0ac fae6da'),jeanb=hx('0a1026 121c3c 1c2c56 283e70 38548a 4c6ea2 688aba 8aa8ce b0c6e0 d6e2f0 f4f8fc'),pyj=hx('0c1838 162650 22386c 324e88 4668a4 6084bc 80a2d0 a4c0e2 c6daf0 e2eefa fafdff'))
RAW['o_card']=shell(lambda c:(isarm(c)&(c[:,1]>.115))|(tors(c)&(c[:,1]>.10)&(c[:,1]<.630-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.022-.006*ss_(v[:,1],.50,.60),9)
def _hem():
    ys=np.linspace(.26,-.115,26);th=np.linspace(0,2*np.pi,72,endpoint=False);R_=[]
    for y in ys:
        k=ss_(np.array(y),.26,-.115);rx=np.interp(y,[-.115,0,.10,.26],[.232,.226,.208,.184]);rz=np.interp(y,[-.115,0,.10,.26],[.196,.190,.168,.134]);f=.004*np.sin(th*11+y*9)*k;R_.append(np.stack([(rx+f)*np.sin(th),np.full(72,y),(rz+f)*np.cos(th)-.012],1))
    return loft(R_)
RAW['o_hem']=_hem()
def _gl():
    m=[];th=np.linspace(0,2*np.pi,25);z=.099
    for s in(-1,1):
        p=[(s*.0345+.0215*np.cos(a),.808+.0195*np.sin(a),z-.10*abs(.0215*np.cos(a)+.0345)**1.5) for a in th];m+=[cyl(a,b,.0024,6) for a,b in zip(p,p[1:])];m.append(cyl((s*.056,.812,z-.004),(s*.077,.812,-.005),.0024,6))
    m.append(cyl((-.013,.811,z),(.013,.811,z),.0024,6));return cat(*m)
RAW['g_spec']=_gl()
def gspec(P):v=np.asarray(RAW['g_spec'].vertices);return (trimesh.Trimesh(poser(P)(v,'g_hair'),RAW['g_spec'].faces,process=False),v,Q['ink'],'gloss','spec')
SKO=hx('2a0e0c 4a1e16 703222 964a30 b46642 cc845c e0a27c eebc98 f8d6b8 fdeacf fff8ea')
def gramps(P,top='card',tr='navy',spec=True,trous=True):
    P=dict(dict(sx=.93),**P);o=[pose('h_skinc',P,SKO,'skin','skin'),pose('h_hair',P,Q['silv'],'hair','hair'),pose('h_brow',P,Q['silv'],'x','brow'),pose('o_card',P,Q[top],'cloth','card'),pose('o_hem',P,Q[top],'cloth','card')]
    if trous:o+=[pose('h_trou',P,Q[tr],'cloth'),pose('h_boot',P,Q['wine'],'x')]
    if spec:o.append(gspec(P))
    return o
bb_=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def paintg(d,open_=1.,smile=.6,shirt=True):
    """white beard, shirt in the cardigan V, buttons, eyes"""
    nm=np.array(d['names']+['']);A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];pn=nm[d['pid']];px=1/d['ppm'];im=d['im'].astype(float);h,w=x.shape;b=bb_(h,w);N=d['N'];v=.10+.46*np.clip(N@LK,0,1)*(.3+.7*d['ac'])+.30*d['ac'];n=vn(A,330,4);ax=np.abs(x)
    q=lambda k,p,vv:im.__setitem__(k,p[np.clip(np.floor(np.clip(vv,0,.999)*len(p)+b*.8),0,len(p)-1).astype(int)][k]);sk=pn=='skin'
    B=sk&(y<.742+.55*np.clip(ax-.028,0,1))&(y>.683)&(z>-.012+0*x);q(B,Q['silv'],v*.85+.14+.10*n);mo=sk&(ax<.019)&(np.abs(y-.7345-smile*9*x*x)<max(px*.5,.0024))&(z>.03);im[mo]=(120,48,50)
    ex,ey=.0325,.8095
    for s in(-1,1):
        e=(x-s*ex);w_=sk&(z>.02)&(np.abs(e)<.0125)
        if open_<.3:im[w_&(np.abs(y-ey+.001)<max(px*.5,.0018))]=(50,20,20);continue
        op=w_&(np.abs(y-ey)<max(.0052,px*.75));im[op]=(244,238,230);im[op&(np.abs(e)<max(.0056,px*.6))]=(36,18,16)
    c=pn=='card'
    if shirt:
        wd=np.clip((y-.30)*.26,0,.060);V=c&(z>0)&(ax<wd);q(V,Q['white'],v+.12);e=c&(z>0)&(np.abs(ax-wd)<px*.7)&(y>.30);im[e]=Q['card'][1];l=c&(z>0)&(ax<px*.6)&(y<=.30);im[l]=Q['card'][1]
        for yy in(.24,.15,.06):im[c&(z>0)&(np.hypot(x-.012,y-yy)<max(.007,px*.8))]=(240,214,130)
    sp=pn=='spec';im[sp]=(84,46,34);ns=cv2.dilate(sp.astype(np.uint8),np.ones((3,3)))>0;im[d['e']&~ns]=np.array([18,8,18]);d['im']=im.clip(0,255).astype(np.uint8);return d
def rg(P,cam,w=300,h=520,extra=(),op=1.,aon=14,**k):
    d=render(gramps(P,**k)+list(extra),cam,w,h,aon=aon,aol=.25,edge=.016,line=(18,8,18));return paintg(d,op,shirt=k.get('top','card')=='card')
# plate of dates: position c, tilt none
def plate(c,r=.115):
    th=np.linspace(0,2*np.pi,40,endpoint=False);R=lambda q,y:np.stack([c[0]+q*np.sin(th),np.full(40,c[1]+y),c[2]+q*np.cos(th)],1);o=[(loft([R(.001,0),R(r*.6,0),R(r,.022),R(r*1.04,.024),R(r,.017),R(r*.6,.008),R(.001,.008)]),None,Q['brass'],'gloss','plate')];rr=np.random.default_rng(3);D=[]
    for i in range(13):
        a=i*2.4;q=r*.70*math.sqrt(i/13);y=.022+(.022 if i<5 else 0);m=trimesh.creation.icosphere(2);v=m.vertices*np.array([.030,.0135,.0145]);R0=rot(0,rr.uniform(0,180),rr.uniform(-8,8));D.append(trimesh.Trimesh(v@R0.T+np.array([c[0]+q*np.sin(a),c[1]+y,c[2]+q*np.cos(a)]),m.faces,process=False))
    o.append((cat(*D),None,Q['dat'],'gloss','dates'));return o
def ptg(P,q,n='h_skinc'):P=dict(dict(sx=.93),**P);return poser(P)(np.array([q,q],float),n)[0]
def reachg(P,s,target,x0,rest=(.44,-.04,.02),w=.00001,ef=None):
    sd='L' if s>0 else 'R'
    def f(a):
        A=dict(P);A['sh'+sd]=(a[0],0,s*a[1]);A['el'+sd]=(a[2],s*a[3],0);h=ptg(A,(s*rest[0],rest[1],rest[2]));return 900*((h-target)**2).sum()+w*((a-np.array(x0))**2).sum()
    r=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500));a=r.x;h=dict(P);h['sh'+sd]=(a[0],0,s*a[1]);h['el'+sd]=(a[2],s*a[3],0);print('reach',sd,a.round(0),round(float(r.fun),3));return h

def seatloft(P,pal,nm,part=None,sty='cloth',gr=0.):
    """loose long robe (or a lap blanket) for somebody sitting: rings along a bent spine"""
    S=np.array([(.605,-.030,.075,.062),(.56,-.025,.140,.090),(.45,-.015,.178,.122),(.25,-.010,.190,.128),(.08,-.010,.212,.140),(-.02,.050,.232,.130),(-.045,.20,.238,.112),(-.045,.36,.232,.108),(-.12,.470,.228,.106),(-.30,.500,.232,.105),(-.55,.500,.242,.112),(-.80,.495,.262,.125)]);u=np.linspace(0,1,len(S));lo,hi=part or (0,1);t=np.linspace(lo,hi,70);C=np.stack([gf1(np.interp(t,u,S[:,i])) for i in range(4)],1);th=np.linspace(0,2*np.pi,80,endpoint=False);T=np.gradient(C[:,:2],axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);R_=[]
    for (y,z,a,b),(ty,tz),q in zip(C,T,t):
        f=(.007*np.sin(th*7+q*9)+.005*np.sin(th*13-q*14))*np.clip((q-.25)*4,0,1);n=np.array([-tz*-1,ty*-1]);ny,nz=tz,-ty;c=np.cos(th)*(b+f+gr);R_.append(np.stack([(a+f+gr*.8)*np.sin(th),y+c*ny,z+c*nz],1))
    m=loft(R_);v=np.asarray(m.vertices);R0=rot(*P.get('rroot',(0,0,0)));w=(v*np.array([P.get('sx',1.)*1.06,1,1]))@R0.T*P.get('sc',1.)+np.array(P.get('root',(0,0,0)),float);r0=np.stack([v[:,0],np.repeat(-t*1.6,80),np.repeat(t*1.75,80)],1);return (trimesh.Trimesh(w,m.faces,process=False),r0,pal,sty,nm)
from scipy.ndimage import gaussian_filter1d
gf1=lambda a:gaussian_filter1d(a,1.6,mode='nearest')
def lady(P,hij='sky',rb='wine'):
    P=dict(dict(sc=.95,sx=.86),**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,Q[hij],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,Q[rb],'cloth',lambda c:c[:,1]>-9),seatloft(P,Q[rb],'robe',(0,.885)),shb2(P,Q[rb]),pose('h_boot',P,Q['shoe'],'x')]

def shb2(P,pal):
    m=cat(*[ball((q*.168,.535,-.028),(.078,.080,.080)) for q in(-1,1)]);v=np.asarray(m.vertices);return (trimesh.Trimesh(poser(P)(v,'m_slv'),m.faces,process=False),v,pal,'cloth','robe')
