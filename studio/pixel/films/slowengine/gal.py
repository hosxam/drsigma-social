"""Nour, nine: child head (MakeHuman, reshaped) with the gentle features of Down syndrome, on the posable body, in football kit"""
from b_room import *
from kit import VT,Image,ImageDraw,txt
import kidm as K, khead as KH, math
K.KA=.46
KH.S_=.126;KH.KC=np.array([0,.684,-.012])
SC=.66
def ks(P):P=dict(dict(sc=SC,sx=.82),**P);P.pop('hs',0);return P
KH.ks=ks
gg=K.g;ss=K.ss
_h0=K.head
def head(cry=0.,lid=0.,turn=0.,nod=0.,roll=0.):
    V=_h0(cry,lid,0,0,0);x0,y0,z0=K.V0.T;ax0=np.abs(x0);s=np.sign(x0);face=ss(z0,.5,1.1)
    # outer corners of the eyes a little higher, small skin fold at the inner corner, flat bridge, round cheeks, small ears
    e=gg(np.hypot(ax0-.31,(y0-7.29)*1.15),.21)*face
    V[:,1]+=e*(ax0-.27)*.30
    f=gg(np.hypot(ax0-.165,(y0-7.27)*1.0),.055)*face;V[:,0]+=s*f*.030;V[:,2]+=f*.035;V[:,1]-=f*.004
    b=gg(x0,.13)*gg(y0-7.22,.17)*face;V[:,2]-=.055*b
    c=gg(ax0-.46,.22)*gg(y0-6.80,.24)*ss(z0,.45,1.);V[:,2]+=.03*c;V[:,0]+=s*.03*c
    er=ss(ax0,.72,.86)*gg(y0-7.2,.5)*gg(z0,.5);cy=7.12;V[:,1]+=er*(cy-V[:,1])*.16;V[:,0]-=er*s*.05
    return V
