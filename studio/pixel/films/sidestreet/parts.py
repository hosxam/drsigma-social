import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sidestreet']
from kit import *
import kit,traffic as TF
from theman import Man
D_='/home/claude/px/vid/sidestreet/'
pk=lambda n:pickle.load(open(D_+'a/'+n+'.pkl','rb'))
CT=TF.CT;BD=pk('body');SEC=pk('sec');BAN=pk('band');TUN=pk('tun');HN=pk('hands');AIR=pk('air');SIDE=pk('side')
_f=HN['fist'];_b0=int(np.nonzero(_f['m'].any(1))[0].max())-3
for _k in('im','m'):_f[_k]=np.concatenate([np.zeros((200,)+_f[_k].shape[1:],_f[_k].dtype),_f[_k][:_b0]]+[_f[_k][_b0-24:_b0]]*9,0)      # longer arm, same centre
_f['dy']=0
fwd=lambda t,a,b:cl((t-a)/(b-a))
def bay(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def dil(m,n=3):return cv2.dilate(m.astype(np.uint8),np.ones((n,n)))>0
def cam(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def arrow(v,x,y,dx,dy,k=1.,col=(255,226,110)):
    L=math.hypot(dx,dy);ux,uy=dx/L,dy/L;b=(x-dx*k,y-dy*k);p=[(x,y),(x-ux*9-uy*7,y-uy*9+ux*7),(x-ux*9+uy*7,y-uy*9-ux*7)]
    for th,g,cc in((7,3,(20,10,16)),(3,0,col)):
        cv2.line(v,(int(b[0]),int(b[1])),(int(x-ux*8),int(y-uy*8)),cc,th);q=np.round(p).astype(np.int32);cv2.fillPoly(v,[q],cc)
        if g:cv2.polylines(v,[q],True,cc,g)
def glow(im,x,y,r,col,k=.5):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)+1),max(0,int(y-r)),min(h,int(y+r)+1)
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;m=bay(8,8)[yy%8,xx%8]<k*np.clip(1-d,0,1)*1.6;s=im[y0:y1,x0:x1];s[m]=np.clip(s[m]*.5+np.array(col)*.55,0,255).astype(np.uint8)
def cell(im,x,y,r,a=0.,q=1.,c=((60,6,20),(196,34,44),(236,84,72),(140,18,34),(255,176,150)),mask=None):
    x,y=int(round(x)),int(round(y));h,w=im.shape[:2]
    if not(-15<x<w+15 and -15<y<h+15) or r<1.3:return
    if mask is not None:
        R=int(r*1.4)+2;x0,x1,y0,y1=max(0,x-R),min(w,x+R+1),max(0,y-R),min(h,y+R+1)
        if x1<=x0 or y1<=y0:return
        s=im[y0:y1,x0:x1].copy();cell(s,x-x0,y-y0,r,a,q,c);m=mask[y0:y1,x0:x1];im[y0:y1,x0:x1][m]=s[m];return
    b=max(1.2,r*q);E=lambda rr,cc,o=0:cv2.ellipse(im,(int(round(x+o*r)),int(round(y+o*r))),(max(1,int(round(r*rr))),max(1,int(round(b*rr)))),a,0,360,cc,-1)
    E(1.28,c[0]);E(1.,c[1]);E(.80,c[2],-.10)
    if r>2.6:E(.42,c[3],.05)
    if r>4:cv2.ellipse(im,(x,y),(int(r*.74),max(1,int(b*.74))),a,190,270,c[4],1)
