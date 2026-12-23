from bake1 import *
from chamber import *
from scipy.optimize import minimize
P_['x']=P_['bone']
_hv=np.asarray(O._C['h_skinc'][0][1].vertices)
def solve(s,base,tgt,x0,reg=2e-6):
    k=isarm(_hv)&(_hv[:,0]*s>0)&(_hv[:,1]<.02);c=_hv[k].mean(0);Q=np.array([c]);sd='L' if s>0 else 'R'
    def e(a):
        P=dict(base);P['sh'+sd]=(a[0],a[1],a[2]);P['el'+sd]=(a[3],a[4],a[5]);o=poser(P)(Q,'h_skinc')[0];return 60*((o-tgt)**2).sum()+3e-5*(max(0,a[3]+4)**2+max(0,-150-a[3])**2+max(0,abs(a[1])-35)**2+max(0,abs(a[4])-50)**2+max(0,abs(a[5])-70)**2)+reg*((a-x0)**2).sum()
    m=minimize(e,np.array(x0,float),method='Powell',options=dict(maxiter=4000,xtol=1e-3,ftol=1e-7));a=m.x;print(sd,m.fun,a.round(1),flush=True);return {'sh'+sd:a[:3],'el'+sd:a[3:6]}
W2=dict(CC,ppm=270.,cen=(-.30,FL+1.22,.2))
def b_men2():
    def M_(P,**k):q=person(P,W2,L=MAN_W,w=300,h=520,dy=.30,**k);return dict(im=q['im'],m=q['m'],at=q['at'],head=q['head'])
    o={};B=stand(6,x=-.36,z=.06,lean=30,neck=(6,0,0));bk=np.array([DX+.16,DT+.07,DZ]);o['write']=[]
    r=[solve(-1,B,bk+np.array([dx,0,dz]),(-40,0,0,-60,0,0)) for dx,dz in((-.13,.02),(-.06,.03),(.01,.02),(-.10,.06))];l=solve(1,B,bk+np.array([.24,-.02,-.02]),(-40,0,0,-50,0,0))
    for i in range(4):P=dict(B,**l,**r[i],twR=30,twL=30);P['neck']=(6+1.5*(i%2),4-2*i,0);o['write'].append(M_(P,open=.5))
    f=lambda k:stand(8,x=-.24,z=.0,lean=-6*k,neck=(4-16*k,0,3*k));h=solve(-1,f(1.),poser(f(1.))(np.array([[-.03,.735,.17]]),'h_hair')[0],(-50,0,0,-125,0,-30));o['yawn']=[]
    for k in(0,.2,.45,.7,.9,1.):P=mix(dict(f(k),**SW),dict(f(k),shL=SW['shL'],elL=SW['elL'],twL=85,twR=20,**h),k);o['yawn'].append(M_(P,open=max(0,1-1.5*k),mouth=1.5*k*(k>.1),brow=-.6*k))
    o['calm']=[M_(stand(8,x=-.24,z=.0,neck=(10+4*i,8,8+2*i),lean=2+2*i),open=(.5,.35,.2)[i]) for i in range(3)]
    sv('c_men2',o);D_=pickle.load(open(HERE+'a/c_desk.pkl','rb'));z=[]
    for q in(o['write'][0],o['write'][2],o['yawn'][2],o['yawn'][5],o['calm'][1]):a=comp(D_['bg2'].copy(),q);k=D_['CL2'];a[k['m']]=k['im'][k['m']];z.append(a)
    show_(z,'men2.png')
def b_bust():
    CB=dict(CMID,ppm=560.);o={};F=dict(c=CB,w=300,h=520,dy=.62)
    o['calm']=[person(stand(20,lean=2-3*q,neck=(6-10*q,-4,2)),open=op,smile=.9,k=q,**F) for q,op in((0,.95),(.1,.7),(.3,.35),(.6,0),(.85,0),(1.,0),(.7,0),(.3,0))]
    o['fear']=[person(stand(24+2*i,lean=-3,neck=(2,-6,0)),open=1.35,brow=1.,mouth=.45+.25*(i%2),k=i%2,**F) for i in range(3)]
    sv('bust',o);show_([q['im'] for q in(o['calm'][0],o['calm'][5],o['fear'][0],o['fear'][1])],'bust.png')