K.head=head
K.HL['girl']=([0,14,26,40,52,64,78,100,180],[7.86,7.85,7.80,7.66,7.42,7.16,7.10,6.96,6.62])
KITY=hx('3a1c02 6a3604 9c5406 c87408 e8940e fab01e ffc83e ffdc6a ffec9c fff8d2 ffffff');KITN=hx('060a24 0c1238 141e52 1e2c6c 2c3e88 3e54a4 566ebc 748cd0 9aaee2 c4d0f0 eef2fc')
BOOTG=hx('3a0820 660e34 961a4a c42c60 e64a7a f87298 ff9cb6 ffc4d2 ffe2ea ffffff ffffff');SOCK=hx('3a3a5a 5a5c7c 80849e a4a8be c0c6d6 d8dce8 eaeef6 f8fafc ffffff ffffff ffffff')
HRC=hx('08040a 140a0e 241216 3a1c1c 542a24 723e2e 965a40');TIE=hx('083a40 0c5a60 148088 2cacb0 6cd4d0 c0f4ec')
KH.HRC[:]=HRC[:len(KH.HRC)]
RAW['g_sock']=shell(lambda c:(c[:,1]<-.44)&(c[:,1]>-.80),.012,6)
RAW['n_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>-.03)&(c[:,1]<.625-.05*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),lambda v:.015+.016*(1-ss_(v[:,1],.10,.26))*(np.abs(v[:,0])<armb(v[:,1])),8)
_nine=np.zeros((60,60,3),np.uint8);_nine=(lambda I:(ImageDraw.Draw(I).text((30,30),'9',font=VT(48),fill=(255,255,255),anchor='mm'),np.array(I)[...,0]>128)[1])(Image.fromarray(_nine))
def khead(P,cry=0.,lid=0.,jaw=0.,smile=0.,tail=(0.,0.),thin=0.,hairon=True,braid=True,**_):
    """tail = (sideways, back) swing of the ponytail"""
    K.JAW=jaw;K.SMILE=smile;K.WHO='girl';V=K.head(cry,lid);k=(K.V0[:,1]>5.45)&((np.abs(K.V0[:,0])<.55)|(K.V0[:,1]>6.15));f=K.FB[k[K.FB].all(1)];tg=K.TG[f].all(1);o=[]
    W_=KH.toworld(P,V);o.append((trimesh.Trimesh(W_,f[~tg],process=False),K.V0,KH.SKC,'x','k_face'));o.append((trimesh.Trimesh(W_,f[tg],process=False),K.V0,KH.TON,'x','k_tong'))
    for v,ff,dr in K.eyes(0,0,0):o.append((trimesh.Trimesh(KH.toworld(P,v),ff,process=False),dr,KH.EYC,'x','k_eye'))
    if not hairon:return o
    key=(round(cry,2),round(jaw,2),round(smile,2))
    if key not in KH._HC:KH._HC[key]=K.hairmesh(V)
    m=KH._HC[key];h=np.asarray(m.vertices);o.append((trimesh.Trimesh(KH.toworld(P,h),m.faces,process=False),h,HRC,'x','k_hair'))
    if not braid:return o
    # ponytail: high at the back, a chain of soft lumps that lags behind the head
    tx,tz=tail;n=9
    for i in range(n):
        u=i/(n-1);c=np.array([tx*u*u*1.1,7.98+.16*math.sin(u*2.6)-1.65*u**1.5,-.62-.20*math.sin(min(1,u*1.6)*1.57)-tz*u*u+.12*u]);r=np.array([.25*(1-.6*thin),.27,.23*(1-.6*thin)])*(.55+.75*math.sin(.35+2.45*u))
        e=trimesh.creation.icosphere(3);v=e.vertices*r+c;o.append((trimesh.Trimesh(KH.toworld(P,v),e.faces,process=False),v,HRC,'x','k_hair'))
    e=trimesh.creation.icosphere(3);v=e.vertices*np.array([.26,.20,.20])+np.array([0,8.00,-.74]);o.append((trimesh.Trimesh(KH.toworld(P,v),e.faces,process=False),v,TIE,'x','k_tie'));return o
def gal(P,shirt=None,trou=None,boots=None,**f):
    P1=ks(P);return [pose('k_body',P1,KH.SKC,'skin','skin'),pose('h_boot',P1,BOOTG if boots is None else boots,'gloss','boot'),pose('n_shirt',P1,KITY if shirt is None else shirt,'cloth'),pose('h_trou',P1,KITN if trou is None else trou,'cloth')]+khead(P,**f)
def teeth(d):
    """upper milk/adult teeth as a clean white strip at the top of the open mouth"""
    I=d['ins'];nm=np.array(d['names']+['']);
    if I.sum()<14:return d
    I=cv2.morphologyEx(I.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0;im=d['im']
    if I.sum()>200:
        p=np.argwhere(I)[:,::-1].astype(np.int32);hu=np.zeros(I.shape,np.uint8);cv2.fillConvexPoly(hu,cv2.convexHull(p),1);cc,lb=cv2.connectedComponents(((hu>0)&~d['ins']).astype(np.uint8));ym=np.median(p[:,1])
        for j in range(1,cc):
            q=lb==j
            if np.nonzero(q)[0].mean()>ym-2 and q.sum()<.2*I.sum():im[q]=(86,20,32)
    ys,xs=np.nonzero(I);x0,x1=xs.min(),xs.max();w=x1-x0+1;hh=ys.max()-ys.min()+1;L=max(2,int(hh*.30))
    for x in range(x0,x1+1):
        k=np.flatnonzero(I[:,x])
        if len(k)<3:continue
        u=abs((x-(x0+x1)/2)/(w/2));l=int(round(L*(1-.45*u*u)));
        if u>.93:continue
        y=k[0];s=((x-(x0+x1)/2)/(w/9.));e=abs(s-round(s))<.5*9./w and w>40;c=np.array([250,246,238])*(1-.25*u);im[y:y+l,x]=c*(.72 if e else 1);
    return d
def paint(d,cry=0.,lid=0.,jaw=0.,smile=0.,gaze=(0,0),red=.35,band=True,prof=False,**_):
    nm=np.array(d['names']+['']);pn=nm[d['pid']];A=d['A'];ppm=d['ppm']*KH.S_*SC
    K.SMILE=smile;d2=dict(d);d2['ppm']=d['ppm']*(KH.S_*SC)/(.138*.54);KH.S_0=KH.S_;s=KH.S_;KH.S_=.138;d2['hairp']=HRC;KH.paintk(d2,cry,lid,jaw,gaze,red);KH.S_=s;d['im']=d2['im'];d['ins']=d2['ins'];im=d['im']
    if jaw>.12 and ppm>=25:teeth(d)
    x,y,z=A[...,0],A[...,1],A[...,2]
    if jaw>.12 and ppm<25*1.32 and not prof:          # small on screen: a clear open laughing mouth instead of a dark dot
        fc=((pn=='k_face')|(pn=='k_tong'))&(z>.95);V=.07+.44*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];k=fc&(np.hypot(x/.36,(y-6.60)/.26)<1);im[k]=KH.SKC[np.clip((V*9).astype(int),4,8)][k]
        top=6.72+.9*x*x;m1=fc&(np.abs(x)<.30)&(y<top)&(y>top-.30*np.sqrt(np.clip(1-(x/.30)**2,0,1)));im[m1]=(120,26,40);im[m1&(y>top-.105)]=(255,250,240)
    x,y,z=A[...,0],A[...,1],A[...,2];k=(pn=='k_hair')&(np.abs(.5*y-.86*z-3.60)<.075)&(y>7.0)&band;v=.10+.5*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.3*d['ac'];b=np.tile(B8,(im.shape[0]//8+1,im.shape[1]//8+1))[:im.shape[0],:im.shape[1]];im[k]=TIE[np.clip(np.floor(np.clip(v,0,.99)*6+b*.7),0,5).astype(int)][k]
    if lid>=.8:
        h=(pn=='k_face')&(z>.8);ax=np.abs(x);bx=(np.abs(ax-.31)<.21);dn=np.roll(y,-1,0);ln=h&bx&(y>7.26)&(y<7.50)&np.roll(h,-1,0)&(y-dn>.05)&(dn>7.05);ek=(pn=='k_eye');ln|=ek&~np.roll(ek,-1,0)
        if ppm<16:ln|=h&bx&(np.abs(y-7.28)<.5/ppm)
        im[ln]=(52,18,18)
    k=(pn=='k_tie');im[k]=TIE[np.clip(np.floor(np.clip(v,0,.99)*6+b*.7),0,5).astype(int)][k]
    q=pn=='n_shirt';y1=np.clip(((.40-y)/.0050+30-6).astype(int),0,59);x1=np.clip((x/.0050+30).astype(int),0,59);n9=q&(z>0)&_nine[y1,x1];st=q&(((np.abs(x)>armb(y))&(y<.375)&(y>.35))|((np.abs(x)<armb(y))&(y<.012)&(y>-.014)));g=n9|st;im[g]=KITN[np.clip(np.floor(np.clip(v*.62,0,.99)*11+b*.7),0,10).astype(int)][g]
    q=(pn=='h_trou')&(y<-.47);im[q]=SOCK[np.clip(np.floor(np.clip(v*1.05,0,.99)*10+b*.7),0,9).astype(int)][q]
    q=(pn=='h_trou')&(np.abs(y+.505)<.013);im[q]=TIE[np.clip(np.floor(np.clip(v,0,.99)*6+b*.7),0,5).astype(int)][q]
    if ppm>45:   # small fold at the inner corner of each eye
        ax=np.abs(x);q=(pn=='k_face')&(z>.9)&(np.abs(np.hypot(ax-.205,y-7.275)-.062)<max(.009,.45/ppm))&(ax<.185)&(y<7.33)&(y>7.215);im[q]=(im[q]*.66).astype(np.uint8)
    d['im']=im;return d
def shot(parts,cam,f=None,aon=16,amb=(1.06,.98,.94),aol=.25,**k):
    d=render(parts,cam,aon=aon,aol=aol,**k)
    if f is not None:paint(d,**f)
    r=dict(im=np.clip(d['im']*np.array(amb),0,255).astype(np.uint8),m=d['m'],z=d['z'].astype(np.float32),pid=d['pid'].astype(np.int8),names=d['names'],A=d['A'].astype(np.float32),X=d['X'].astype(np.float32),N=d['N'].astype(np.float32),su=d['su']);return r
def headcam(P,ppm,yaw=0,pitch=2,off=(0,0,0)):
    c=KH.toworld(P,np.array([[0,7.15,.5]]*2))[0]+np.array(off);return camera(yaw,pitch,ppm,tuple(c))
IDLE=dict(shL=(2,0,-10),shR=(2,0,10),elL=(-14,0,0),elR=(-14,0,0))
JOY=dict(jaw=.55,smile=.9,lid=-.1,red=.35);SM=dict(jaw=0.,smile=.8,lid=-.2,red=.3)
if __name__=='__main__':
    t=time.time();o=[]
    a=shot(gal(IDLE,**JOY),headcam(IDLE,1050),JOY,aon=6);o.append((a['im'],a['m']));print(time.time()-t)
    a=shot(gal(IDLE,**SM),headcam(IDLE,1050,28),SM,aon=6);o.append((a['im'],a['m']))
    a=shot(gal(IDLE,**SM),camera(-20,5,330,(0,.05,0)),SM,aon=6);o.append((a['im'],a['m']));print(time.time()-t)
    show(o,'ref/g.png'.replace('ref','/home/claude/px/vid/slowengine/ref'),2)
