"""cross-section through the windpipe, looking down it. s: 0 open .. 1 swollen almost shut. Front of the neck is up: C-shaped cartilage, muscle at the back (bottom)."""
import sys,os;os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px')
from art import *
import cv2,pickle,time
W,H=300,520;CX,CY=150,214
Y,X=np.mgrid[0:H,0:W].astype(float);dx,dy=X-CX,Y-CY;r=np.hypot(dx,dy)+1e-6;th=np.arctan2(dy,dx)   # th=+pi/2 is the back
LX,LY=-.55,-.83
MU=hx('2a0812 4a101e 74202e 9c3240 c04c54 da6c6c ee9488 fabcaa ffe0d2');MR=hx('30040a 5a0a14 8c1420 b8242c d84038 ee6650 fa9074 ffbc9e ffe4d0')
SUB=hx('3a0e20 5e1c32 883246 ae5060 cc7278 e2969a f2bab4 fcdcd2');SUR=hx('44060e 720e1a a21e28 c83a3a e25e54 f28a78 fcb6a2 ffe0d2')
CA=hx('1a2a3a 2e4a5e 4a7086 6e98aa 98bcc8 c0d8de e0eef0 f8fcfc');MS=hx('2c060e 52101a 7c1e28 a63238 c84c4a e27064 f49a88 ffc8b6')
DP=hx('040106 0a030a 160610 280c18 401622 5c2430 7e3842 a45458 c87c78');EXT=hx('0c0610 180c1a 281628 3a2238 4e304a 64425e 7c5876')
t0,_,g0=cells(H,W,17,14,EXT,(8,3,10),7,nuc=(3,2.4,[(50,22,50),(78,40,80),(110,66,112)],.6))
n1=noise(H,W,1.2,2);n2=noise(H,W,4,5);n3=noise(H,W,9,6);bb=np.tile(B8+.5,(66,38))[:H,:W]
rg=np.random.default_rng(6);LAC=[(rg.uniform(-math.pi,math.pi),rg.uniform(.16,.84),rg.uniform(-.5,.5)) for _ in range(150)]
def angn(k,sd):
    q=np.random.default_rng(sd);return sum(q.uniform(.4,1)*np.cos(j*th+q.uniform(0,6.28)) for j in k)
A1=angn((5,7,9,12),1);A2=angn((3,4,6),2);A3=angn((11,14,17),3)
def lay(im,k,u,pal,base,amp,tex=0.,flip=1):
    """bevelled annulus; u 0 inner..1 outer"""
    pr=-np.cos(np.pi*np.clip(u,0,1))*-1;nl=(dx*LX+dy*LY)/r;v=base+amp*nl*np.cos(np.pi*np.clip(u,0,1))*-flip+.10*np.sin(np.pi*np.clip(u,0,1))+tex;q=ramp(np.clip(v,0,.99),pal,.7);im[k]=q[k]
