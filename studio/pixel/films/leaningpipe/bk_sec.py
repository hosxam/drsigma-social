import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/leaningpipe']
from kit import *
from secf import *
from scipy.ndimage import gaussian_filter as gf
Q='/home/claude/px/vid/leaningpipe/'
Y,X=np.mgrid[0:TH,0:TW].astype(float);n1,n2,n4,n12,n40=[noise(TH,TW,s,i+3) for i,s in enumerate((1,2,4,12,40))]
INK=(16,5,22)
MUC=hx('3c1808 6a300c 96501a be7a2e dca24c f2c878 fbe4ae fff6dc');WAL=hx('3a0c26 621a3a 8c3050 b44e66 d47680 ecA29c fac8b8 ffe8dc');SER=hx('4c3a5c 78648a a894b4 d4c6d8 f2eaf2')
BIL=hx('2a0e02 562004 8a3a06 ba5e0a e08a14 f8b830 fedc68 fff2b4');EMP=hx('1a0a1c 32142c 4e2238 6e3444 8c4c54 a86a68 c69084')
PC,pi_,pg=cells(TH,TW,19,15,hx('4a2008 743810 9c5a20 c08038 dca45a eec684 f8e2b0 fff4d6'),(50,20,20),5,warp=n12*4,jit=.45,lw=1.3)
FC,fi_,fg=cells(TH,TW,30,26,hx('0a1444 122260 1c347e 2c4c9c 4468b8 688cd0 98b6e4'),(6,8,36),9,warp=n12*5,jit=.45,lw=1.4)          # fat, night blue
MCe,mi_,mg=cells(TH,TW,9,8,hx('16141c 2a2632 443e4c 625c6a 827c88 a49eaa c8c4cc e8e6ea'),(14,10,18),21,warp=n4*2,jit=.47,lw=.9,nuc=(2.2,2.0,((30,10,34),(70,30,70),(130,80,130)),.75))
LIVt,_,_=cells(TH,TW,13,11,hx('3a0c14 5e1a1e 86302a ac4a3a ca6a50 e29474 f4c0a0'),(40,8,14),14,warp=n12*3,jit=.45,lw=1.1)
r_=np.random.default_rng(3)
def dist(P,R):
    b=np.full(X.shape,1e9);ix=np.zeros(X.shape,int)
    for i in range(len(P)):
        y0,y1=int(max(0,P[i,1]-95)),int(min(TH,P[i,1]+95))
        if y1<=y0:continue
        d=np.hypot(X[y0:y1]-P[i,0],Y[y0:y1]-P[i,1])-R[i];k=d<b[y0:y1];b[y0:y1][k]=d[k];ix[y0:y1][k]=i
    return b,ix
# still pieces -------------------------------------------------
yl=74+26*np.sin(X*.012+1.8)+10*np.sin(X*.05);liver=Y<yl
hx0=36+14*np.sin(Y*.012+.5);DU=X-(hx0+38*np.clip((Y-400)/60,0,1)*0);duoC=np.stack([np.full(60,20.)+16*np.sin(np.linspace(0,3,60)),np.linspace(452,900,60)],1)
DD,DI=dist(duoC,np.full(60,40.))
head=((Y>372+46*np.cos((X-170)*.018)+5*n12)&(Y<790+18*np.sin(X*.03)+4*n12))&(DD>13)
tone=np.clip(.05*n40,-.2,.2)
def shade(im,k,f):im[k]=(im[k]*f).astype(np.uint8)
def hollow(P,R,ix):
    ux=(X-P[ix,0])/np.maximum(R[ix],2);uy=(Y-P[ix,1])/np.maximum(R[ix],2);q=np.clip(ux*ux+uy*uy,0,1);return ux,uy,np.sqrt(1-q)
cyC=bez([(148,168),(112,120),(74,150),(40,190),(-20,176)],60);CD,CI=dist(cyC,np.full(60,8.5))
pdC=bez([(330,640),(262,622),(212,664),(150,668)],70);PD,PI_=dist(pdC,np.linspace(9.,6.,70))
def tubewall(im,d,ix,phase,wt=9.,lin=MUC):
    k=(d<wt+3)&(d>=0);im[k]=INK;k=(d<wt+1.6)&(d>=0);im[k]=ramp(np.clip(.62+.08*n2-.0016*(X-60),0,.99),SER,.6)[k]
    k=(d<wt-.6)&(d>=0);v=.52+.15*np.sin(d*2.4+n4*.7)+.07*np.sin(ix*1.3)+.05*n1-.0013*(X-90);im[k]=ramp(np.clip(v,0,.99),WAL,.7)[k]
    e=2.6+1.1*np.sin(ix*2.1+Y*.25+phase);k=(d<e+.9)&(d>=0);im[k]=(58,24,10);k=(d<e)&(d>=0);im[k]=ramp(np.clip(.74+.10*n1-.0014*(X-90)+.14*np.sin(ix*2.1),0,.99),lin,.6)[k]
