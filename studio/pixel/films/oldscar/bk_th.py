"""the theatre: covered patient on the table, lamps, surgeon behind; wide + close, awake + asleep"""
from geo import *
import geo
A_='/home/claude/px/vid/oldscar/a/';T_='/home/claude/px/vid/oldscar/t/'
TEST='test' in sys.argv;AO=5 if TEST else 16
Q.update(drape=hx('02201c 06342e 0c4c42 146658 1e8270 36a08a 5cbaa2 8ad0ba b4e4d2 daf4ea ffffff'),plum=hx('2a1030 44204a 623468 804a86 9c64a0 b482b6 c89eca dabadc ead4ec f6eaf6 ffffff'),gown=hx('0a1638 122452 1c366e 2a4c8c 3c66a8 5482c0 74a0d4 9abce4 c0d6f0 e0ecf8 fafcff'),teal=hx('04181e 08282e 0e3c42 165458 207070 308c88 4aa89e 74c0b4 a4d8cc d0ece4 f2fbf8'),
 steelw=hx('1a2430 2a3846 3e4e5e 566878 708494 8ca0ae a8bac4 c4d2d8 dce6e8 f0f6f6 ffffff'),wallg=hx('081226 0e1e3a 162c50 203e68 2e5280 426a98 5c84ae 7ea0c4 a4bedA c8daea f0f6fc'.lower()),flo=hx('120e1e 1c182e 2a2442 3a3458 4c466e 605a84 78729a 9490b2 b4b0ca d2d0e0 f0f0f6'),pad=hx('0a0c18 121628 1c223a 2a3250 3a4468 4e5a82 68769c 8894b4 aab4cc ccd4e2 eef2f8'),glas=hx('1c4450 2c6470 428490 60a2ac 84bec4 a6d4d8 c6e6e6 def2f0 f0faf8 ffffff ffffff'))
TOP=-.02                                                  # table top height
RL=np.array([[0,-1,0],[0,0,1],[-1,0,0]],float)               # rest -> lying (head to the left)
def lay(v):v=np.asarray(v,float);return (v-np.array([-.006,.62,-.10]))@RL.T+np.array([-.42,TOP+.045,0])
HRO=rot(0,-30,0);HJ_=np.array([-.006,0,-.055])
def hr(v):return (np.asarray(v,float)-HJ_)@HRO.T+HJ_
def part(n,pal,st,nm):m=RAW[n];v=np.asarray(m.vertices,float);return (trimesh.Trimesh(lay(hr(v)),m.faces,process=False),v,pal,st,nm)
def drapeM(x0=-.44,x1=1.35,flare=1.):
    def body(x):                                             # height of the covered body above the table, half width
        h=np.interp(x,[-.44,-.36,-.25,-.05,.15,.40,.8,1.1,1.2,1.26,1.35],[.115,.150,.190,.205,.170,.185,.125,.110,.185,.12,.03]);w=np.interp(x,[-.44,-.36,-.25,0,.35,.8,1.25,1.35],[.14,.20,.235,.225,.205,.17,.14,.12]);return h,w
    def f(u,v):
        x=x0+(x1-x0)*u;h,w=body(x);s=(v-.5)*2;a=abs(s);sg=np.sign(s);hang=.40+.02*np.sin(x*17)
        if a<.45:q=a/.45;z=w*q;y=TOP+.05+h*np.sqrt(max(0,1-q**2.6))*1+.006*np.sin(x*31+z*20)
        elif a<.6:q=(a-.45)/.15;z=w+(.345-w)*q;y=TOP+.05-.012*q+.004*np.sin(x*40)
        else:q=(a-.6)/.4;z=.345+.014*np.sin(x*24+q*1.5)*q+.03*q;y=TOP+.038-hang*q
        y+=.006*np.sin(x*22+3*np.sin(z*9));return (x,y,sg*z)
    return grid(f,150,110)
