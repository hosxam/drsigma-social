"""real chest inside the boy: lungs, airway tree, ribs, breathing muscles, all carried by his own pose"""
from room import *
sys.path.insert(0,'/home/claude/px/vid/pe');import geochest as GC
from scipy.ndimage import gaussian_filter as gf_
UP=dict(rroot=(0,0,0),root=(0,0,0),waist=(0,0,0),neck=(-13,0,0),shL=(4,0,-9),shR=(4,0,9),elL=(-12,0,0),elR=(-12,0,0))
P0=ks(UP);PO=poser(P0)
CHC=camera(-7,3,930,(0,.290,0))
MUSC=hx('20040a 440a14 701420 9c2028 c43834 de5a48 f08468 fab090 ffd8bc fff0e0 ffffff');RIB=P_['bone'];CART=P_['cart']
LUNG=P_['lung']
def place_(v,b=0.):return PO(puff(np.asarray(v,float),b),'x')
def rb(v,b):return GC.cagebr(np.asarray(v,float),b*1.3)
def msh(v,f):return trimesh.Trimesh(v,f,process=False)
CG_=GC.cages()
def ribs(b,back=True):
    o=[]
    for kind,pal in(('rib',RIB),('cart',CART)):
        L=[m for n,m in CG_ if (n.startswith('rib') if kind=='rib' else n.startswith('cart')) and (back or 'back' not in n)]
        if kind=='rib':L=L+[m for n,m in CG_ if n.startswith(('stern','clav'))]+([m for n,m in CG_ if n.startswith(('vert','disc')) and m.vertices[:,1].max()<.665] if back else [])
        m=cat(*L);v=np.asarray(m.vertices);o.append((msh(place_(rb(v,b),b),m.faces),v,pal,'x',kind+'s'))
    return o
def between(b,suck,i0=2,i1=9):
    """muscle and skin of the rib spaces: a sheet hung between two ribs that dips inwards when he pulls"""
    M_=[];A=[]
    for i in range(i0,i1):
        P,th=GC.ribc(i);q,t2=GC.ribc(i+1);T=np.linspace(.95,2.70,46);a=np.stack([np.interp(T,th,P[:,k]) for k in range(3)],1);c=np.stack([np.interp(T,t2,q[:,k]) for k in range(3)],1)
        for s in(1,-1):
            V=[]
            for u in np.linspace(0,1,11):
                w=a*(1-u)+c*u;n=np.stack([-np.sin(T),0*T,-np.cos(T)],1);d=(.0015-(.019*suck+.001)*math.sin(math.pi*u)**.8);V.append((w+n*d)*np.array([s,1,1]))
            V=np.concatenate(V);n_=len(T);F=[]
            for r in range(10):
                for j in range(n_-1):p=r*n_+j;F+=[(p,p+1,p+n_),(p+1,p+n_+1,p+n_)]
            F=np.array(F);F=F if s>0 else F[:,::-1];M_.append(msh(V,F))
    m=cat(*M_);v=np.asarray(m.vertices);return [(msh(place_(rb(v,b),b),m.faces),v,MUSC,'x','inter')]
def neckm(b,ten):
    """sternomastoid, two heads on each side, and the scalenes behind it"""
    L=[];r=.0105+.0045*ten;tw=lambda pts,rr,n=26:(lambda C:GC.tube(C,rr*np.sin(np.linspace(.30,math.pi-.30,n))**.6,rr*np.sin(np.linspace(.30,math.pi-.30,n))**.6*1.0,12))(np.stack([np.interp(np.linspace(0,len(pts)-1,n),range(len(pts)),gaussian_filter(np.array(pts)[:,k],.01)) for k in range(3)],1))
    for s in(1,-1):
        t=(s*.106,.782,-.036);L+=[tw([t,(s*.074,.690,.004),(s*.040,.610,.044),(s*.012,.574,.058)],r),tw([t,(s*.088,.690,-.004),(s*.066,.612,.034),(s*.056,.590,.050)],r*.9),tw([(s*.056,.70,-.03),(s*.066,.635,-.018),(s*.088,.592,.004)],r*.85)]
    m=cat(*L);v=np.asarray(m.vertices);return [(msh(place_(v,b),m.faces),v,MUSC,'x','neck')]
def dia(b):
    m=GC.diaph(0.,0.)[0][1];v=np.asarray(m.vertices).copy();v2=v.copy();v2[:,1]-=.034*b*np.clip((v[:,1]-.36)/.07,0,1);return [(msh(place_(rb(v2,b),b),m.faces),v,MUSC,'x','dia')]
def lungs(b):
    L=[msh(v,f) for _,v,f in GC.LG];m=cat(*L);v=np.asarray(m.vertices);w=np.array([.0,.53,-.01])+(v-np.array([.0,.53,-.01]))*np.array([1+.06*b,1+.07*b,1+.05*b]);return [(msh(place_(w,b),m.faces),v,LUNG,'x','lung')]
