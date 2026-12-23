"""close view: the vein under the lining, the clear cap of the scope sucks it up, the ring slides down its neck. axis horizontal, wall at the right"""
from bake_sec import *
WX=232.;CY=250.
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def band(u,ring,shr=0.):
    """u 0..1 pulled into the cap ; ring 0 none 1 closed ; shr 0..1 the banded knob shrinks"""
    yy=Y-CY;wall=lambda off:(WX+off+4*np.sin(Y*.03)+2*np.sin(Y*.08))-X      # >0 left of the wall
    R=lp(40,37,u)*(1-.42*shr);cx=WX+lp(16,-52,u)+34*shr;nk=lp(40,17,u)*(1-.55*ring)
    def S(off,r):     # signed distance, inside tissue <0
        a=wall(off);b=np.hypot((X-cx)/1.12,yy)-R+r;nx=WX-8;n=np.maximum(np.abs(yy)-np.maximum(nk-r+np.abs(X-nx)*.16*(1+ring)+np.maximum(0,X-nx-8)*.35,1.),np.abs(X-(cx+WX)/2-8)-abs(WX-cx)/2-16);return smin(smin(a,n,10),b,12)
    s=S(0,0);im=ramp(np.clip(.40+.15*np.sin(X*.13+1.5*np.sin(Y*.018)+.5*n3)+.03*n2+.03*n1-.05*(np.sin(Y*.07+.7*n3)>.93)-.20*np.clip((X-120)/160,0,1),0,.99),BACK,.8)
    sh=np.roll(np.roll(s,9,0),5,1)<0;im[sh&(s>0)]=(im[sh&(s>0)]*.55).astype(np.uint8)
    k=s<0;gy,gx=np.gradient(gf(s,1.5));lt=-(gx*.6+gy*.8)
    d=-s;im[k]=ramp(np.clip(.60+.13*n2+.07*n1,0,.99),SUB,.8)[k];t=mu[(Y.astype(int)*1)%H,np.clip(d*1.2+3,0,259).astype(int)].astype(float)
    m=lp(4.5,3.2,u);dep=X-WX;b1=30+2*np.sin(Y*.07);b2=b1+20;q=k&(dep>b1);im[q]=ci[Y.astype(int),np.clip(dep-b1,0,259).astype(int)][q];q=k&(np.abs(dep-b1)<1);im[q]=(40,6,16);q=k&(dep>b2);im[q]=lo[Y.astype(int),np.clip(dep-b2,0,259).astype(int)][q];q=k&(np.abs(dep-b2)<1);im[q]=(226,170,150)
    # vein: knob + feeders up and down behind the lining
    vein=smin(S(5+0*X,m+3)+0,1e3,1);fe=np.abs(X-(WX+15+3*np.sin(Y*.05)))-lp(9,8,u)*(1-.35*ring*np.exp(-(yy/40.)**2));kn=np.maximum(np.hypot((X-cx)/1.12,yy)-R+m+4.5,-1e3);nn=np.maximum(np.abs(yy)-np.maximum(nk-m-5,0.6),np.maximum(cx-X,X-WX-14));ve=smin(smin(kn,fe,6),nn,7) if nk-m-5>1 else np.minimum(kn,fe)
    dark=ring*.0;q=k&(ve<0);v=.32+.30*np.clip(-ve/20,0,1)*(.6+.5*lt)+.05*n2;P=BLU_;im[q]=ramp(np.clip(v,0,.99),P,.8)[q]
    if ring>.5:
        z=q&(X<WX-12);im[z]=ramp(np.clip(v*.95,0,.99),hx('0a0410 1c0a24 32143c 4c2256 683670 885490'),.8)[z]
    q=k&(np.abs(ve)<1.7);im[q]=(142,132,228);q=k&(np.abs(ve+2.4)<.6);im[q]=(26,12,58)
    q=k&(d<m)&(ve>1.2);tt=t+(np.array([255,214,222])-t)*.30;tt=tt*(1+.22*lt)[...,None];im[q]=tt.clip(0,255).astype(np.uint8)[q];q=k&(d<1.6);im[q]=(255,228,222);q=(s>=0)&(s<1.5);im[q]=(52,8,24)
    hl=k&(d>2.5)&(d<4.2)&(lt>.75);im[hl]=(255,244,240)
    if ring>0:   # the rubber ring, seen edge-on round the neck
        nx=WX-8;hh=(nk+lp(9,5.5,ring))
        z=((X-nx)/8.5)**2+(yy/hh)**2;q=(z<1.25);im[q]=(8,8,16);q=z<1;v=.30+.45*np.clip(1-((X-nx+2.5)/5.)**2,0,1)-.25*yy/hh+.05*n1;im[q]=ramp(np.clip(v,0,.99),hx('0c1a4a 163088 2450c8 3f7cf0 82b4ff dcecff'),.7)[q]
    return im
if __name__=='__main__':
    o=dict(pull=[band(u,0) for u in np.linspace(0,1,13)],snap=[band(1,r) for r in(.25,.6,1.)],shr=[band(1,1,s) for s in np.linspace(0,1,9)],WX=WX,CY=CY);pickle.dump(o,open(D_+'a/band.pkl','wb'),4)
    cv2.imwrite(D_+'t/band.png',cv2.resize(np.concatenate([o['pull'][0],o['pull'][6],o['pull'][12],o['snap'][2],o['shr'][8]],1)[80:420][...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