def dish(c,r,nrm_,n=44):
    """an operating lamp: housing + pale face, facing nrm_"""
    d=np.array(nrm_,float);d/=np.linalg.norm(d);a=np.cross(d,[0,1,.3]);a/=np.linalg.norm(a);b=np.cross(d,a);c=np.array(c,float);th=np.linspace(0,2*np.pi,n,endpoint=False);ring=lambda q,o:c+d*o+q*r*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b)
    H_=loft([ring(.05,-.13),ring(.35,-.125),ring(.75,-.085),ring(1.0,-.02),ring(1.03,.0),ring(1.0,.018),ring(.94,.012)]);F_=loft([ring(.94,.010),ring(.5,.006),ring(.01,.006)])
    L=[]
    for q,k in((.0,1),(.36,6),(.70,12)):
        for i in range(k):an=i*2*np.pi/k+.2;p=c+d*.010+q*r*(np.cos(an)*a+np.sin(an)*b);L.append(cyl(p,p+d*.006,r*.115,14))
    hd=cyl(c+d*.01,c+d*.10,.022,14);return H_,F_,cat(*L),hd,c-d*.13
LA=[((-.30,1.02,.10),.27,(.05,-.70,.80)),((.37,1.17,-.02),.21,(-.30,-.72,.70))]
def room(lamps=True,am=True):
    P=[(BX(-1.6,1.9,FL-.05,FL,-1.5,1.6),None,Q['flo'],'floor','floor'),(BX(-1.6,1.9,FL,2.2,-1.58,-1.5),None,Q['wallg'],'tile','wall'),(cat(BX(-1.6,1.9,.62,.66,-1.5,-1.48),BX(-1.6,1.9,FL,FL+.10,-1.5,-1.485)),None,Q['steelw'],'x','rail')]
    # glass-front cupboards on the far wall, supplies inside
    P.append((cat(BX(.35,1.15,.78,1.62,-1.5,-1.36)),None,Q['steelw'],'gloss','cup'));P.append((cat(BX(.40,.74,.83,1.57,-1.36,-1.352),BX(.77,1.10,.83,1.57,-1.36,-1.352)),None,Q['glas'],'gloss','cglass'))
    sh=[BX(.40,1.10,y,y+.012,-1.352,-1.345) for y in(1.06,1.30)];P.append((cat(*sh),None,Q['steelw'],'x','shelf'))
    r=np.random.default_rng(4);bx=[[],[],[]]
    for y in(.835,1.072,1.312):
        x=.42
        while x<1.05:
            w=r.uniform(.05,.10);h=r.uniform(.08,.17)
            if not(.72<x+w and x<.79):bx[r.integers(3)].append(BX(x,x+w,y,y+h,-1.352,-1.342))
            x+=w+.012
    for i,p in enumerate(('plum','drape','cream')):P.append((cat(*bx[i]),None,Q[p],'x','b%d'%i))
    # table
    P+=[(rbox(-.80,1.42,TOP-.10,TOP,-.29,.29,.03,5),None,Q['pad'],'gloss','pad'),(cat(BX(-.80,1.42,TOP-.16,TOP-.10,-.27,.27),BX(-.80,1.40,TOP-.125,TOP-.10,.29,.315)),None,Q['steelw'],'gloss','rails'),(cat(cyl((.25,TOP-.16,0),(.25,FL+.1,0),.10,24),rbox(-.20,.70,FL,FL+.11,-.24,.24,.03,4)),None,Q['steelw'],'gloss','ped')]
    P.append((rbox(-.79,-.47,TOP,TOP+.055,-.17,.17,.027,4),None,Q['white'],'cloth','pil'))
    # anaesthetic machine + monitor by the head, far side
    ax,az=-.86,-.86
    if am:P.append((cat(rbox(ax-.24,ax+.24,FL+.10,-.12,az-.2,az+.2,.02,4),BX(ax-.24,ax+.24,-.12,.02,az-.2,az+.04)),None,Q['steelw'],'gloss','am'));P.append((cat(*[BX(ax-.20,ax+.20,y,y+.17,az+.2,az+.215) for y in(-.74,-.54,-.34)]),None,Q['teal'],'gloss','dr'));P.append((cyl((ax,.0,az),(ax,.50,az),.022),None,Q['steelw'],'gloss','pole'));P.append((rbox(ax-.25,ax+.25,.42,.80,az+.0,az+.06,.02,4),None,Q['pad'],'gloss','mon'));P.append((BX(ax-.22,ax+.22,.455,.765,az+.06,az+.064),None,Q['pad'],'flatb','scr'))
    if 0:P.append((cat(cyl((ax+.16,-.06,az+.1),(ax+.16,.14,az+.1),.055,20)),None,Q['glas'],'gloss','bel'))
    if lamps:
        hs,fs,ls,hd,ar=[],[],[],[],[]
        for c,r_,d in LA:a,b,l,h,bk=dish(c,r_,d);hs.append(a);fs.append(b);ls.append(l);hd.append(h);el=bk+np.array([.10 if c[0]<0 else -.06,.22,-.16]);ar+=[cyl(bk,el,.022,12),cyl(el,(.10,2.2,-.30),.024,12)]
        P+=[(cat(*hs,*ar),None,Q['steelw'],'gloss','lamp'),(cat(*fs),None,Q['glas'],'x','lface'),(cat(*ls),None,Q['cream'],'flatc','led'),(cat(*hd),None,Q['white'],'x','lh')]
    return P
