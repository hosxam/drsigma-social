"""evening ward: ochre walls, teal curtain, striped pyjamas, a doctor in a white coat and magenta scarf"""
from base import *;from base import _ax
import w_geo as WG
from scipy.optimize import minimize
FL=WG.FL;MT=WG.MT;BW=WG.BW;HZ=WG.HZ;BK=52
K.update(ochre=hx('2a1206 482008 6a340e 8c4c18 ac6826 c88438 dc9e50 ecb870 f6d096 fce6c0 fff6e4'),teal=hx('031418 06242a 0a363c 105054 18686a 24827e 389c92 5cb6a6 8accba badfd0 e6f6ee'),
 indig=hx('0a0a24 14143a 1e2054 2c3070 3e448c 545ca6 6e78bc 8c96d0 aeb6e2 d2d8f2 f4f6fe'),mag=hx('24041c 40082e 600e42 821858 a4286e c23e84 d85e9a e884b2 f4aecc fbd6e4 fff2f8'),coat=hx('343250 4e4e6e 6e7090 9294ae b2b4c8 ccced e2e4ec'.replace('ccced','ccced8')+' f0f2f6 fafbfd ffffff ffffff'),
 pyj=hx('3a4258 566078 76809a 98a2b8 b6bece d0d6e0 e2e6ee f0f2f7 fafbfd ffffff ffffff'),oak=hx('1e0c06 34180c 4e2814 6c3c1e 8a522c a66c3e be8654 d2a270 e4be92 f2d8b8 fcf0e0'))
SKM=hx('30120c 50241a 743a28 98553a b67250 ce8e68 e0a884 eec2a2 f8dac2 fff0e2 ffffff')
T=WG.trolley(BK);P=[]
def A(m,p,s,n):P.append((m,None,K[p] if isinstance(p,str) else p,s,n))
A(T['t_matt'],'navy','x','matt');A(T['t_sheet'],'linen','cloth','sheet');A(T['t_pill'],'linen','cloth','pill');A(T['t_frame'],'steel','gloss','frame');A(T['t_wheel'],'dark','x','wheel')
RX=BW+.055;RY=MT+.17
def railm(x):
    z0,z1=-.05,.62;return cat(*[cyl((x,MT-.10,z),(x,RY,z),.0095) for z in np.linspace(z0+.05,z1-.05,5)],cyl((x,RY,z0),(x,RY,z1),.0165,20),cyl((x,MT-.10,z0),(x,RY,z0),.0165),cyl((x,MT-.10,z1),(x,RY,z1),.0165))
A(railm(-RX),'steel','gloss','rail')
def lg(X,z):return .16*(np.exp(-(np.abs(X-.10)/.105)**3)+np.exp(-(np.abs(X+.10)/.105)**3))*(1-.25*ss_(np.array(z),.3,.8))
def blanket(z0=-.24,z1=.97,lift=0.,nv=120):
    def f(u,v):
        z=lp(z0,z1,v);x=lp(-1,1,u);X=x*(BW+.022);a=abs(x);y=MT+.04+lift+lg(X,z)+.07*np.exp(-((z-.86)/.06)**2)*(np.abs(X)<.2)+.035*np.exp(-((z+.10)/.16)**2)*np.exp(-(X/.2)**4)+.010*np.sin(z*23+X*13+2*np.sin(X*9+z*5))+.006*np.sin(z*47-X*22)
        if a>.90:k=(a-.90)/.10;X=np.sign(x)*(BW+.012+lift+.02*k);y=MT+.04-.26*k**1.2+.012*np.sin(z*30)
        return (X,y,z)
    return grid(f,90,nv)
