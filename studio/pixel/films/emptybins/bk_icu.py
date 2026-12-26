"""intensive care, morning: rose walls, green blanket, a thin man of 64"""
from base import *;from base import _ax
import w_geo as WG
FL=WG.FL;MT=WG.MT;BW=WG.BW;HZ=WG.HZ;BK=46
T=WG.trolley(BK);R_=rot(BK,0,0)
P=[]
def A(m,p,s,n):P.append((m,None,K[p] if isinstance(p,str) else p,s,n))
A(T['t_matt'],'navy','x','matt');A(T['t_sheet'],'linen','cloth','sheet');A(T['t_pill'],'linen','cloth','pill');A(T['t_frame'],'steel','gloss','frame');A(T['t_wheel'],'dark','x','wheel')
RX=BW+.055;RY=MT+.20
def railm(x):
    z0,z1=-.42,.30;return cat(*[cyl((x,MT-.10,z),(x,RY,z),.0095) for z in np.linspace(z0+.05,z1-.05,6)],cyl((x,RY,z0),(x,RY,z1),.0165,20),cyl((x,MT-.10,z0),(x,MT-.10,z1),.013),cyl((x,MT-.10,z0),(x,RY,z0),.0165),cyl((x,MT-.10,z1),(x,RY,z1),.0165))
A(railm(-RX),'butter','gloss','rail')
def blanket():
    Z0,Z1=-.24,.97
    def f(u,v):
        z=lp(Z0,Z1,v);x=lp(-1,1,u);X=x*(BW+.022);a=abs(x);leg=.17*np.exp(-(np.abs(X-.10)/.105)**3)+.17*np.exp(-(np.abs(X+.10)/.105)**3);leg=leg*(1-.25*ss_(np.array(z),.3,.8))+.07*np.exp(-((z-.86)/.06)**2)*(np.abs(X)<.2)
        hip=.035*np.exp(-((z+.10)/.16)**2)*np.exp(-(X/.2)**4);y=MT+.04+leg+hip+.010*np.sin(z*23+X*13+2*np.sin(X*9+z*5))+.006*np.sin(z*47-X*22)
        if a>.90:k=(a-.90)/.10;X=np.sign(x)*(BW+.012+.02*k);y=MT+.04-.24*k**1.2+.012*np.sin(z*30)
        return (X,y,z)
    return grid(f,90,120)
A(blanket(),'bottle','cloth','blk')
def hem():
    def f(u,v):
        x=lp(-1,1,u);X=x*(BW+.024);z=-.245+.10*v+.01*np.sin(X*18);leg=.17*(np.exp(-(np.abs(X-.10)/.105)**3)+np.exp(-(np.abs(X+.10)/.105)**3));hip=.035*np.exp(-((z+.10)/.16)**2)*np.exp(-(X/.2)**4);y=MT+.055+leg+hip+.008*np.sin(X*31)
        if abs(x)>.9:k=(abs(x)-.9)/.1;y=MT+.05-.2*k;X=np.sign(x)*(BW+.018+.02*k)
        return (X,y,z)
    return grid(f,80,14)