MM=(-.007,.7135,.074)
def mask3():
    """clear face mask + hose, in rest coordinates"""
    th=np.linspace(0,2*np.pi,30,endpoint=False);R_=[]
    for k in np.linspace(0,1,9):q=np.sqrt(max(0,1-k**2.2));R_.append(np.stack([MM[0]+.036*(q*.9+.1)*np.cos(th),MM[1]+.004+(.044*(q*.9+.1))*np.sin(th)*(1+.12*np.sin(th)),np.full(30,MM[2]-.022+.062*k)+.012*np.cos(2*th)*(1-k)],1))
    rim=loft([R_[0]*1.0,R_[0]+(R_[0]-R_[0].mean(0))*.12+[0,0,-.002],R_[0]+(R_[0]-R_[0].mean(0))*.12+[0,0,.007],R_[0]+[0,0,.009]]);p=np.array([(MM[0],MM[1]+.004,MM[2]+.036),(MM[0],MM[1]+.01,MM[2]+.085),(MM[0]+.01,MM[1]+.05,MM[2]+.13),(MM[0]+.07,MM[1]+.13,MM[2]+.11),(MM[0]+.16,MM[1]+.20,MM[2]-.02),(MM[0]+.26,MM[1]+.26,MM[2]-.12)])
    from scipy.interpolate import CubicSpline
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];P=CubicSpline(u,p)(np.linspace(0,u[-1],90));s=np.linspace(0,1,90);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T,[.31,.2,.93]);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T,a);r=.0125+.0022*np.sign(np.sin(np.arange(90)*np.pi/1.5));h=loft([P[i]+r[i]*(np.cos(q)[:,None]*a[i]+np.sin(q)[:,None]*b[i]) for i in range(90) for q in [np.linspace(0,2*np.pi,14,endpoint=False)]])
    return loft(R_),rim,h
def patient(asleep=False):
    P=[part('f_skin',SKM,'skin','fskin'),part('f_hijab',Q['plum'],'cloth','hijab'),(drapeM(),None,Q['drape'],'cloth','drape')]
    if asleep:
        a,b,h=mask3();L=lambda m,pl,st,n:(trimesh.Trimesh(lay(hr(m.vertices)),m.faces,process=False),np.zeros((len(m.vertices),3)),pl,st,n);P+=[L(a,Q['glas'],'gloss','mask'),L(b,Q['teal'],'gloss','rim'),L(h,Q['steelw'],'gloss','hose')]
    return P
