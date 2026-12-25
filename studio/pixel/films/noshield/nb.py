"""our boy (6): white kandura with a cord; his friend: blue kandura. both only ever shown from the waist up behind a table"""
from boy import *
LK_.clear();LK_.extend([('boy',0,1,'kand','kand',True,''),('boy',2,1,'fblue','fblue',True,'')])
Q['kand']=hx('2c3050 464c70 666e92 8a92b0 aab2c8 c4cadb d8dde9 e8ecf3 f4f6fa ffffff ffffff')
Q['fblue']=hx('0a1c40 10305e 184a86 2466ac 3a84c8 5aa0da 80bae8 a6d2f2 cae6f9 e6f4fd ffffff')
RAW['c_shirt']=shell(lambda c:(isarm(c)&(c[:,1]>.12))|(tors(c)&(c[:,1]>-.01)&(c[:,1]<.655-.030*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.08))),.017,6)
def paintn(d,sm=0,who=0):
    """placket, collar band, tassel cord; small-scale mouth"""
    nm=np.array(d['names']+['']);A=d['A'];im=d['im'];h,w=im.shape[:2];b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];p_=nm[d['pid']]
    s=(p_=='h_shirt')&~d['e'];x,y,z=A[...,0],A[...,1],A[...,2];px=1/(d['ppm']*.6);fr=s&(z>.0)
    v0=.07+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];pk_=Q[LK_[who][3]];g=(p_=='skin')&~d['e']&isarm(np.stack([x,y,z],-1).reshape(-1,3)).reshape(h,w)&(y>.10);im[g]=pk_[np.clip(np.floor(np.clip(v0,0,.999)*len(pk_)+b*.8),0,len(pk_)-1).astype(int)][g]
    line=fr&(np.abs(np.abs(x)-.013)<max(.0016,px*.5))&(y<.600)&(y>.36);im[line]=(im[line]*.72).astype(np.uint8)
    for yb in(.56,.50,.44,.38):
        k=fr&(np.hypot(x,y-yb)<max(.0045,px*.9));im[k]=(150,160,190) if who==0 else (240,248,255)
    sk_=np.isin(p_,['k_face','skin'])&(y<8);r=max(2,int(d['ppm']*.0105));ker=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1));nk=cv2.dilate(sk_.astype(np.uint8),ker)>0;top=np.arange(h)[:,None]<np.nonzero(s)[0].min()+d['ppm']*.12 if s.any() else s;c=s&nk&top&(np.abs(x)<.105);ed=c&~(cv2.erode((c|sk_).astype(np.uint8),np.ones((3,3)))>0);im[c]=np.clip(im[c]*1.06+6,0,255).astype(np.uint8);im[ed]=(im[ed]*.52).astype(np.uint8)
    if who==0:
        t=fr&(np.abs(x-.030)<max(.0036,px*.8))&(y<.600)&(y>.465);im[t]=(196,44,52);t=fr&(np.abs(x-.030)<.010)&(y<.47)&(y>.425);im[t]=(150,26,40);t&=((np.floor(x/.004)%2)==0);im[t]=(226,84,80)
    if d['ppm']*S2*.6<30:
        k=(nm[d['pid']]=='k_face')&(A[...,2]>1.0);yy=A[...,1];px=1/(d['ppm']*S2*.6);SK_=SKS[LK_[who][1]];v=.07+.42*np.clip(d['N']@LK,0,1)*(.3+.7*d['ac'])+.26*d['ac'];c=k&(np.hypot(x/.36,(yy-6.60)/.17)<1);p=SK_;im[c]=p[np.clip(np.floor(np.clip(v-.02,0,.999)*len(p)+b*.7),0,len(p)-1).astype(int)][c];m=k&(np.abs(x)<.24)&(np.abs(yy-6.60-(1.9 if sm else -.6)*(x*x-.02))<px*.52);im[m]=(122,40,42)
    return d
