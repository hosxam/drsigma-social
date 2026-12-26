"""the man: 72, white beard, glasses, plum waistcoat, long white sleeves"""
from base import *;from base import _ax
from scipy.optimize import minimize
K['teal']=hx('062028 0a3038 10444a 18595c 227070 318884 4aa098 6cb8ac 94cec0 c0e4d6 e6f6ee')
K['plumv']=hx('12040e 240a1c 38122c 4e1a3c 64254c 7a315c 90426e a65a84 bc789c d2a0ba ecd0de')
K['slate']=hx('0a1220 141f32 1f2e46 2c3f5a 3b526e 4e6784 667f9a 849ab0 a6b8c8 ccd8e0 eef4f8')
K['white']=hx('3a4668 5a688a 7e8ca8 a0acc2 bcc6d6 d2dae4 e2e8ee f0f4f6 fafcfc ffffff ffffff')
K['silver']=hx('4a4a58 686876 868692 a2a2ac bcbcc4 d0d0d6 e0e0e4 eeeef0 f8f8f8 ffffff ffffff')
K['saff']=hx('4a1c02 7a3404 a85208 d07414 ec961e fab236 ffc858 ffda84 ffeab2 fff6da ffffff')
K['orng']=hx('4a1002 7c2404 b04008 dc6010 f6821e ffa03a ffba5e ffd28c ffe6b8 fff4de ffffff')
RAW['vest']=O._C['h_vest'][0][1]
def _gl():
    p=[]
    for s in(-1,1):
        c=np.array([s*.0325,.8075,.108]);n=26;q=[c+[.0235*np.cos(a),.0185*np.sin(a),-.010*(abs(.0235*np.cos(a)*s+.0)/.0235)*(np.cos(a)*s>0)] for a in np.linspace(0,2*np.pi,n)];p+=[cyl(q[i],q[i+1],.0019,6) for i in range(n-1)];p.append(cyl(c+[s*.0235,.004,-.010],(s*.078,.812,.0),.0018,6))
    p.append(cyl((-.009,.810,.111),(.009,.810,.111),.0019,6));return cat(*p)
RAW['glasses']=_gl()
RAW['collar']=shell(lambda c:tors(c)&(c[:,1]>.612)&(c[:,1]<.668-.026*np.clip(c[:,2]/.1,0,1))&(np.abs(c[:,0])<.092),.015,5)
_ii=np.asarray(O._C['h_skinc'][0][1].vertices)
def posh(n,P,pal,st,name):m=RAW[n];v=np.asarray(m.vertices,float);return (trimesh.Trimesh(poser(P)(v,'h_hair'),m.faces,process=False),v,pal,st,name)
def cutm(q,keep):
    m,v,*r=q;f=np.asarray(m.faces);c=v[f].mean(1);return (trimesh.Trimesh(m.vertices,f[keep(c)],process=False),v,*r)
def man_(P):
    sk=cutm(pose('h_skinc',P,SKM,'skin','skin'),lambda c:~((tors(c)&(c[:,1]<.632))|(isarm(c)&(c[:,1]>.15))))
    inn=cutm(pose('h_skinc',P,K['plumv'],'cloth','inner'),lambda c:((tors(c)&(c[:,1]>.0)&(c[:,1]<.640))|(isarm(c)&(c[:,1]>.15))))
    return [sk,inn,pose('h_hair',P,K['silver'],'hair','hair'),pose('h_brow',P,K['silver'],'x','brow'),cutm(pose('h_trou',P,K['slate'],'cloth','trou'),lambda c:c[:,1]<.035),pose('h_boot',P,K['dark'],'x','boot'),pose('h_shirt',P,K['plumv'],'cloth','shirt'),pose('m_slv',P,K['plumv'],'cloth','slv'),pose('collar',P,K['white'],'cloth','vest'),posh('glasses',P,K['black'],'x','glass')]
_v=np.asarray(RAW['h_skinc'].vertices,float);_e=np.array([.295,.31,-.03]);_k=(_v[:,0]>.2)&(_v[:,1]<.35);_w=_v[_k];_u=(_w-_e)@_ax;um=_u.max();palm=_w[(_u>um-.12)&(_u<um-.07)].mean(0)
def hand_(P,s):return poser(P)(palm[None]*[s,1,1],'h_skinc')[0]
def reach_(base,s,tgt,x0=(-40,0,-10,-50),tw=0.):
    """x0 = sh x, sh z, el x, sh y"""
    sd='L' if s>0 else 'R';ps=lambda q:dict(base,**{'sh'+sd:(q[0],q[3]*s,q[1]*s),'el'+sd:(q[2],0,0),'tw'+sd:tw});L=lambda q:((poser(ps(q))(palm[None]*[s,1,1],'h_skinc')[0]-np.array(tgt))**2).sum()*100+2e-6*((q-np.array(x0))**2).sum()+1e-3*max(0,q[2])**2
    b=minimize(L,np.array(x0,float),method='Nelder-Mead',options=dict(maxiter=2500));return ps(b.x)