WC=camera(9,15,214,(-.02,.34,0));CC=camera(-20,34,560,(-.46,.06,.02))
PLS=[((LA[0][0][0]+.02,LA[0][0][1]-.06,LA[0][0][2]+.08),.95,.18),((LA[1][0][0]-.05,LA[1][0][1]-.06,LA[1][0][2]+.08),.80,.18)]
def surgeon(ph=0,look=0):
    p=dict(root=(.34,-.02,-.50),neck=(20+4*ph,-14+look,0),waist=(5,0,0),shL=(-34,0,5),shR=(-34,0,-5),elL=(-66-5*ph,-34,0),elR=(-64-5*ph,34,0));old=Q['terra'];Q['terra']=Q['gown'];P=mother(p);Q['terra']=old;o=[]
    for m,v,pl,st,n in P:o.append((m,v,Q['teal'] if n=='hijab' else hx('0c1040 1a2468 2c3c92 4258b8 5e78d4 7e98e6 a2b8f2 c6d6fa e4ecfe ffffff') if n=='h_skinc' else pl,'cloth' if n=='robe' else st,n))
    return o
def pack(d):
    """off (dim) / on (lit) copies"""
    L=np.minimum(d['PL'][0]*1.5+d['PL'][1]*1.1,1.5)[...,None];nm=np.array(d['names']+['']);p=nm[d['pid']];n=d['im'].astype(float)
    off=n*np.array([.34,.44,.62]);on=n*(np.array([.50,.58,.66])+L*np.array([.86,.76,.56]))
    for k in('led','lface'):q=p==k;on[q]=np.array([255,252,226]) if k=='led' else np.array([236,244,214]);off[q]=n[q]*np.array([.42,.5,.62])
    e=d['e'];off[e]=(6,10,18);on[e]=(10,14,20)
    return dict(off=off.clip(0,255).astype(np.uint8),on=on.clip(0,255).astype(np.uint8),m=d['m'],z=d['z'].astype(np.float32),A=d['A'].astype(np.float32),face=p=='fskin',drape=p=='drape',scr=p=='scr',wall=p=='wall')
def paintface(d,op,ws=0.):
    import facepe;nm=np.array(d['names']+['']);sk=nm[d['pid']]=='fskin';d['im']=facepe.paint(d['im'],d['A'],sk,op,ws,(0,0));return d
if __name__=='__main__':
    o={};t0=time.time()
    d=render(room()+patient(),WC,aon=AO,pls=PLS,edge=.03);o['wide']=pack(paintface(d,.95,.5) if 0 else faceit(d,0.,0,who='fskin'));print('w',time.time()-t0,flush=True)
    s=[pack(maskit(faceit(render(surgeon(i,l),WC,aon=AO,pls=PLS,edge=.03),1,0,who='fskin'),Q['glas'],'fskin')) for i,l in ((0,0),(1,0),(0,30))];o['sur']=s;print('s',time.time()-t0,flush=True)
    if 1:
        a=o['wide']['on'].copy();b=s[0];q=b['m']&(b['z']>o['wide']['z']);a[q]=b['on'][q];cv2.imwrite(T_+'th.png',cv2.resize(np.concatenate([o['wide']['off'],a],1)[...,::-1],None,fx=2,fy=2,interpolation=0));pickle.dump(o,open(A_+'th.pkl','wb'));sys.exit()
    o['closea']=pack(paintface(render(room(False,False)+patient(False),CC,aon=AO,pls=PLS,edge=.012),.95,.7))
    pj=lambda cam,X:tuple(float(q) for q in proj(cam,X)[:2]);L=lambda x,y,z:lay(np.array([[x,y,z]]))[0]
    o['pt']={k:dict(neck=pj(c,L(0,.60,.03)),adr=pj(c,L(.05,.36,.02)),adr2=pj(c,L(-.05,.36,.02)),face=pj(c,L(0,.75,.08)),lamp=pj(c,LA[0][0]),lamp2=pj(c,LA[1][0])) for k,c in(('wide',WC),('close',CC))};print(o['pt'])
    pickle.dump(o,open(A_+('th_t' if TEST else 'th')+'.pkl','wb'));I=[]
    for k in('off','on'):
        a=o['wide'][k].copy();b=s[0];q=b['m']&(b['z']>o['wide']['z']);a[q]=b[k][q];I.append(a)
    I+=[o['close']['on'],o['closea']['on']];cv2.imwrite(T_+'th.png',np.concatenate(I,1)[...,::-1]);print(time.time()-t0)
