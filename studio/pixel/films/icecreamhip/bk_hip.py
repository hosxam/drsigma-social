from hipgeo import *
import time;t=time.time();A=D_+'a/'
def pk(d,k):
    pr=lambda q:np.array([float(z) for z in d['pix'](q)]);o=dict(im=d['im'],m=d['m'],pid=d['pid'].astype(np.int8),P=d['P'].astype(np.float16));o['pc']=pr(PC);o['hc']=pr(HC);o['ax']=pr(PC-AX*.05)-pr(PC);o['pn']=pr(slip(PC[None],k)[0]);o['nb']=pr(slip((PC-AX*.030)[None],k)[0]);return o
which=sys.argv[1:]
if 'slip' in which:
    K=np.linspace(0,1,11);o=dict(K=K,f=[pk(shot(k,ves=False),k) for k in K]);print(time.time()-t,flush=True)
    o['v']=[pk(shot(k),k) for k in(.6,.8)];pickle.dump(o,open(A+'hip.pkl','wb'));print(time.time()-t)
    show([dict(im=q['im'],m=q['m']) for q in(o['f'][0],o['f'][5],o['f'][10],o['v'][1])],D_+'t/hip2.png',k=1.4)
KS=.8
def screw():
    E=slip((PC-AX*.040+FW*.0165-UP*.004)[None],KS)[0];T=HC+(HC-E)/np.linalg.norm(HC-E)*.012;u=(T-E)/np.linalg.norm(T-E);E=E-u*.006;L=np.linalg.norm(T-E);a=np.cross(u,[0,0,1.]);a/=np.linalg.norm(a);b=np.cross(u,a);n=260;s=np.linspace(0,1,n);R=[]
    th=np.linspace(0,2*np.pi,20,endpoint=False)
    for x in s:
        y=x*L
        if y<.005:r=np.full(20,.0052)
        elif y>L-.004:r=np.full(20,.0034*np.sqrt(max(.0,(L-y)/.004))+.0002)
        elif y>L*.52:r=.0030+.0014*np.clip(np.cos(th-y/.0034*2*np.pi),-.2,1)
        else:r=np.full(20,.0029)
        R.append(E+u*y+r[:,None]*(np.cos(th)[:,None]*a+np.sin(th)[:,None]*b))
    return bulk([R[0]*0+E]+R),E,T
if 'screw' in which:
    m,E,T=screw();organ._C['z_scr']=[('z_scr',m)];ST=hx('10182a 26344c 40546e 607690 829ab0 a4bac8 c4d6de e0ecf0 f6fcfd ffffff ffffff')
    d=sprite([('z_scr','.',ST,'wet')],300,520,aon=18,edge=.0026,**CAM);b=shot(KS,ves=False);o=dict(s=dict(im=d['im'],m=d['m']),E=d['pix'](E),T=d['pix'](T),b=pk(b,KS));pickle.dump(o,open(A+'screw.pkl','wb'))
    im=b['im'].copy();im[~b['m']]=(20,16,40);im=(im*.5).astype(np.uint8);im[d['m']]=d['im'][d['m']];show([dict(im=im,m=b['m']|True)],D_+'t/scr.png',k=1.4);print(o['E'],o['T'])