def twigs():
    """small airways grown to points spread through each real lung"""
    r=np.random.default_rng(6);V=np.concatenate([v for _,v,_ in GC.LG]);out=[]
    for s in(1,-1):
        L=V[V[:,0]*s>.012];hil=np.array([.030*s,.512,-.008]);T_=[];c=L.mean(0)
        nodes=[np.array([.012*s,.545,-.006]),hil];rad=[.0052,.0048];par=[None,0]
        pts=[c+(L[i]-c)*r.uniform(.25,.90) for i in r.integers(0,len(L),110)];pts.sort(key=lambda p:np.linalg.norm(p-hil))
        for p in pts:
            N_=np.array(nodes[1:]);d=np.linalg.norm(N_-p,axis=1)+.0*np.arange(len(N_));j=int(d.argmin())+1;q=nodes[j]
            m=(q+p)/2+r.normal(0,.003,3);nodes+=[m,p];rad+=[rad[j]*.74,rad[j]*.60];par+=[j,len(nodes)-2]
        for i in range(1,len(nodes)):
            a,b=nodes[par[i]],nodes[i]
            if np.linalg.norm(a-b)>1e-4:out.append(GC.tube(np.stack([a+(b-a)*u for u in(0,.5,1)]),np.linspace(max(rad[par[i]]*.9,.0019),max(rad[i],.0016),3),np.linspace(max(rad[par[i]]*.9,.0019),max(rad[i],.0016),3),7))
    return cat(*out)
_TW=[None]
def tree(b):
    if _TW[0] is None:_TW[0]=twigs()
    m=_TW[0];v=np.asarray(m.vertices);c=np.array([.0,.53,-.01]);o=[(msh(place_(c+(v-c)*np.array([1+.06*b,1+.07*b,1+.05*b]),b),m.faces),v,hx('5a2a3a 8a4a58 c08a90 e4c0bc f6e2dc ffffff ffffff'),'x','twig')]
    for f in('trachea','bronchus','larynx'):
        for n,m in GC.organ._load(f):
            if f=='larynx' and not re.search('(?i)thyroid|cricoid',n):continue
            v=np.asarray(m.vertices,float);w=v.copy()
            if f=='larynx':w=(v-np.array([0,.625,.0]))*np.array([.8,.72,.8])+np.array([0,.622,.0])
            o.append((msh(place_(w,b),m.faces),v,CART,'x','tree'))
    return o
import re
def fibre(d):
    """muscle fibres along each group, lung mottling, dark line round every piece"""
    nm=np.array(d['names']+['']);p=nm[d['pid']];A=d['A'];x,y,z=np.abs(A[...,0]),A[...,1],A[...,2];im=d['im'].astype(float);n=vn(A,260,3)
    f=np.zeros_like(x);k=p=='neck';f[k]=np.sin((x*1.6-z*1.2+y*.15)*900+n*1.5)[k];k=p=='inter';f[k]=np.sin((y+x*.9+z*.6)*560+n)[k];k=p=='dia';a=np.arctan2(A[...,0],z+.01);f[k]=np.sin(a*46+n)[k]
    k=np.isin(p,['neck','inter','dia']);im[k]*=(1+.17*f[k])[:,None]
    k=p=='lung';q=vn(A,190,5);im[k]*=(1-.20*(np.abs(q[k])<.09)+.05*n[k])[:,None]
    k=p=='tree';im[k]*=(1-.22*(np.sin(y*820)>.55)[k])[:,None]
    im[d['e']&(p!='twig')]=(26,4,14);tw=p=='twig';im[tw]=im[tw]*.35+np.array([250,232,226])*.62;e2=(np.roll(np.roll(tw,1,0),1,1))&(p=='lung');im[e2]*=.55;d['im']=im.clip(0,255).astype(np.uint8);return d
KI=('rib','carts','ribs','neck','inter','dia','lung','tree','brain')
def cls_(d):
    nm=np.array(d['names']+['']);p=nm[d['pid']];o=np.zeros(p.shape,np.uint8)
    for i,k in enumerate(('ribs','neck','inter','dia','lung','tree','carts','brain','k_eye')):o[p==k]=i+1
    o[~d['m']]=0;return o
def glass(d):
    """the clothed boy turned to blue glass"""
    im=d['im'];l=(im@np.array([.3,.59,.11]))/255.;h,w=l.shape;bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];rim=np.clip(1-d['N'][...,2],0,1)**1.6;p=hx('04101c 081c30 0c2c48 124264 1c5e84 2e84a8 56b0cc 9adcec e0fafe');g=p[np.clip(np.floor((l*.40+.62*rim)*9+(bb-.5)*.9),0,8).astype(int)].astype(np.uint8);g[d['e']]=(120,214,240);return g