A(blanket(),'indig','cloth','blk');A(blanket(-.25,-.13,.014,14),'linen','cloth','hem')
ZB=-1.72;wx0,wx1,wy0,wy1=-.28,.52,.70,1.66
A(cat(BX(-2.6,wx0,.16,3.2,ZB-.06,ZB),BX(wx1,3,.16,3.2,ZB-.06,ZB),BX(wx0,wx1,.16,wy0,ZB-.06,ZB),BX(wx0,wx1,wy1,3.2,ZB-.06,ZB)),'ochre','wall','wall');A(BX(-2.6,3,FL,.10,ZB-.06,ZB),'teal','wall','dado');A(BX(-2.6,3,.10,.16,ZB-.06,ZB+.03),'linen','x','strip')
A(grid(lambda u,v:(lp(-2.6,3,u),FL,lp(ZB,3,v)),60,60),'cob','floor','floor')
A(BX(wx0-.02,wx1+.02,wy0-.02,wy1+.02,ZB-.09,ZB-.08),'sky','x','sky')
A(cat(BX(wx0-.05,wx0,wy0-.05,wy1+.05,ZB-.05,ZB+.03),BX(wx1,wx1+.05,wy0-.05,wy1+.05,ZB-.05,ZB+.03),BX(wx0-.05,wx1+.05,wy1,wy1+.05,ZB-.05,ZB+.03),BX(wx0-.09,wx1+.09,wy0-.06,wy0,ZB-.05,ZB+.10),BX(wx0,wx1,1.16,1.19,ZB-.05,ZB-.01)),'linen','x','wfr')
def curt():
    def f(u,v):
        z=lp(ZB+.20,.45,u);y=lp(1.92,FL+.10,v);a=u*62;return (-1.02+.055*np.sin(a)*(.6+.4*v)+.02*np.sin(a*2.3+v*3),y,z+.02*np.cos(a))
    return grid(f,240,30)
A(curt(),'teal','cloth','curt');A(cyl((-1.02,1.94,ZB),(-1.02,1.94,.6),.016),'steel','gloss','crail')
# monitor on an arm, cabinet and lamp
MXC,MYC=.98,1.44;MQ=np.array([(MXC-.20,MYC+.145,ZB+.187),(MXC+.20,MYC+.145,ZB+.187),(MXC+.20,MYC-.145,ZB+.187),(MXC-.20,MYC-.145,ZB+.187)])
A(cat(rbox(MXC-.23,MXC+.23,MYC-.18,MYC+.18,ZB+.09,ZB+.18,.02,3),cyl((MXC,MYC,ZB),(MXC,MYC,ZB+.1),.03)),'linen','gloss','mon');A(BX(MXC-.20,MXC+.20,MYC-.145,MYC+.145,ZB+.18,ZB+.187),'black','x','mscr')
A(cat(rbox(-.88,-.46,FL+.02,-.04,-1.42,-1.02,.015,2)),'oak','wood3','cab');A(cat(*[BX(-.84,-.50,y,y+.012,-1.02,-1.012) for y in(-.36,-.62)],cyl((-.70,-.24,-1.0),(-.64,-.24,-1.0),.01)),'dark','x','cabl')
A(cat(cyl((-.74,-.04,-1.24),(-.74,.20,-1.24),.012),cyl((-.74,-.04,-1.24),(-.74,-.02,-1.24),.07,28)),'brass','gloss','lampf');A(WG.O.trimesh.Trimesh(*(lambda m:(m.vertices,m.faces))(grid(lambda u,v:((-.74+(.115-.05*v)*np.cos(u*6.2832)),.16+.15*v,-1.24+(.115-.05*v)*np.sin(u*6.2832)),40,6)),process=False),'linen','flatc','shade')
A(cat(cyl((-.56,-.04,-1.12),(-.56,.07,-1.12),.032,20)),'sky','gloss','cup')
def bz(a,b,c,d,n=18):u=np.linspace(0,1,n)[:,None];return (1-u)**3*np.array(a,float)+3*u*(1-u)**2*np.array(b,float)+3*u*u*(1-u)*np.array(c,float)+u**3*np.array(d,float)
def tube(p,r,n=8):return cat(*[cyl(p[i],p[i+1],r,n) for i in range(len(p)-1)])
# ------------------------------------------------ arms
_v=np.asarray(RAW['h_skinc'].vertices,float);_e=np.array([.295,.31,-.03]);_k=(_v[:,0]>.2)&(_v[:,1]<.35);_w=_v[_k];_u=(_w-_e)@_ax;um=_u.max();palm=_w[(_u>um-.12)&(_u<um-.07)].mean(0);tipp=_w[_u>um-.03].mean(0)
def solve(base,s,tgt,fd,x0,TW=-75,wf=.02):
    sd='L' if s>0 else 'R';mir=np.array([s,1,1]);ps=lambda q:dict(base,**{'sh'+sd:(q[0],q[3]*s,q[1]*s),'el'+sd:(q[2],q[4]*s,0),'tw'+sd:TW*s})
    def L(q):a=poser(ps(q))(np.array([palm,tipp])*mir,'h_skinc');d=a[1]-a[0];d/=np.linalg.norm(d);return ((a[0]-np.array(tgt))**2).sum()*80+wf*(1-d@np.array(fd)/np.linalg.norm(fd))+3e-7*((q-x0)**2).sum()+1e-3*max(0,q[2])**2
    b=min((minimize(L,x,method='Nelder-Mead',options=dict(maxiter=3000)) for x in(np.array(x0,float),np.array([-30.,-15,-40,0,0]))),key=lambda r:r.fun);print(s,round(b.fun,4),b.x.round(1).tolist());return ps(b.x)
