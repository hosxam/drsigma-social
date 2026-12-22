from man import *
import time,sys
HERE='/home/claude/px/vid/alcohol/a/';t0=time.time()
def pk(d,part=0):
    o={k:d[k] for k in('im','m','view')}
    if part:
        nm=np.array(d['names']+['']);p=nm[d['pid']];o['armR']=np.isin(p,['m_armR','m_slvR'])&d['m'];o['armL']=np.isin(p,['m_armL','m_slvL'])&d['m']
    return o
def sv(n,x):pickle.dump(x,open(HERE+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def fin(d,stub=1.):
    """hair strands, stubble, seams"""
    nm=np.array(d['names']+['']);p=nm[d['pid']];X=d['P'].astype(float);im=d['im'].copy();x,y,z=X[...,0],X[...,1],X[...,2];s=d['view']['s'];r=np.random.default_rng(5);h,w=y.shape
    hr=p=='hair';n=gaussian_filter(r.standard_normal((h,w)),(3.2,.55));n/=n.std();lum=(im@np.array([.3,.59,.11]))/255
    v=np.clip(.10+.42*lum+.11*n,0,.99);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im[hr]=hx('08060a 140e12 20161a 2e2024 402e30 564040 6e5452')[np.clip(np.floor(v*7+bb*.7),0,6).astype(int)][hr]
    sk=(p=='m_body')
    fr=cv2.dilate(hr.astype(np.uint8),np.ones((5,3),np.uint8))>0;k=sk&fr&(n>-.1);im[k]=(im[k]*.42).astype(np.uint8)
    face=sk&(z>.0)&(y<.80)&(y>.665)
    jaw=np.clip((.752+.25*np.clip(np.abs(x)-.035,0,1)-y)/.012,0,1)*np.clip((y-.672)/.02,0,1)*np.clip((z+.0)/.03,0,1);jaw=np.maximum(jaw,.9*np.exp(-((y-.7425)/.0045)**2)*(np.abs(x)<.030)*(z>.06));jaw*=np.clip(((x/.030)**2+((y-.7265)/.0115)**2-.8)/.5,0,1)
    if stub:
        q=r.random((h,w));k=face&(q<.62*jaw*stub);im[k]=np.clip(im[k]*.50+np.array([4,2,6]),0,255).astype(np.uint8);k=face&(q>1-.3*jaw);im[k]=np.clip(im[k]*.86,0,255).astype(np.uint8)
    k=sk&(y<.55)&((np.abs(x)>.085)|(y<.5));sh=SH[np.clip(np.floor(lum*7+bb),1,6).astype(int)];im[k]=sh[k];d['im']=im;return d
def M_(P,part=1,**k):return pk(fin(man(P,**k)),part)
def sw(k,dy=0.,dx=0.):
    x=-.16+.33*k;return arm('R',(x+dx,.425+.05*math.sin(math.pi*k)+dy,.20+.06*math.sin(math.pi*k)),(-1,-.5,-.1),(.5,-.6,-.4))
KW=dict(w=420,aon=18)
def tremor(i):
    a=2*np.pi*i/4;d=.011*math.sin(a);e=.007*math.cos(a);return {**arm('L',(.125+e,.485+d,.24),(1,-1,-.2),(.10*math.sin(a),.05,1)),**arm('R',(-.125+e,.485-d,.24),(-1,-1,-.2),(.10*math.sin(a),-.05,1))}
bl=lambda:arm('L',(.215,.30,.14),(1,-.3,-.5),(-.2,0,-1))
def swat(k):
    k=float(k);x=lp_(-.215,.10,k);y=.30+.20*math.sin(math.pi*min(1,k*.8));return {**bl(),**arm('R',(x,y,.14+.12*math.sin(math.pi*k*.7)),(-1,-.5,-.2),(.25*k,-.2*k,-1))}
lp_=lambda a,b,k:a+(b-a)*k
GH=dict(cen=(0,.775,.014),ext=.44,w=300,h=520,yaw=90,pitch=0,aol=.03,aon=20)
B={}
B['sweep']=lambda:[M_(sw(k),**KW) for k in np.linspace(0,.8,7)]
B['shake']=lambda:[M_(sw(.42,.035+.008*math.sin(a),.006*math.cos(a)),**KW) for a in(0,1.57,3.14,4.71)]
B['rest']=lambda:[M_({},**KW)]
B['trem']=lambda:[M_(tremor(i),**KW) for i in range(4)]
B['swat']=lambda:[M_(swat(k),**KW) for k in np.linspace(0,1,7)]
B['stiff']=lambda:[M_({**arm('L',(.175+.004*s,.40+.006*s,.21),(1,-.6,-.3),(0,0,-1)),**arm('R',(-.175+.004*s,.40-.006*s,.21),(-1,-.6,-.3),(0,0,-1))},**KW) for s in(-1,1)]
B['close']=lambda:[M_({},cen=(0,.735,0),ext=.52,w=420,h=520,aon=24)]
B['side']=lambda:[pk(fin(sprite(LAY,**GH),.7)),pk(sprite([('brain','.','brain','brain')],**dict(GH,aol=.012)))]
B['brainB']=lambda:[pk(sprite([('brain','.',p,'brain')],cen=(0,.832,-.004),ext=.30,w=300,h=520,yaw=90,pitch=0,aol=.012,aon=24)) for p in('brain','nerve')]
# ---------------- pedals
STL=hx('0a0e16 161e2a 26323f 3a4856 54646f 71828c 91a1a8 b4c1c5 d4dddf eef3f3 ffffff');RUB=hx('050509 0c0c12 15151d 20202a 2c2c38 3a3a48 4a4a5a 5e5e70 78788c 9898aa c0c0ce')
BLUP=hx('04102c 0a2050 12387c 1c54a8 2c74cc 4694e4 6cb2f2 98cefa c2e4fe e6f6ff ffffff');ORP=hx('2c0a02 561804 862c06 b6460a dc6612 f48824 fcaa48 fec878 fee2ac fff4da ffffff');RST=hx('140804 2a120a 46200f 643218 824826 9c6238 b47e50 caa074 dec09a f0dcc2 ffffff')
def box(sz,c,R=None):
    m=trimesh.creation.box(sz);
    if R is not None:m.apply_transform(np.block([[np.array(R),np.zeros((3,1))],[np.zeros((1,3)),1]]))
    m.apply_translation(c);return m
def tube(P,r,n=8):
    P=np.array(P,float);k=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;v=[];f=[];a=np.cross(T[0],[.31,.2,.93])
    for i in range(k):
        a=a-T[i]*(a@T[i]);a/=np.linalg.norm(a);b=np.cross(T[i],a)
        for j in range(n):t=2*np.pi*j/n;v.append(P[i]+r*(np.cos(t)*a+np.sin(t)*b))
    for i in range(k-1):
        for j in range(n):x,y=i*n+j,i*n+(j+1)%n;f+=[(x,y,x+n),(y,y+n,x+n)]
    return trimesh.Trimesh(np.array(v),np.array(f),process=False)
cat_=trimesh.util.concatenate
def pedal(kind,k):
    """lever hinged at the back wall; the pad goes DOWN onto a spring. k 0..1 pressed"""
    from scipy.interpolate import splprep,splev
    pv=np.array([0,.085,-.19]);R=rot(25*k);mv=lambda m:trimesh.Trimesh((np.asarray(m.vertices)-pv)@R.T+pv,m.faces,process=False)
    w,h={'brake':(.150,.092),'weak':(.092,.058),'acc':(.066,.150)}[kind];c0=np.array([0,.012,.03]);Tm=rot(-(48 if kind!='acc' else 42));pl=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@Tm.T+c0,m.faces,process=False);ar=.012 if kind!='weak' else .0055
    pad=pl(box((w,h,.012),(0,0,0)));rim=[pl(box((w+.010,h+.010,.009),(0,0,-.006)))];n={'brake':5,'weak':3,'acc':8}[kind]
    ribs=[pl(box((w*.86,h/n*.42,.007),(0,(i-(n-1)/2)*h/n*.92,.009))) for i in range(n)]
    A=[pv,(0,.105,-.15),(0,.098,-.09),(0,.060,-.035),(0,.018,.012)];tc,_=splprep(np.array(A).T,s=0,k=3);A=np.stack(splev(np.linspace(0,1,34),tc),1);armm=tube(A,ar,10)
    pin=trimesh.creation.cylinder(radius=.016,height=.08,sections=22);pin.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0]));pin.apply_translation(pv)
    br=[box((.012,.060,.05),(sx*.030,.085,-.205)) for sx in(-1,1)]+[box((.13,.10,.012),(0,.085,-.235))]
    e=(np.array([0,-.004,.022])-pv)@R.T+pv;fl=-.125;end=np.array([0,fl,e[2]-.004]);q=np.linspace(0,1,190);rr=.024 if kind!='weak' else .013;tn=6 if kind!='weak' else 5
    sp=e+(end-e)*q[:,None]+rr*(np.cos(q*tn*2*np.pi)[:,None]*np.array([1,0,0])+np.sin(q*tn*2*np.pi)[:,None]*np.array([0,0,1]));spr=tube(sp,.0042 if kind!='weak' else .0022,7)
    ft=trimesh.creation.cylinder(radius=.040,height=.010,sections=30);ft.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0]));ft.apply_translation((0,fl-.004,.02))
    O._C['q1']=[('pad',mv(pad))];O._C['q2']=[('ribs',mv(cat_(ribs)))];O._C['q3']=[('rim',mv(cat_(rim)))];O._C['q4']=[('arm',cat_([mv(armm)]+[pin]))];O._C['q5']=[('spr',spr)];O._C['q6']=[('br',cat_(br+[ft]))]
    ac=ORP if kind=='acc' else BLUP;st=RST if kind=='weak' else STL
    d=sprite([('q1','.',RUB,'smooth'),('q2','.',ac,'smooth'),('q3','.',st,'cartilage'),('q4','.',st,'cartilage'),('q5','.',st if kind=='weak' else STL,'cartilage'),('q6','.',STL,'cartilage')],w=200,h=300,ext=.40,cen=(0,.005,-.05),yaw=-14 if kind!='acc' else 12,pitch=24,aol=.02,aon=20,edge=.004)
    o=pk(d);o['top']=[float(q) for q in d['pix']((c0+np.array([0,.012,.012])-pv)@R.T+pv)];return o