VEN=((26,4,26),(136,22,54),(184,50,78),(88,10,42),(240,150,160))
# ------------------------------------------------ city
CZ=CT['z'];CMT=CT['mt'];LIT=CT['lit'];CH_,CW_=CZ.shape;_yy,_xx=np.mgrid[0:CH_,0:CW_];CB=bay(CH_,CW_);RIV=CMT==1;WX_=CT['wz'].astype(np.float32)
_blk={i:np.nonzero(LIT==i) for i in range(1,8)}
def city(t,scar,cars,sideglow=0.,hot=0.):
    im=CT['im'][int(round(cl(scar)*9))].copy()
    # river: broken light on small waves
    w=np.sin(WX_[...,2]*5.2+1.3*np.sin(WX_[...,0]*.9+t*1.1)+t*2.2)*np.sin(WX_[...,0]*2.1-t*1.4+WX_[...,2]);k=RIV&(w>.80);im[k]=(44,104,164);k=RIV&(w>.93);im[k]=(150,204,232)
    rx=np.abs(WX_[...,0]-.2);k=RIV&(rx<4.5)&(w>.45)&(CB<.8*(1-rx/4.5));im[k]=(224,130,70)
    # windows switch on and off
    i=1+int(t*2.3)%7;im[_blk[i]]=(18,22,44)
    if sideglow>0:
        P=CT['paths']['side'];n=int(len(P)*cl(sideglow))
        for j in range(0,n,9):x,y,_=P[j];glow(im,x,y,15,(255,190,90),.55)
    if hot>0:k=(np.abs(WX_[...,2]-11)<6)&(np.abs(WX_[...,0])<6)&((CMT==0)|(CMT==3))&(CB<.40*hot*(.7+.3*math.sin(t*9)));im[k]=np.clip(im[k]*.6+np.array([255,40,40])*.45,0,255).astype(np.uint8)
    nar=lambda y:1-.62*cl(scar)*cl(min(388-y,y-226)/14.)
    L=[(TF.pos(k,d,ln),ln,v) for k,d,ln,v in cars]
    for (x,y,z,ex,ey),ln,v in L:       # beams first
        x-=-ln*0;xx_,yy_=int(x+ex*11),int(y+ey*11)
        if 2<yy_<CH_-3 and 2<xx_<CW_-3 and CZ[yy_,xx_]<z+1.5:glow(im,xx_,yy_,9,(255,232,160),.42)
    for (x,y,z,ex,ey),ln,v in sorted(L,key=lambda q:q[0][1]):
        if ln and 226<y<388:cx=TF.pos('a',max(0,TF.wy(y)),0)[0];x=cx+(x-cx)*nar(y)
        X,Y=int(x),int(y)
        if not(3<X<CW_-4 and 3<Y<CH_-4) or CZ[Y,X]>z+1.6:continue
        cell(im,x,y,4.7,math.degrees(math.atan2(ey,ex)),.86);hx_,hy_=x+ex*5,y+ey*5;tx,ty=x-ex*5,y-ey*5
        for s in(-2,2):
            a,b=int(hx_-ey*s),int(hy_+ex*s);im[b:b+1,a:a+2]=(255,248,206);a,b=int(tx-ey*s),int(ty+ex*s);im[b:b+2,a:a+2]=(255,60,48) if v<26 else (150,16,28)
        if v<26:glow(im,tx,ty+2,8,(255,40,40),.35)
    return im
# ------------------------------------------------ body map
BH,BW=BD['skin']['m'].shape;BBY=bay(BH,BW);_by,_bx=np.mgrid[0:BH,0:BW]
def _pt(a,d,k=1.,tint=None):
    q=d['im'][d['m']]*k
    if tint is not None:q=q*np.array(tint)
    a[d['m']]=np.clip(q,0,255).astype(np.uint8)
def _bodies():
    o=[];sk=np.zeros((BH,BW,3),np.uint8);sk[:]=(8,10,26);_pt(sk,BD['skin'],.46,(.9,.75,1.15));sk[(_by%16==0)&(_bx%2==0)]=np.minimum(255,sk[(_by%16==0)&(_bx%2==0)].astype(int)+12)
    for i in range(3):
        a=sk.copy();
        for d,k,tn in((BD['gut'],.58,(1,.80,.92)),(BD['eso'],.95,None),(BD['liv'][i],1.,None)):
            s=np.roll(np.roll(d['m'],6,0),5,1)&~d['m'];a[s]=(a[s]*.6).astype(np.uint8);_pt(a,d,k,tn)
        _pt(a,BD['pv']);o.append(a)
    return o
BODY=_bodies()
def alongp(p,u):
    n=len(p)-1;f=cl(u)*n;i=min(n-1,int(f));return p[i]+(p[i+1]-p[i])*(f-i)