def nshot(P,cam,extra=(),who=0,lid=0.,sm=0.,jaw=0.,frown=0.,gaze=(0,0),red=.3,aon=14,base=True,**k):
    import boy as B_
    B_.PUFF,B_.JAWK,B_.FRN=0.,jaw,frown;o=(child(who,P,lid=lid,sm=sm) if base else [])+list(extra);B_.JAWK=B_.FRN=0.
    d=shot(o,cam,i=who,f=dict(lid=min(max(lid,0),1.),red=red,gaze=gaze,jaw=jaw),aon=aon,edge=.012,**k)
    if jaw>.05:d=mouth2(d)
    d=eyes2(d,gaze)
    d=masks(paintn(d,sm,who),gaze);oc=np.isin(np.array(d['names']+[''])[d['pid']],['occ']);d['m']=d['m']&~oc;return d
IRB=hx('1a0a06 34160a 5a2a12 84461e ac6a30 cc9450')
def eyes2(d,g):
    nm=np.array(d['names']+['']);k=(nm[d['pid']]=='k_eye')&~d['e'];x,y,z=[d['A'][...,i] for i in range(3)];r=np.hypot(x-g[0],y-g[1]);th=np.arctan2(y-g[1],x-g[0]);im=d['im'];h,w=k.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];px=1/(d['ppm']*S2*.6)/.205
    if k.sum()<30:return d
    q=k&(z>0)&(r<.62);p=EYC;v=np.full((h,w),.72)-.22*np.clip((y-.05)/.5,0,1);im[q]=p[np.clip(np.floor(v*6+b*.7),0,5).astype(int)][q]
    ir=k&(z>0)&(r<.52);v=.30+.45*np.clip(-(y-g[1])*1.5,-.3,1)+.10*np.sin(th*13)*(r>.28)-.30*(r>.455);im[ir]=IRB[np.clip(np.floor(np.clip(v,0,.99)*6+b*.8),0,5).astype(int)][ir];im[k&(z>0)&(r<.25)]=(10,4,8);hi=k&(z>0)&(np.hypot(x-g[0]+.19,y-g[1]-.20)<max(.11,px*.6));im[hi]=(255,255,255);im[k&(z>0)&(np.hypot(x-g[0]-.17,y-g[1]+.20)<px*.75)]=(210,170,130);return d
def mouth2(d):
    I=d['ins'].astype(np.uint8)
    if I.sum()<25:return d
    c,_=cv2.findContours(I,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);p=np.concatenate(c);M=np.zeros_like(I);cv2.fillConvexPoly(M,cv2.convexHull(p),1);M=M>0;im=d['im'];ys,xs=np.nonzero(M);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();yy,xx=np.mgrid[0:I.shape[0],0:I.shape[1]].astype(float);u=(yy-y0)/max(1,y1-y0);w=(xx-(x0+x1)/2)/max(1,(x1-x0)/2);b=np.tile(B8,(I.shape[0]//8+1,I.shape[1]//8+1))[:I.shape[0],:I.shape[1]]
    P=lambda pal,v,k:im.__setitem__(k,pal[np.clip(np.floor(np.clip(v,0,.99)*len(pal)+b*.8),0,len(pal)-1).astype(int)][k]);P(MOUC,.30-.2*u,M);t=M&(((w/.78)**2+((u-1.02)/.46)**2)<1);P(TON,.62-.25*np.abs(w)-.3*np.exp(-(w/.10)**2)*.5+.1*(1-u),t);te=M&(u<.20+.07*(1-w*w))&(np.abs(w)<.86);im[te]=(246,240,228);g=te&(np.abs((w*4.5)%1-.5)>.46);im[g]=(196,180,176);e=M&(cv2.erode(M.astype(np.uint8),np.ones((3,3)))==0);im[e]=(70,16,24);d['ins']=M;return d
def masks(d,gaze=(0,0)):
    nm=np.array(d['names']+['']);p=nm[d['pid']];A=d['A'];x,y,z=A[...,0],A[...,1],A[...,2];e=p=='k_eye';r=np.hypot(x-gaze[0],y-gaze[1]);d['ey']=e;d['sc']=e&(r>=.52)&~d['e'];ins=d.get('ins',np.zeros_like(e));d['sk']=((p=='k_face')&~ins|(p=='skin')&(y<.10)|(p=='skin')&(y>.6))&d['m']&~d['e'];return d
KEEP=('sc','sk','ey')