RAW['pyj']=shell(lambda c:(isarm(c)&(c[:,1]>.13))|(tors(c)&(c[:,1]>-.05)&(c[:,1]<.632-.07*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.07))),lambda v:.014+.010*np.clip((.40-v[:,1])/.3,0,1)-.004*ss_(v[:,1],.52,.60),7)
B0=dict(root=(0,.03,0),rroot=(-90,0,0),waist=(BK-2,0,0),neck=(8,0,-2))
PF=HERE+'a/pose.pkl'
if os.path.exists(PF):LY=pickle.load(open(PF,'rb'))
else:
    LY=solve(solve(B0,1,(.19,MT+.235,.12),np.array([-.25,-.1,.95]),[-14,-6,-46,-10,0]),-1,(-.20,MT+.245,.10),np.array([.18,-.1,.95]),[-14,-6,-46,-10,0]);pickle.dump(LY,open(PF,'wb'))
def him(LY,br=0.):
    H=[pose('h_skinc',LY,SKM,'skin','skin'),pose('h_hair',LY,K['grey'],'hair','hair'),pose('h_brow',LY,K['grey'][1:6],'x','brow'),pose('pyj',LY,K['pyj'],'cloth','pyj')]
    m=H[0][0];c=H[0][1][np.asarray(m.faces)].mean(1);keep=~((tors(c)&(c[:,1]<.54))|(isarm(c)&(c[:,1]>.17))|((np.abs(c[:,0])>.095)&(c[:,1]>.40)&(c[:,1]<.615)));H[0]=(trimesh.Trimesh(m.vertices,m.faces[keep],process=False),)+H[0][1:]
    g=H[3];q=np.array(g[1]);w=np.exp(-((q[:,1]-.36)/.16)**2)*np.clip(q[:,2]*12+.5,0,1)*(np.abs(q[:,0])<.2);q[:,2]+=.014*br*w;H[3]=(trimesh.Trimesh(poser(LY)(q,'pyj'),g[0].faces,process=False),)+g[1:]
    return H