def paint(d,a,op=1.):
    """beard, hair strands, eyes; a = lit picture"""
    b=d['im'].copy();faceit(d,op) if d['ppm']<420 else fine(d,op);fk=(d['im']!=b).any(-1);a[fk]=d['im'][fk]*np.array([1.,.96,.95])
    A_=d['A'];x,y,z=A_[...,0],A_[...,1],A_[...,2];r=np.random.default_rng(4);n=r.random(x.shape)
    q=np.clip((.757-y)/.010,0,1)*np.clip((y-.655)/.014,0,1);q=np.where(np.abs(x)>.036,np.clip((.812-y)/.02,0,1)*np.clip((y-.655)/.014,0,1),q);q*=~((np.abs(x)<.024)&(y>.7285)&(y<.7455));k=pick(d,'skin')&(z>-.012)&(y>.65)&(y<.82)&(n<q*1.6)&((np.abs(x)>.054-.25*(.76-y))|(y<.757));N1=vn(A_*np.array([1,.3,1]),300,5);v=np.clip(.30+.52*d['v']+.07*N1,0,.99);a[k]=K['silver'][(v*11).astype(int)][k]
    k2=pick(d,'skin')&(y<.665)&(y>.20)&((np.abs(x)>.066)|(z<-.045)&(y<.640));a[k2]=K['plumv'][np.clip((d['v'][k2]*.86*11),0,10).astype(int)]*np.array([.92,.86,.96])
    hr=pick(d,'hair');g=gaussian_filter(r.standard_normal(x.shape),(1.5,.6));g/=g.std();v=np.clip(.22+.60*d['v']+.09*g,0,.99);a[hr]=K['silver'][(v*11).astype(int)][hr]*np.array([.94,.94,1.]);e=d['e']&(hr|k);a[e]=a[e]*.45
    return a
def fine(d,op=1.):
    """detailed eyes, nose, mouth in the relaxed face, for close views"""
    A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];im=d['im'];sk=pick(d,'skin')&(z>.03)&(y>.70)&(y<.88)
    for s in(-1,1):
        e=(x-s*.0325)*s;h=.0066*op*np.clip(1-(e/.0146)**2,0,1)**.7;q=y-.8090+e*-.05;w=sk&(np.abs(e)<.0146)&(q<h*.45)&(q>-h*.80);im[w]=(236,226,218);im[w&(q>h*.12)]=(186,164,158)
        ir=w&(np.hypot(e+.001,q+.0004)<.0062);im[ir]=(84,50,30);im[ir&(np.hypot(e+.001,q+.0004)<.0030)]=(14,8,10);im[ir&(np.hypot(e+.0030,q-.0012)<.0012)]=(255,252,244)
        k=sk&(np.abs(e)<.0156)&(q>=h*.45)&(q<h*.45+.0024);im[k]=(44,18,18);k=sk&(np.abs(e)<.0130)&(q<=-h*.80)&(q>-h*.80-.0013);im[k]=(140,72,58)
        for o,g in((.0092,.80),(-.0112,.80),(-.0150,.86)):k=sk&(np.abs(e)<.0135)&(np.abs(q-o+.25*e*e/.0146)<.0009);im[k]=(im[k]*g).astype(np.uint8)
        for j in(-1,0,1):k=sk&(e>.0170)&(e<.0250)&(np.abs(q-j*(e-.014)*.45)<.0008);im[k]=(im[k]*.80).astype(np.uint8)
    for y0,wd in((.846,.040),(.856,.036),(.866,.030)):k=pick(d,'skin')&(z>.03)&(np.abs(y-y0-.0016*np.sin(x*90+y0*900))<.0010)&(np.abs(x)<wd);im[k]=(im[k]*.80).astype(np.uint8)
    w=.0240;u=np.clip(1-(x/w)**2,0,1);k=sk&(y-.7375<.0055*u)&(y-.7375>-.0076*u);im[k]=np.clip(im[k]*np.array([.90,.72,.70])+np.array([4,0,2]),0,255).astype(np.uint8);k=sk&(np.abs(y-.7375+.10*x*x/w)<.0013)&(np.abs(x)<w);im[k]=(70,24,26)
    for s in(-1,1):k=sk&(((x-s*.0085)/.0040)**2+((y-.7585)/.0022)**2<1);im[k]=(70,30,26)
    return d