def b_head():
    names_=O.names('brain');rx='amygdal';am=lambda sd:np.concatenate([np.asarray(m.vertices) for n,m in O._load('brain') if re.search(rx+'.*_'+sd+'$',n)])
    for sd in'LR':
        h=trimesh.convex.convex_hull(am(sd));
        for _ in range(4):h=h.subdivide()
        h=trimesh.Trimesh(h.vertices,h.faces,process=True);trimesh.smoothing.filter_laplacian(h,lamb=.5,iterations=14);O._C['am_'+sd]=[('am_'+sd,h)]
    cL=am('L').mean(0);cR=am('R').mean(0);print('amyg',cL,cR);o={};K=lambda d:dict(im=d['im'],m=d['m'])
    for n,s,cen in(('head',980.,(0,.70,.01)),('close',2700.,(cL[0]*.3,cL[1]+.004,cL[2]-.004))):
        cam=dict(ext=520/s,cen=cen,w=300,h=520,yaw=-58,pitch=3,aol=.03,aon=18);g=sprite(HIM,**dict(cam,aol=.10));q=dict(g=(g['im']@np.array([.3,.59,.11])/255).astype(np.float32),gm=g['m'])
        q['brain']=K(sprite([('brain','.','brain','brain')],**dict(cam,aol=.012)));q['cord']=K(sprite([('cord','.','nerve','smooth')],**cam))
        for sd,c in(('L',cL),('R',cR)):d=sprite([('am_'+sd,'.','inflamed','wet')],**dict(cam,aol=.01));q['am'+sd]=K(d);q['p'+sd]=[float(a) for a in d['pix'](c)]
        q['hip']=K(sprite([('brain','hippocampus_L|hippocampus_R','nerve','smooth')],**cam));o[n]=q;print(n,q['pL'],q['pR'])
    sv('head',o);z=[]
    for q in o.values():a=(q['g'][...,None]*np.array([90,150,220])).clip(0,255).astype(np.uint8);b=q['brain'];a[b['m']]=(b['im'][b['m']]*.8).astype(np.uint8);[a.__setitem__(q[k]['m'],q[k]['im'][q[k]['m']]) for k in('hip','amR','amL')];z.append(a)
    show_(z,'head.png')
def b_ther():
    src=open('/home/claude/px/vid/sofastairs/bwife.py').read().split("t=time.time();B=[]")[0]
    HJ_="hx('1a1006 33210c 523814 72521e 926e2e ae8a44 c6a462 dabe84 ecd6a8 f8ecd0 ffffff')";GN_="hx('10142a 1a2244 26325e 364678 4a5e92 6278a8 7e94bc 9eb0ce c0cee0 e0e8f0 ffffff')"
    src=re.sub(r"HJc=\"hx\('.*?'\)\"",'HJc="'+HJ_+'"',src);src=re.sub(r"GNc=\"hx\('.*?'\)\"",'GNc="'+GN_+'"',src);G={'__name__':'th'};exec(src,G);o={}
    for n,ppm,w,h,cy in(('CL',118.,200,290,0.),('TWO',215.,280,480,.02)):
        o[n]=[]
        for nd,ey,wo,mo in((4,.95,0.,0),(8,.9,0.,.3),(6,.1,0.,0),(5,.95,0.,.2)):
            b=G['headp'](G['body'](0,0,nd,w=w,h=h,ext=h/ppm,cen=(0,cy,0),yaw=-52,pitch=7,aol=.06,aon=14),nd,ey,wo,.55,mo);o[n].append(dict(im=b['im'],m=b['m']))
    sv('ther',o);show_([o['TWO'][0]['im'],o['TWO'][1]['im'],np.pad(o['CL'][0]['im'],((0,190),(0,0),(0,0)))],'ther.png')
if __name__=='__main__':
    for n in sys.argv[1:]:globals()['b_'+n]()