B_=np.linspace(0,1,6)
def machine():
    o=[]
    for b in B_:
        g=render(boy(UP,b,jaw=.2,cry=.1,lid=-.1),CHC,aon=12,edge=.008);g=paintb(g,jaw=.2,cry=.1,lid=-.1);d=fibre(render(ribs(b)+between(b,b)+neckm(b,b)+dia(b),CHC,aon=16,aol=.05,edge=.006));l=fibre(render(lungs(b),CHC,aon=14,aol=.05,edge=.006));t=fibre(render(tree(b),CHC,aon=12,aol=.04,edge=.004))
        o.append(dict(g=glass(g),gm=g['m'],im=d['im'],c=cls_(d),lim=l['im'],lm=l['m'],tim=t['im'],tm=t['m']))
        print(b,round(time.time()-t0),flush=True)
    dump('mach',o)
def ribclose():
    c=place_(np.array([[-.098,.470,.045]]))[0];cam=camera(34,2,2300,tuple(c));o=[]
    for b in np.linspace(0,1,7):
        d=fibre(render(ribs(.4*b)+between(.4*b,b*1.15),cam,aon=18,aol=.03,edge=.003,line=(26,4,14)));d['im'][~d['m']]=(10,14,30);o.append(dict(im=d['im'],m=d['m'],c=cls_(d)))
    dump('ribc',o)
def brain():
    os.chdir('/home/claude/px/mesh');BR=[(n,m) for n,m in GC.organ._load('brain') if re.search('(?i)gyrus|gyri|lobule|pole|cuneus|planum|opercul|cerebell|pons|medulla|isthmus|midbrain',n) and not re.search('(?i)ventric|white|peduncle|nuclei|canal',n)]
    c0=np.array([0,.830,0.]);C0=(np.array([0,7.80,.40])-np.array([0,6.6,.1]))*S2+KC;HP=dict(UP,rroot=(0,34,0),neck=(4,0,0));f=lambda v:poser(ks(HP))((np.asarray(v,float)-c0)*np.array([1.50/.86*.92,1.32,1.36])+C0,'g_hair')
    cen=tow(HP,np.array([[0,7.0,.2]]))[0];cam=camera(0,3,1130,tuple(cen+np.array([0,-.015,0])));gp=dict(jaw=.05,lid=.45,cry=0.)
    P=[(msh(f(m.vertices),m.faces),np.asarray(m.vertices),P_['brain'],'x','brain') for n,m in BR]
    def art(s):
        A=np.array([(s*.018,.36,.02),(s*.030,.59,.012),(s*.036,.65,.0),(s*.030,.72,-.012),(s*.026,.80,.0)]);u=np.linspace(0,4,30);A=np.stack([np.interp(u,range(5),A[:,i]) for i in range(3)],1);A=gf_(A,(2,0),mode='nearest');return A
    AR=[art(s) for s in(1,-1)];Pk=ks(HP);po=lambda v:np.concatenate([poser(Pk)(v[:18],'x'),poser(Pk)(v[18:],'g_hair')]) if 0 else poser(Pk)(v,'g_hair')*0+np.where((v[:,1]>.66)[:,None],poser(Pk)(v,'g_hair'),poser(Pk)(v,'x'))
    V=[];
    for A in AR:m=GC.tube(A,.0085,.0085,12);V.append((msh(po(np.asarray(m.vertices)),m.faces),np.asarray(m.vertices),P_['artery'],'x','art'))
    o={}
    for n,l in(('o',.1),('h',.5),('c',1.)):
        q=dict(gp,lid=l);g=paintb(render(boy(HP,.2,**q),cam,aon=12,edge=.008),**q);o['g'+n]=glass(g);o['gm'+n]=g['m']
    d=render(P,cam,aon=20,aol=.03,edge=.004);n=vn(d['A'],150,3);d['im']=(d['im']*(1+.05*n)[...,None]).clip(0,255).astype(np.uint8);d['im'][d['e']]=(40,10,26);a=render(V,cam,aon=12,aol=.03)
    o.update(im=d['im'],m=d['m'],aim=a['im'],am=a['m'],path=[proj(cam,po(A))[:,:2] for A in AR]);dump('head',o)
def comp(q,mode='mus',lum=1.):
    im=np.zeros((520,300,3),np.uint8);im[:]=(8,14,34);im[q['gm']]=q['g'][q['gm']]
    if mode=='mus':k=q['c']>0;im[k]=q['im'][k]
    else:im[q['lm']]=q['lim'][q['lm']];im[q['tm']]=q['tim'][q['tm']]
    return im
if __name__=='__main__':
    for k in(sys.argv[1:] or('machine','ribclose','brain')):globals()[k]()
    m=load_('mach');r=load_('ribc');o=[comp(m[0]),comp(m[5]),comp(m[0],'l'),comp(m[5],'l'),r[0]['im'],r[6]['im']];h=load_('head');z=np.zeros((520,300,3),np.uint8)+np.uint8([8,14,34]);z[h['gmh']]=h['gh'][h['gmh']];z[h['am']]=h['aim'][h['am']];z[h['m']]=h['im'][h['m']];o.append(z);cv2.imwrite(AA+'../ref/an.png',np.concatenate(o,1)[...,::-1])