A(hem(),'linen','cloth','hem')
# room
W0=-1.5;ZB=-1.75;wx0,wx1,wy0,wy1=-1.02,-.02,.62,1.62
A(cat(BX(-1.6,wx0,.18,3,ZB-.06,ZB),BX(wx1,3,.18,3,ZB-.06,ZB),BX(wx0,wx1,.18,wy0,ZB-.06,ZB),BX(wx0,wx1,wy1,3,ZB-.06,ZB)),'rose','wall','wall');A(BX(-1.6,3,FL,.12,ZB-.06,ZB),'plum','wall','dado');A(BX(-1.6,3,.12,.18,ZB-.06,ZB+.03),'linen','x','strip')
A(grid(lambda u,v:(lp(-2.2,3,u),FL,lp(ZB,3,v)),60,60),'cob','floor','floor')
A(BX(wx0-.02,wx1+.02,wy0-.02,wy1+.02,ZB-.09,ZB-.08),'sky','x','sky')
A(cat(BX(wx0-.05,wx0,wy0-.05,wy1+.05,ZB-.05,ZB+.03),BX(wx1,wx1+.05,wy0-.05,wy1+.05,ZB-.05,ZB+.03),BX(wx0-.05,wx1+.05,wy1,wy1+.05,ZB-.05,ZB+.03),BX(wx0-.09,wx1+.09,wy0-.06,wy0,ZB-.05,ZB+.10),BX((wx0+wx1)/2-.014,(wx0+wx1)/2+.014,wy0,wy1,ZB-.05,ZB-.01)),'linen','x','wfr')
A(cyl((wx1-.17,wy0,ZB+.02),(wx1-.17,wy0+.12,ZB+.02),.05,24),'butter','gloss','pot')
r=np.random.default_rng(3);lv=[]
for i in range(13):
    a=r.uniform(0,6.28);L=r.uniform(.12,.24);lv.append(grid(lambda u,v,a=a,L=L:(wx1-.17+u*L*.55*np.cos(a)-(v-.5)*.05*np.sin(np.pi*min(1,u*.95+.05))*np.sin(a),wy0+.11+.24*np.sin(u*2.0)-.08*u*u,ZB+.02+u*L*.4*np.sin(a)+(v-.5)*.05*np.sin(np.pi*min(1,u*.95+.05))*np.cos(a)),9,4))
A(cat(*lv),'bottle','x','leaf')
# pump tower and monitor behind him
PX,PZ=.56,-1.10
A(cat(cyl((PX,FL,PZ),(PX,1.50,PZ),.016),*[cyl((PX,FL+.03,PZ),(PX+.26*np.cos(q),FL+.03,PZ+.26*np.sin(q)),.014) for q in np.arange(5)*1.2566],cyl((PX-.15,1.48,PZ),(PX+.15,1.48,PZ),.012)),'steel','gloss','pole')
A(cat(*[rbox(PX-.15,PX+.15,y,y+.145,PZ-.03,PZ+.12,.018,3) for y in(.10,.27,.44)]),'linen','gloss','pump');A(cat(*[BX(PX-.12,PX+.05,y+.055,y+.115,PZ+.118,PZ+.124) for y in(.10,.27,.44)]),'black','x','pscr')
A(cat(rbox(PX-.15,PX-.02,1.10,1.40,PZ,PZ+.05,.025,4),rbox(PX+.03,PX+.15,1.13,1.40,PZ,PZ+.05,.025,4)),'gown','gloss','dbag')
MX=-.60;MZ=-1.42
A(cat(rbox(.62-.27,.62+.27,1.62,1.98,ZB+.10,ZB+.18,.02,3)),'linen','gloss','mon');A(BX(.62-.24,.62+.24,1.655,1.945,ZB+.18,ZB+.186),'black','x','mscr')
def bz(a,b,c,d,n=18):u=np.linspace(0,1,n)[:,None];return (1-u)**3*np.array(a,float)+3*u*(1-u)**2*np.array(b,float)+3*u*u*(1-u)*np.array(c,float)+u**3*np.array(d,float)
def tube(p,r,n=8):return cat(*[cyl(p[i],p[i+1],r,n) for i in range(len(p)-1)])
# him
_v=np.asarray(RAW['h_skinc'].vertices,float);_e=np.array([.295,.31,-.03]);_k=(_v[:,0]>.2)&(_v[:,1]<.35);_w=_v[_k];_u=(_w-_e)@_ax;um=_u.max();palm=_w[(_u>um-.12)&(_u<um-.07)].mean(0);tipp=_w[_u>um-.03].mean(0)
TW=-75
def solve(base,s,tgt,fd,x0):
    sd='L' if s>0 else 'R';mir=np.array([s,1,1]);ps=lambda q:dict(base,**{'sh'+sd:(q[0],q[3]*s,q[1]*s),'el'+sd:(q[2],0,0),'tw'+sd:TW*s})
    def L(q):a=poser(ps(q))(np.array([palm,tipp])*mir,'h_skinc');d=a[1]-a[0];d/=np.linalg.norm(d);return ((a[0]-np.array(tgt))**2).sum()*80+.02*(1-d@np.array(fd))+3e-7*((q-x0)**2).sum()+1e-3*max(0,q[2])**2
    b=min((minimize(L,x,method='Nelder-Mead',options=dict(maxiter=3000)) for x in(np.array(x0,float),np.array([-30.,-15,-40,0,0]))),key=lambda r:r.fun);print(s,b.fun,b.x.round(1).tolist());return ps(b.x)