def clipm(LY,s=-1):
    """the clip on his pointing finger, plus the lead"""
    f=poser(LY);tp=f(np.array([tipp,palm])*[s,1,1],'h_skinc');k=_w[_u>um-.10];r=f(k*[s,1,1],'h_skinc');d=tp[0]-tp[1];d/=np.linalg.norm(d);j=np.argsort(-(r@d)+0)[:40];c=r[j].mean(0);e1=d;up=np.array([0,1.,0]);up-=e1*(up@e1);up/=np.linalg.norm(up);e2=np.cross(up,e1);b=rbox(-.018,.018,-.017,.021,-.052,.020,.007,3);R=np.stack([e2,up,e1]);m=trimesh.Trimesh(np.asarray(b.vertices)@R+c,b.faces,process=False);l=rbox(-.010,.010,.0205,.0225,-.030,.006,.001,1);l=trimesh.Trimesh(np.asarray(l.vertices)@R+c,l.faces,process=False)
    a=c-e1*.05+up*.012;return [(m,None,K['indig'],'gloss','clip'),(l,None,hx('20c070 30e088 50f8a0 90ffc0 d0ffe0'),'flatc','cled'),(tube(bz(a,a+[-.10,.04,-.14],a+[-.24,-.12,-.4],(-.45,.1,-1.0)),.0045),None,K['dark'],'x','lead')],c
