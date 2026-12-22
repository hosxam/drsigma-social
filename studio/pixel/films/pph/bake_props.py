import sys;sys.path.insert(0,'/home/claude/px/vid/pph')
from pr3 import *
from film3 import ramp,polyd,M,cells
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W]
SH=hx('0e2a34 1c444c 306468 4c8684 70a69c 98c4b4 bcdccc dcf0e0 f4fcf0 ffffff');IND=hx('0a0c22 121638 1c2250 2a326c 3c468a 545ea6 7880c0 a4a8d8')
nz=lambda s,k,ax=1.:noise(H,W,s,k,ax)
def relief(z,pal,base=.5,amp=.42,tint=0.,d=.8):
    gy,gx=np.gradient(z);N=np.stack([-gx,-gy,np.ones_like(z)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);v=base+amp*(N@np.array([-.55,-.62,.56])/1.0-.56)+tint;return ramp(np.clip(v,0,.99),pal,d)
def belly():
    r=np.sqrt(((X-150)/118)**2+((Y-236)/136)**2);z=92*np.exp(-(r**2)*1.0);a=np.arctan2(Y-236,X-150);out=np.clip((r-.75)/.6,0,1)
    f=0
    for k,(fr,ph) in enumerate(((7,0),(11,2),(17,1))):f=f+np.abs(np.sin(a*fr/2+ph+nz(26,20+k)*.55+r*.8))**(.7)*(7,3.2,1.2)[k]
    z=z+f*out+nz(9,31)*.5+.18*np.sin(X*1.57)*np.sin(Y*1.57)
    u=Y-.55*z+nz(30,5)*2;st=0
    im=relief(z,SH,.70,.60,.012*nz(1.3,3)-.16*np.exp(-((r-1.18)/.28)**2)*(1+.6*np.cos(a-.9)))
    for y0 in(70,82,396,408):
        k=(np.abs(u-y0)<2.6);g=im[k].astype(float)@np.array([.3,.6,.1]);im[k]=np.clip(g[:,None]/255*np.array([120,116,214])*1.15,0,255).astype(np.uint8)
    return im
def ward():
    v=.34+.05*nz(30,3)+.02*nz(2,4)+.16*np.exp(-((X-60)**2+(Y-90)**2)/14000)-.10*Y/H;im=ramp(np.clip(v,0,.99),IND,.9)
    k=(Y>330)&(Y<336);im[k]=(120,128,196);k=(Y>=336)&(Y<339);im[k]=(14,16,44);k=Y>=339;z=ramp(np.clip(.24+.04*nz(20,8)-.0006*(Y-339)+.05*(np.sin(X/12.)>.9),0,.99),IND,.9);im[k]=z[k]
    # night window
    x0,y0,x1,y1=22,48,128,196;im[y0-6:y1+6,x0-6:x1+6]=(10,12,34);im[y0-5:y1+5,x0-5:x1+5]=(150,156,214);s=ramp(np.clip(.15+.55*((Y-y0)/(y1-y0))+.05*nz(12,9,3),0,.99),hx('0c1030 1c1c50 3c2a72 6c3c84 a8587e e08a70 fcc488'),1.);im[y0:y1,x0:x1]=s[y0:y1,x0:x1];r=np.random.default_rng(3)
    for i in range(9):
        w=int(r.integers(9,19));xx=x0+i*12;h=int(r.integers(24,66));b=min(x1,xx+w);im[y1-h:y1,xx:b]=(18,18,52)
        for j in range(8):a,c=int(r.integers(xx+2,max(xx+3,b-2))),int(r.integers(y1-h+3,y1-3));im[c:c+2,a:a+2]=(255,214,120)
    for i in range(14):a,c=int(r.integers(x0+2,x1-2)),int(r.integers(y0+2,y0+50));im[c,a]=(240,236,255)
    im[y0:y1,73:77]=(150,156,214);im[y0:y1,77]=(20,22,60);im[118:122,x0:x1]=(150,156,214);im[122,x0:x1]=(20,22,60)
    # curtain on the right
    k=X>214+3*np.sin(Y/40);z=8*np.abs(np.sin((X+4*np.sin(Y/90)+nz(40,6)*2)/9.5))**.6*(1+.2*Y/H);c=relief(z,hx('1c1030 341c4c 54306c 7a4a8c a26caa c896c4 e8c4dc fae8f0'),.46,.40,.01*nz(1.5,7)-.06*(X-214)/86);im[k]=c[k];e=np.abs(X-214-3*np.sin(Y/40))<1.2;im[e]=(14,8,28);return im
YB=372;YT_=122;VMAX=700.
YV=lambda v:YB-226*math.sqrt(max(0,v)/VMAX)
def hw(y):u=np.clip((y-YT_)/(YB-YT_),0,1);return 100*np.clip(1-u**1.5,0,1)**.72+0*y
def pouch(im):
    """clear calibrated drape hanging from the sheet; returns empty, full(liquid) and mask"""
    im=im.copy();w=hw(Y);d=X-150;k=(np.abs(d)<w)&(Y>YT_-10)&(Y<YB+1)
    g=ramp(np.clip(.42+.10*nz(14,8,.4)+.22*np.clip(-d/np.maximum(w,1),-1,1)+.12*np.sin(d/7+Y/60),0,.99),hx('26345e 3c5280 5c78a4 86a2c4 b2c8dc dcecf4 ffffff'),.9);im[k]=(im[k]*.38+g[k]*.62).astype(np.uint8)
    lq=ramp(np.clip(.44-.20*d/np.maximum(w,10)+.06*nz(16,4,2)+.05*nz(3,5)-.12*(Y-250)/130,0,.99),hx('2a0410 520a18 7e1220 a81e28 cc3432 e8584a f88c74'),.8);full=im.copy();full[k]=lq[k]
    for A in(im,full):
        e=(np.abs(np.abs(d)-w)<2.0)&(Y>YT_)&(Y<YB-2);A[e]=(232,242,250);e=(np.abs(np.abs(d)-w-2.6)<1.0)&(Y>YT_)&(Y<YB);A[e]=(16,18,44);e=(np.hypot(d,Y-YB+1)<7);A[e]=(232,242,250);e=(np.abs(np.hypot(d,Y-YB+1)-7.5)<1);A[e]=(16,18,44)
        e=k&(np.abs(d+w*.72)<3.2)&(Y>YT_+16)&(Y<YB-60)&(BB<.75);A[e]=(255,255,255);e=k&(np.abs(d+w*.58)<1)&(Y>YT_+16)&(Y<YB-80)&(BB<.6);A[e]=(240,250,255)
        for v in range(100,601,50):
            y=int(YV(v));L=26 if v in(300,500) else 14 if v%100==0 else 7;x=int(150+float(hw(np.array(y*1.)))-6);A[y:y+2,x-L:x]=(255,250,232);A[y+2,x-L:x]=(16,18,44)
    # sheet over the edge, folded band
    z=6*np.abs(np.sin((X+nz(20,3)*3)/21))**.7+.14*np.sin(X*1.57)*np.sin(Y*1.57)+np.clip((Y-(YT_-26))/10,0,1)*0;yb=YT_-6+5*np.sin(X/23)+2*np.sin(X/9);s=relief(z,SH,.62-.0,.42,-.0018*(Y-40)+.01*nz(1.4,6));q=Y<yb
    for A in(im,full):
        A[q]=s[q];A[(Y>=yb)&(Y<yb+2)]=(12,22,34);e=(Y>=yb+2)&(Y<yb+9)&(BB<.6);A[e]=(A[e]*.5).astype(np.uint8);e=q&(np.abs(Y-yb+9)<1.6);A[e]=(120,116,214)
    return im,full,k&(Y>=yb+2)
def pad():
    """an absorbent pad cut open: tiny mark on top, wide underneath. field f: soaked where f<s"""
    im=ramp(np.clip(.32+.06*nz(24,3)+.14*np.exp(-((X-90)**2+(Y-120)**2)/20000),0,.99),IND,.9);n1=nz(1.2,5);n2=nz(6,6,2);yt=196+5*np.sin(X/37)+4*np.cos((X-150)/60);u=Y-yt
    # top cover, seen slightly from above
    k=(u>-62)&(u<=0);w=np.sin((X-(X-150)*(-u)*.0022)/9.5)*np.sin(u/7.);z=ramp(np.clip(.70+.13*w+.03*n1+.0022*u*1,0,.99),hx('5a6480 8490ac aebace d0dae6 e8eef4 f8fbfd ffffff'),.8);im[k]=z[k];k=(u>-64)&(u<=-62);im[k]=(18,20,48)
    k=(u>0)&(u<=128);fb=.62+.10*np.sin(Y*.9+3.2*n2+X*.10)+.08*nz(1.0,9,5)+.05*n2-.0010*u;z=ramp(np.clip(fb,0,.99),hx('5a5a78 8486a4 acb0c8 d0d4e0 e8eaf0 f8f8fc ffffff'),.8);im[k]=z[k];k=(u>0)&(u<=5);im[k]=ramp(np.clip(.8-.05*u+.04*n1,0,.99),hx('8490ac aebace d0dae6 e8eef4 ffffff'),.6)[k];k=(u>5)&(u<=6.4);im[k]=(70,74,110)
    k=(u>128)&(u<=140);im[k]=ramp(np.clip(.6-.05*(u-128)+.03*n1,0,.99),hx('14304c 1e5070 2c7898 4ca4bc 90d4dc'),.7)[k];k=(np.abs(u-128)<1)|(np.abs(u-141)<1.4);im[k]=(12,16,40)
    k=u>142;z=ramp(np.clip(.22+.05*nz(10,8,4)-.0007*u,0,.99),IND,.9);im[k]=z[k]
    d=X-150;f=np.where(u<=0,np.where(np.hypot(d/19,(u+24)/9)<1,np.hypot(d/19,(u+24)/9)*.30,9.),np.where(u<=128,np.sqrt((d/132)**2+((u-66)/62)**2)+.05*n2,9.));f=np.where((u>0)&(u<=44),np.minimum(f,np.where(np.abs(d)<13+.6*u+3*n2,.30+.003*u,9.)),f);f=np.where(u<-62,9,f)
    red=ramp(np.clip(.60+.16*(fb-.6)*4*.6-.0016*u+.05*n1,0,.99),hx('3a0614 6a0e1c 98182a c02c34 de5048 f4887a'),.8);k=(f<9);red=np.where((BB<.80)[...,None],red,(im*.45+red*.55).astype(np.uint8));return im,red,f.astype(np.float32)
def bag(im,name=None):
    im=im.copy();cx=150;d=X-cx;w=np.where(Y<92,46+(Y-66)*.75,66)-np.clip((Y-228)/40,0,1)**2*40;k=(np.abs(d)<w)&(Y>62)&(Y<268)
    im[(np.abs(d)<w+2.4)&(Y>59.6)&(Y<270.4)]=(12,14,40);u=d/66;v=.56-.26*u+.13*np.cos(u*3.4+1)+.04*nz(10,3,.4);g=ramp(np.clip(v,0,.99),hx('2c5a80 4886a8 78b4cc a8d8e4 d4f0f4 f4fdff ffffff'),.9);im[k]=g[k]
    a=k&(Y<100);im[a]=(im[a]*.55+np.array([210,226,240])*.45).astype(np.uint8);e=k&(np.abs(Y-100)<1.2);im[e]=(255,255,255);e=k&(np.abs(d+52)<3)&(Y>104)&(Y<226)&(BB<.8);im[e]=(255,255,255)
    q=(np.abs(d)<7)&(np.abs(Y-74)<4);im[q]=(12,14,40);k=(np.abs(d)<2.2)&(Y<72);im[k]=(190,200,226);im[(np.abs(d-1.6)<.8)&(Y<72)]=(90,96,140)
    for i in range(8):y=114+i*15;im[y:y+2,200-(12 if i%2 else 7):200]=(20,50,90)
    x0,x1,y0,y1=108,184,130,190;im[y0-2:y1+2,x0-2:x1+2]=(12,14,40);im[y0:y1,x0:x1]=(246,241,226);im[y0:y0+9,x0:x1]=(18,144,138);im[y1-4:y1,x0:x1]=(18,144,138)
    # port, chamber, line
    k=(np.abs(d)<9)&(Y>=268)&(Y<284);im[(np.abs(d)<11)&(Y>=268)&(Y<286)]=(12,14,40);im[k]=ramp(np.clip(.6-.05*d,0,.99),hx('0a3c3a 128070 34bca8 90ecd8'),.7)[k]
    k=(np.abs(d)<19)&(Y>=284)&(Y<372);im[(np.abs(d)<21)&(Y>=282)&(Y<374)]=(12,14,40);g=ramp(np.clip(.36-.012*d+.3*(np.abs(d)>15),0,.99),hx('16204c 26386e 44609a 7c9cc8 c0d8ec ffffff'),.8);im[k]=g[k];q=k&(Y>338);g=ramp(np.clip(.6-.014*d,0,.99),hx('2c5a80 4886a8 78b4cc a8d8e4 d4f0f4 ffffff'),.8);im[q]=g[q];im[(np.abs(d)<19)&(np.abs(Y-338)<1)]=(255,255,255);k=(np.abs(d)<4)&(Y>=374);im[(np.abs(d)<5.4)&(Y>=374)]=(12,14,40);im[k]=(168,210,226);im[k&(d<-1)]=(244,252,255)
    k=(np.abs(d+12)<1.6)&(Y>=290)&(Y<332);im[k]=(255,255,255);return im
def button(p):
    s=S();s.at(rotm(12,-16,0));s.box((0,0,0),(1.2,1.45,.16),.12,1,0);s.ell((0,-.1,.14),(.92,.92,.16),2,1);z=.42-.20*p;s.ell((0,-.1,z),(.68,.68,.36),3,2);o=s.render(230,270,0,0,84,3,.5);im,m=shade(o,{1:(hx('5a6480 8490ac aebace d0dae6 e8eef4 ffffff'),.3,1.0),2:(hx('3c2a04 74540c b48a18 e8bc34 fce07c fff6cc'),.4,1.1),3:(hx('30040c 6a0818 a81224 dc2834 fc5c50 ffa48c ffe8dc'),.8,1.1)},dz=.7,edge=.2,ol=(14,12,34));return rgba(im,m)
if __name__=='__main__':
    O={};O['belly']=belly();w=ward();O['ward']=w;O['p0'],O['p1'],O['pm']=pouch(w);O['pad'],O['padr'],O['padf']=pad();O['bag']=bag(w);O['but']=[button(p) for p in(0,.5,1)]
    pickle.dump(O,open(AD+'props.pkl','wb'));a=O['p0'].copy();k=O['pm']&(Y>YV(500));a[k]=O['p1'][k];b=O['pad'].copy();k=O['padf']<.95;b[k]=O['padr'][k];show([O['belly'],w,a,b,O['bag'],O['but'][0]],'/tmp/pp5.png',k=1.2)
