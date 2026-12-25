"""drawing for the sofa children"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sofachildren']
from kit import *
import kit
HERE='/home/claude/px/vid/sofachildren/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
HK,SHF,BED,WK,DAU,CL,BR,PR=[pk(n) for n in('hook','shuf','bed','week','dau','cells','brain','prop')]
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;u8=lambda a:np.clip(a,0,255).astype(np.uint8);LG=np.array([.3,.59,.11]);TE=(20,150,138);AM=(236,170,40);RR=np.random.default_rng(7).random((600,6));GO=(250,190,70)
def paste(im,a,m,x=0,y=0,al=1.):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0 or al<=0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def pq(im,q,dx=0,dy=0,al=1.):paste(im,q['im'],q['m'],q['o'][0]+dx,q['o'][1]+dy,al)
def glow(im,x,y,r,k,col=(255,206,96)):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    d=np.hypot(X[:y1-y0,:x1-x0]+x0-x,Y[:y1-y0,:x1-x0]+y0-y)/r;q=np.tile(B8+.5,(h//8+1,w//8+1))[y0:y1,x0:x1]<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*.45+np.array(col)*.6)
def dust(im,t,n=24,col=(255,226,170)):
    h,w=im.shape[:2]
    for a,b,c_,d,e,_ in RR[:n]:
        x=int((a*w+t*(5+9*c_)+8*math.sin(t+d*6))%w);y=int((b*h-t*5*(.4+c_))%h)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
# ------------------------------------------------ living room
def kids(im,t,al,sc=1.,src=None):
    """soft, see-through children; al(i) 0..1 how far they are there"""
    for i in(2,1,0):
        a=al(i) if callable(al) else al
        if a<=0:continue
        q=HK['kids'][i][int(t*3.2+i*2)%6];x,y=q['o'];h,w=q['m'].shape;z=im[y:y+h,x:x+w];n=.5*np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]+.5*np.clip(.5+.25*noise(h,w,4,i+3),0,1);k=q['m']&(n<a*1.02);z[k]=u8(z[k]*.20+q['im'][k]*.80+np.array([14,12,4]))
        e=cv2.dilate(q['m'].astype(np.uint8),np.ones((3,3)))>0;e&=~q['m'];b=(np.indices((h,w)).sum(0)%2==0)&(n<a);z[e&b]=u8(z[e&b]*.4+np.array([255,240,200])*.6)
        if a<1:
            for j in range(16):
                r=RR[40+i*20+j];xx,yy=int(x+r[0]*w),int(y+h*r[1]-14*(1-a)*r[2])
                if 0<yy<im.shape[0]-2 and 0<xx<im.shape[1]-2 and r[3]<.9*math.sin(math.pi*cl(a)):im[yy-1:yy+2,xx]=(255,244,200);im[yy,xx-1:xx+2]=(255,244,200)
def room(t,al=0.,q=1.,freeze=False):
    im=HK['bg'].copy();dust(im,t,26)
    if callable(al) or al>0:kids(im,t,al)
    n=len(HK['man'])-1;d=HK['man'][int(round(cl(q)*n))];y=0 if freeze else round(.8*math.sin(t*2.1));pq(im,d,0,y);return im,d
def greyman(im,d,k):
    """colour drains from head to foot, k 0..1"""
    x,y=d['o'];h,w=d['m'].shape;yy=np.arange(h)[:,None]+1.5*np.sin(np.arange(w)*.5)[None];c=d['m']&(yy<k*(h+6)-3);z=im[y:y+h,x:x+w];g=(d['im']@LG)[...,None]*np.array([.80,.86,1.0])*.95+10;z[c]=u8(g)[c];e=d['m']&(np.abs(yy-k*(h+6)+3)<2.)&(0<k<1);z[e]=(226,240,255)
from oldman import Man as _M
_mn=_M('bust');
def _bl():
    a=HK['bg'].astype(np.float32);a=cv2.resize(a[150:430,20:180],(W,H),interpolation=cv2.INTER_LINEAR);a=cv2.GaussianBlur(a,(0,0),9);return u8(np.floor(a*.86/15+DZ[...,None])*15)
BLR=_bl()
def _refl():
    im=HK['bg'].copy();kids(im,0,1.);return cv2.resize(im[208:322,92:272],(90,57),interpolation=cv2.INTER_AREA)
RFL=_refl()
FX,FY=-40,14
def face(t,smile=.5,gaze=(0,0),kd=1.,worry=.35,nod=0.):
    """his face; round glasses with the children in them"""
    op=(1.,1.);
    if (t*.31+.55)%1<.045:op=(.1,.1)
    im=BLR.copy();dust(im,t,24);a=_mn.draw(open=op,gaze=gaze,brow=(.35,.35),worry=worry,smile=smile);b=int(round(1.4*math.sin(t*1.9)+nod));o=cv2.dilate(_mn.m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros(a.shape,np.uint8)+np.uint8([26,10,20]),o,FX,FY+b);paste(im,a,_mn.m,FX,FY+b)
    c=[_mn.px(s*37.,808.) for s in(-1,1)];r=int(27*_mn.s/1000)
    for j,(x,y) in enumerate(c):
        x,y=int(x+FX),int(y+FY+b);yy,xx=np.mgrid[-r:r+1,-r:r+1];D=np.hypot(xx,yy);ins=D<r-1;h=2*r+1
        rf=cv2.resize(RFL,(h+6,int(h*.62)),interpolation=cv2.INTER_AREA);rh=rf.shape[0];q=np.zeros((h,h,3));qm=np.zeros((h,h),bool);oy=int(h*.43);hh=min(rh,h-oy);q[oy:oy+hh]=rf[:hh,3:3+h];qm[oy:oy+hh]=True
        z=im[y-r:y+r+1,x-r:x+r+1];bb=np.tile(B8+.5,(h//8+1,h//8+1))[:h,:h];lo=np.clip((yy+r*.20)/(r*.22),0,1);k=ins&qm&(bb<kd*.92*lo);z[k]=u8(q*1.18+14)[k]
        gl=ins&(np.abs(xx+yy*.9+r*.75)<2.2)&(yy<0);z[gl]=(255,255,250);z[(D>=r-1)&(D<r+3.2)]=(34,18,26);z[(D>=r+.2)&(D<r+1.6)&(yy+xx<0)]=(196,120,70)
    (x0,y0),(x1,y1)=c;yy=int(y0+FY+b-2);cv2.line(im,(int(x0+FX+r+1),yy),(int(x1+FX-r-1),yy),(34,18,26),4);cv2.line(im,(int(x0+FX+r+2),yy-1),(int(x1+FX-r-2),yy-1),(196,120,70),1)
    for s,(x,y) in zip((-1,1),c):cv2.line(im,(int(x+FX+s*(r+1)),yy),(int(x+FX+s*(r+15)),yy-3),(34,18,26),4)
    return im
def pillcup(im,x,y):q=PR['cup'];m=q['m'];sh=np.zeros((H,W),bool);paste(im,np.zeros(q['im'].shape,np.uint8)+np.uint8([20,8,24]),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,x-m.shape[1]/2+4,y+5,.6);paste(im,q['im'],m,x-m.shape[1]/2,y)
# ------------------------------------------------ the week, seven windows
GOOD=[1,0,1,0,0,1,0];CELLS=[(30+(i%2)*128,40+(i//2)*118) for i in range(8)]
def _wall():
    j=np.floor(Y/9);u=(X+9*(j%2))%18;v=Y%9;im=ramp(np.clip(.42+.10*noise(H,W,14,2)+.05*np.sin(j*7.1+np.floor((X+9*(j%2))/18)*3.7)-.22*((u<1)|(v<1)),0,.99),hx('120a28 1e1238 2e1c4c 402a62 543a78 6a4c8c 8464a0'),.8)
    for i,(x,y) in enumerate(CELLS):
        cv2.rectangle(im,(x-8,y-8),(x+119,y+111),(14,8,24),-1);cv2.rectangle(im,(x-7,y-7),(x+118,y+110),(206,190,196),-1);cv2.rectangle(im,(x-7,y-7),(x+118,y-5),(240,230,232),-1);cv2.rectangle(im,(x-3,y-3),(x+114,y+106),(90,70,96),-1)
    return im
WALL=_wall()
def pane(i,t):
    w,h=112,104;g=GOOD[i];xx,yy=X[:h,:w],Y[:h,:w];b=DZ[:h,:w]
    if i in PC and PC[i][0]==int(t*10):return PC[i][1]
    if g:
        im=ramp(np.clip(.95-np.hypot(xx-86,yy-20)/120+.02*np.sin(xx*.8),0,.99),hx('a85c34 d08040 eca454 f8c870 fde49c fff6cc'),.8);cv2.circle(im,(90,18),9,(255,250,226),-1);q=WK['sharp%d'%(math.sin(t*1.3+i)>.55)];paste(im,q['im'],q['m'])
    else:
        im=ramp(np.clip(.42-.10*yy/h+.05*noise(h,w,9,3),0,.99),hx('1a2036 28304a 3a4460 505c78 6c7890 8c98aa'),.8)
        cv2.circle(im,(22,24),14,(24,26,44),-1);cv2.circle(im,(22,24),12,(206,210,218),-1);a=t*(5.2+i*.3)
        for L,sp in((9,1.),(6,.083*3)):cv2.line(im,(22,24),(int(22+L*math.sin(a*sp)),int(24-L*math.cos(a*sp))),(30,30,50),2)
        q=WK['lost%d'%(math.sin(t*.9+i)>.5)];z=u8((q['im']@LG)[...,None]*np.array([.62,.68,.82])*.75+q['im']*.25+14);paste(im,z,q['m'])
        n=FOG[int(yy[0,0]):h,:][:, (np.arange(w)+int(t*13+i*40))%300];n2=FOG[150:150+h][:,(np.arange(w)-int(t*8)+i*70)%300];f=np.clip(n*.55+n2*.55+.12,0,1);k=b<f*.80;im[k]=u8(im[k]*.35+np.array([172,182,200])*.62)
    im[:, w//2-2:w//2+1]=0 if 0 else im[:, w//2-2:w//2+1];PC[i]=(int(t*10),im);return im
PC={};FOG=np.clip(.35+.30*np.concatenate([(lambda a:a)(noise(300,300,11,5))],1),0,1)
DAYS=['MON','TUE','WED','THU','FRI','SAT','SUN']
def week(t,on=9.,lit=None):
    im=WALL.copy()
    for i,(x,y) in enumerate(CELLS):
        if i==7:
            im[y:y+104,x:x+112]=(26,18,40)
            for j in range(13):im[y+j*8:y+j*8+6,x+2:x+110]=(104,140,132);im[y+j*8:y+j*8+1,x+2:x+110]=(158,192,178)
            continue
        im[y:y+104,x:x+112]=pane(i,t) if i<on else (34,24,52)
        if GOOD[i] and i<on:
            for r_ in(9,12,15):cv2.rectangle(im,(x-r_,y-r_),(x+111+r_,y+103+r_),(250,196,100),1) if r_==9 else None
        yy=y+90;im[yy:yy+22,x-7:x+41]=(14,8,24);im[yy+1:yy+21,x-6:x+40]=(240,232,214);txt(im,(x+17,yy+11),DAYS[i],VT(32),(30,22,40),'mm')
    return im
# ------------------------------------------------ hall and bed
def shuffle(t,x=0,spd=1.):
    im=SHF['bg'].copy();dust(im,t,20);q=SHF['w'][int(t*spd*9)%8];fy=int(SHF['foot'][0][1])
    for i in range(9):
        xx=int(150+x-14-i*11);k=.8-.08*i
        if 0<xx<W-10:
            z=im[fy-2+(i%2)*5:fy+1+(i%2)*5,xx:xx+8];z[:]=u8(z*(1-.5*k))
    z=im[fy-2:fy+8,int(150+x-26):int(150+x+34)];kk=np.hypot(*(np.mgrid[-5:5,-30:30]/np.array([5,30])[:,None,None]))<1;kk=kk[:, :z.shape[1]];z[kk]=u8(z[kk]*.55);pq(im,q,x,0);return im
def bed(t,k):
    im=BED['bg'].copy();f=BED['f'][0] if k<0 else BED['f'][1+int(k)%7];pq(im,f);dust(im,t,16,(150,170,255));return im
# ------------------------------------------------ brain
def _tb(p,s,g=(150,230,150)):return bgd(p,s,g)
DEEP=_tb('03141a 06222a 0a323a 10464c 185c60',4)
_h=BR['head'];_ed=_h['m']&(cv2.erode(_h['m'].astype(np.uint8),np.ones((3,3)))==0);_ys,_xs=np.nonzero(BR['ctx']['m']);_r=np.random.default_rng(12);_i=_r.permutation(len(_ys));CP=[]
for j in _i:
    p=(int(_xs[j]),int(_ys[j]))
    if BR['ctx']['m'][max(0,p[1]-6):p[1]+7,max(0,p[0]-6):p[0]+7].all() and all(math.hypot(p[0]-q[0],p[1]-q[1])>17 for q in CP):CP.append(p)
    if len(CP)>=26:break
def lbody(im,x,y,r):
    if r<1:return
    x,y,r=int(x),int(y),int(round(r));cv2.circle(im,(x,y),r+2,(74,30,84),-1);cv2.circle(im,(x,y),r+1,(236,196,226),-1);cv2.circle(im,(x,y),r,(178,120,176),-1);cv2.circle(im,(x-(r>3),y-(r>3)),max(1,r-2),(250,224,244),-1)
def head(t,think=0.,ctx=1.):
    im=DEEP.copy();dust(im,t,26,(120,220,220));im[_h['m']&(DZ<.55)]=(22,84,92);im[_ed]=(130,232,226)
    for n in('stem','nig'):paste(im,BR[n]['im'],BR[n]['m'])
    paste(im,BR['cbl']['im'],BR['cbl']['m'],0,0,ctx);paste(im,BR['ctx']['im'],BR['ctx']['m'],0,0,ctx)
    if think>0:
        for i,(x,y) in enumerate(CP):
            k=ss(think*30,i,i+3);glow(im,x,y,13,.6*k*(.8+.2*math.sin(t*5+i)),(255,170,220));lbody(im,x,y,4*k)
    return im
_c,_l,_st,_cn=cv2.connectedComponentsWithStats(BR['nig2']['m'].astype(np.uint8));NC2=_cn[1+int(np.argmax(_st[1:,4]))]
_ny,_nx=np.nonzero(cv2.erode(BR['nig2']['m'].astype(np.uint8),np.ones((5,5)))>0);_q=np.random.default_rng(3).permutation(len(_ny));NP=[]
for j in _q:
    p=(int(_nx[j]),int(_ny[j]))
    if all(math.hypot(p[0]-q[0],p[1]-q[1])>12 for q in NP):NP.append(p)
    if len(NP)>=9:break
def stem(t,k):
    im=DEEP.copy();dust(im,t,26,(120,220,220))
    for n in('cbl2','stem2'):paste(im,BR[n]['im'],BR[n]['m'],0,0,.55 if n=='cbl2' else 1.)
    n=BR['nig2'];o=(cv2.dilate(n['m'].astype(np.uint8),np.ones((5,5)))>0);im[o&~n['m']]=(255,196,90) if math.sin(t*5)>-.3 else (220,150,70);paste(im,n['im'],n['m'])
    for i,(x,y) in enumerate(NP):lbody(im,x,y,4.6*ss(k*12,i,i+3))
    return im
def _nb(d,sc,x,y,dim,im):
    a=cv2.warpAffine(d['im'],np.float32([[sc,0,x],[0,sc,y]]),(W,H),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),np.float32([[sc,0,x],[0,sc,y]]),(W,H),flags=0)>0;im[m]=u8(a[m]*dim+np.array([4,22,28])*(1-dim)*2)
def _back(k,s1):
    im=DEEP.copy();r=np.random.default_rng(s1)
    for i in range(26):p=bez([(r.uniform(-40,340),-10),(r.uniform(0,300),160),(r.uniform(0,300),340),(r.uniform(-40,340),530)],40);cv2.polylines(im,[p.astype(np.int32)],False,tuple(int(v) for v in np.array([22,82,88])+r.integers(-12,12)),1+(i%3==0))
    d=CL[k][-1];_nb(d,.55,-40,-60,.42,im);_nb(d,.60,190,250,.46,im);return im
NB={k:_back(k,i+3) for i,k in enumerate('cm')}
def cell(t,k='c',g=1.):
    im=NB[k].copy();dust(im,t,34,(150,240,230));L=CL[k];d=L[int(round(cl(g)*(len(L)-1)))];dx,dy=1.8*math.sin(t*1.1),1.8*math.cos(t*.9);paste(im,d['im'],d['m'],dx,dy)
    for i in range(5):                # small signals run along the branches
        u=(t*.6+i/5)%1;x=150+dx+4*math.sin(u*9);y=(300+dy+u*190) if i%2 else (150-u*150+dy)
        if 4<y<H-4:glow(im,x,y,9,.8,(255,226,150));im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(255,246,210)
    return im
# ------------------------------------------------ the gap: drops and cups
CUY=232;CT=[(x,y+CUY) for x,y in CL['cups']['top']];SYB=bgd('050a1e 0a1430 122046 1a2e5c',8,(150,300,120));GD=(hx('5a2c06 a05c10 dc9420 f6c44a fde890 fffbe0'))
def oil(im,x,y,r=6,st=1.):
    """golden oil drop"""
    x,y=int(x),int(y);p=np.array([(x,y-int(r*2.0*st)),(x+r-1,y-1),(x-r+1,y-1)]);cv2.fillPoly(im,[p+[0,-1]],(74,34,6));cv2.circle(im,(x,y),r+1,(74,34,6),-1);cv2.fillPoly(im,[np.array([(x,y-int(r*1.6*st)),(x+r-2,y-1),(x-r+2,y-1)])],(222,146,30));cv2.circle(im,(x,y),r-1,(222,146,30),-1);cv2.circle(im,(x-1,y-1),max(1,r-3),(250,206,84),-1);cv2.circle(im,(x-2,y-2),1,(255,252,226),-1)
def syn(t,D_,lids=(),hold=4):
    """D_ drops [(t0,cup,blocked)], lids [(t0,cup)] (tab land time)"""
    im=SYB.copy();dust(im,t,34,(150,190,255));e=CL['end'];b=1.2*math.sin(t*1.6);paste(im,e['im'],e['m'],0,30+b)
    for i in range(hold):x,y=e['ves'][i];oil(im,x,y+33+b,5,.8)
    c=CL['cups'];ga=[0]*4
    for t0,k,bl in D_:
        q=(t-t0-.46)
        if not bl and q>0:ga[k]=max(ga[k],math.exp(-q*1.6))
    for k,g in enumerate(ga):glow(im,CT[k][0],CT[k][1]+18,46,.75*g,(255,206,90))
    paste(im,c['im'],c['m'],0,CUY)
    q=CUY+238;im[q:]=im[q-(H-q):q][::-1]
    for k,g in enumerate(ga):
        if g>.05:cv2.ellipse(im,(int(CT[k][0]),int(CT[k][1])),(17,5),0,0,360,(222,150,36),-1);cv2.ellipse(im,(int(CT[k][0])-4,int(CT[k][1])-1),(8,2),0,0,360,(255,236,150),-1)
    for t0,k in lids:
        q=t-t0
        if q>-.42:
            if q<0:u=(q+.42)/.42;y=lp(-60,CT[k][1]-4,u*u);d=CL['tab'][1+int(u*4.9)%5]
            else:y=CT[k][1]-4-7*abs(math.sin(q*13))*math.exp(-q*9);d=CL['tab'][0]
            m=d['m'];paste(im,d['im'],m,CT[k][0]-40,y-40)
            if 0<=q<.25:
                for j in range(6):a=j/6*6.28;xx,yy=CT[k][0]+(26+60*q)*math.cos(a),y+(8+22*q)*math.sin(a);cv2.circle(im,(int(xx),int(yy)),1,(230,236,255),-1)
    for t0,k,bl in D_:
        q=(t-t0)/.46;x1,y1=CT[k];x0,y0=lp(150,x1,.72),228
        if 0<=q<1:oil(im,lp(x0,x1,q),lp(y0,y1-(14 if bl else 0),q*q),6,1+.5*q)
        elif bl and 1<=q<3.2:
            z=(q-1)*.46;s=-1 if k<2 else 1;xx=x1+s*78*z+(6*s);yy=y1-14-120*z+300*z*z;oil(im,xx,yy,5,.7)
            for j in(-1,1):cv2.circle(im,(int(x1+j*70*z),int(y1-12-60*z+300*z*z)),2,(246,190,70),-1)
    return im
def inset(v,t,x,y,r,mv=1.,gk=0.,ph=0.):
    """little round picture: the man, walking when the oil gets through"""
    a=SHF['bg'][95:425,30:275].copy();q=SHF['w'][int(ph)%8];im=SHF['bg'].copy();pq(im,q);T_=min(k['o'][1] for k in SHF['w']);a=im[T_-10:T_+238,26:274];a=cv2.resize(a,(2*r+1,2*r+1),interpolation=cv2.INTER_AREA)
    if gk>0:g=(a@LG)[...,None]*np.array([.80,.86,1.]);a=u8(a*(1-gk)+g*gk)
    c=a;yy,xx=np.mgrid[-r:r+1,-r:r+1];D=np.hypot(xx,yy);z=v[y-r:y+r+1,x-r:x+r+1]
    k=D<=r;z[k]=c[k];z[(D>r-3)&k]=(250,190,70) if gk<.5 else (150,160,180);z[(D>r-1)&k]=(20,12,26)
def gauge(v,t,L,y=24):
    """dopamine as oil left in a glass tube"""
    x,w,h=12,246,34;v[y+3:y+h+3,x+3:x+w+3]=(5,5,12);v[y-2:y+h+2,x-2:x+w+2]=(196,150,80);v[y:y+h,x:x+w]=(12,16,40);txt(v,(x+8,y+h//2+1),'DOPAMINE',VT(32),(250,236,206),'lm')
    a,b=x+122,x+w-9;v[y+8:y+h-8,a:b]=(34,40,70);n=int((b-a)*L)
    if n>0:
        xx=np.arange(a,a+n);v[y+8:y+h-8,a:a+n]=(222,146,30);v[y+9:y+12,a:a+n]=(255,226,130)
        for i in range(3):e=a+int((i*31+t*14)%max(1,n));v[y+16:y+18,e:e+2]=(255,240,180)
        v[y+8:y+h-8,a+n-1:a+n+1]=(255,240,190)
def panelchk(v,t,t0,items,y=24):
    k=ss(t,t0,t0+.18);h=int((16+30*len(items))*k)
    if h<8:return
    x,w=36,198;v[y+4:y+h+4,x+4:x+w+4]=(10,8,14);v[y-2:y+h+2,x-2:x+w+2]=(18,16,24);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+5,x:x+w]=TE
    for i,(s,a,b) in enumerate(items):
        yy=y+24+30*i
        if yy+14>y+h or t<a:continue
        cv2.rectangle(v,(x+10,yy-9),(x+28,yy+9),(30,26,40),2);txt(v,(x+38,yy+1),s,VT(32),(22,18,30),'lm')
        if t>b:q=cl((t-b)/.15);p=[(x+12,yy-1),(x+18,yy+6),(x+31,yy-13)];cv2.line(v,p[0],p[1],TE,4);cv2.line(v,p[1],(int(lp(p[1][0],p[2][0],q)),int(lp(p[1][1],p[2][1],q))),TE,4)

_T=min(k['o'][1] for k in SHF['w'])-8;_f=94/250.;_sw=int(300*_f)
def strip(t,x):
    f=lambda a:cv2.resize(a[_T:_T+255],(_sw,96),interpolation=cv2.INTER_AREA)
    a=f(shuffle(t,x));b=f(SHF['bg']);n=(246-_sw)//2+1;return np.concatenate([b[:,:n][:,::-1],a,b[:,-n:][:,::-1]],1)[:,:246]
