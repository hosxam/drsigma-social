"""places for the old-scar film"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/oldscar']
from kit import *
from kit import _b
from facepe import paint as fpaint
from scipy.ndimage import gaussian_filter as _g,distance_transform_edt as edt
A_='/home/claude/px/vid/oldscar/a/';X,Y=X_,Y_
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
RT_=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
RIM=RT_(H,W);GRNc=(20,150,138)
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
# ================================================================ inside: the loop and the band
GUT,_,_,MES,BAND,NB=1,2,3,4,5,6
LP_=pk('loop');NL=12
def tab(P):
    T=np.zeros((8,NL,3))
    for i,p in P.items():T[i]=np.stack([np.interp(np.linspace(0,1,NL),np.linspace(0,1,len(p)),p[:,k]) for k in range(3)],1)
    return T
TA=tab({GUT:hx('2a0810 541424 86283a b04450 cc6460 e28676 f0a48c fac4a8 fedcc6 fff0e2 ffffff'),NB:hx('1c0812 3a1022 5c2034 7c3244 984a54 b06664 c68478 daa08e e8bca8 f4d6c4 fff0e4'),MES:hx('5a2814 844420 ac6a30 cc9044 e2b464 f0d088 fae6b0 fff6d8'),BAND:hx('38406a 6a78a4 9caccc c8d4e6 e6ecf4 f8faff ffffff ffffff')})
TD=TA.copy();TD[GUT]=tab({1:hx('0c0612 1c0e22 301a38 46284c 5c3a5e 744e70 8c6684 a6829a c2a2b2 dcc6cc f0e4e4')})[1];TD[MES]=tab({1:hx('2c1a1c 4a2c2c 6a443c 8c6450 aa8668 c4a688 dcc8ac f0e6d0')})[1]
def _cav():
    im=bgd('04101a 081c2a 0e2c3c 163e50 225466',5,(110,250,170)).astype(np.uint8);B=pk('body');d=B['gut'][3];m=d['m'];ys,xs=np.nonzero(m);a=d['im'][ys.min():ys.max()+1,xs.min():xs.max()+1];k=m[ys.min():ys.max()+1,xs.min():xs.max()+1];s=2.15;a=cv2.resize(a,None,fx=s,fy=s,interpolation=0);k=cv2.resize(k.astype(np.uint8),None,fx=s,fy=s,interpolation=0)>0
    h,w=k.shape;g=(a@np.array([.3,.59,.11]))/255.;c=ramp(np.clip(g*.9,0,.99),hx('040c16 081a28 10293a 1a3a4c 28505e 3a6672'),.8)
    for ox,oy in((-30,130),(70,-120)):
        x0,y0=max(0,ox),max(0,oy);x1,y1=min(W,ox+w),min(H,oy+h);q=k[y0-oy:y1-oy,x0-ox:x1-ox];r=im[y0:y1,x0:x1];r[q]=c[y0-oy:y1-oy,x0-ox:x1-ox][q]
    return im
CAV=_cav()
def _wall():
    """the belly wall in section down the left edge: skin outside, then fat, muscle, the smooth inner sheet"""
    w=46;xx=np.arange(w)[None]+0*Y[:,:w];yy=Y[:,:w];ed=36+2.2*np.sin(yy/27.)+1.2*np.sin(yy/9.);n=noise(H,W,2,3)[:,:w];d=ed-xx;im=np.zeros((H,w,3),np.uint8);m=d>0
    fat=cells(H,W,11,9,hx('8a5410 c08a24 e6b840 f8dc78 fff2b4'),(96,52,14),5,jit=.45)[0].astype(np.uint8)[:,:w];mu=ramp(np.clip(.44+.26*np.sin(d*1.15+1.4*np.sin(yy*.05))+.07*n,0,.99),hx('2c0612 5e1620 9c2c32 cc4c48 ee8068 ffc0a0'),.7)
    im[m]=fat[m];k=(d>4)&(d<20);im[k]=mu[k];k=(d>0)&(d<=4);im[k]=ramp(np.clip(.9-.1*d+.05*n,0,.99),hx('a05a64 d89a98 f6cfc4 fff0e6'),.6)[k];im[np.abs(d-4)<.7]=(70,14,26);im[np.abs(d-20)<.7]=(250,226,204);e=(d<=0)&(d>-1.6);im[e]=(14,4,12);return im,m|e
WL,WLM=_wall()
def _tree():
    """(u across, v along) lines on the mesentery: artery / vein, width, below the band"""
    T=[];r=np.random.default_rng(3)
    def add(P,w,kind,vb):T.append((np.array(P,float),w,kind,vb))
    v=np.linspace(0,.86,40);add([(.44+.05*math.sin(a*8),a) for a in v],2.6,0,0);add([(.57+.05*math.sin(a*8+.4),a) for a in v],3.6,1,0)
    for i,a in enumerate(np.arange(.06,.92,.075)):
        for s in(-1,1):
            u0=.44 if s<0 else .46;u1=.03 if s<0 else .97;b=a+.02*(i%2);
            for kind,o in((0,0.),(1,.022)):
                us=np.linspace(u0 if kind==0 else .57,u1,14);q=np.abs(us-us[0])/abs(us[-1]-us[0]);P=[(x,min(.99,b+o+.075*z**.7+.008*math.sin(z*9+i))) for x,z in zip(us,q)];add(P,1.3+.5*kind,kind,b)
                j=8;ux=us[j];add([(ux+(u1-ux)*z,min(.99,P[j][1]-.045*z**1.2)) for z in np.linspace(0,1,8)],1.,kind,b)
    return T
TREE=_tree()
def mpix(M,P):
    h,w=M.shape[:2];v=np.clip(P[:,1]*(h-1),0,h-1.001);u=np.clip(P[:,0]*(w-1),0,w-1.001);i=v.astype(int);j=u.astype(int);a=(v-i)[:,None];b=(u-j)[:,None];return M[i,j]*(1-a)*(1-b)+M[i+1,j]*a*(1-b)+M[i,j+1]*(1-a)*b+M[i+1,j+1]*a*b
_n5=noise(H,W,7,19)
YBD=262.
def loopim(d,t,dusk=0.,vein=0.,art=1.,glow=0.,wob=1.,bg=None,wave=0.,tw=0.):
    """dusk 0..1 colour of the trapped loop ; vein 0..1 outflow stops ; art 1..0 inflow ; glow lights the band ; tw twang amplitude"""
    im=(CAV if bg is None else bg).copy();pid,v=d['pid'],d['v']/255.;m=pid>0;s=np.roll(np.roll(m,9,0),7,1)&~m;s[:9]=False;im[s]=(im[s]*.5).astype(np.uint8)
    l=np.clip(np.floor(np.minimum(v,.999)*NL+(RIM-.5)*.8),0,NL-1).astype(int);a=TA[pid,l]
    if dusk>0:
        fld=np.clip(1-np.abs(Y-YBD)/190.,0,1)*.45+.55*np.clip((_n5+2)/4,0,1);k=(((pid==GUT)&(d['y']>YBD+2))|((pid==MES)&(Y>YBD)))
        w=np.clip((dusk*1.55-fld+(RIM-.5)*.12)*3.5,0,1)*k*.94;a=a*(1-w[...,None])+TD[pid,l]*w[...,None]
    im[m]=a[m].astype(np.uint8);vz=d['vz'];tr=(d['y']>YBD) if dusk or vein else np.zeros((H,W),bool);im[vz==1]=(206,44,56);im[vz==2]=(86,92,176)
    if vein>0 or dusk>0:q=(vz==2)&tr;im[q]=np.array([86,92,176])*(1-vein)+np.array([34,16,60])*vein;q=(vz==1)&tr;im[q]=np.array([206,44,56])*art+np.array([96,52,84])*(1-art)
    ov=np.zeros((H,W,3),np.uint8);M=d['M']
    for ps in(0,1):
        for P,w,kind,vb in TREE:
            Q=mpix(M,P);low=Q[:,1]>YBD-6;ww=w*(1+(.75*vein if kind else -.4*(1-art)) if low[-1] or low[0] else 1)
            parts=[(Q,False)] if not low.any() else [(Q[~low],False),(Q[low],True)]
            for q,lw in parts:
                if len(q)<2:continue
                z=q.round().astype(np.int32);k=vein if lw else 0.;k2=(1-art) if lw else 0.
                c=(12,6,16) if ps==0 else tuple(int(x) for x in (np.array((84,104,204))*(1-k)+np.array((52,22,84))*k if kind else np.array((226,48,52))*(1-k2)+np.array((112,60,84))*k2));cv2.polylines(ov,[z],False,c,max(1,int(round((ww if lw else w)+(1.6 if ps==0 else 0)))))
        if ps==0:pass
    for P,w,kind,vb in TREE:                               # blood on the move: out along the red, back along the blue
        Q=mpix(M,P)
        for j in range(4 if w>2 else 1):
            u=(t*.55+j/4+vb*2.3)%1;u=u if kind==0 else 1-u;x,y=Q[int(u*(len(Q)-1))];z=y>YBD-6
            if z and ((kind and vein>.35) or (not kind and art<.4)):continue
            cv2.circle(ov,(int(x),int(y)),1,(255,226,200) if kind==0 else (190,206,255),-1)
    k=(pid==MES)&(ov.sum(2)>0);im[k]=ov[k];im[d['e']]=(20,4,12);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(20,4,12)
    b=pid==BAND
    if glow>0:
        q=cv2.dilate(b.astype(np.uint8),np.ones((9,9)))>0;h=q&~b&(RIM<glow*.55);im[h]=np.clip(im[h].astype(int)+[90,100,120],0,255).astype(np.uint8)
    if tw:                                                   # the string rings
        o=(tw*np.sin(np.pi*np.clip((X[0]-22)/264,0,1))*math.sin(t*70)).round().astype(int);bb=np.zeros((H,W),bool);j=im.copy();src=TA[BAND,l].astype(np.uint8)
        for x in range(20,290):
            if o[x]:
                c=b[:,x]|(d['e'][:,x]&(np.abs(Y[:,x]-YBD)<26)&False);yy=np.flatnonzero(c)
                if len(yy):f0,f1=max(0,yy[0]-3),yy[-1]+4;im[f0:f1,x]=j[np.arange(f0,f1)+(f1-f0)+1,x];y2=np.clip(yy+o[x],0,H-1);im[y2,x]=src[yy,x];im[np.clip(y2[-1]+1,0,H-1),x]=(20,4,12);im[np.clip(y2[0]-1,0,H-1),x]=(20,4,12)
    if wob:
        a_=1.5*wob;w_=np.clip(np.abs(Y-YBD)/60.,0,1);g=(X+a_*w_*np.sin(Y*.06+t*2.1)).astype(np.float32);h=(Y+a_*.8*w_*np.sin(X*.05-t*1.7)).astype(np.float32);im=cv2.remap(im,g,h,0,borderMode=cv2.BORDER_REPLICATE)
    r=im[:,:46];r[WLM]=WL[WLM];q=b[:,:46]&(X[:,:46]>14);r[q]=TA[BAND,l][:,:46][q];return im
seqf=lambda n,k:LP_[n][int(round(cl(k)*(len(LP_[n])-1)))]
# ================================================================ the patch of skin in its window of cloth
def height():
    r=np.random.default_rng(2);dx=np.abs(X-150-3*np.sin(Y/60.))-50;dy=np.abs(Y-236)-152;d=np.hypot(np.maximum(dx,0),np.maximum(dy,0))+np.minimum(np.maximum(dx,dy),0)-0;d=d-14+2.0*np.sin(Y/19.)*(np.abs(dy)<200)+1.3*np.sin(X/13.+Y/31.)
    cloth=d>0;h=np.where(cloth,16*(1-np.exp(-d/7.))+5*np.exp(-((d-9)/6.)**2),0.);fo=7*np.sin((X*.8+Y*.35)/23.+2.1*noise(H,W,46,3))+3.2*np.sin((X*.3-Y)/19.+1.6*noise(H,W,38,7));h+=np.where(cloth,fo*np.clip(d/40.,0,1),0);sk=-((X-150)**2/900.+(Y-236)**2/9000.);h+=np.where(cloth,0,sk);return h,cloth,d
_HT,CLOTH,_DW=height()
SCX=lambda y:150+3.4*np.sin(y/33.)+1.6*np.sin(y/12.+1)
def shade(h,pal,am=.42,k=.55,tex=0.,gloss=0.):
    gy,gx=np.gradient(_g(h,.6));n=1/np.sqrt(1+gx**2+gy**2);l=np.clip((-gx*-.48*-1+ -gy*-.60*-1)*1.0+.64,-1,2)*n if 0 else np.clip((gx*.48+gy*.60+.64)*n,0,1.4);return ramp(np.clip(am*.5+k*l+tex+gloss*np.clip(l-.93,0,1)*6,0,.99),pal,.8)
def patch(state):
    """0 fresh, neatly closed ; 1 pink, healing ; 2 twenty years on"""
    n=noise(H,W,2,5);n9=noise(H,W,14,6);h=_HT.copy();in_=(np.abs(Y-236)<128);ds=np.abs(X-SCX(Y));w=[1.6,4.2,3.6][state]+.7*np.sin(Y/7.)*(state>0);z=np.clip(1-np.abs(Y-236)/128.,0,1)**.25
    h=h+np.where(CLOTH|~in_,0,[1.0,2.6,1.7][state]*np.exp(-(ds/(w+1.2))**2)*z);im=np.zeros((H,W,3),np.uint8)
    cl_=shade(h,hx('1e1a3e 302a5c 463e7c 5e569a 7a72b4 9890ca b8b2de d6d2ee f2f0fc'),.30,.62,.022*n+.03*(((X.astype(int)+Y.astype(int))%4)==0)-.03*np.exp(-(_DW/3.)**2));sk=shade(h,hx('5e2c20 86442e a8623f c48258 daa274 ecc094 f8dab6 fff0da'),.36,.66,.020*n+.035*n9)
    im[CLOTH]=cl_[CLOTH];s=~CLOTH;im[s]=sk[s];gy_,gx_=np.gradient(_g(_DW,2));sh=s&(_DW>-14);q=np.clip(1+_DW/14.,0,1)*np.clip(-gx_*.55-gy_*.75+.12,0,1);im[sh]=(im[sh]*(1-.62*q[sh][:,None])).astype(np.uint8);im[np.abs(_DW)<1.0]=(24,14,40);hem=CLOTH&(np.abs(_DW-9)<.9)&((Y.astype(int)+X.astype(int))%6<4);im[hem]=(232,228,246)
    k=s&in_&(ds<w*z)
    pal=[hx('5a1a20 7a2a2c 963c38'),hx('a03a40 c85c58 e4847a f4aca0'),hx('b87e6a daaa94 f2d2be fff0e4 fffaf4')][state];v=.55-.45*(X-SCX(Y))/np.maximum(w,1)+.10*n+.12*np.sin(Y/3.1);im[k]=ramp(np.clip(v,0,.99),pal,.7)[k];e=s&in_&(ds>=w*z)&(ds<w*z+1.2)&(X>SCX(Y));im[e]=(im[e]*.72).astype(np.uint8)
    for i,y in enumerate(np.arange(118,358,17)):            # stitches, later only their dots
        for sd in(-1,1):
            x=SCX(y)+sd*9;kk=np.hypot(X-x,Y-y)<(1.9 if state==2 else 1.6);im[kk&s]=(236,200,176) if state==2 else (170,70,66) if state else (24,40,110)
            if state==2:im[(np.hypot(X-x-1,Y-y-1)<1.9)&~kk&s]=(170,104,78)
        if state==0:
            x0,x1=SCX(y)-9,SCX(y)+9;cv2.line(im,(int(x0),y+1),(int(x1),y+1),(70,34,40),3);cv2.line(im,(int(x0),y),(int(x1),y),(46,80,190),2);cv2.line(im,(int(x0)+2,y-1),(int(x1)-3,y-1),(150,184,250),1)
    return im
SKN=[patch(i) for i in range(3)];HN=pk('hands')
def hand(im,i,x,y,rot=0.,sc=1.,kind='point',tip=(127,43),sh=(9,8)):
    """sprite pasted so that its fingertip lands on x,y"""
    d=HN[kind][i];a,m=d['im'],d['m'];h,w=m.shape;A=cv2.getRotationMatrix2D(tip,rot,sc);A[0,2]+=x-tip[0];A[1,2]+=y-tip[1];s=(im.shape[1],im.shape[0]);aa=cv2.warpAffine(a,A,s,flags=0,borderMode=cv2.BORDER_REPLICATE);mm=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0
    ys=np.flatnonzero(mm[-1] if 0 else mm.any(1));q=np.roll(np.roll(mm,sh[0],0),sh[1],1)&~mm;q[:sh[0]]=False;q[:,:sh[1]]=False;im[q]=(im[q]*.55).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(22,8,16);im[mm]=aa[mm];return mm
def strip(t,yf=None,st=2,glass=0.,L=None,mix=0.):
    """skin window; yf = finger height on the scar; glass 0..1 shows what lies behind"""
    im=SKN[st].copy()
    if mix>0 and st<2:k=RIM<mix;im[k]=SKN[st+1][k]
    if glass>0 and L is not None:
        A=np.float32([[.62,0,150-150*.62],[0,.62,236-262*.62]]);J=cv2.warpAffine(L,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);k=(~CLOTH)&(_DW<-3)&(RIM<glass*1.02);im[k]=np.clip(J[k]*.94+np.array([4,10,16]),0,255).astype(np.uint8);k=(~CLOTH)&(np.abs(_DW+4)<1.2)&(RIM<glass);im[k]=(140,226,240);s=(np.abs(X-SCX(Y))<1.5)&(np.abs(Y-236)<128)&(~CLOTH)&(np.sin(Y*.8)>-.2);im[s]=(255,240,222)
    if yf is not None:hand(im,1,float(SCX(yf))+2,yf+3,-14+1.2*math.sin(t*1.7),1.12)
    return im
# ================================================================ down through the wall: a tall picture
DH=860;_XD,_YD=np.meshgrid(np.arange(W,dtype=float),np.arange(DH,dtype=float));RD=RT_(DH,W)
def _dive():
    im=np.zeros((DH,W,3),np.uint8);n=noise(DH,W,2,3);n9=noise(DH,W,12,4);w1=3*np.sin(_XD/38.)+1.5*np.sin(_XD/15.+1);Yw=_YD-w1
    im[:]=ramp(np.clip(.4+.1*n9+.25*np.exp(-((_XD-110)**2+(_YD-40)**2)/9000),0,.99),hx('1e1a3e 302a5c 463e7c 5e569a 7a72b4'),.9)
    k=(Yw>78)&(Yw<104);im[k]=ramp(np.clip(.86-.018*(Yw-78)+.05*n+.03*n9,0,.99),hx('86442e b06a48 d29468 ecc094 fbe2c4 fff4e4'),.7)[k];im[np.abs(Yw-78)<1.3]=(40,14,20)
    fat=cells(DH,W,19,16,hx('8a5410 c08a24 e6b840 f8dc78 fff2b4'),(96,52,14),5,jit=.45)[0].astype(np.uint8);k=(Yw>=104)&(Yw<206);im[k]=fat[k];im[np.abs(Yw-104)<1.2]=(110,40,30)
    k=(Yw>=206)&(Yw<216);im[k]=ramp(np.clip(.72+.16*np.sin(_XD*.9+Yw*.6)+.08*n,0,.99),hx('8a8aa0 b4b6c8 d8dce6 f4f6fa ffffff'),.7)[k];mu=ramp(np.clip(.46+.26*np.sin(Yw*.62+1.8*np.sin(_XD*.045)+n9)+.07*n,0,.99),hx('2c0612 5e1620 9c2c32 cc4c48 ee8068 ffc0a0'),.7);k=(Yw>=216)&(Yw<282);im[k]=mu[k];im[np.abs(Yw-206)<1]=(60,24,40);im[np.abs(Yw-216)<1]=(60,14,26)
    k=(Yw>=282)&(Yw<294);im[k]=ramp(np.clip(1.0-.05*(Yw-282)+.05*n,0,.99),hx('a05a64 d89a98 f6cfc4 fff0e6'),.6)[k];im[np.abs(Yw-282)<1]=(70,14,26);im[np.abs(Yw-294)<1.3]=(16,4,14)
    # the old scar runs through every layer
    c=150+4*np.sin(_YD/21.)+2*np.sin(_YD/8.);wd=5.5+1.8*np.sin(_YD/13.)+np.clip((Yw-262)/32.,0,1)*8;d=np.abs(_XD-c);k=(Yw>78)&(Yw<294)&(d<wd);im[k]=ramp(np.clip(.80-.30*(_XD-c)/wd+.16*np.sin(_YD*.55+3*np.sin(_XD*.4))+.06*n,0,.99),hx('7a6478 a894a4 d0c0c8 ece2e4 fffaf6'),.7)[k];k=(Yw>78)&(Yw<294)&(d>=wd)&(d<wd+1.3);im[k]=(84,40,50)
    q=Yw>=295;cv=np.concatenate([CAV,CAV[::-1]],0)[:DH-280];b=np.zeros_like(im);b[280:]=cv[:DH-280];im[q]=b[q];sh=q&(Yw<310);im[sh]=(im[sh]*.6).astype(np.uint8);return im
DIVE=_dive()
def _lowgut():
    B=pk('body')['gut'][0];m=B['m'];ys,xs=np.nonzero(m);a=B['im'][ys.min():ys.max()+1,xs.min():xs.max()+1];k=m[ys.min():ys.max()+1,xs.min():xs.max()+1];return a,k
# a hanging mass of real loops, ray traced big for this picture
BIG=pk('big') if os.path.exists(A_+'big.pkl') else None
def dive(t,g=0.,taut=0.):
    """g 0..1 strands grow into a band ; taut pulls it straight"""
    im=DIVE.copy()
    if BIG is not None:
        a,m=BIG['im'],BIG['m'];dy=int(round(3*math.sin(t*1.3)));y0=520+dy;h=min(m.shape[0],DH-y0);q=m[:h];r=im[y0:y0+h];s=np.roll(q,7,0)&~q;s[:7]=False;r[s]=(r[s]*.5).astype(np.uint8);r[q]=a[:h][q]
    if g>0:
        A=np.array([152.,296.]);B=np.array([176.,564.+3*math.sin(t*1.3)]);n=60;u=np.linspace(0,1,n)
        for j in range(9):
            r=np.random.default_rng(40+j);gj=cl(g*1.7-j*.075);
            if gj<=0:continue
            k=max(2,int(n*ss(gj,0,1)));sp=(1-taut);x=A[0]+(j-4)*5.5*np.exp(-u*9)+(B[0]-A[0])*u+(j-4)*6.0*np.exp(-(1-u)*8)+sp*(r.uniform(-1,1)*34*np.sin(u*np.pi)+9*np.sin(u*r.uniform(6,11)+j+t*1.5))+2.4*np.sin(u*17+j*2.1);y=A[1]+(B[1]-A[1])*u;P=[np.stack([x,y],1)[:k].round().astype(np.int32)]
            for w,c in((5+int(2*taut),(26,22,48)),(3+int(taut),(168,180,212)),(2,(232,238,250)),(1,(255,255,255))):cv2.polylines(im,[P[0]-(np.array([1,0]) if w==1 else 0)],False,c,w)
    return im
# ================================================================ the pipe cut open: above and below the band
def _n(s,k):return noise(H,W,s,k)
_n2,_n3,_n9b=_n(2,31),_n(4,32),_n(13,33);YP=286.;CXP=150.
SEBG=CAV.copy()
WALLP=dict(mu=hx('5a1026 962440 cc4a5e ee8088 fcb8b0 ffe4d8'),sb=hx('a86a64 dca49a f6d0c2 fff0e4'),ms=hx('3a0814 70182a a83440 d45a58 f08e7c ffc6ac'),se=hx('8a2c3c c45c62 ec9c94 ffd6c8 fff6ee'))
FPAL=(hx('3a2408 6a4a14 a07a28 d0a844 f0d888'),hx('3e1408 74301a a85630 d68850 f6c08c'),hx('16300c 2e5418 527e2a 86aa48 c4d88a'))
def _food():
    o=[]
    for i in range(36):
        im=np.zeros((H,W,3),np.uint8);im[:]=(1,2,3);_b(im,150,150,3.6+(i%6)*.9,FPAL[i%3],(30,14,6));m=(im!=(1,2,3)).any(-1);ys,xs=np.nonzero(m);s_=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));o.append((im[s_].copy(),m[s_].copy()))
    return o
FOOD=_food()
def stamp(im,s,x,y):
    a,m=s;h,w=m.shape;x0,y0=int(x)-w//2,int(y)-h//2
    if x0<0 or y0<0 or x0+w>im.shape[1] or y0+h>im.shape[0]:return
    r=im[y0:y0+h,x0:x0+w];r[m]=a[m]
def pipe(t,sw=0.,fill=0.,sq=(),pin=1.,push=0.,emp=None):
    """long cut through the bowel. sw swelling above + collapse below ; fill fluid level 0..1 ; sq = [(y, depth)] squeezing rings above the band"""
    yy=np.arange(H,dtype=float);up=1/(1+np.exp((yy-YP)/9.));e=sw if emp is None else emp;R=up*lp(46,86,sw)+(1-up)*lp(46,13,e);R=R*(1-(1-.0)*0);g=np.exp(-((yy-YP)/lp(13,17,sw))**2)*pin;R=R*(1-g)+5.*g
    for y0,k in sq:R=R*(1-k*np.exp(-((yy-y0)/24.)**2))
    R=R+1.6*np.sin(yy/11.)*up*(R>12)+1.*np.sin(yy/5.+1)*(1-up);cx=CXP+5*np.sin(yy/80.+.5)+1.2*np.sin(t*1.5+yy/60.);TH=np.where(yy<YP,lp(17,12,sw),lp(17,15,e));R=np.maximum(R,3.2)
    dx=X-cx[:,None];a=np.abs(dx);q=(a-R[:,None])/TH[:,None];im=SEBG.copy();o=(q<1)
    s=np.roll(np.roll(o,9,0),8,1)&~o;im[s]=(im[s]*.5).astype(np.uint8)
    # back wall with its round folds
    lum=q<0;z=np.clip(1-(dx/R[:,None])**2,0,1)**.5;per=lp(17,24,sw);ph=((Y-9*z)/per)%1;fo=np.exp(-((ph-.5)/.16)**2);v=.20+.34*z+.24*fo*z-.16*(ph>.62)*(ph<.80)+.03*_n2+.03*_n9b-.10*(dx>0)*(1-z);im[lum]=ramp(np.clip(v,0,.99),hx('2a0616 541028 86203e b43c54 da6670 f29a94 ffd0c2'),.8)[lum]
    if fill>0:                                               # gas on top, fluid below, food in it
        yl=lp(YP-12,96,fill)+2.2*np.sin(X/13.+t*3)+1.2*np.sin(X/6.-t*4.4);f=lum&(Y>yl)&(Y<YP-4);im[f]=(im[f]*.42+ramp(np.clip(.42+.10*np.sin(Y/13.+X/17.+t)+.05*_n3-.0012*(Y-yl),0,.99),hx('4a4a10 6e6c1a 98922a c0b444 e2d676 f8f2b4'),.9)[f]*.60).astype(np.uint8);k=f&(Y<yl+2.6);im[k]=(255,252,214)
        r=np.random.default_rng(6);n=int(34*fill)+4
        for i in range(n):
            x0=r.uniform(-.82,.82);d_=r.uniform(0,1)**.7;y=YP-20-d_*(YP-30-lp(YP-12,96,fill))+4*math.sin(t*1.6+i);j=int(cl(y,0,H-1));x=cx[j]+x0*max(0,(R[j]-9))+3*math.sin(t*1.1+i*2)
            if R[j]>14 and y>lp(YP-12,96,fill)+7:stamp(im,FOOD[i%36],x,y)
        for i in range(16):
            u=(t*r.uniform(.25,.5)+r.uniform())%1;y=YP-18-u*(YP-22-lp(YP-12,96,fill));j=int(cl(y,0,H-1));x=cx[j]+r.uniform(-.8,.8)*R[j]
            if y>lp(YP-12,96,fill)+4:cv2.circle(im,(int(x),int(y)),1+i%3,(248,246,196),1)
    w=(q>=0)&(q<1);n=.05*_n2
    k=w&(q<.34);vil=np.abs(np.sin(Y*.55+.8*np.sin(Y*.13)));im[k]=ramp(np.clip(.44+.40*vil-.35*q+n,0,.99),WALLP['mu'],.7)[k];k=w&(q>=.34)&(q<.50);im[k]=ramp(np.clip(.62+.10*_n3+n,0,.99),WALLP['sb'],.7)[k];k=w&(q>=.50)&(q<.70);im[k]=ramp(np.clip(.50+.26*np.abs(np.sin(Y*.8))+n,0,.99),WALLP['ms'],.7)[k];k=w&(q>=.70)&(q<.88);im[k]=ramp(np.clip(.44+.26*np.sin(q*38+np.sin(Y*.1))+n,0,.99),WALLP['ms'],.7)[k];k=w&(q>=.88);im[k]=ramp(np.clip(.70-.30*np.sign(dx)+n,0,.99),WALLP['se'],.6)[k]
    for b in(0.,.34,.50,.70,.88):e=np.abs(a-R[:,None]-b*TH[:,None])<.55;im[e&(q<1)]=(52,10,24)
    e=(q>=1)&(a<R[:,None]+TH[:,None]+1.6);im[e]=(18,3,10)
    if len(sq):                                              # clenching muscle lights up
        for y0,k_ in sq:
            if k_>.12:
                k=w&(q>.5)&(q<.88)&(np.abs(Y-y0)<20)&(RIM<k_*1.6);im[k]=np.clip(im[k].astype(int)+[56,40,24],0,255).astype(np.uint8)
    # the band goes round it
    if pin>0:
        yb=YP+push*5;xs=np.arange(W);B=[]
        for j in range(3):B.append(np.stack([xs,yb+(xs-150)*.05+3.6*np.sin(xs/16.+j*2.09)+2.*np.sin(np.pi*xs/300)*push],1))
        for w_,c in((9,(16,12,32)),(6,(150,162,198)),(4,(222,230,246))):
            for P in B:cv2.polylines(im,[P.round().astype(np.int32)],False,c,w_)
        for P in B:cv2.polylines(im,[(P-[0,1]).round().astype(np.int32)],False,(255,255,255),1);cv2.polylines(im,[(P+[0,2]).round().astype(np.int32)],False,(120,130,170),1)
        r=im[:,:46];r[WLM]=WL[WLM]
    return im
# ================================================================ the pain line
def pain(v,t,fn,y0=28,t0=-9,t1=1e9,span=4.6,name='PAIN'):
    if t<t0 or t>t1:return
    y=int(lp(-50,y0,ss(t,t0,t0+.16)));x0,x1,h=14,256,46
    if y<2:return
    hot=fn(t)>.92;v[y+3:y+h+3,x0+3:x1+3]=(6,6,10);v[y-2:y+h+2,x0-2:x1+2]=(236,226,206);v[y:y+h,x0:x1]=(14,20,34);v[y+8:y+h:10,x0:x1]=(26,38,58);v[y:y+h,x0+62:x1:12]=(26,38,58);n=x1-x0-64;P=np.array([(x0+58+i,int(y+h-6-fn(t-(1-i/n)*span)*(h-14))) for i in range(n)],np.int32)
    cv2.fillPoly(v,[np.r_[P,[[x0+58+n-1,y+h-2],[x0+58,y+h-2]]].astype(np.int32)],(104,30,48));cv2.polylines(v,[P],False,(255,120,96),2);cv2.circle(v,tuple(int(q) for q in P[-1]),3,(255,240,214),-1);v[y:y+h,x0:x0+54]=(214,56,66);txt(v,(x0+27,y+h//2+1),name,VT(32),(255,244,236),'mm')
# ================================================================ her
LD=pk('lady') if os.path.exists(A_+'lady.pkl') else None
def _sky(o):
    m=o['sky'];im=ramp(np.clip(.30+.0010*(Y-60)+.05*noise(H,W,22,4),0,.99),hx('070a20 0c1230 141c46 20285c 303a74'),.9).astype(np.uint8);r=np.random.default_rng(5)
    for i in range(46):x,y=int(r.integers(2,W-3)),int(r.integers(2,240));im[y,x]=(220,226,255) if i%3 else (255,240,200)
    return im,m
_sk={}
def room(o,t,lamp=1.,red=0.):
    k=id(o)
    if k not in _sk:
        s,m=_sky(o);a=np.clip(o['n'].astype(float)+o['m']*.75+o['l']*.95,0,255).astype(np.uint8);a[m]=s[m];_sk[k]=a
    im=_sk[k].copy()
    if red>0:im=np.clip(im*np.array([1.,1-.18*red,1-.14*red]),0,255).astype(np.uint8)
    return im
def ouch(v,x,y,t,n=7,col=(255,226,150)):
    q=(t*1.7)%1
    for i in range(n):
        a=-2.7+i*2.3/(n-1);r0=24+22*q+(i%2)*5;r1=r0+15*(1-q)+6
        for th,cc in((5,(30,8,20)),(2,col if i%2 else (255,120,110))):cv2.line(v,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))),cc,th)
FC=pk('face')
FBG=bgd('140a16 241224 381c34 4e2a46 66385a',4,(90,150,160)).astype(np.uint8);FBH=bgd('0a1c2c 12303e 1c4652 2c6068 468084',4,(200,120,170)).astype(np.uint8);FBD=bgd('3a2a1c 664a2c 946c3c c0944e e4c070',4,(80,120,190)).astype(np.uint8)
def face(t,eye=1.,worry=0.,smile=0.,gaze=(0,0),pale=0.,op=0,bg=None,tube=0.,flow=0.,dy=0,sweat=0.):
    d=FC[op];im=(FBG if bg is None else bg).copy();b=(t%3.1)<.12;a=fpaint(d['im'],d['P'],d['face'],.05 if b else eye,worry,gaze,1.,0.,smile,0.,0.,pale);x,y=d['P'][...,0],d['P'][...,1];sk=d['face']&(d['P'][...,2]>-.045)
    if op:
        q=.5;mx,my=-.0075,.6985;u=(x-mx)/.0262;bot=my-.0004-.0182*q*np.clip(1-np.abs(u)**2.3,0,1)**.65;z=sk&(np.abs(u)<.97)&(y<my-.0002)&(y>bot);a[z]=(40,6,16);a[z&(y>my-.0036)&(np.abs(u)<.72)]=(238,230,218);e=sk&(np.abs(u)<1)&(np.abs(y-bot)<.0008);a[e]=(120,36,44)
    if sweat>0:
        for j,(sx,sy) in enumerate(((-.030,.800),(.020,.805),(.036,.786),(-.048,.752))):
            yy=sy-.010*((t*.5+j*.37)%1);e=((x-sx)/(.0024-.10*np.clip(y-yy,0,.004)))**2+((y-yy)/.0040)**2;a[sk&(e<1.9)]=(110,70,72);a[sk&(e<1)]=(150,196,226)
    m=d['m']
    if dy:m=np.roll(m,dy,0);a=np.roll(a,dy,0)
    s=np.roll(np.roll(m,8,0),8,1)&~m;im[s]=(im[s]*.6).astype(np.uint8);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(16,6,18);im[m]=a[m]
    if tube>0:
        nx,ny=d['nose'];ny+=dy;P=bez([(nx-4,ny+1),(nx-4,ny+12),(nx-26,ny+16),(nx-58,ny+4),(nx-86,ny+46),(nx-104,ny+150),(nx-150,ny+260)],40);n=max(2,int(len(P)*tube));Q=[P[:n].round().astype(np.int32)]
        for w,c in((9,(14,10,20)),(6,(150,190,200)),(4,(214,238,240)) if flow<=0 else (4,(196,190,84)),(1,(255,255,255))):cv2.polylines(im,Q if w>1 else [Q[0]-1],False,c,w)
        if flow>0:
            for j in range(9):u=(t*.5+j/9)%1;q=P[int(u*(len(P)-1))];cv2.circle(im,(int(q[0]),int(q[1])),2,(120,116,40),-1)
        if tube>.3:
            for cx,cy,r in((nx-1,ny-10,0),(nx-50,ny+4,12)):
                q=cv2.boxPoints(((cx,cy),(22,12),r)).astype(np.int32);cv2.fillPoly(im,[q],(240,236,226));cv2.polylines(im,[q],True,(120,104,110),1)
    return im
# ================================================================ clothed glass body
BO=pk('body');BV=BO['skin']['view'];BH,BW=BO['skin']['m'].shape;RB_=RT_(BH,BW)
def bpix(q):q=np.asarray(q,float)-BV['c'];return np.stack([q[...,0]*BV['s']+BV['w']/2,BV['h']/2-q[...,1]*BV['s']],-1)
def _glass():
    bg=ramp(np.clip(.30+.10*noise(BH,BW,28,4),0,.99),hx('040c18 081826 0c2434 123446'),.9).astype(np.uint8);S_=BO['skin'];z,m=S_['z'].astype(float),S_['m'];zf=_g(np.where(m,z,z[m].min()),1.4);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*BV['s']**2);v=np.clip((1-nz)**1.3*.90+.12+.04*noise(BH,BW,3,8),0,.99);k=ramp(v,hx('0a1c2c 102c40 184458 28647a 4490a2 7cc4cc c4f0ee'),.9);im=bg.copy();im[m]=k[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(140,226,232)
    for n_,k in(('bone',.50),('colon',.30)):d=BO[n_];q=d['m'];im[q]=(d['im'][q]*k+np.array([10,30,44])*(1-k)).astype(np.uint8)
    return im
GLASS=_glass()
BP=(-.004,.187)                                                   # where the band lies across the gut
def body(t,k=0.,sto=0.,band=0.,tube=0.,flow=0.,ring_=0.):
    """k swelling 0..1 ; sto show stomach ; tube 0..1 how far the nose tube is down ; flow drains"""
    im=GLASS.copy()
    if sto>0:d=BO['sto'];q=d['m']&(RB_<sto);o=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,6,12);im[q]=d['im'][q]
    d=BO['gut'][int(round(cl(k)*8))];q=d['m'];o=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[o]=(16,4,12);im[q]=d['im'][q]
    nm=np.array(d['names']+['']);il=np.char.find(nm[d['pid']].astype(str),'ileum')>=0;il&=q
    if k>0:im[il]=(im[il]*(1-.30*k)+np.array([60,40,70])*.30*k).astype(np.uint8)
    if band>0:
        a,b=bpix((BP[0]-.075,BP[1]+.010,0)),bpix((BP[0]+.085,BP[1]+.004,0));u=np.linspace(0,1,40)[:,None];P=a+(b-a)*u;P[:,1]+=1.2*np.sin(u[:,0]*20);P=[P[:max(2,int(40*band))].round().astype(np.int32)]
        for w,c in((6,(14,10,30)),(4,(190,202,228)),(2,(255,255,255))):cv2.polylines(im,P,False,c,w)
    if tube>0:
        T=[(-.012,.722),(-.010,.700),(-.002,.690),(.003,.640),(.004,.560),(.005,.480),(.010,.425),(.034,.405),(.056,.392),(.052,.362)];P=bez([tuple(bpix((x,y,0))) for x,y in T],26);n=max(2,int(len(P)*tube));Q=[P[:n].round().astype(np.int32)]
        x0,y0=P[0];E=bez([(x0,y0),(x0-10,y0+6),(x0-40,y0+4),(x0-62,y0+60),(x0-80,y0+170),(x0-120,y0+330)],30)
        for R_,c0 in(([E.round().astype(np.int32)],0),(Q,1)):
            for w,c in((6,(10,16,26)),(4,(206,240,244) if flow<=0 else (206,196,82)),(1,(255,255,255))):cv2.polylines(im,R_,False,c,w)
        if flow>0:
            for R_ in(P,E):
                for j in range(8):u=(t*.7+j/8)%1;u=1-u if R_ is P else u;q=R_[int(u*(len(R_)-1))];cv2.circle(im,(int(q[0]),int(q[1])),2,(96,92,26),-1)
    return im
# ================================================================ CT
CTS=pk('ct');CP=hx('04060a 0c1218 1a242c 2e3a44 465460 64747e 8898a0 b0bcc2 d8e0e2 ffffff')
def ct(t,i,hl=0.,on=1.):
    d=CTS[int(cl(i,0,8))];g=d['g'];h,w=g.shape;im=ramp_(np.clip(g*(1+.05*math.sin(t*30)),0,.99),CP)
    if hl>0:
        r=RT_(h,w);z=d['zone'];k=(z==1)&(g>.2)&(r<hl*.6);im[k]=np.clip(im[k]*.6+np.array([255,150,60])*.42,0,255);k=(z==2)&(r<hl*.7);im[k]=np.clip(im[k]*.55+np.array([70,190,255])*.45,0,255)
    return im.astype(np.uint8)
def ramp_(v,p):h,w=v.shape;return p[np.clip(np.floor(v*len(p)+(RT_(h,w)-.5)*.8),0,len(p)-1).astype(int)]
# ================================================================ knot, bottle, bag, theatre
KN=pk('knot');KP={1:hx('04202a 083a48 0e5868 1a7a88 2e9ea6 58c0c0 94dcd6 d0f2ec ffffff'),2:hx('4a2604 7c4a0a b87818 e6a82e fccc5a ffe89a fffae0')}
def _tb():
    v=.42+.10*np.sin(Y/2.4+2.4*noise(H,W,60,2)+X/120)*.5+.05*noise(H,W,3,3)+.20*np.exp(-((X-110)**2+(Y-190)**2)/26000);im=ramp(np.clip(v,0,.99),hx('2a1018 48202a 6a343a 8c4c48 ae6a5a cc8e74'),.8).astype(np.uint8)
    for y in(96,232,368,500):im[np.abs(Y-y)<1.1]=(30,10,16);k=np.abs(Y-y-2)<.8;im[k]=(190,126,102)
    return im
TBL=_tb()
def knot(t,i):
    d=KN[int(cl(i,0,len(KN)-1))];im=TBL.copy();m=d['pid']>0;s=np.roll(np.roll(m,11,0),9,1)&~m;im[s]=(im[s]*.5).astype(np.uint8);v=d['v']/255.
    for j,p in KP.items():k=d['pid']==j;im[k]=ramp_(np.clip(v,0,.99),p)[k]
    e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[e&~m]=(6,8,16);im[d['e']]=(6,12,20);return im
def bottle(im,x,y,sc=1.):
    """plain bottle, no maker"""
    w,h=int(74*sc),int(150*sc);x0,y0=int(x-w/2),int(y-h/2);yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(float);u=(xx-x)/(w/2);sh=np.clip((yy-y0-26*sc)/(24*sc),0,1);hw=np.where(yy<y0+30*sc,.42,.42+.58*np.sin(sh*np.pi/2));m=(np.abs(u)<hw)&(yy>=y0+22*sc)&(yy<y0+h);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0
    q=np.roll(np.roll(m,9,0),9,1);im[q]=(im[q]*.5).astype(np.uint8);im[o]=(24,8,10);l=.62-.55*np.abs(u/np.maximum(hw,.1)+.30)**1.5+.10*(np.abs(u+.55*hw)<.10);im[m]=ramp_(np.clip(l,0,.99),hx('4a1606 7c2c0a b04c10 dc7820 f6a644 ffd488 fff0cc'))[m];c=(np.abs(u)<.50)&(yy>=y0)&(yy<y0+26*sc);im[(np.abs(u)<.54)&(yy>=y0-1.5)&(yy<y0+27*sc)]=(24,20,40);im[c]=ramp_(np.clip(.8-.5*np.abs(u+.2)+.12*np.sin(u*40),0,.99),hx('6a6a86 9a9ab2 c6c6d6 ececf4 ffffff'))[c]
    a,b=int(y0+66*sc),int(y0+124*sc);k=m&(yy>=a)&(yy<b);im[k]=ramp_(np.clip(.95-.35*np.abs(u+.2),0,.99),hx('a89c90 d2c8b8 eee6d6 fffaf0'))[k];txt(im,(int(x),(a+b)//2),'LAXATIVE',VT(16) if sc<1.2 else VT(32),(70,30,60),'mm');return x0,y0,w,h
def bag(im,t,x=150,y0=60):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';ol=(10,20,34);d.line((x,-10,x,y0+8),fill=(180,196,210),width=4);d.ellipse((x-9,y0-4,x+9,y0+14),outline=(200,214,226),width=3);d.rounded_rectangle((x-56,y0+12,x+56,y0+206),18,fill=(150,206,232),outline=ol,width=2);l=int(y0+56+6*math.sin(t*.8));d.rounded_rectangle((x-52,l,x+52,y0+202),14,fill=(74,158,214));d.rectangle((x-52,l,x+52,l+3),fill=(214,244,255));d.rectangle((x-44,y0+26,x-38,y0+190),fill=(214,240,250))
    d.rectangle((x-30,y0+84,x+36,y0+130),fill=(246,244,236),outline=ol);d.text((x+3,y0+107),'FLUID',font=VT(32),fill=(24,60,100),anchor='mm');d.rectangle((x-9,y0+206,x+9,y0+222),fill=(222,232,240),outline=ol);d.rounded_rectangle((x-15,y0+222,x+15,y0+290),6,fill=(196,228,240),outline=ol,width=2);d.rectangle((x-12,y0+262,x+12,y0+286),fill=(74,158,214));q=(t*1.9)%1;yy=y0+226+q*q*34;d.ellipse((x-4,yy,x+4,yy+9),fill=(40,120,196));d.line((x,y0+290,x,540),fill=ol,width=7);d.line((x,y0+290,x,540),fill=(150,206,232),width=4);im[:]=np.array(I)
TH=pk('th') if os.path.exists(A_+'th.pkl') else None
def theatre(t,l):
    o=TH['wide'];im=(o['off']*(1-l)+o['on']*l).astype(np.uint8);b=TH['sur'][int(t*3)%2];q=b['m']&(b['z']>o['z']);im[q]=(b['off']*(1-l)+b['on']*l).astype(np.uint8)[q];return im
def calendar(v,t,n,x=186,y=26,flip=0.):
    """YEAR n of 20"""
    w,h=72,66;v[y+4:y+h+4,x+4:x+w+4]=(8,8,16);v[y-2:y+h+2,x-2:x+w+2]=(20,14,28);v[y:y+18,x:x+w]=(206,60,70);v[y+18:y+h,x:x+w]=(246,241,226);txt(v,(x+w//2,y+9),'YEAR',SK,(255,240,230),'mm');txt(v,(x+w//2,y+42),str(n),VT(48),(36,26,48),'mm')
    for i in(16,w-16):v[y-6:y+5,x+i-2:x+i+2]=(210,214,226)
    if 0<flip<.30:hh=int((h-18)*(1-flip/.30));v[y+18:y+18+hh,x:x+w]=(226,220,204);v[min(y+18+hh,y+h-1),x:x+w]=(120,110,120)
def ring(v,x,y,t,r=22,col=(255,214,110)):
    r=int(r+2*math.sin(t*8));cv2.circle(v,(x,y),r,(20,4,10),4);cv2.circle(v,(x,y),r,col,2)
def tick(v,x,y,q,cc=(70,230,160),s=1.):
    if q<=0:return
    P=[(int(x-8*s),y),(int(x-2*s),int(y+7*s)),(int(x+10*s),int(y-8*s))]
    for w,k in((7,(8,20,22)),(4,cc)):
        cv2.line(v,P[0],P[1],k,w)
        if q>.5:cv2.line(v,P[1],P[2],k,w)

def meal(im,t):
    """a plate and a glass seen from above"""
    I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(24,12,24)
    d.ellipse((62,158,254,350),fill=(40,18,24));
    for r,c in((92,(226,232,244)),(86,(250,250,252)),(66,(206,214,232)),(62,(238,240,248))):d.ellipse((150-r,244-r,150+r,244+r),fill=c,outline=ol if r in(92,) else None)
    im[:]=np.array(I);q=np.hypot(X-150,Y-244)<46;v=.50+.16*noise(H,W,4,4)+.10*noise(H,W,1.6,7)-.0016*(X-150+Y-244);im[q]=ramp(np.clip(v,0,.99),hx('7a5a1c b0882c dcb44c f4da84 fff2c0'),.8)[q]
    r=np.random.default_rng(4)
    for i in range(16):a,b=r.uniform(0,6.28),r.uniform(0,38);stamp(im,FOOD[1+3*(i%8)+(i%2)],150+b*math.cos(a),244+b*math.sin(a))
    I=Image.fromarray(im);d=ImageDraw.Draw(I)
    for x in(34,):d.rounded_rectangle((x-6,190,x+6,330),5,fill=(196,204,220),outline=ol);d.ellipse((x-13,150,x+13,204),fill=(214,222,236),outline=ol);d.ellipse((x-8,156,x+4,190),fill=(240,244,250))
    im[:]=np.array(I)