def render(s,ph=0.):
    L=lambda a,b:a+(b-a)*s
    im=(t0*.9).astype(np.uint8);fade=np.clip((r-150)/150,0,1)
    im=(im*(1-.55*fade[...,None])).astype(np.uint8)
    flat=1-.10*np.clip(np.sin(th),0,1)**4                        # flatter at the back
    Ro=(132+1.5*A2)*flat;Ci=(104+1.2*A2)*flat;Rl=L(80,12)*(1+L(.016,.16)*A1/2.6+L(.008,.05)*A3/2)*flat+0;Rl=np.maximum(Rl,L(70,4));Ep=Rl+L(9,10)
    # sheath
    k=(r<Ro+7);u=(r-Ro)/7;lay(im,k,u,SUB,.36,.3,.03*n1)
    back=np.abs(((th-math.pi/2+math.pi)%(2*math.pi))-math.pi);C=back>.62+.03*A2
    k=r<Ro;u=(r-Ci)/(Ro-Ci);lay(im,k,u,CA,.60,.24,.035*n2+.02*n1)
    # cartilage cells
    for a,q,o in LAC:
        R0=104+q*28;x,y=CX+R0*math.cos(a),CY+R0*math.sin(a);d=((X-x)*math.cos(a+1.57+o*.4)+(Y-y)*math.sin(a+1.57+o*.4))/3.6;e=(-(X-x)*math.sin(a+1.57+o*.4)+(Y-y)*math.cos(a+1.57+o*.4))/2.1;g=d*d+e*e;g=np.where(C&(r<Ro-2)&(r>Ci+2),g,9);im[g<1]=(38,62,80);im[g<.42]=(96,74,120);im[(g>=1)&(g<1.7)&(e<0)]=(236,246,248)
    # muscle at the back
    k=(r<Ro)&(r>Ci-4)&~C;w=np.sin(r*1.25+2.2*np.sin(th*14)+n2*.5);v=.46+.17*w-.10*(w<-.75)+.2*(-dy*0-(r-118)/40)+.03*n1;q=ramp(np.clip(v,0,.99),MS,.7);im[k]=q[k]
    for sg in(-1,1):
        e=(np.abs(back-.62-.03*A2)<.012)&(r<Ro)&(r>Ci-3);im[e]=(24,6,14)
    # swollen lining
    k=r<Ci;u=np.clip((r-Ep)/(Ci-Ep+1e-3),0,1);fi=np.sin(th*46+3*np.sin(r/7)+n2*1.5);v=.50+.10*fi*(1-.4*s)+.05*n2-.18*np.clip(1-(Ci-r)/7,0,1)+.24*((dx*LX+dy*LY)/r)*-np.cos(np.pi*u)+.12*np.sin(np.pi*u)*s;q=ramp(np.clip(v,0,.99),SUB,.8);q2=ramp(np.clip(v,0,.99),SUR,.8);m=bb<s*.95;q[m]=q2[m];im[k]=q[k]
    # glands / small vessels in the lining
    for i in range(22):
        a=i*2*math.pi/22+.11*math.sin(i*5);R0=L(97,88)-L(2,26)*((i*7)%5)/5;x,y=CX+R0*math.cos(a),CY+R0*math.sin(a);R1=L(3.0,5.4)+(i%3)*.5;g=np.hypot(X-x,(Y-y))/R1;f=(g<1)&(r>Ep+2)&(r<Ci-1);im[f]=(150,20,36) if i%2 else (96,40,90);im[f&(g<.62)]=(226,60,58) if i%2 else (170,110,160);im[f&(g<.4)&(X<x)&(Y<y)]=(255,190,170);im[(g>=1)&(g<1.35)&(r>Ep+2)&(r<Ci-1)]=(52,8,22)
    im[(np.abs(r-Ci)<.8)]=(36,6,18);im[np.abs(r-Ro)<.9]=(20,4,12)
    # epithelium: tall cells with nuclei and cilia
    k=(r<Ep)&(r>=Rl);u=(r-Rl)/(Ep-Rl);nc=L(120,64);c=(th/(2*math.pi)*nc)%1;v=.72-.30*u+.16*((dx*LX+dy*LY)/r)*-1+.03*n1;q=ramp(np.clip(v,0,.99),MU,.6);q2=ramp(np.clip(v,0,.99),MR,.6);q[m]=q2[m];im[k]=q[k];im[k&(c<.13)]=(84,16,34);nu=k&(np.abs(c-.56)<.24)&(np.abs(u-.62)<.17);im[nu]=(92,34,98);im[nu&(u<.6)]=(140,72,146);im[k&(u<.13)]=(255,226,210);im[np.abs(r-Ep)<.7]=(60,10,28)
    # inside: the tube going down, ridged by the rings behind
    k=r<Rl;q_=np.clip(r/Rl,1e-3,1);d=1/np.maximum(q_,.04);ri=np.sin(5.2*np.log(d)*2.2+.4);v=(.88*q_**.95)*(.66+.34*ri)+.18*((dx*LX+dy*LY)/r)*-1*q_+.02*n1;z=ramp(np.clip(v,0,.99),DP,.8);im[k]=z[k]
    im[k&(ri<-.95)&(q_>.2)]=(16,3,10);ci=k&(q_>.90)&(((th*nc*1.5).astype(int))%2==0);im[ci]=(255,216,200)
    im[(r<Rl)&(r>Rl-1.1)]=(24,3,12)
    return im
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 3;t=time.time();o=[render(i/(n-1)) for i in range(n)];print((time.time()-t)/n)
    if n>4:pickle.dump(o,open('/home/claude/px/vid/anaphylaxis/assets_local/airway.pkl','wb'))
    cv2.imwrite('/tmp/an/air.png',cv2.resize(np.concatenate([o[0],o[n//2],o[-1]],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
