from lib3d import *
import lib3d as LB3,sys,time
P_['fatd']=np.clip(P_['fat']*np.array([.80,.66,.62])[None],0,255)
VW3=dict(w=300,h=520,ext=.66,cen=(0,.25,0),yaw=0,pitch=0)
NAV=(0.,.190)
def torso():
    def XH(X,mt):
        x,y=X[...,0],X[...,1];f=X[...,2]>0
        q=((x-NAV[0])/.0065)**2+((y-NAV[1])/.0085)**2;h=-.0072*np.exp(-q*1.0)+.0022*np.exp(-(((x)/.013)**2+((y-NAV[1]-.0125)/.0055)**2))+.0010*np.exp(-(((x)/.014)**2+((y-NAV[1]+.014)/.006)**2))
        rib=lambda q:np.exp(-q**2)
        h=h-.0014*rib(x/.011)*S01(y,.20,.25)*(1-S01(y,.38,.46))
        for s in(1,-1):
            h=h-.0014*rib((s*x-(.066+.014*np.sin((y-.12)*9)))/.015)*S01(y,.10,.17)*(1-S01(y,.28,.38))
            h=h-.0022*rib((y-(.385-1.0*np.abs(x)))/.020)*S01(s*x,.00,.04)*(1-S01(s*x,.07,.13))
            h=h+.0012*rib(np.hypot(s*x-.105,y-.505)/.005)+.0004*rib((np.hypot(s*x-.105,y-.505)-.011)/.003)
            h=h-.0016*rib((y-(.065+.62*(s*x-.02)))/.012)*S01(s*x,.03,.06)*(1-S01(s*x,.10,.15))
        for yy in(.258,.312):h=h-.0009*rib((y-yy-.004*np.cos(x*50))/.010)*rib(x/.045)*(1-.7*rib(x/.010))
        return h*f
    def XT(X,mt):
        x,y=X[...,0],X[...,1];q=((x-NAV[0])/.0048)**2+((y-NAV[1])/.0062)**2;t=-.34*np.exp(-q*1.2)
        for s in(1,-1):t=t-.13*np.exp(-(np.hypot((s*x-.105)/.012,(y-.505)/.011))**6)
        return t+.02*np.sin(0*x)
    LB3.XH,LB3.XT=XH,XT;g=LB3.__dict__;d=g['sprite']([('skinm','.','skin','skin')],aon=26,aol=.05,**VW3);LB3.XH=LB3.XT=lambda X,mt:0
    # shorts
    im,X,m=d['im'],d['P'],d['m'];x,y=X[...,0],X[...,1];wl=.070+.55*np.clip(np.abs(x)-.05,0,1)**1.35*2.2;sh=m&(y<wl)&(np.abs(x)<.19)&(X[...,2]>-.2)
    L=(im.astype(float)@np.array([.3,.59,.11]))/255;Y_,X_=np.mgrid[0:520,0:300];bb=np.tile(B8,(66,38))[:520,:300]
    T=hx('06222a 0c3a42 12555c 1a7474 28938e 48b2a6 7accbc b4e4d6');fold=.10*np.sin((x*1.0+np.abs(x)*.6-y*.9)*120+3*np.sin(y*60));v=np.clip(.04+.78*L**1.3+fold*.6,0,.99);c=T[np.clip(np.floor(v*8+bb*.8),0,7).astype(int)]
    im[sh]=c[sh].astype(np.uint8);band=sh&(y>wl-.017);v=np.clip(.12+.8*L**1.3+.10*np.sin(X_*1.5),0,.99);c=hx('1a2430 2c3c4c 465a6c 6a8092 94aab8 c0d0d8 e6eef0')[np.clip(np.floor(v*7+bb*.7),0,6).astype(int)];im[band]=c[band].astype(np.uint8)
    e=sh&(y>wl-.0022);im[e]=(20,10,16);e=sh&(np.abs(y-(wl-.0175))<.0010);im[e]=(10,24,30);d['nav']=NAV;d['shorts']=sh
    dump('torso',d);return d
def belly():
    reg('app',appendix(.35));reg('meso',meso())
    d=sprite([('colon','vermiform','gut','tube') if 0 else ('app','.',blendp('gut','inflamed',.8),'tube'),('meso','.','fatd','lobe'),('colon','^(?!.*(vermiform|rectum))','colon','haustra',lift),('sbowel','jejunum|ileum','gut','tube',lift),('liver','.','liver','lobe'),('bladder','fundus','bladder' if 'bladder' in P_ else 'gut','wet')],aon=24,aol=.03,**VW3);dump('belly',d);return d
if __name__=='__main__':
    a=torso();b=belly();show([a,b],'/tmp/ap/t2.png',k=2)