def body(t,scar=0,det=-1,flow=1.,jam=0.,lit=0.,dflow=0.):
    """jam: cells crowd in front of the liver ; det index of the detour width ; lit: glow at the lower food pipe"""
    im=BODY[scar].copy()
    if det>=0:_pt(im,BD['det'][det])
    P=BD['path']
    for j,(k,n) in enumerate((('sm',17),('im',13),('sv',14))):
        for i in range(n):
            u=((i/n)+t*.30*flow+j*.1)%1
            if jam>0:u=u*lp(1,.80,jam)+0*u
            x,y=alongp(P[k],u);cell(im,x+1.5*math.sin(i*2.4),y+1.5*math.cos(i*1.7),3.5,i*40,.8)
    if jam>0:
        r=np.random.default_rng(3)
        for i in range(int(26*jam)):u=r.uniform(.62,.80);x,y=alongp(P[('sm','sv','im')[i%3]],u);cell(im,x+r.uniform(-5,5)+math.sin(t*7+i),y+r.uniform(-4,4)+math.cos(t*6+i),3.6,i*50,.85)
    if dflow>0:
        for k,o in(('det',0),('det2',.5)):
            for i in range(15):
                u=((i+o)/15+t*.34)%1
                if u<dflow:x,y=alongp(P[k],u);cell(im,x,y,3.2,i*40,.85)
    if lit>0:x,y=alongp(P['det'],.72);glow(im,x,y,46+4*math.sin(t*8),(255,96,80),lit)
    return im
