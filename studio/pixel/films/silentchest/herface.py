"""paints eyes, brows, lips, hives on the ray-traced head using its body coordinates (P)"""
import numpy as np,sys
def vn(P,f,s):
    sys.path.insert(0,'/home/claude/px/mesh');from skin import vn as q;return q(P,f,s)
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
B8=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64.-.5
def R(v,p,di=.8):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*di),0,len(p)-1).astype(int)]
EX=((-.0425,-1),(.0305,1));EY=.7640;EW=.0172
LP=hx('2e0a12 561420 7c2430 a03a42 bc5456 d27470 e8998e f6c0b2 ffe6da');SC=hx('5a4450 8a7078 b8a4a6 d8ccc8 efe8e2 fffdf8');IR=hx('140806 2c140a 4a2410 6c3a18 905426 b47a40')
WH=hx('701c22 a02c34 c4464a de6458 ee8270 f6a08a fcc4ac')
def paint(im,P,sk,o=1.,worry=0.,gaze=(0,0),lip=1.,sw=0.,smile=0.,hive=0.,flush=0.,pale=0.,nz=None,gap=0.,blue=0.):
    """im rgb float copy, P body xyz, sk skin mask of the face"""
    im=im.astype(float);x,y,z=P[...,0],P[...,1],P[...,2];fr=sk&(z>-.045);g=(im@np.array([.3,.59,.11]))/255.
    if pale>0:im[fr]=(im*(1-.45*pale)+(g[...,None]*np.array([236,226,232]))*.45*pale)[fr]
    if flush>0:
        k=fr&(np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]<flush*(.25+.9*np.exp(-(((np.abs(x+.006)-.042)/.022)**2+((y-.728)/.022)**2))));im[k]=im[k]*.72+np.array([214,58,60])*.28
    if hive>0:
        n=nz if nz is not None else vn(P,62,7)+.45*vn(P,130,8);th=1.05-.72*hive;hz=((x+.0075)/.036)**2+((y-.698)/.017)**2>1
        for ex,s in EX:hz&=((x-ex)/.027)**2+((y-EY-.004)/.0185)**2>1
        k=fr&(n>th)&hz;e=fr&~k&(n>th-.24)&hz;im[e]=im[e]*.55+np.array([196,34,44])*.45;w=R(g*.72+.02+.8*np.clip(n-th,0,.35),WH);im[k]=w[k]
    if blue>0:
        k=fr&(((np.abs(x+.0075))/.036)**2+((y-.700)/.024)**2<1)&(np.tile(B8+.5,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]]<.55*blue);im[k]=im[k]*.72+np.array([92,84,150])*.28
    # lips
    mx=-.0075;u=(x-mx)/(.0265+.004*sw+.0065*smile);my=.6985+.0092*smile*np.clip(np.abs(u),0,1.2)**2-.002*worry*np.clip(np.abs(u),0,1.2)**2;v=y-my
    up=(.0072+.0052*sw)*np.clip(1-np.abs(u)**2.2,0,1)**.75*(1-.18*np.exp(-(u/.16)**2));lo=-(.0092+.0058*sw)*np.clip(1-np.abs(u)**2.4,0,1)**.7
    LQ=LP*(1-.62*blue)+hx('160c26 2a1a44 40305e 584878 706490 8a80a8 a8a0c2 c8c4da e4e2ee')*.62*blue
    dp=.0205*gap*np.clip(1-np.abs(u)**2.3,0,1)**.62;v2=np.where(v<0,np.minimum(v+dp,0),v);hole=fr&(np.abs(u)<.97)&(v<=0)&(v>-dp)
    k=fr&(np.abs(u)<1)&(v2<up)&(v2>lo)&~hole;w=R(g*1.02-.02+.05*sw,LQ);im[k]=w[k]
    if gap>.05:
        q=np.clip(-v/(.0205*gap),0,1);w=R(.10+.42*q**2,hx('0a0206 1a040c 300a16 561420 8a2c36 c05a5a'));im[hole]=w[hole];te=hole&(v>-.0042*min(1,gap*2.2))&(np.abs(u)<.74);im[te]=(236,228,214);im[te&(np.abs((x*1000)%6.2-3)<.35)]=(196,180,168);rim=fr&(np.abs(u)<1.0)&((np.abs(v+dp)<.0007)|(np.abs(v)<.0007));im[rim]=(58,10,20)
    ln=(gap<=.05)&fr&(np.abs(u)<1.04)&(np.abs(v)<.0009+.0007*(1-u*u));im[ln]=(58,10,20)
    if sw>.3:
        gl=k&(np.abs(v-lo*.42)<.0011)&(np.abs(u+.25)<.32);im[gl]=(255,232,224);gl=k&(np.abs(v-up*.6)<.0009)&(np.abs(u+.28)<.2);im[gl]=(255,222,212)
    for ex,s in EX:
        u=(x-ex)/EW*s;v=(y-EY)/EW   # u: + is the outer corner
        a=np.clip(1-u*u,0,1);yu=.60*o*a**.62+.05*u-.03;yl=-(.30-.20*smile)*o*a**.8+.05*u-.03;box=fr&(np.abs(u)<1.0)
        q=box&(v<yu)&(v>yl)
        if o>.12:
            s1=R(.82-.30*np.abs(u)**2-.75*np.clip((v-yu+.26)/.26,0,1)+.05,SC);im[q]=s1[q];rr=np.hypot(u-(gaze[0]*s),(v-(.10*o+gaze[1])));i=q&(rr<.40);w=R(.52+.5*np.clip(-(v-.1),-.4,.4)+.25*(rr>.2)*(rr<.32)-.6*np.clip((v-yu+.2)/.2,0,1),IR);im[i]=w[i];im[q&(rr<.43)&(rr>=.385)]=(24,10,10);im[q&(rr<.185)]=(8,4,8);hl=q&(np.hypot((x-ex)/EW-gaze[0]+.13,v-(.24*o+gaze[1]))<.095);im[hl]=(255,255,255)
        lash=fr&(np.abs(u)<1.08)&(v>yu-.035)&(v<yu+.105+.05*np.clip(u,0,1));im[lash]=(24,10,14);wing=fr&(u>.86)&(u<1.22)&(np.abs(v-(.02+.32*(u-.86)))<.05);im[wing]=(24,10,14)
        ll=fr&(np.abs(u)<.98)&(v<yl)&(v>yl-.06);im[ll]=(118,46,40)
        cr=fr&(np.abs(u)<.98)&(np.abs(v-(yu+.24+.05*o))<.035);im[cr]=im[cr]*.62
        # brow
        bu=(x-ex)/EW*s+.10;by=.86+.10*worry*(1-bu)-.30*np.clip(bu,0,2)**2+.18*worry*np.clip(-bu,0,1);th=.13*np.clip(1.25-np.abs(bu)*.75,.25,1);b=fr&(bu>-1.02)&(bu<1.18)&(np.abs(v-by)<th);im[b]=(44,24,26);im[b&(((x*2600).astype(int)+(y*1700).astype(int))%5==0)]=(82,48,42)
    return np.clip(im,0,255).astype(np.uint8)