def frame(g):
    P,R=pipe(g);d,ix=dist(P,R);im=ramp(np.clip(.0,0,1)+0*X,BIL);im=FC.copy();v=np.clip(1+.10*n40-.0008*(Y-300),.7,1.15)[...,None];im=np.clip(im*v,0,255).astype(np.uint8)
    k=np.roll(liver,12,0)&~liver;shade(im,k,.45);im[liver]=LIVt[liver];k=liver&(Y>yl-4);im[k]=ramp(np.clip(.8-.1*n2-.2*(Y-yl+4)/4,0,.99),SER,.6)[k];k=np.abs(Y-yl)<1.3;im[k]=INK
    # pancreas head : lobules, a paler skin, soft shadow around the pipe
    k=np.roll(np.roll(head,8,0),6,1)&~head;shade(im,k,.5);im[head]=PC[head];e=cv2.dilate(head.astype(np.uint8),np.ones((5,5)))>0;k=e&~head&(DD>10);im[k]=INK;q=head&(cv2.erode(head.astype(np.uint8),np.ones((9,9)))==0);im[q]=ramp(np.clip(.78+.1*n2-.0012*(X-100),0,.99),hx('5a300c 90581e c48a42 e8bc7a fae4b4'),.6)[q]
    # growth
    if g>0:
        rg=growth(g);an=np.arctan2(Y-MY,X-MX);lob=1+.10*np.sin(an*5+1.2)+.07*np.sin(an*9+4)+.04*np.sin(an*17);mx=MX+(1-g)*(-14);m=np.hypot((X-mx)*1.02,(Y-MY)*.92)-rg*lob;m=np.maximum(m,-(d-7.5)*1.0)
        k=(m<5)&(m>=0)&(d>7);im[k]=(im[k]*.55+np.array([60,50,66])*.3).astype(np.uint8);M_=(m<0)&(d>7);sh=np.clip(1.10-.42*((X-mx)*.55+(Y-MY)*.75)/max(rg,8),.5,1.35);im[M_]=np.clip(MCe[M_]*sh[M_][:,None],0,255).astype(np.uint8)
        k=(np.abs(m)<1.3)&(d>7);im[k]=(12,8,16);k=(m<-1.4)&(m>-3.4)&(d>8)&((X-mx)+(Y-MY)<0);im[k]=(206,202,212)
        spk=(m>0)&(m<16*g+3)&(np.abs(np.sin(an*8+.7*np.sin(an*3)))>.93)&(d>9)&head;im[spk]=(74,66,82)           # strands into the gland
    # side pipes
    CR=CD-6*g;tubewall(im,CR,CI,1.,7.);L=CR<0;ux,uy,nz=hollow(cyC,np.full(60,8.5+6*g),CI);im[L]=ramp(np.clip(.25+.5*np.clip(ux*.5+uy*.42+nz*.62,0,1)+.03*n2,0,.99),BIL,.8)[L]
    pr=PD-3*g*(X>230);tubewall(im,pr,PI_,2.,5.,hx('4a2a4a 7a5078 a880a0 d0b0c4 f0dce4 fff4f6'));L=pr<0;im[L]=ramp(np.clip(.55+.04*n2+.02*(Y-640),0,.99),hx('3a2a50 5c4a78 8a78a4 b8aacc e2d8ea'),.8)[L]
    # bowel : folds that ring the tube
    wt=13;k=(DD<wt+2.5)&(DD>=0);im[k]=INK;k=(DD<wt+1)&(DD>=0);im[k]=ramp(np.clip(.58+.15*np.sin(DD*1.7+n4*.6)+.06*n1,0,.99),WAL,.7)[k]
    fo=5+7*np.abs(np.sin(Y*.145+.35*np.sin(X*.2)))**3;k=(DD<0)&(DD>-fo-2);im[k]=(70,16,40);k=(DD<0)&(DD>-fo);im[k]=ramp(np.clip(.60+.10*n1+.22*np.sin(Y*.145*2+.5)-.02*(DD+6),0,.99),hx('5a1430 8a2c48 b84c62 d8747e ee9e9c fcccc0'),.7)[k];k=(DD<=-fo-2);ripp=np.sin(Y*.29+.9*np.sin(X*.09));im[k]=ramp(np.clip(.30+.13*ripp+.05*n2-.003*(X-10),0,.99),EMP,.8)[k]
    # the pipe
    tubewall(im,d,ix,0.);ux,uy,nz=hollow(P,R,ix);L=d<0;v=.20+.60*np.clip(ux*.50+uy*.30+nz*.62,0,1)-.10*np.clip(-ux,0,1)+.035*n2+.04*np.sin(ix*1.9+3*n12);v-=.05*g*(Y<MY);im[L]=ramp(np.clip(v,0,.99),BIL,.8)[L];k=L&(Y>MY+4)&(np.tile(B8+.5,(TH//8+1,TW//8+1))[:TH,:TW]<(g-.35)*1.5*np.clip((Y-MY)/50,0,1));im[k]=ramp(np.clip(v*.95,0,.99),hx('200a12 401a1c 6a3428 96583c bc8258 dcae82 f2d6b0'),.8)[k];im[np.abs(d)<.7]=(44,16,4)
    # mouth of the pipe in the bowel
    k=(np.hypot(X-58,Y-707)<15)&(DD<2)&(d>0);im[k]=ramp(np.clip(.7-.02*(Y-707)-.01*(X-58),0,.99),hx('6a1c38 a03e54 d06a74 f0a09a fdd4c4'),.6)[k]
    return im
if __name__=='__main__':
    if len(sys.argv)>1:o=[frame(float(a)) for a in sys.argv[1:]];cv2.imwrite(Q+'t/sec.png',np.concatenate(o,1)[...,::-1]);sys.exit()
    pickle.dump([frame(i/14) for i in range(15)],open(Q+'a/sec.pkl','wb'));print('ok')