# ------------------------------------------------ doctor
def coatrobe(P,ph=None,amp=0.):
    m,v,_,s,_n=robe(P,ph,amp);w=np.array(P.get('waist',(0,0,0)),float);u=np.array(v);k=ss_(v[:,1],.0,.30)[:,None];j=np.array(J['waist']);u=u*(1-k)+((u-j)@rot(*w).T+j)*k;R0=rot(*P.get('rroot',(0,0,0)));return (trimesh.Trimesh(P.get('sc',1.)*((u*[P.get('sx',1.)*1.1,1,1])@R0.T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v,K['coat'],'cloth','robe')
def doc(P,ph=None,amp=0.):
    P=dict(dict(sc=.95,sx=.86),**P);return [pose('f_skin',P,SKM,'skin','fskin'),pose('f_hijab',P,K['mag'],'cloth','hijab'),armcut('h_skinc',P,SKM,'skin',lambda c:isarm(c)&(c[:,1]<.13)),armcut('m_slv',P,K['coat'],'cloth',lambda c:c[:,1]>-9),coatrobe(P,ph,amp)],P
PLS=[((-.74,.42,-1.0),.95,.35),((1.2,2.2,1.8),2.6,.3)]
CM=dict(wide=camera(20,15,178,(.10,.42,-.35)),mid=camera(16,14,335,(.0,.62,-.6)))
def paintface(d,op=1.,mouth=0.):
    A_=d['A'];x,y,z=A_[...,0],A_[...,1],A_[...,2];r=np.random.default_rng(4);n=r.random(x.shape);im=d['im'];px=1/d['ppm'];sk=pick(d,'skin')&(z>.0)&(y>.66)&(y<.82)
    # short grey moustache + stubble
    b=.62*(np.clip((.757-y)/.010,0,1)*np.clip((y-.668)/.012,0,1));b=np.where(np.abs(x)>.040,.5*np.clip((.795-y)/.02,0,1)*np.clip((y-.668)/.012,0,1),b);b=np.where((np.abs(x)<.028)&(y>.742)&(y<.755),1.3,b);b*=~((np.abs(x)<.026)&(y>.722)&(y<.742));k=sk&(n<b*.62);v=np.clip(.36+.30*d["v"]+.10*(n*3.7%1),0,.99);im[k]=K['grey'][(v*11).astype(int)][k]
    hr=pick(d,'hair');q=gaussian_filter(r.standard_normal(x.shape),(1.5,.6));q/=q.std();v=np.clip(.10+.55*d['v']+.13*q,0,.99);im[hr]=K['grey'][(v*11).astype(int)][hr]*np.array([.86,.88,.96])
    fr=cv2.dilate(hr.astype(np.uint8),np.ones((3,3)))>0;k=pick(d,'skin')&fr&(n<.5);im[k]=(110,96,104)
    s0=pick(d,'skin')&(z>.03);q=max(px*.62,.0026)
    for s in(-1,1):
        e=(x-s*.0325)*s;w=s0&(np.abs(e)<.0165);hh=max(.0068,px*.9);yl=.8095-hh+2*hh*op
        if op>.15:o=w&(np.abs(y-.8095)<hh)&(y<yl);im[o]=(238,230,222);im[o&(np.abs(e)<max(.0062,px*.7))]=(34,16,16)
        lid=w&(y>=yl)&(y<.8095+hh*1.1);im[lid]=SKM[6];ln=w&(np.abs(y-yl)<q*.6);im[ln]=(36,14,16)
        b=s0&(np.abs(e)<.020)&(np.abs(y-.8300)<max(.0026,px*.5));im[b]=(92,86,96)
    k=s0&(np.abs(x)<.021)&(np.abs(y-.7355)<max(px*.5,.0025+.012*mouth));im[k]=(96,26,34) if mouth<.2 else (44,8,16)
    for s in(-1,1):k=s0&(((x-s*.0085)/.0046)**2+((y-.7575)/.0028)**2<1);im[k]=(80,30,26)
    return d
def post(d,cam):
    X=d['X'];a=lay(d,(.40,.36,.52),[(.95,.62,.26),(.50,.46,.48)],[1.7,1.5]).astype(float)
    fk=d['fk'];a[fk]=d['im'][fk]*np.array([.98,.88,.84]);y=X[...,1];x=X[...,0];h,w=y.shape
    k=pick(d,'sky');v=np.clip((y-.78)/.9,0,.99);sk=hx('f8a860 e87a5c b85272 7c3c80 48307c 2a2464 1a1a4c');a[k]=sk[np.clip(np.floor(v*7+BBt(h,w)*.8),0,6).astype(int)][k];r=np.random.default_rng(5);q=wx0
    while q<wx1:
        ww=r.uniform(.05,.11);t=wy0+r.uniform(.12,.42);m=k&(x>q)&(x<q+ww)&(y<t);a[m]=(46,30,76);u_=(x-q)/.022;v_=(y-wy0)/.034;m2=m&(u_%1>.45)&(v_%1>.5)&(np.sin(np.floor(u_)*12.9+np.floor(v_)*78.2+q*40)>.0);a[m2]=(255,206,112);q+=ww+.008
    k=pick(d,'dado');t=k&((np.abs((y/.15)%1-.5)>.46)|(np.abs((x/.15)%1-.5)>.46));a[t]*=.66
    k=pick(d,'pyj');u=(d['A'][...,0]*1.+.0)/.030;st=k&((u%1)<.36);a[st]=a[st]*np.array([.34,.50,.86]);
    col=k&(np.abs(d['A'][...,0])<.0035)&(d['A'][...,2]>0);a[col]*=.6
    k=pick(d,'robe');R=d['A'];f=k&(np.cos(np.arctan2(R[...,0],R[...,2]))>0);xx=np.abs(R[...,0]);op=.018+.10*np.clip((R[...,1]-.25)/.35,0,1);i=f&(xx<op);a[i]=a[i]*np.array([.22,.50,.62]);e=f&(np.abs(xx-op)<.005);a[e]*=.45;e=f&(np.abs(xx-.11)<.045)&(np.abs(R[...,1]-.10)<.004);a[e]*=.5
    k=pick(d,'cled');a[k]=(120,255,180);k=pick(d,'shade');a[k]=np.clip(a[k]*.4+np.array([250,206,130])*.72,0,255)
    return np.clip(a,0,255).astype(np.uint8)
def shoot(parts,cam,op=(1.,),aon=12,w=300,h=520,df=None):
    """op: list of (lids, mouth) -> list of pictures"""
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.22,edge=.02,pls=PLS);b=d['im'].copy();o=[]
    for q in op:
        q=q if isinstance(q,tuple) else (q,0.);d['im']=b.copy();paintface(d,*q)
        if df is not None:faceit(d,df.get('o',1.),df.get('m',0.),0.,df.get('g',0.),'fskin')
        d['fk']=(d['im']!=b).any(-1);o.append(post(d,cam))
    d['a']=o[0];return o,d