for _k in('brake','weak','acc'):B[_k]=lambda _k=_k:[pedal(_k,i/7) for i in range(8)]
# ---------------- doors in the membrane
def door(n,o,pal):
    v=trimesh.creation.icosphere(subdivisions=3);M=[]
    for i in range(n):
        a=2*np.pi*(i+.5)/n;R=.0115+.0075*o;c=np.array([np.sin(a),0,np.cos(a)]);V=np.asarray(v.vertices);y=V[:,1];q=V*np.array([.0098,.034,.0098]);bul=1+.42*np.clip(y,0,1)**2;q[:,0]*=bul;q[:,2]*=bul;tl=c*(.0045*o)*y[:,None];M.append(trimesh.Trimesh(q+c*R+tl+np.array([0,.0,0]),v.faces,process=False))
    O._C['ch']=[('c%d'%i,m) for i,m in enumerate(M)];return pk(sprite([('ch','.',pal,'wet')],w=76,h=120,ext=.110,cen=(0,.0,0),yaw=0,pitch=26,aol=.012,aon=20,edge=.0045))
GRY=hx('0c1018 181e2a 262e3c 363f4f 485263 5c6678 727c8e 8a94a4 a6aebc c4cad4 e4e8ee')
B['dblue']=lambda:[door(5,i/4,BLUP) for i in range(5)]
B['dgrey']=lambda:[door(5,0,GRY)]
B['dor']=lambda:[door(4,i/4,ORP) for i in range(5)]
if __name__=='__main__':
    for k in(sys.argv[1:] or B):sv(k,B[k]())