from scipy.optimize import minimize
# gown: short sleeves, higher neck, loose
RAW['gown']=shell(lambda c:(isarm(c)&(c[:,1]>.47))|(tors(c)&(c[:,1]>-.05)&(c[:,1]<.632-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.013+.010*np.clip((.40-v[:,1])/.3,0,1)+.010*(np.abs(v[:,0])>.205)*ss_(v[:,1],.55,.47),7)
f=np.array([.15,-.35,.9]);f/=np.linalg.norm(f)
B0=dict(root=(0,.03,0),rroot=(-90,0,0),waist=(BK-2,0,0),neck=(14,0,-3))
LY=solve(solve(B0,1,(.20,MT+.245,.10),np.array([-.25,-.1,.95]),[-14,-6,-46,-10,0]),-1,(-.17,MT+.245,.13),np.array([.25,-.1,.95]),[-14,-6,-46,-10,0]);print(LY)
pickle.dump(LY,open(OUT+'pose.pkl','wb'))
def him(LY,k=1.,br=0.):
    H=[tpose('h_skinc',LY,SKM,'skin','skin',k),pose('h_hair',LY,K['grey'],'hair','hair'),pose('h_brow',LY,hx('2a2628 3a3436 4a4446 5a5456 6a6466 7a7476 8a8486'),'x','brow'),pose('gown',LY,K['gown'],'cloth','gown')]
    m=H[0][0];c=H[0][1][np.asarray(m.faces)].mean(1);keep=~((tors(c)&(c[:,1]<.55))|((np.abs(c[:,0])>.10)&(np.abs(c[:,0])<.235)&(c[:,1]>.44)&(c[:,1]<.612)));H[0]=(trimesh.Trimesh(m.vertices,m.faces[keep],process=False),)+H[0][1:]
    g=H[3];v=g[1];y=v[:,1];ar=np.abs(v[:,0])>armb(y)-.015;q=thin(v,.5);w=(~ar)*ss_(y,.60,.46);q[:,2]=np.where(w>0,(q[:,2]+.02)*(1-.24*w)-.02,q[:,2]);q[:,0]*=1-.09*w
    w=np.exp(-((y-.36)/.16)**2)*np.clip(v[:,2]*12+.5,0,1)*(np.abs(v[:,0])<.2);q[:,2]+=.012*br*w;H[3]=(trimesh.Trimesh(poser(LY)(q,'gown'),g[0].faces,process=False),)+g[1:]
    return H
hand=poser(LY)(np.array([palm*np.array([1,1,1])]),'h_skinc')[0]
A(tube(bz((PX,.10,PZ+.1),(PX+.02,-.25,PZ+.3),(.52,.02,-.35),tuple(hand+np.array([.0,.030,-.02]))),.0042),'sky','x','line')
PLS=[((-.52,1.25,-1.2),1.5,.25),((.9,1.9,1.6),2.1,.3)]
CM=dict(wide=camera(-26,18,190,(.06,.40,-.30)),mid=camera(-30,22,330,(.03,.36,-.30)))
def paintface(d,op=1.):
    faceit(d,op);A_1=d['A'];x,y,z=A_1[...,0],A_1[...,1],A_1[...,2];r=np.random.default_rng(4);n=r.random(x.shape);im=d['im'];sk=pick(d,'skin')&(z>.0)&(y>.66)&(y<.82)
    b=np.clip((.757-y)/.010,0,1)*np.clip((y-.668)/.012,0,1);b=np.where(np.abs(x)>.040,np.clip((.800-y)/.02,0,1)*np.clip((y-.668)/.012,0,1),b);b=np.where(np.abs(x)>.040,b*np.clip((.062+.0-np.abs(x))/.012+np.clip((.735-y)/.02,0,1),0,1),b);b*=~((np.abs(x)<.026)&(y>.724)&(y<.7475));k=sk&(n<b*1.1);v=np.clip(.16+.44*d['v']+.10*(n*3.7%1),0,.99);im[k]=K['grey'][(v*11).astype(int)][k]
    hr=pick(d,'hair');q=gaussian_filter(r.standard_normal(x.shape),(1.5,.6));q/=q.std();v=np.clip(.12+.55*d['v']+.13*q,0,.99);im[hr]=K['grey'][(v*11).astype(int)][hr]*np.array([.9,.9,.96])
    fr=cv2.dilate(hr.astype(np.uint8),np.ones((3,3)))>0;k=pick(d,'skin')&fr&(n<.5);im[k]=(120,104,108);d['hr']=hr
    # quiet lines of age
    for y0,w in((.842,.040),(.852,.034)):k=sk*0+pick(d,'skin')&(z>.05)&(np.abs(y-y0-.002*np.sin(x*90))<max(.0011,.4/d['ppm']))&(np.abs(x)<w)&(n<.8);im[k]=(im[k]*.80).astype(np.uint8)
    return d
def post(d,cam):
    nm=d['names'];X=d['X'];
    a=lay(d,(.52,.45,.60),[(.42,.40,.36),(.40,.35,.29)],[1.6,1.45]).astype(float)
    # face painted on im by faceit: copy painted pixels
    fk=d['fk'];a[fk]=d['im'][fk]*np.array([.98,.92,.95])
    k=pick(d,'sky');y=X[...,1];x=X[...,0];g=k&(y<.62+.34+.09*np.sin(x*9)+.05*np.sin(x*23));sk=hx('f6d6c8 f3dcd4 e4e2e6 cfe2ee b8d8ec');v=np.clip((y-.95)/.7,0,.99);h,w=k.shape;a[k]=sk[np.clip(np.floor(v*5+BBt(h,w)*.8),0,4).astype(int)][k]
    r=np.random.default_rng(5);q=wx0
    while q<wx1:
        ww=r.uniform(.07,.14);t=.62+r.uniform(.16,.44);m=k&(x>q)&(x<q+ww)&(y<t);a[m]=(196,150,176);m2=m&(((x-q)/.026%1)>.45)&(((y)/.04%1)>.5);a[m2]=(236,200,200);q+=ww+.01
    k=pick(d,'dado');t=k&((np.abs((y/.17)%1-.5)>.46)|(np.abs(((x+.09*(np.floor(y/.17)%2))/.18)%1-.5)>.46));a[t]*=.72
    k=pick(d,'gown');u=np.floor(d['A'][...,0]/.034);w_=np.floor(d['A'][...,1]/.034);dt=k&(np.hypot(d['A'][...,0]/.034-u-.5,d['A'][...,1]/.034-w_-.5)<.26)&((u+w_)%2==0);a[dt]=a[dt]*np.array([.45,.55,.85])
    return np.clip(a,0,255).astype(np.uint8)
def shoot(cam,k=1.,op=1.,aon=16,br=0.):
    d=render(P+him(LY,k,br),cam,aon=aon,aol=.22,edge=.02,pls=PLS);b=d['im'].copy();paintface(d,op);d['fk']=(d['im']!=b).any(-1);d['a']=post(d,cam);return d
CM['arm']=camera(-38,34,560,(.235,MT+.30,-.17))
def two(cam,k,br,ops=(1.,)):
    d=render(P+him(LY,k,br),cam,aon=14,aol=.22,edge=.02,pls=PLS);b=d['im'].copy();o=[]
    for op in ops:d['im']=b.copy();paintface(d,op);d['fk']=(d['im']!=b).any(-1);o.append(post(d,cam))
    return o
if __name__=='__main__':
    for n in('wide','mid'):save(n,dict(F=[two(CM[n],1.,b,(.72,.1)) for b in(0,.5,1.)]));
    d=pickle.load(open(OUT+'wide.pkl','rb'));e=pickle.load(open(OUT+'mid.pkl','rb'));shw('icu1.png',d['F'][0][0],d['F'][0][1],e['F'][0][0],e['F'][2][1])
    save('arm',dict(F=[two(CM['arm'],k,0)[0] for k in np.linspace(0,1,9)]))