def dpt(u):return alongp(BD['path']['det'],u)
# ------------------------------------------------ lengthwise cut of the food pipe
YB=236;_r=np.random.default_rng(8);VC=[(_r.uniform(0,1),_r.uniform(.18,.82),_r.uniform(.85,1.15),_r.uniform(0,360)) for _ in range(46)];FC=[(_r.uniform(0,1),_r.uniform(-1,1),_r.uniform(.8,1.25)) for _ in range(40)]
def sect(t,s,hole=0.,out=0.,plug=0.,fluid=0.,drug=0.,t0=0.,vs=1.,puls=0.):
    """s swelling ; hole 0..1 the gap in the wall ; out 0..1 stream of cells into the tunnel ; plug 0..1 clot ; fluid 0..1 clear salt water in the vein ; drug 0..1 green beads"""
    s=cl(s+puls*.05*math.sin(t*9));im,g=SEC[int(round(s*24))];im=im.copy();n=int(lp(14,46,s))
    for sd,(e,m,w) in((1,(g['eR'],g['mR'],g['wR'])),(-1,(g['eL'],g['mL'],g['wL']))):
        for i,(a,l,q,ro) in enumerate(VC[:n if sd>0 else n*2//3]):
            y=(540-((a*540+t*vs*q*lp(96,44,s)*(1+.8*fluid))%560));yi=int(cl(y,0,H-1));ww=w[yi];x=e[yi]+sd*(m[yi]+ww*(.5+(l-.5)*max(0,1-6/max(ww,6.1))))
            r_=min(4.8,ww*.42)
            if fluid>0 and i%5<3*fluid:cv2.circle(im,(int(x),int(y)),max(2,int(r_*.8)),(70,150,214),-1);cv2.circle(im,(int(x)-1,int(y)-1),1,(214,244,255),-1);continue
            if drug>0 and i%4==0:cv2.circle(im,(int(x),int(y)),3,(10,60,40),-1);cv2.circle(im,(int(x),int(y)),2,(90,240,160),-1);continue
            cell(im,x,y,r_,ro+t*60*q,.78,VEN)
    if hole>0:
        yb=YB;e=g['eR'][yb];m=g['mR'][yb];h=max(1,int(9*hole));xx=X_-e;k=(np.abs(Y_-yb)<h+1.2*np.sin(X_*1.3))&(xx>-3)&(xx<m+5)
        im[dil(k,5)&(xx>-4)&(xx<m+3)]=(255,214,196);im[k]=(92,16,48);glow(im,e-4,yb,58,(255,52,44),.55*hole*(.8+.2*math.sin(t*11)))
        if out>0:
            for i,(a,b,q) in enumerate(FC[:int(8+30*out)]):
                u=(a+(t-t0)*.62*q)%1
                if (t-t0)*.62*q<u:continue
                f=u;x=e+6-44*min(1,f*3.0)**.7*(1+.12*b)+5*b*f+2*math.sin(t*3+i);y=yb+3*b+250*f**1.5
                cell(im,max(g['eL'][min(H-1,int(y))]+7,x),y,4.6,i*37+t*120*q,.62+.3*abs(math.sin(t*3+i)))
    if plug>0:
        e=g['eR'][YB];M.blob(im,e+2-(1-plug)*46,YB+(1-plug)**2*90,9,11,hx('30060e 5c0e18 8a1c22 b4342e d8604c f4a07c'),(24,4,10),5)
        if plug>.9:
            for j in range(5):cv2.line(im,(int(e-6),YB-9+j*4),(int(e+8),YB-7+j*4+(j%2)*2),(240,208,150),1)
    return im
def vedge(s,y=YB):return SEC[int(round(cl(s)*24))][1]['eR'][y]
# ------------------------------------------------ banding
def bandv(t,u,ring,shr,out=0.):
    """u pull, ring 0..1, shr shrink, out scope withdraws"""
    im=(BAN['shr'][int(shr*8)] if shr>0 else BAN['snap'][min(2,int(ring*2.99))] if ring>0 else BAN['pull'][int(round(u*12))]).copy();cy=250;dx=-170*out;x1=212+dx if ring<=0 else 212+dx
    b=bay(H,W)
    # scope body from the left with metal collar, then the clear cap round the vein
    k=(np.abs(Y_-cy)<44)&(X_<118+dx);v=.46-.40*(Y_-cy)/44*.8+.25*np.exp(-((Y_-cy+26)/5.)**2)-.12*(np.abs((X_%15)-7)<1.2);im[dil(k,5)]=(6,6,12);im[k]=ramp(np.clip(v,0,.99),hx('08080e 15151f 232330 363646 525268 80809a b8b8cc'),.7)[k]
    k=(np.abs(Y_-cy)<47)&(np.abs(X_-116-dx)<8);im[dil(k,3)]=(6,6,12);im[k]=ramp(np.clip(.60-.35*(Y_-cy)/47+.3*np.exp(-((Y_-cy+28)/6.)**2),0,.99),hx('20222c 4a5060 7c8698 b0bcca e6eef6'),.7)[k]
    for o_,cc in((-22,(255,250,214)),(0,(60,110,190)),(22,(255,250,214))):
        cv2.circle(im,(int(122+dx),cy+o_),6,(10,12,20),-1);cv2.circle(im,(int(122+dx),cy+o_),4,cc,-1);glow(im,140+dx,cy+o_,26,(255,244,200),.35 if o_ else 0)
    k=(np.abs(Y_-cy)<47)&(X_>124+dx)&(X_<x1);im[k&(b<.34)]=np.clip(im[k&(b<.34)]*.75+np.array([190,230,250])*.30,0,255).astype(np.uint8)
    for s in(-1,1):
        q=(np.abs(Y_-cy-s*47)<2.2)&(X_>122+dx)&(X_<x1);im[dil(q,3)]=(20,30,44);im[q]=(206,240,252)
    q=(np.abs(X_-x1)<1.6)&(np.abs(Y_-cy)<48);im[q&(b<.7)]=(206,240,252);q=(np.abs(Y_-cy+36)<2)&(X_>130+dx)&(X_<x1-10);im[q&(b<.8)]=(255,255,255)
    if ring<=0:                       # waiting rubber rings on the outside of the cap
        for j in range(2):
            xr=x1-12-13*j;k=(np.abs(X_-xr)<4.5)&(np.abs(Y_-cy)<53);z=k&((np.abs(Y_-cy)>44)|(np.abs(X_-xr)<4.5));im[dil(z,3)&(np.abs(Y_-cy)>43)]=(8,8,16);z&=np.abs(Y_-cy)>44;im[z]=(63,124,240);im[z&(X_<xr-1)]=(150,200,255)
            for e in(-1,1):cv2.line(im,(int(xr),cy-44),(int(xr),cy+44),(40,84,170),1)
    # cells in the wall vein
    for i,(a,l,q,ro) in enumerate(VC[:22]):
        y=540-((a*540+t*60*q)%560);x=247+3*math.sin(y*.05)+(l-.5)*8
        if ring>0 and abs(y-cy)<20 and shr>.3:continue
        cell(im,x,y,3.8,ro+t*50,.8,VEN)
    return im
# ------------------------------------------------ bags, syringe, bottle
def tx(im,x,y,s,col,f=32):
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1';d.text((x,y),s,font=VT(f),fill=col,anchor='mm');im[:]=np.array(I)
def _bag(kind,fill,w=92,h=132):
    c=np.zeros((h+44,w+12,3),np.uint8);m=np.zeros(c.shape[:2],bool);yy,xx=np.mgrid[0:h+44,0:w+12].astype(float);X=xx-(w/2+6);Y=yy-16;b=bay(*m.shape)
    hw=w/2-5*np.exp(-Y/9)-9*np.exp(-(h-Y)/14)+1.2*np.sin(Y*.09);k=(np.abs(X)<hw)&(Y>0)&(Y<h);top=(np.abs(X)<14)&(Y>-14)&(Y<=4);ring=top&~((np.hypot(X/1.4,Y+5))<5)
    pal={'S':hx('123a66 1d5c96 2f82c2 57a8de 92cdf0 cdebfc f6fdff'),'B':hx('1c0208 420610 700c1a 9c1826 c42e34 e2605a f8a898'),'A':hx('3a2804 6e4c08 a8780e dca426 f6cc56 fde896 fffbe0')}[kind]
    lv=h*(1-fill)*.92+8;v=.46+.22*np.sqrt(np.clip(1-(X/np.maximum(hw,1))**2,0,1))-.22*X/(w/2)+.05*np.sin(Y*.22+X*.06);e=ramp(np.clip(.62-.20*X/(w/2)+.10*np.sin(Y*.1+X*.1),0,.99),hx('5a6a80 8496aa b0c0ce d6e2ea f4fafc'),.8)
    im=ramp(np.clip(v,0,.99),pal,.8);c[k]=np.where((Y<lv)[...,None],e,im)[k];q=k&(np.abs(Y-lv)<1.3);c[q]=pal[-1];c[ring]=(196,210,222)
    q=k&(np.abs(X+hw*.72)<2.4)&(Y>12)&(Y<h-22);c[q&(b<.85)]=(255,255,255)
    for x in(-12,10):q=(np.abs(X-x)<4)&(Y>=h-2)&(Y<h+18);c[q]=(210,222,230);m|=q;q=(np.abs(X-x)<5.5)&(Y>h+10)&(Y<h+18);c[q]=(80,150,220) if x<0 else (230,232,236);m|=q
    m|=k|ring;L=(np.abs(X)<hw-8)&(np.abs(Y-h*.46)<(24 if kind!='A' else 30));c[dil(L,3)&k]=(40,40,56);c[L]=(244,240,226)
    q=dil(m)&~m;c[q]=(8,10,20);m=m|q;t_={'S':('SALINE',),'B':('BLOOD',),'A':('ANTI-','BIOTIC')}[kind];xc=w//2+6;yc=16+int(h*.46)
    for i,s in enumerate(t_):tx(c,xc,yc+(0 if len(t_)==1 else -13+26*i),s,(24,40,90) if kind!='B' else (150,14,28))
    return c,m
BAG={k:[_bag(k,f) for f in np.linspace(1,.25,7)] for k in 'SBA'}
def bag(im,kind,x,y,rot=0.,used=0.,sc=1.):
    """x,y = the hook"""
    c,m=BAG[kind][int(cl(used)*6)];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,10),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-10;a=cv2.warpAffine(c,A,(im.shape[1],im.shape[0]),flags=0);q=cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0;s=np.roll(np.roll(q,8,0),7,1)&~q;im[s]=(im[s]*.6).astype(np.uint8);im[q]=a[q]
    r=math.radians(rot);d=(h-10)*sc;return x+math.sin(r)*d-12*sc,y+math.cos(r)*d
def tube(im,p,col,w=4):
    q=[np.round(np.array(p)).astype(np.int32)];cv2.polylines(im,q,False,(10,14,26),w+3);cv2.polylines(im,q,False,col,w);cv2.polylines(im,[q[0]-np.array([1,1])],False,tuple(min(255,int(c*1.3+40)) for c in col),1)
def spaste(im,d,x,y,sc=1.,rot=0.,flip=False,shadow=True):
    a,m=d['im'],d['m']
    if flip:a,m=a[:,::-1],m[:,::-1]
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;S_=(im.shape[1],im.shape[0]);a=cv2.warpAffine(np.ascontiguousarray(a),A,S_,flags=0);q=cv2.warpAffine(np.ascontiguousarray(m).astype(np.uint8),A,S_,flags=0)>0
    if shadow:s=np.roll(np.roll(q,8,0),7,1)&~q;im[s]=(im[s]*.6).astype(np.uint8)
    im[q]=a[q];return q
# ------------------------------------------------ the ward at night: same city in the window
def _ward():
    v=.40+.05*noise(H,W,30,3)+.02*noise(H,W,1.2,4)-.10*(Y_/H)-.12*np.clip((X_-60)/260,0,1);im=ramp(np.clip(v,0,.99),hx('0c0a20 161234 221c4a 302a62 423c7c 5a5698 7e7cb6'),.8).astype(np.uint8)
    x0,x1,y0,y1=176,292,64,232;c=cv2.resize(CT['im'][0][10:250,20:186],(x1-x0,y1-y0),interpolation=0);im[y0-8:y1+12,x0-8:x1+8]=(10,8,22);im[y0-6:y1+6,x0-6:x1+6]=(116,122,166);im[y0-6:y0-4,x0-6:x1+6]=(180,186,220);im[y0:y1,x0:x1]=c
    im[y0:y1,(x0+x1)//2-2:(x0+x1)//2+3]=(98,104,148);im[(y0+y1)//2-2:(y0+y1)//2+2,x0:x1]=(98,104,148);im[y1+6:y1+14,x0-14:x1+8]=(136,142,186);im[y1+14:y1+16,x0-14:x1+8]=(10,8,22)
    k=(np.abs(Y_-318)<3);im[k]=(98,96,150);im[(Y_>321)]=(im[Y_>321]*.72).astype(np.uint8);return im
WARD=_ward()
def _bed():
    im=WARD.copy();k=(Y_>250)&(Y_<470)&(np.abs(X_-150)<142);im[dil(k,5)]=(8,8,18);im[k]=ramp(np.clip(.52-.0009*(X_-20)+.04*noise(H,W,14,2),0,.99),hx('1c2a4a 2c4270 40609a 5c82bc 84a8d8 b4d0ee'),.8)[k];im[k&(np.abs(Y_-256)<2)]=(180,210,240)
    e=np.abs((X_-150)/126.)**3+np.abs((Y_-350)/78.)**3;k=e<1;v=.70-.10*(X_-150)/126-.16*(Y_-350)/78+.06*noise(H,W,9,6)-.35*np.exp(-((X_-150)**2/(2*70**2)+(Y_-346)**2/(2*52**2)))*.6;im[dil(k,5)]=(14,16,34);im[k]=ramp(np.clip(v,0,.99),hx('4a5478 6e7aa2 98a4c8 c0cae4 e0e8f6 f8fbff'),.8)[k]
    k=Y_>456;im[k]=ramp(np.clip(.5+.10*np.sin(X_*.05+Y_*.04+1.2*noise(H,W,20,7))+.03*noise(H,W,2,3)-.0010*(X_-150),0,.99),hx('0e3a40 17565c 24767a 3a9a9a 66bcb8 a4dcd6'),.8)[k];im[(np.abs(Y_-456)<1.5)]=(8,20,28);return im
BED=_bed();BUST=Man('bust')
def blink(t):return 0. if (t*.41+.2)%1>.955 else 1.
def pale(a,m,k):
    l=a.astype(float)@np.array([.3,.59,.11]);sk=m&(a[...,0]>a[...,2].astype(int)+18);g=l[...,None]*np.array([1.02,.98,.92])+np.array([14,16,18]);o=a.astype(float);o[sk]=(o*(1-k)+g*k)[sk];return np.clip(o,0,255).astype(np.uint8)
def man(im,x,y,sc,t,pl=0.,rot=0.,sweat=0,**k):
    """x,y = point between the eyes"""
    a=BUST.draw(**k);m=BUST.m;ex,ey=BUST.px(0,806)
    if pl:a=pale(a,m,pl)
    if sweat:
        a=a.copy()
        for i,(sx,sy) in enumerate(((-34,846),(-14,858),(20,850),(42,838),(-52,800),(54,792),(6,842))):
            q,w=BUST.px(sx,sy-((t*7+i*5)%16));q,w=int(q),int(w);a[w:w+4,q:q+2]=(226,244,255);a[w+3:w+4,q:q+3]=(150,190,220)
    A=cv2.getRotationMatrix2D((ex,ey),rot,sc);A[0,2]+=x-ex;A[1,2]+=y-ey;S_=(im.shape[1],im.shape[0]);a=cv2.warpAffine(a,A,S_,flags=0,borderMode=cv2.BORDER_REPLICATE);q=cv2.warpAffine(m.astype(np.uint8),A,S_,flags=0)>0
    s=np.roll(np.roll(q,7,0),8,1)&~q;im[s]=(im[s]*.62).astype(np.uint8);im[dil(q)]=(14,8,18);im[q]=a[q];return q
def basin(im,x,y,t,g=1.):
    """steel bowl held up to him; what is inside only shows as a red shine"""
    pass
    e=((X_-x)/92.)**2;bt=y+62*np.sqrt(np.clip(1-e,0,1));k=(np.abs(X_-x)<92)&(Y_>y)&(Y_<bt);v=.42-.35*(X_-x)/92+.35*np.exp(-((X_-x+46)/12.)**2)-.15*(Y_-y)/62+.12*np.exp(-((X_-x-60)/9.)**2)
    im[dil(k,5)]=(8,10,20);im[k]=ramp(np.clip(v,0,.99),hx('1c2434 34425a 566a86 8296b0 b4c6d8 e2eef6 ffffff'),.8)[k]
    r=((X_-x)/98.)**2+((Y_-y)/15.)**2;im[(r<1.10)]=(8,10,20);im[r<1]=ramp(np.clip(.72-.3*(X_-x)/98,0,.99),hx('56687e 8a9cb2 c2d2e0 f2f8fc'),.7)[r<1]
    q=((X_-x)/89.)**2+((Y_-y-1)/10.5)**2<1;im[q]=ramp(np.clip(.40-.2*(Y_-y)/10+.10*np.sin(X_*.12+t*3)+.18*g,0,.99),hx('1a040c 3e0812 721018 aa2026 e04a3c ff8a62'),.9)[q]
    for s in(1,-1):spaste(im,HN['fist'],x+s*88,y+106,.74,-s*9,flip=s<0,shadow=False)
# ------------------------------------------------ gauges
def gauge(v,t,t0,lv,t1=1e9,y=24):
    """pressure in the vein in front of the liver"""
    y=int(lp(-64,y,ss(t,t0,t0+.16)*(1-ss(t,t1-.14,t1))));x,w,h=8,254,50
    if y+h<2:return
    a=max(0,y);hot=lv>.66;col=(255,70,72) if hot else (250,176,60) if lv>.36 else (80,226,160);fl=hot and int(t*7)%2;v[max(0,y+3):y+h+3,x+3:x+w+3]=(5,5,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(255,226,220) if fl else (120,132,176);v[a:y+h,x:x+w]=(12,14,34);v[a:max(0,y+2),x:x+w]=col
    if y>0:
        txt(v,(x+8,y+2),'VEIN PRESSURE',VT(32),(236,238,252));n=16;q=lv*n
        for i in range(n):xx=x+9+i*15;on=i<q;cc=(80,226,160) if i<6 else (250,176,60) if i<11 else (255,70,72);v[y+33:y+44,xx:xx+12]=cc if on else (34,38,66);v[y+33:y+35,xx:xx+12]=tuple(min(255,c+60) for c in cc) if on else (48,54,86)
def bpfall(v,t,t0,k,y=24):
    """his own blood pressure: a falling line, no number"""
    y=int(lp(-64,y,ss(t,t0,t0+.14)));x,w,h=8,254,62
    if y+h<2:return
    a=max(0,y);v[max(0,y+3):y+h+3,x+3:x+w+3]=(5,5,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(120,132,176);v[a:y+h,x:x+w]=(8,20,28);v[a:max(0,y+2),x:x+w]=(255,70,72)
    if y>0:
        v[y+28:y+h:10,x:x+w]=(16,40,48);txt(v,(x+8,y+1),'BLOOD PRESSURE',VT(32),(236,238,252));p=[]
        for i in range(236):
            u=i/236
            if u>k:break
            ph=(u*15)%1;p.append((x+8+i,int(y+36+15*u-(11*(1-.62*u))*max(0,math.sin(ph*math.pi*1.2))**1.4*(1 if ph<.83 else 0)+4)))
        if len(p)>1:cv2.polylines(v,[np.array(p,np.int32)],False,(255,96,92),2);cv2.circle(v,p[-1],3,(255,240,230),-1)
def clockf(im,x,y,r,h):
    """h hours gone, green sector"""
    d=np.hypot(X_-x,Y_-y);im[(np.hypot(X_-x-6,Y_-y-8)<r+9)]=(6,6,14);im[d<r+9]=(20,18,40);k=d<r+6;im[k]=ramp(np.clip(.6-.35*(X_-x+Y_-y)/(2*r),0,.99),hx('4a4680 7a76b0 b2b0da e6e6f8'),.8)[k];im[d<r]=(20,18,40);k=d<r-2;im[k]=ramp(np.clip(.82-.10*(X_-x+Y_-y)/(2*r),0,.99),hx('cfc6b0 e6decb f4efdf fdfaf0'),.7)[k]
    a=(np.degrees(np.arctan2(X_-x,-(Y_-y)))%360);k=(d<r-16)&(a<h*30);im[k&(bay(H,W)<.75)]=(98,214,160)
    for i in range(12):
        q=math.radians(i*30);c_,s_=math.sin(q),-math.cos(q);cv2.line(im,(int(x+c_*(r-13)),int(y+s_*(r-13))),(int(x+c_*(r-5)),int(y+s_*(r-5))),(30,26,50),4 if i%3==0 else 2)
    for ang,L,w,cc in((h*30,.55,7,(30,26,50)),(h*360,.78,4,(214,50,64))):q=math.radians(ang);cv2.line(im,(int(x),int(y)),(int(x+math.sin(q)*r*L),int(y-math.cos(q)*r*L)),cc,w)
    cv2.circle(im,(x,y),7,(30,26,50),-1);cv2.circle(im,(x,y),3,(255,214,110),-1)
# ------------------------------------------------ glass side view for the airway
def _glass():
    sk=SIDE['skin'];m=sk['m'];h,w=m.shape;yy,xx=np.mgrid[0:h,0:w];bg=ramp(np.clip(.28+.08*noise(h,w,26,4)+.32*np.exp(-(((xx-200)/150.)**2+((yy-330)/260.)**2)),0,.99),hx('070616 0e0c28 18143c 241e54 342c70'),.9).astype(np.uint8)
    l=cv2.GaussianBlur(((sk['im']@np.array([.3,.59,.11]))/255).astype(np.float32),(0,0),2.);d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);rim=np.clip(1-d/13,0,1);v=.05+.36*l+.42*rim**1.5+.025*noise(h,w,3,3);im=bg.copy();g=ramp(np.clip(v,0,.99),hx('120e34 1e1a54 2e2c78 44489e 646cc4 929ce2 c8d2f8'),.85);im[m]=g[m];im[m&(d<1.6)]=(190,200,255)
    q=SIDE['eso']['m'];im[q]=np.clip(SIDE['eso']['im'][q]*np.array([1.,.80,.80]),0,255).astype(np.uint8);q=SIDE['air']['m'];im[q]=np.clip(SIDE['air']['im'][q]*np.array([.62,.84,.95]),0,255).astype(np.uint8);return im
GLS=_glass()
def airway(t,k,cuff):
    im=GLS.copy();p=AIR['tube'];n=max(3,int(len(p)*.93*k));E=AIR['eso']
    for i in range(16):
        u=1-((i/16+t*.22)%1)*.80;x,y=E[int(u*199)];cell(im,x+2*math.sin(i*3),y,3.6,i*40+t*50,.8)
    glow(im,*E[70],60,(255,60,50),.38+.08*math.sin(t*8))
    q=[np.round(p[:n]).astype(np.int32)];cv2.polylines(im,q,False,(8,24,34),13);cv2.polylines(im,q,False,(96,214,206),9);cv2.polylines(im,[q[0]-np.array([1,2])],False,(226,255,250),2)
    x,y=p[0];cv2.rectangle(im,(int(x)-24,int(y)-9),(int(x)+4,int(y)+13),(8,24,34),-1);cv2.rectangle(im,(int(x)-22,int(y)-7),(int(x)+2,int(y)+11),(240,244,250),-1);cv2.rectangle(im,(int(x)-22,int(y)-7),(int(x)+2,int(y)-3),(255,255,255),-1)
    if cuff>0:
        x,y=p[232];M.blob(im,x,y,4+7*cuff,13*max(.3,cuff),hx('0c5a60 16868a 30b4b0 72dcd2 c4faf2'),(6,30,40),3,None,-22)
    if k>=1:                                # air goes in and out through the tube
        for i in range(9):u=((i/9+t*.9)%1);x,y=p[int(u*(len(p)*.92))];cv2.circle(im,(int(x),int(y)),2,(255,255,255),-1)
    return im
