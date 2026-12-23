"""places and people for the two stiff mornings"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/kettleclock']
from kit import *
import kit
from facepe import paint
import types
HERE='/home/claude/px/vid/kettleclock/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
HN,FC,PR,JT=pk('hand'),pk('face'),pk('prop'),pk('joint')
_s=open(HERE+'bk_face.py').read();_g={'np':np,'B8':B8};exec(_s[_s.index('def seg('):_s.index("if __name__")],_g);age,glasses=_g['age'],_g['glasses']
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;GR=(20,150,138);u8=lambda a:np.clip(a,0,255).astype(np.uint8);RR=np.random.default_rng(7).random((400,5))
def paste(im,a,m,x=0,y=0,al=1.):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def shadow(im,m,x,y,k=.62,col=(.50,.46,.58),lo=0,hi=H):
    x,y=int(round(x)),int(round(y));z=np.zeros((H,W),bool);h,w=m.shape;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1>x0 and y1>y0:z[y0:y1,x0:x1]=m[y0-y:y1-y,x0-x:x1-x]
    z&=(DZ<k)&(Y>=lo)&(Y<hi);im[z]=u8(im[z]*np.array(col))
def resz(a,m,s):sz=(max(1,int(m.shape[1]*s)),max(1,int(m.shape[0]*s)));return cv2.resize(a,sz,interpolation=0),cv2.resize(m.astype(np.uint8),sz,interpolation=0)>0
def dust(im,t,n=24,col=(255,236,206)):
    for a,b,c_,d,e in RR[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.3:im[y,x]=u8(im[y,x]*.35+np.array(col)*.65)
# ------------------------------------------------- the two beds, seen from the pillow
def _quilt():
    """hand-sewn patchwork, warm"""
    a=np.radians(-7);x=X*np.cos(a)-Y*np.sin(a)+7*np.sin(Y*.022+1);y=X*np.sin(a)+Y*np.cos(a)+7*np.sin(X*.025);s=52.;i,j=np.floor(x/s).astype(int),np.floor(y/s).astype(int);fx,fy=x/s-i,y/s-j;P=[hx(p) for p in('3e1c10 74401c b06c2c d89a48 f0c880','36101a 6a1e28 9e3a36 c86450 ecA084','3c2c16 6c5628 a08840 ccb468 ece0a4','10282c 20484a 3c7470 6aa294 a8ccb8','3a1a30 6a3450 9c5a70 c88890 eec0b8')]
    puff=1-((2*fx-1)**4+(2*fy-1)**4)*.5;f=.36+.34*puff+.12*np.sin(x*.045+y*.03+2*noise(H,W,40,3))+.05*noise(H,W,3,4)+.10*(1-X/W);im=np.zeros((H,W,3),np.uint8)
    for k,p in enumerate(P):
        q=((i*2+j*3)%5)==k;pt=.0
        if k==0:pt=-.16*((np.hypot((fx*4)%1-.5,(fy*4)%1-.5)<.22))
        if k==1:pt=.14*(((fx*6).astype(int)+(fy*6).astype(int))%2)
        if k==2:pt=-.14*((fx*7)%1<.28)
        if k==3:pt=.16*(np.hypot((fx*3)%1-.5,(fy*3)%1-.5)<.20)
        im[q]=ramp(np.clip(f+pt,0,.99),p,.9)[q]
    e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy))*s;k=e<1.5;im[k]=u8(im[k]*.48);k=(e>3)&(e<4.3)&(((x+y).astype(int)//3)%2==0);im[k]=(255,244,222);return im
def _duvet():
    """cool striped cotton, first light"""
    f=.44+.17*np.sin(X*.030+Y*.055+1.6*noise(H,W,42,7))+.10*np.sin(X*.085-Y*.03+2.2*noise(H,W,24,9))+.04*noise(H,W,3,8)+.12*(1-X/W);im=ramp(np.clip(f,0,.99),hx('101c34 1c3452 2f5274 4c7694 78a0b4 acc8d0 dceae8'),.9);w=6*np.sin(Y*.03+1)+5*noise(H,W,40,2);s=(X+w)%34;k=s<7;im[k]=ramp(np.clip(f+.16,0,.99),hx('2a2444 463c66 6c5e8c 9a8cb0 c8bcd2 f0e8f0'),.9)[k];k=(s>9)&(s<10.2);im[k]=u8(im[k]*.7);return im
QU,DU=_quilt(),_duvet()
def light(im,t,k,col,lo,hi,sp=6.):
    """a bar of sun that slides across the bed"""
    u=(X+Y*.55-60-t*sp)%420;g=(((u<74)|((u>88)&(u<150)))&(Y>=lo)&(Y<hi))&(DZ<k);im[g]=u8(im[g]*.80+np.array(col)*.34)
def ring(v,x,y,t,q,col=(255,230,130)):
    for s in(-1,1):
        for i in range(3):
            r=24+i*8+4*math.sin(t*50);a0=(200 if s<0 else 300)
            cv2.ellipse(v,(int(x),int(y)),(int(r+8),int(r)),0,a0,a0+40,col,2)
def aclock(im,x,y,mins,t=0,rg=0.,big=False,al=1.):
    """red twin-bell clock, centre x,y"""
    a,m,(cx,cy)=PR['clock' if big else 'clocks'];s=58. if big else 41.;dx=(2.2*math.sin(t*95)) if rg else 0;dy=(1.2*math.cos(t*83)) if rg else 0;x+=dx;y+=dy;shadow(im,m,x-cx+7,y-cy+9);paste(im,a,m,x-cx,y-cy);c=(int(round(x)),int(round(y)))
    for an,r,th in((mins/720*6.2832,.25,3),(mins/60*6.2832,.39,2)):e=(int(round(x+r*s*math.sin(an))),int(round(y-r*s*math.cos(an))));cv2.line(im,c,e,(40,16,24),th)
    cv2.circle(im,c,2,(200,50,50),-1)
    if rg:ring(im,x,y-.45*s,t,rg)
def hm(m):m=int(m+1e-6);return f'{m//60}:{m%60:02d}'
def dclock(im,x,y,mins,t=0,rg=0.,col=(110,255,226)):
    """black LED bedside clock"""
    if rg:x+=1.8*math.sin(t*95);y+=1.*math.cos(t*83)
    x,y=int(round(x)),int(round(y));w,h=37,21;z=np.zeros((H,W),bool);z[max(0,y-h+8):y+h+9,max(0,x-w+6):x+w+9]=True;z&=DZ<.6;z=z[:im.shape[0],:im.shape[1]];im[z]=u8(im[z]*.45);cv2.rectangle(im,(x-w,y-h),(x+w,y+h),(8,8,16),-1);cv2.rectangle(im,(x-w+1,y-h+1),(x+w-1,y+h-1),(52,56,78),-1);cv2.rectangle(im,(x-w+3,y-h+4),(x+w-3,y+h-3),(24,26,40),-1);cv2.rectangle(im,(x-w+5,y-h+6),(x+w-5,y+h-5),(4,16,20),-1);im[y-h+2:y-h+3,x-w+3:x+w-3]=(130,138,164)
    for i in range(y-h+7,y+h-5,3):im[i,x-w+5:x+w-5]=(8,30,34)
    s=hm(mins);on=not(rg and int(t*9)%3==2);txt(im,(x+1,y+1),s,VT(32),col if on else (30,92,88),'mm')
    if rg:ring(im,x,y-10,t,rg,(150,255,236))
OY=dict(oa=42,ra=258)
def frame_of(kind,k):L=HN[kind+'L'];kk=k/(1. if kind=='oa' else .62);return int(round(cl(kk)*(len(L)-1)))
def pair(im,t,kind,k,y0,lo=0,hi=H,ox=5,trem=0.,kr=None):
    """both hands of one woman, her own view"""
    for sd in('L','R'):
        q=HN[kind+sd][frame_of(kind,k if sd=='L' or kr is None else kr)];x=ox if sd=='L' else W-160-ox;x+=trem*1.1*math.sin(t*43+(sd=='R')*2);y=y0+trem*.9*math.cos(t*51+(sd=='R'))+1.0*math.sin(t*2.1+(sd=='R'));mm=q['m'];h=min(262,int(hi-y));yy=int(round(y));shadow(im,mm[:h],x+9,yy+12,.60,lo=lo,hi=hi);paste(im,q['im'][:h],mm[:h],x,yy)
def pix(kind,sd,k,f,j,y0,ox=5):p=HN[kind+sd][frame_of(kind,k)]['jp'][f][j];return (p[0]+(ox if sd=='L' else W-160-ox),p[1]+y0)
SP=260
def split(t,ka,kb,ma,mb,ra=0.,rb=0.,ta=0.,tb=0.,dim=(0,0)):
    im=QU.copy();im[SP:]=DU[SP:];light(im,t,.55,(255,214,140),0,SP);light(im,t+9,.34,(200,214,236),SP,H);aclock(im,150,92,ma,t,ra);dclock(im,150,305,mb,t,rb);pair(im,t,'oa',ka,OY['oa'],0,SP,trem=ta);pair(im,t,'ra',kb,OY['ra'],SP,H,trem=tb)
    for i,(a,b) in enumerate(((0,SP),(SP,H))):
        if dim[i]>0:im[a:b]=u8(im[a:b]*(1-.66*dim[i]))
    im[SP-4:SP+4]=(20,12,22);im[SP-2:SP+2]=(244,204,120);im[SP-2:SP-1]=(255,240,196);return im
def bed(t,kind,k,mins,trem=0.,kr=None,rg=0.,clk=True,y0=222,dark=0.):
    """one woman only, full frame"""
    im=(QU if kind=='oa' else DU).copy();light(im,t,.55 if kind=='oa' else .36,(255,214,140) if kind=='oa' else (206,218,238),0,H);dust(im,t)
    if dark:im=u8(im*(1-dark))
    if clk:(aclock if kind=='oa' else dclock)(im,150,170 if kind=='oa' else 168,mins,t,rg)
    pair(im,t,kind,k,y0,trem=trem,kr=kr);return im
def big(t,kind,bg=None,dx=0,dy=0):
    im=((QU if kind=='oa' else DU) if bg is None else bg).copy();im=u8(im*.80);light(im,t,.5,(255,214,140) if kind=='oa' else (206,218,238),0,H);dust(im,t);q=HN[kind+'B'];b=1.2*math.sin(t*2);shadow(im,q['m'],dx+14,dy+16+b);paste(im,q['im'],q['m'],dx,dy+b);return im
# ------------------------------------------------- faces
def _room(warm):
    im=np.zeros((H,W,3));t_=(Y/H)[...,None];A,B_=((214,150,112),(150,84,84)) if warm else ((64,76,112),(38,44,80));im[:]=np.array(A)*(1-t_)+np.array(B_)*t_
    x0,x1=(190,340) if warm else (-40,96);w=(X>x0)&(X<x1)&(Y<250);g=np.clip(Y/250,0,1)[...,None];C_=((255,196,120),(255,236,184)) if warm else ((120,140,180),(196,196,206));im[w]=(np.array(C_[0])*(1-g)+np.array(C_[1])*g)[w];fr=(250,226,190) if warm else (150,160,190)
    for xx in(x0,x1,(x0+x1)/2):im[(np.abs(X-xx)<4)&(Y<254)]=fr
    for yy in(120,250):im[(np.abs(Y-yy)<4)&(X>x0-4)&(X<x1+4)]=fr
    if warm:
        k=(X<176)&(((X*.5).astype(int)%22)<2);im[k]*=.88
        for cx,cy,r in((70,96,34),(118,190,22)):im[(np.abs(X-cx)<r+5)&(np.abs(Y-cy)<r*1.25+5)]=(120,66,40);im[(np.abs(X-cx)<r)&(np.abs(Y-cy)<r*1.25)]=(238,214,176)
    im=cv2.GaussianBlur(np.clip(im,0,255).astype(np.float32),(0,0),3.4);n=noise(H,W,9,4)[...,None];im*=1+.03*n;s=14.;return u8(np.floor(im/s+DZ[...,None])*s)
RM=dict(OA=_room(True),RA=_room(False))
def _ext(a,m,n=0):return a,m
def face_im(k,t,eye=1.,worry=.4,gaze=(0,0),smile=0.):
    d=FC[k]
    if (t*.29+(.2 if k=='OA' else .6))%1<.045:eye=.06
    a=paint(d['im'],d['P'].astype(float),d['face'],eye*(.70 if k=='OA' else 1.),worry,gaze,1.,0.,smile)
    if k=='OA':a=glasses(age(a,d['P'],d['face']),d)
    return a,d['m']
def face(t,k,ks=None,dy=-4,trem=0.,hy=300,**kw):
    """portrait; ks = how far the raised hands close (None = no hands)"""
    im=RM[k].copy();dust(im,t);a,m=face_im(k,t,**kw);b=int(round(1.2*math.sin(t*2)));y=dy+b;m=m.copy();m[466:]=False;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;paste(im,np.zeros((H,W,3),np.uint8)+np.array([26,12,24],np.uint8),o,0,y);paste(im,a,m,0,y);z=466+y
    if z<H:im[z:]=im[z-1:z]
    if ks is not None:pair_out(im,t,k.lower(),ks,hy,trem)
    return im
def pair_out(im,t,kind,k,y0,trem=0.):
    """she holds her hands up to us: thumbs outward"""
    for sd in('R','L'):q=HN[kind+sd][frame_of(kind,k)];x=(-6 if sd=='R' else W-154)+trem*math.sin(t*43+(sd=='R')*2);y=y0+trem*math.cos(t*51)+1.5*math.sin(t*2.1+(sd=='R'));shadow(im,q['m'],x+8,y+10,.6);paste(im,q['im'],q['m'],x,y)
# ------------------------------------------------- kitchen
def _kit():
    im=np.zeros((H,W,3),np.uint8);v=.60+.10*noise(H,W,20,3)+.16*(1-X/W)-.10*Y/H;im[:]=ramp(np.clip(v,0,.99),hx('8a4e34 b87450 dc9c70 f0c298 fbe2c2 fff4e2'),.9);s=38;gx,gy=(X%s),(Y%s);k=(gx<2)|(gy<2);im[k]=u8(im[k]*.72);k=((gx>=2)&(gx<4))|((gy>=2)&(gy<4));im[k]=u8(im[k]*1.08+6);i,j=(X//s).astype(int),(Y//s).astype(int);q=((i*7+j*5)%6==0)&(np.abs(gx-19)+np.abs(gy-19)<11);im[q]=ramp(np.clip(v-.12,0,.99),hx('1c4a4a 2e6e68 52948a 88bcae c2ded0'),.9)[q]
    c=Y>430;im[c]=ramp(np.clip(.50+.16*np.sin(X*.02+Y*.25+2*noise(H,W,30,4))+.08*noise(H,W,4,3)-.002*(Y-430),0,.99),hx('3a1c10 5e3018 8a4c24 b47038 d89a58 f0c488'),.9)[c];im[428:432]=(60,28,18);im[432:434]=(250,214,160);return im
KIT=_kit()
def tap(im,x,y):
    P=[(x-150,y-46),(x-60,y-46),(x-22,y-44),(x-4,y-30),(x,y-8)];p=[np.array(bez(P,30) if len(P)==4 else P,np.int32)];p=[np.array([(x-160,y-40),(x-40,y-40),(x-18,y-37),(x-6,y-28),(x,y-12)],np.int32)]
    for th,c in((23,(18,16,28)),(19,(98,108,124)),(13,(150,162,176)),(5,(226,236,242))):cv2.polylines(im,[p[0]-(np.array([1,3]) if th==5 else 0)],False,c,th)
    cv2.rectangle(im,(x-13,y-14),(x+13,y+2),(18,16,28),-1);cv2.rectangle(im,(x-11,y-13),(x+11,y),(130,142,158),-1);cv2.rectangle(im,(x-8,y-13),(x-5,y),(230,240,246),-1)
def stream(im,x,y0,y1,t):
    if y1<=y0:return
    for y in range(int(y0),int(y1)):
        w=5.5+1.2*math.sin(y*.22-t*30)+.8*math.sin(y*.5-t*44);xc=x+.8*math.sin(y*.13-t*20);a,b=int(xc-w),int(xc+w);im[y,a-1:b+2]=(30,84,120);im[y,a:b+1]=(134,206,232);im[y,a+2:a+4]=(240,252,255)
        if (y*7+int(t*300))%23<6:im[y,b-3:b]=(92,170,214)
def steam(im,x,y,t,k=1.,n=26):
    for i in range(n):
        a,b,c_,d,e=RR[200+i];p=(t*.42*(.7+.6*c_)+a)%1;xx=x+20*math.sin(t*1.3+b*7+p*5)*(p+.2)+(d-.5)*26;yy=y-p*170;r=5+15*p;q=(np.hypot(X-xx,Y-yy)<r)&(DZ<.34*k*(1-p));im[q]=u8(im[q]*.45+np.array([255,250,240])*.55)
def kettle(t,fill=0.,grip=True,lift=0.,open_=True,st=0.):
    im=KIT.copy();light(im,t,.42,(255,226,160),0,430);dust(im,t);a,m=PR['kettleo' if open_ else 'kettle'];x,y=2,int(178-lift);shadow(im,m,x+16,y+10);
    if open_:tap(im,104,y+62)
    paste(im,a,m,x,y)
    if fill>0:
        stream(im,104,y+64,lp(y+66,y+112,min(1,fill*6)),t)
        for i in range(10):q=(t*3.1+i*.37)%1;cv2.circle(im,(int(104+(RR[i,0]-.5)*52*q),int(y+110-22*q*(1-q)*4*RR[i,1]*1.3)),1,(220,246,255),-1)
    if st>0:steam(im,x+288,y+120,t,st)
    if grip:g=HN['grip'];ga,gm=g['im'],g['m'];gx,gy=x+84,y-176+3*math.sin(t*5)*(fill>0);shadow(im,gm,gx+8,gy+9);paste(im,ga,gm,gx,gy)
    return im
# ------------------------------------------------- her cardigan
def _knit():
    s=9.;c=np.floor(X/s);u=X/s-c;y=Y+np.abs(u-.5)*s*1.3;r=(y%8)/8;v=.66-.34*np.abs(r-.5)*2-.26*np.abs(np.abs(u-.5)*2-.5)+.10*noise(H,W,30,3)+.05*noise(H,W,3,2)+.10*(1-X/W);return v
def _card():
    v=_knit();im=ramp(np.clip(v,0,.99),hx('0a1030 141e50 243478 3a509e 5a74be 88a0da bccdf0'),.9);a=(X>128)&(X<190);rib=.60-.30*np.abs(((Y%7)/7)-.5)*2+.10*noise(H,W,20,5)+.08*np.sin((X-128)/62*3.14);im[a]=ramp(np.clip(rib,0,.99),hx('101850 1c2a6c 30448e 4a62ae 6e88cc 9cb2e4 d0def8'),.9)[a]
    for x in(128,190):k=(np.abs(X-x)<1.5);im[k]=(12,14,44)
    k=(X>190)&(X<202);im[k]=u8(im[k]*.62);k=(np.abs(X-133)<1)|(np.abs(X-185)<1);k&=((Y.astype(int)//4)%2==0);im[k]=(190,208,244);return im
CARD=_card();HOLE=(160,262)
def hole(im,x,y,o=0.):
    cv2.ellipse(im,(x,y),(17,int(6+4*o)),0,0,360,(200,214,246),-1)
    for i in range(14):a=i/14*6.283;cv2.line(im,(int(x+15*math.cos(a)),int(y+(5+4*o)*math.sin(a))),(int(x+20*math.cos(a)),int(y+(9+4*o)*math.sin(a))),(96,116,176),1)
    cv2.ellipse(im,(x,y),(13,int(2+4*o)),0,0,360,(8,8,28),-1)
def cardigan(t,q,slip):
    """q: button travels to the hole 0..1; slip: it jumps out again 0..1"""
    im=CARD.copy();light(im,t,.30,(200,214,244),0,H)
    for yy in(96,428):shadow(im,PR['b0'][1],HOLE[0]-28,yy-28,.7);paste(im,*PR['b0'],HOLE[0]-32,yy-32)
    hole(im,*HOLE,ss(q,.6,1)*(1-slip));L=HN['pinL'][0 if slip<.3 else 1 if slip<.7 else 2];R_=HN['pinR'][0];tr=1.3
    tip=lambda h:(np.array(h['jp'][2][3])+np.array(h['jp'][1][3]))/2
    a=np.array([lp(214,176,q),lp(300,HOLE[1]+2,q)]);b=a.copy()
    if slip>0:a=a+np.array([26*slip,10*slip]);b=np.array([lp(b[0],172,slip),lp(b[1],352,slip**1.6)+0*slip])+np.array([5*math.sin(slip*14)*(1-slip),0])
    a=a+np.array([tr*math.sin(t*39),tr*math.cos(t*47)]);bx,by=(a if slip==0 else b);bs='b1' if slip<.05 else ('b2','b1','b0')[min(2,int(slip*3))]
    cv2.line(im,(226,330),(int(bx),int(by)),(236,228,210),1);c=np.array([96,300])+np.array([tr*math.sin(t*35+2),tr*math.cos(t*41)]);p=c-tip(R_);shadow(im,R_['m'],p[0]+8,p[1]+12);paste(im,R_['im'],R_['m'],*p)
    p=a-tip(L);shadow(im,L['m'],p[0]+8,p[1]+12);shadow(im,PR[bs][1],bx-28,by-26,.7);paste(im,*PR[bs],bx-32,by-32);paste(im,L['im'],L['m'],p[0]+4,p[1]);return im
# ------------------------------------------------- inside
def iris(v,c,r,im2):
    """v shows im2 inside a growing ring"""
    d=np.hypot(X[:VH,:VW]-c[0],Y[:VH,:VW]-c[1]);v[d<r+4]=(24,10,26);v[d<r+3]=(255,226,150);k=d<r;v[k]=im2[k]
def joint(key,q):L=JT[key];return L[int(round(cl(q)*(len(L)-1)))]
from joint import VY,lintop
def lining(t,sw,cells_=0.):
    q=JT['ln'][int(round(cl(sw)*16))];im=q.copy();r=RR
    for i in range(20):a,b,c_,d,e=r[i];x=(a*340+t*(70+40*c_))%340-20;M.spr(im,RB[0][int(i+t*4)%8],x,VY[0]+14+b*48+2*math.sin(t*3+i))
    for i in range(16):a,b,c_,d,e=r[60+i];x=int((a*W+t*7*(c_-.5))%W);y=int(18+b*(float(lintop(sw)[x])-40)+3*math.sin(t+d*6));im[y-1:y+1,x-1:x+1]=(196,244,236)
    n=int(34*cl(cells_*1.4))
    for i in range(34):
        a,b,c_,d,e=r[120+i];d0=a*.75
        p=cells_*2.6-d0*1.6 if i<n or cells_>0 else -1
        if p<=0:continue
        p=min(p,1.);x=12+e*(W-24)+10*math.sin(p*5+i)*(1-p);top=float(lintop(sw)[int(cl(x/W)*(W-1))]);ye=lp(top+14,284,b);y=lp(VY[0]+20,ye,p)+1.6*math.sin(t*5+i*2);x+=1.4*math.sin(t*6+i);S_=JT['MA'] if i%3==0 else JT['LY'];paste(im,*S_,x-S_[1].shape[1]/2,y-S_[1].shape[0]/2)
        if p>=1 and (t*2.4+i*.31)%1<.35:
            for j in range(3):an=t*3+i+j*2.1;rr=15+16*((t*2.4+i*.31)%1);xx,yy=int(x+rr*math.cos(an)),int(y+rr*math.sin(an));cv2.circle(im,(xx,yy),1,(255,226,120),-1) if 0<xx<W and 0<yy<H else None
    return im
# ------------------------------------------------- paper
def paper(v,t,t0,title,rows,x=22,y=70,w=226,h=190,acc=(60,130,190)):
    u=ss(t,t0,t0+.2);y=int(lp(-h-10,y,u))
    if y+h<4:return y
    Z=np.zeros((VH+400,VW,3),np.uint8);Z[200:200+VH]=v;yy=y+200;Z[yy+6:yy+h+6,x+6:x+w+6]=u8(Z[yy+6:yy+h+6,x+6:x+w+6]*.4);Z[yy-2:yy+h+2,x-2:x+w+2]=(24,20,34);g=ramp(np.clip(.80+.06*noise(H,W,12,3)-.0006*X,0,.99),hx('c8bca8 dcd2c0 ece4d6 f6f0e6 fcf9f2'),.9)[:h,:w];Z[yy:yy+h,x:x+w]=g;Z[yy:yy+34,x:x+w]=acc;v[:]=Z[200:200+VH]
    if u>.9:
        txt(v,(x+w//2,y+18),title,VT(32),(250,250,244),'mm')
        for i,(a,b,c,tt) in enumerate(rows):
            yy=y+58+i*40
            if t>tt:txt(v,(x+12,yy),a,VT(32),(40,34,50),'lm');txt(v,(x+w-10,yy),b,VT(32),c,'rm') if b else None;v[yy+18:yy+19,x+12:x+w-12]=(190,178,160)
    return y
def stamp(v,q,s,cx,cy,col=(214,34,52)):
    if q<=0:return
    k=1+1.6*max(0,1-q/.12);im=np.zeros((90,250,3),np.uint8);cv2.rectangle(im,(4,18),(245,72),col,5);cv2.rectangle(im,(11,25),(238,65),col,1);txt(im,(126,46),s,VT(48),col,'mm');m=im.any(-1);n=noise(90,250,2,5)>1.5;m&=~n;A=cv2.getRotationMatrix2D((125,45),9,k*.88);A[0,2]+=cx-125;A[1,2]+=cy-45;a=cv2.warpAffine(im,A,(VW,VH),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0;v[mm]=u8(v[mm]*.12+a[mm]*.88)
# ------------------------------------------------- the score: minutes of stiffness
def bar(v,t,t0,mins,y=24,x=12,over=False,done=False):
    u=ss(t,t0,t0+.16)
    if u<=0:return
    y=int(lp(-64,y,u));w,h=246,56
    if y<2:return
    col=(92,226,170) if mins<=30.01 else (255,190,70) if mins<=60.01 else (255,84,92);v[y+3:y+h+4,x+3:x+w+4]=(6,5,12);v[y-2:y+h+2,x-2:x+w+2]=(236,214,170) if not(mins>60 and int(t*5)%2) else col;v[y:y+h,x:x+w]=(26,18,40);txt(v,(x+8,y+14),'STIFF FOR',VT(32),(232,222,206),'lm');s=f'{int(round(mins))} MIN';txt(v,(x+w-7,y+14),s,VT(32),col,'rm')
    x0,x1,ya,yb=x+9,x+w-9,y+29,y+41;f=lambda m:int(round(lp(x0,x1,cl(m/95))));v[ya-1:yb+1,x0-1:x1+1]=(84,70,104);v[ya:yb,x0:x1]=(14,10,24);n=0
    for xx in range(x0+1,x1-4,6):
        if xx+4<=f(mins)+1:m=(xx-x0)/(x1-x0)*95;c=np.array((92,226,170) if m<=30 else (255,190,70) if m<=60 else (255,84,92));v[ya+1:yb-1,xx:xx+5]=c;v[ya+1:ya+3,xx:xx+5]=u8(c*.5+128)
    for m,s in((30,'30 MIN'),(60,'60 MIN')):xx=f(m);v[ya-4:yb+4,xx-1:xx+1]=(255,248,224);txt(v,(xx+1,y+50),s,SK,(255,240,206),'mm')
def halo(v,p,t,k=1.,r=17,col=(255,96,84)):
    x,y=int(p[0]),int(p[1]);R=int(round(r+(3 if r>10 else 1)*math.sin(t*8)));cv2.circle(v,(x,y),R+1,(40,8,20),1);cv2.circle(v,(x,y),R,col,2);cv2.circle(v,(x,y),R-3,(255,226,190),1) if r>10 else None
