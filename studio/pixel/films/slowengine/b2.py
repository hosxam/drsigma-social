"""glass girl: brain from the side, bowel from the front; the four ages"""
from b1 import *
import organ as O;os.chdir('/home/claude/px/mesh')
GH=hx('04122a 0a2450 123e74 1e6098 3490c0 66c0e2 b4ecfa f4ffff')
def org(parts,cam,aon,**k):
    d=render(parts,cam,aon=aon,**k);return d
def mparts(f,rx,pal,T,nm,st='x'):return [(trimesh.Trimesh(T(np.asarray(m.vertices)),m.faces,process=False),np.asarray(m.vertices),pal,st,nm) for n,m in O._load(f) if re.search(rx,n)]
def glassy(r):
    g=(r['im']@np.array([.3,.59,.11]))/255.;b=np.tile(B8,(66,38))[:520,:300];im=GH[np.clip(np.floor(np.clip(g*.72,0,.99)*8+(b-.5)*.9),0,7).astype(int)].astype(np.uint8);m=r['m'];e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(150,240,255);return im
def b_brain():
    P=dict(IDLE,neck=(0,0,0));cam=headcam(P,900,-90,0,(0,-.030,-.045));f=dict(SM);r=shot(gal(P,**f),cam,f,aon=AON)
    Tb=lambda v:KH.toworld(P,np.array([0,7.66,-.02])+(np.asarray(v)-np.array([0,.835,0]))*np.array([1.3,1.45,1.42])/.126)
    b=render(mparts('brain','_L$|chiasm',O.P_['brain'],Tb,'brain'),cam,aon=AON,aol=.03,edge=.004)
    pt=proj(cam,Tb(np.array([[0,.8035,.019]]*2)))[0,:2];print(pt);cam2=camera(-90,0,1700,tuple(Tb(np.array([[0,.812,.016]]*2))[0]));b2=render(mparts('brain','_L$|chiasm',O.P_['brain'],Tb,'brain'),cam2,aon=AON,aol=.03,edge=.0025);pt2=proj(cam2,Tb(np.array([[0,.8035,.019]]*2)))[0,:2]
    r2=dict(r,im=glassy(r));return dict(real=pk(r),g=pk(r2),b=pk(b),pt=pt,near=pk(b2),pt2=pt2)
def b_thin():
    P=dict(IDLE,neck=(0,0,0));cam=headcam(P,900,-90,0,(0,-.030,-.045));o=[]
    for k in(0,.35,.7,1.):f=dict(SM,thin=k,tail=(0,.0));o.append(pk(shot(gal(P,**f),cam,f,aon=AON)))
    return o
def b_gut():
    P=gr(STD[0]);cam=camera(0,2,620,tuple(poser(ks(P))(np.array([[0,.13,.05]]*2),'h_shirt')[0]));f=dict(SM);r=shot(gal(P,**f),cam,f,aon=AON);fp=poser(ks(P));cc=np.array([0,.13,.03]);T=lambda v:fp((np.asarray(v)-cc)*np.array([1.5,1.22,1.])+cc,'h_shirt')
    c=render(mparts('colon','.',O.P_['colon'],T,'colon'),cam,aon=AON,aol=.05,edge=.006);return dict(real=pk(r),g=pk(dict(r,im=glassy(r))),c=pk(c))
def lathe(L,n=48):th=np.linspace(0,2*np.pi,n,endpoint=False);return loft([np.stack([r*np.sin(th),np.full(n,y),r*np.cos(th)],1) for r,y in L])
_ey=K.eyes
def b_ages():
    """same face at birth, six months, one year, nine; the little ones wrapped or in a round romper"""
    o=[];keep=(K.KA,KH.S_,dict(K.HL));P=dict(IDLE,neck=(-2,0,0))
    for i,(ka,s_,f) in enumerate(((.98,.150,dict(lid=1.,smile=.35,jaw=0.,red=.6,band=False)),(.88,.150,dict(lid=-.25,smile=.8,jaw=.0,red=.5,band=False)),(.74,.146,dict(JOY,jaw=.32,lid=-.25,band=False)),(.46,.126,dict(JOY)))):
        K.KA=ka;KH.S_=s_;KH._HC.clear();K.HL['girl']=keep[2]['girl'] if i==3 else ([0,14,26,40,52,64,78,100,180],[8.02,8.0,7.95,7.85,7.62,7.36,7.25,7.05,6.8])
        dz=(.0,.035,.030,0)[i];K.eyes=lambda a,b,c_,dz=dz:[(v+np.array([0,0,dz]),q,w) for v,q,w in _ey(a,b,c_)]
        ps=khead(P,braid=i==3,**f)
        if i==3:ps+=[pose('k_body',ks(P),KH.SKC,'skin','skin'),pose('n_shirt',ks(P),KITY,'cloth')]
        else:
            nk=trimesh.creation.cylinder(radius=.42,segment=[(0,5.6,.0),(0,6.35,.05)],sections=30);ps.append((trimesh.Trimesh(KH.toworld(P,nk.vertices),nk.faces,process=False),None,KH.SKC,'skin','skin'))
            L=[(1.35,3.0),(1.42,4.2),(1.28,5.0),(1.10,5.55),(.88,5.92),(.60,6.12),(.50,6.10)] if i else [(1.15,3.0),(1.46,4.2),(1.50,5.0),(1.38,5.6),(1.22,6.05),(1.10,6.42),(1.02,6.40)]
            ys=np.linspace(3.0,L[-2][1],60);r=np.interp(ys,[q[1] for q in L[:-1]],[q[0] for q in L[:-1]]);r=gaussian_filter(r,2);q=lathe(list(zip(r,ys))+[(r[-1]*.93,ys[-1]-.05),(r[-1]*.80,ys[-1]-.12)],60);v=np.asarray(q.vertices)*np.array([1,1,.82])+np.array([0,0,.10])
            if i==0:a=np.arctan2(v[:,0],v[:,2]);v=v*(1+.030*np.sin(5*a+v[:,1]*4)*0)[:,None]+np.stack([0*a,0*a,.05*np.clip(np.sin(3.2*(v[:,1]+.9*v[:,0])),0,1)*(v[:,2]>0)],1)
            ps.append((trimesh.Trimesh(KH.toworld(P,v),q.faces,process=False),v,[Q['ivory'],Q['mint'],Q['violet']][i],'cloth','top'))
            if i:
                for s in(1,-1):
                    e=trimesh.creation.capsule(radius=.36,height=1.5,count=[24,16]);R=rot(18,0,0)@rot(0,0,s*20)@rot(90,0,0);v=np.asarray(e.vertices)@R.T+np.array([s*1.42,4.75,.25]);ps.append((trimesh.Trimesh(KH.toworld(P,v),e.faces,process=False),v*.3,[0,Q['mint'],Q['violet']][i],'cloth','arm'))
        if i==0:
            m=ps[4][1];c=np.array([0,7.75,.0]);v=c+(m-c)*1.06;ps[4]=(trimesh.Trimesh(KH.toworld(P,v),ps[4][0].faces,process=False),v,Q['aqua'],'cloth','cap')
        cam=headcam(P,560 if i<3 else 620,6,2,(0,-.05,0));r=shot(ps,cam,f,aon=AON);o.append(pk(r))
    K.eyes=_ey;K.KA,KH.S_=keep[:2];K.HL.update(keep[2]);KH._HC.clear();return o
if __name__=='__main__':
    for n in sys.argv[1:]:
        if n=='t':continue
        o=globals()['b_'+n]();view_(o,n)
        if not TEST:dump(n,o)
        print(n,round(time.time()-T0,1),flush=True)
