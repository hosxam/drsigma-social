"""the key picture: skin on top, muscle below, one small vessel feeding both. and the close-up: fibres that fray and leak"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
X,Y=X_,Y_;DZ=np.tile(B8+.5,(66,38))[:H,:W];u8=lambda a:np.clip(a,0,255).astype(np.uint8);R_=np.random.default_rng(11).random((500,5))
SKO=hx('3a1410 6a2c20 9c5038 c47a56 dc9c74 ecbc96 f8d8b8 fdecd6');EPI=hx('4a1428 7a2844 a84464 cc6a80 e494a0 f4bcc0 fce0dc');DER=hx('4a1a30 743048 9c4c62 bc6e7e d4949c e8b8b8 f6d8d2');FAT=hx('5a3408 8c5a14 bc8628 dcb040 f0d068 faE69a fff6d0');MUS=hx('24040c 480c16 741822 9c2a2c c04640 da6c58 ee9a80 f8c8b0')
VS=hx('3c0410 6c0c1c 9c1a28 c83438 e45c54 f48e7c fcc4ae');GREY=hx('241a30 3c3048 564a62 74687e 948a9a b4acb6')
wob=lambda x,s=0:5*np.sin(x*.031+s)+3*np.sin(x*.07+1.7*s)
BR={'main':[(-20,276),(40,270),(96,262),(140,254)],'up':[(136,255),(150,226),(150,190),(166,150),(150,118)],'up2':[(150,190),(196,164),(214,130)],'up3':[(152,170),(110,150),(92,122)],'dn':[(136,255),(158,292),(150,330),(166,384),(158,440),(170,540)],'dn2':[(151,336),(210,352),(320,362)],'dn3':[(164,384),(100,408),(-20,416)]}
RAD=dict(main=17,up=12,up2=8,up3=8,dn=13,dn2=9,dn3=9);PTS={k:np.array(bez(v,40)) if len(v)==4 else None for k,v in BR.items()}
def smooth(p,k=3):
    p=[tuple(map(float,a)) for a in p]
    for _ in range(k):q=[p[0]];[q.extend([(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]) for a,b in zip(p,p[1:])];q.append(p[-1]);p=q
    return np.array(p)
for k,v in BR.items():PTS[k]=smooth(v)
def dist(p):
    """distance to a polyline, signed side"""
    D=np.full((H,W),1e9);S=np.zeros((H,W));T_=np.zeros((H,W));n=len(p)-1
    for i,((a,b),(c,d)) in enumerate(zip(p,p[1:])):
        vx,vy=c-a,d-b;L=vx*vx+vy*vy+1e-9;q=np.clip(((X-a)*vx+(Y-b)*vy)/L,0,1);e=np.hypot(X-a-vx*q,Y-b-vy*q);k=e<D;D[k]=e[k];S[k]=((X-a)*vy-(Y-b)*vx)[k]/math.sqrt(L);T_[k]=((i+q)/n)[k]
    return D,S,T_
DS={k:dist(v) for k,v in PTS.items()}
LT={k:-(np.gradient(v[0])[1]*.62+np.gradient(v[0])[0]*.78) for k,v in DS.items()}
def _base(sick):
    im=np.zeros((H,W,3),np.uint8);n1,n2,n3=noise(H,W,26,3),noise(H,W,8,5),noise(H,W,3,9);s0=34+wob(X,1)*.8;s1=s0+34+7*np.sin(X*.16+np.sin(X*.05));s2=206+wob(X,3);s3=246+wob(X,5)
    k=Y<s0;im[k]=ramp(np.clip(.18+.2*(Y/60)+.03*n1,0,.99),hx('120a1e 1c1230 2a1c44 3a2a58'),.9)[k]
    q=(Y-s0)/(s1-s0);k=(q>=0)&(q<.22);im[k]=ramp(np.clip(.78-.5*q+.10*n2+.1*np.sin(X*.4+Y),0,.99),SKO,.9)[k]
    # epidermis: brick cells
    a,b,_=cells_(13,11,4);k=(q>=.22)&(q<1);v=.62-.30*q+.22*a+.08*n3;im[k]=ramp(np.clip(v,0,.99),EPI,.7)[k];nu=k&(b<.20);im[nu]=ramp(np.clip(.25+.2*a,0,.99),hx('3a0c40 5e1c60 843a84'),.7)[nu]
    k=(q>=1)&(Y<s2);f=np.sin(X*.10+Y*.23+3.2*n1+2*np.sin(X*.03));g=np.sin(X*.05-Y*.33+3*n2);v=.56+.13*f+.09*g+.08*n3-.12*(Y-90)/120;im[k]=ramp(np.clip(v,0,.99),DER,.9)[k];k=k&(q<1.05);im[k]=u8(im[k]*.62)
    a,b,e=cells_(30,26,8);k=(Y>=s2)&(Y<s3);v=.40+.50*a+.06*n3;im[k]=ramp(np.clip(v,0,.99),FAT,.8)[k];k&=e<.10;im[k]=(92,52,16)
    # fascia then muscle bundles running left to right
    k=(Y>=s3)&(Y<s3+6);im[k]=ramp(np.clip(.7+.2*np.sin(X*.09+Y)+.1*n3-.1*(Y-s3),0,.99),hx('8a7484 b4a0a8 d8c8c8 f2e8e2'),.8)[k]
    yy=Y-s3-6+4*np.sin(X*.02);p=27.;j=np.floor(yy/p);u=yy/p-j;m=Y>=s3+6;rd=np.sqrt(np.clip(1-(2*u-1)**2,0,1));st=.10*np.sign(np.sin((X+3*np.sin(j*7)+5*rd)*1.15));v=.10+.62*rd*(1.05-.5*u)+st*rd+.05*n2;im[m]=ramp(np.clip(v,0,.99),MUS,.7)[m];gp=m&(np.minimum(u,1-u)<.05);im[gp]=(30,6,16)
    for i in range(46):
        x,jj=R_[i,0]*W,int(R_[i,1]*9);y=s3[0,int(x)]+6+jj*p+(4 if i%2 else p-6)-4*math.sin(x*.02)
        if y<H-4:cv2.ellipse(im,(int(x),int(y)),(6,2),0,0,360,(64,18,60),-1);cv2.ellipse(im,(int(x),int(y)-1),(4,1),0,0,360,(120,52,110),-1)
    if sick:
        g=(im@np.array([.3,.59,.11]))[...,None];sk=(Y>=s0)&(Y<s2);z=np.clip(1-np.hypot((X-152)/150,(Y-96)/110),0,1);w=(z*1.5>DZ)&sk;im[w]=u8(im[w]*.45+np.array([138,64,150])*.55*(g[w]/150));mm=Y>=s3+6;im[mm]=u8((im*.50+g*np.array([.42,.34,.40])))[mm]
    return im
def cells_(sx,sy,seed):
    r=np.random.default_rng(seed);gx,gy=int(W/sx)+3,int(H/sy)+3;P=r.random((gy,gx,2))*.7+.15;cx,cy=X/sx,Y/sy;d1=np.full((H,W),9.);d2=np.full((H,W),9.);ix,iy=np.floor(cx).astype(int),np.floor(cy).astype(int)
    for a in(-1,0,1):
        for b in(-1,0,1):
            q=P[(iy+a)%gy,(ix+b)%gx];d=np.hypot(cx-(ix+b)-q[...,0],cy-(iy+a)-q[...,1]);k=d<d1;d2=np.where(k,d1,np.minimum(d2,d));d1=np.where(k,d,d1)
    return np.clip(1-d1*1.1,0,1),d1,d2-d1
def _vessels(im,dim):
    """dim 0 lively red, 1 starved: narrow, dusky"""
    for ph in(0,1,2):
        for k,(D,S,T_) in DS.items():
            r=RAD[k]*(1 if k=='main' else 1-.30*dim);w=5 if r>10 else 4
            if ph==0:q=D<r+w+2;im[q]=(24,6,18)
            elif ph==1:q=D<r+w;v=.52+.34*LT[k]*np.clip(D/(r+w),0,1)+.14*np.sin(T_*160)+.05*noise(H,W,4,3);im[q]=ramp(np.clip(v*(1-.25*dim*(k!='main')),0,.99),hx('5a1024 8a2438 b84450 d8706c f0a08e fcd0b8') if dim<.5 or k=='main' else hx('3a1a3c 5a3058 7a4e74 987090 b494aa d0bac4'),.8)[q]
            else:
                q=D<r;v=.34-.24*LT[k]*np.clip(D/r,0,1);im[q]=ramp(np.clip(v,0,.99),hx('3a0410 5c0a18 861422 ae2430') if dim<.5 or k=='main' else hx('240a1e 3c1630 542444 6c3656'),.8)[q]
    return im
SEC=[_vessels(_base(False),0.),_vessels(_base(True),1.)]
def along(k,s):p=PTS[k];i=cl(s)*(len(p)-1);a=int(i);b=min(a+1,len(p)-1);return p[a]*(1-i+a)+p[b]*(i-a)
def rbc(im,x,y,i,al=1.,s=1.):
    a=RB[0][i%8]
    M.spr(im,a,x,y)
def clump(im,x,y,t,i,s=1.):
    """an immune clump: antibodies (Y) stuck to their target"""
    x+=1.0*math.sin(t*5+i);y+=1.0*math.cos(t*4+i*2);a0=i*1.3+.25*math.sin(t*2+i)
    for j,(da,ox,oy) in enumerate(((0,3,-2),(2.3,3,2),(4.1,-3,1))):
        a=a0+da+.3*math.sin(i*3+j);c,s_=math.cos(a),math.sin(a);X0,Y0=x+ox*s,y+oy*s;p=(X0+3*s*c,Y0+3*s*s_);q=(X0+10*s*c,Y0+10*s*s_)
        for w,col in((5,(16,40,20)),(3,(150,226,70))):
            cv2.line(im,tuple(np.int32(np.round(p))),tuple(np.int32(np.round(q))),col,w)
            for g in(-.8,.8):e=(q[0]+7*s*math.cos(a+g),q[1]+7*s*math.sin(a+g));cv2.line(im,tuple(np.int32(np.round(q))),tuple(np.int32(np.round(e))),col,w-(w==3))
    cv2.circle(im,(int(round(x-5*s)),int(round(y+3*s))),int(5*s),(16,40,20),-1);cv2.circle(im,(int(round(x-5*s)),int(round(y+3*s))),int(4*s),(228,150,50),-1)
    cv2.circle(im,(int(round(x)),int(round(y))),int(5*s),(16,40,20),-1);cv2.circle(im,(int(round(x)),int(round(y))),int(4*s),(250,196,66),-1);im[int(y)-1:int(y)+1,int(x)-2:int(x)]=(255,246,200)
SPOT=[('up',.12,-1),('dn',.10,1),('up',.42,1),('dn',.34,-1),('up3',.45,1),('up2',.5,-1),('dn2',.35,1),('dn3',.4,-1),('up',.72,-1),('dn',.66,1),('main',.86,1),('up',.93,1),('dn',.80,-1)]
def section(t,atk=0.,dim=0.,foc=None):
    """atk 0..1 clumps arrive and lodge; dim 0..1 both branches fail; foc 'up'/'dn' lights one half"""
    im=SEC[0].copy()
    if dim>0:k=DZ<dim;im[k]=SEC[1][k]
    fl=1-.72*dim
    for n,(k,cnt) in enumerate((('main',9),('up',7),('dn',8),('up2',4),('up3',4),('dn2',4),('dn3',4))):
        for i in range(cnt):
            if k!='main' and i/cnt>1-.55*dim:continue
            s=(i/cnt+t*(.34 if k=='main' else .30)*(1 if dim==0 else fl)+n*.13)%1;x,y=along(k,s);o=(R_[n*20+i,2]-.5)*RAD[k]*.7
            if 0<x<W and 0<y<H:
                r=5 if RAD[k]>10 else 4;c=(214,44,46) if dim<.5 or k=='main' else (150,60,84);cv2.circle(im,(int(x),int(y+o)),r,(70,4,16),-1);cv2.circle(im,(int(x),int(y+o)),r-1,c,-1);cv2.circle(im,(int(x),int(y+o)),1,(120,10,24),-1);im[int(y+o)-2:int(y+o)-1,max(0,int(x)-2):int(x)]=(255,170,150)
    if atk>0:
        for i,(k,s,sd) in enumerate(SPOT):
            a=cl(atk*1.7-i*.055)
            if a<=0:continue
            if a<1:x,y=(lp(-14,140,a/.45),along('main',a/.45)[1]) if a<.45 and k!='main' else tuple(along(k,s*((a-.45)/.55 if k!='main' else a)))
            else:x,y=along(k,s)
            p2=along(k,min(1,s+.03))-along(k,max(0,s-.03));n_=np.array([-p2[1],p2[0]])/(np.linalg.norm(p2)+1e-6);x,y=np.array([x,y])+n_*sd*RAD[k]*.80*ss(a,.8,1)
            if a>=1 and (t*1.7+i*.37)%1<.4:
                q=(t*1.7+i*.37)%1/.4
                for j in range(4):an=j*1.57+i;xx,yy=int(x+(9+10*q)*math.cos(an)),int(y+(9+10*q)*math.sin(an));im[max(0,yy-1):yy+1,max(0,xx-1):xx+1]=(255,240,150)
            clump(im,x,y,t,i,.82 if RAD[k]>10 else .66)
    if foc:
        k=(Y>250) if foc=='up' else (Y<240);im[k]=u8(im[k]*.42)
    return im
# ------------------------------------------------ close: two muscle fibres, the blood between them
FB=((-8,128),(300,560));VY=(168,262)
def _fib(dmg):
    im=np.zeros((H,W,3),np.uint8);n1,n2,n3=noise(H,W,26,13),noise(H,W,7,15),noise(H,W,3,19);im[:]=ramp(np.clip(.30+.12*n1+.08*n2,0,.99),hx('2a0a20 481834 6c2c4a 945066 bc7c88'),.9)
    for i,(a,b) in enumerate(FB):
        e=2.2*np.sin(X*.06+i*2)+1.6*np.sin(X*.15+i);top,bot=a+e,b+e
        if dmg>0:   # ragged bites out of the edge that faces the vessel
            bite=dmg*(26*np.exp(-((X-92-i*70)/20)**2)+20*np.exp(-((X-206+i*88)/15)**2)+9*np.abs(np.sin(X*.21+i)))
            if i==0:bot=bot-bite
            else:top=top+bite
        u=(Y-top)/(bot-top);k=(u>0)&(u<1);r=np.sqrt(np.clip(1-(2*u-1)**2,0,1));mf=np.floor(Y/7.5+.3*np.sin(X*.05));mu=(Y/7.5+.3*np.sin(X*.05))%1;ph=(X+4*np.sin(Y*.03)+1.0*np.sin(mf*2.4)*(1+6*dmg*np.abs(n1))+(dmg*9*n1))/13%1;ban=np.where(ph<.42,.20,np.where(np.abs(ph-.71)<.05,-.18,-.02));v=.22+.42*r+ban*(1-.45*dmg)*(.4+.6*r)-.16*(mu<.16)+.05*n3-(.16*dmg*(n2>.35))
        im[k]=ramp(np.clip(v,0,.99),MUS if dmg<.5 else hx('26080f 48141c 6e2a2c 924440 ae6656 c48c78 dcb4a0 f0d8c8'),.6)[k];d=np.minimum(Y-top,bot-Y);im[k&(d<3)]=ramp(np.clip(.7+.2*np.sin(X*.3),0,.99),hx('8a4a5a c08088 e8b8b0'),.6)[k&(d<3)];im[(d>-3)&(d<=0)]=(28,6,18)
        for j in range(4):
            x=int(30+j*76+20*i);y=int((b-13+e[0,min(W-1,x)]) if i==0 else a+15+e[0,min(W-1,x)])
            if dmg<.5 or j%2:cv2.ellipse(im,(x,y),(13,5),0,0,360,(40,10,46),-1);cv2.ellipse(im,(x,y),(11,4),0,0,360,(112,54,126),-1);cv2.ellipse(im,(x-2,y-1),(6,1),0,0,360,(186,126,190),-1)
    y0,y1=VY;e=2*np.sin(X*.04+1);k=(Y>y0+e-6)&(Y<y1+e+6);v=np.minimum(Y-y0-e+6,y1+e+6-Y)/6;im[k]=ramp(np.clip(.35+.25*v+.12*np.sin(X*.22),0,.99),hx('5a1430 8c3048 c05a6a e48e8c f8c6b4'),.7)[k];k=(Y>y0+e)&(Y<y1+e);q=(Y-y0-e)/(y1-y0);im[k]=ramp(np.clip(.25+.5*np.sin(np.clip(q,0,1)*3.14)-.12*q,0,.99),hx('4a0612 740e1c 9c1c28 c03438 d65048'),.9)[k]
    for g in(y0,y1):im[np.abs(Y-g-e-(-7 if g==y0 else 7))<1]=(26,6,18)
    return im
FIB=[_fib(d) for d in(0.,.35,.7,1.)]
def bead(im,x,y,r=4):
    x,y=int(round(x)),int(round(y))
    if 5<x<W-5 and 5<y<H-5:cv2.circle(im,(x,y),r+1,(70,30,6),-1);cv2.circle(im,(x,y),r,(248,188,44),-1);im[y-r//2-1:y-r//2+1,x-r//2-1:x-r//2+1]=(255,250,206);cv2.line(im,(x,y+r-1),(x+r-2,y+1),(190,112,20),1)
def fibres(t,dmg=0.,leak=0.,ck=0.):
    """dmg: fray; leak: gold C.K. beads from the torn edges into the blood"""
    i=cl(dmg)*3;a=int(i);im=FIB[a].copy()
    if a<3:k=DZ<(i-a);im[k]=FIB[a+1][k]
    for j in range(17):
        z=R_[j];x=(z[0]*350+t*(46+30*z[1]))%350-24;y=VY[0]+15+z[2]*62+2*math.sin(t*3+j);M.spr(im,RB[0][int(j+t*4)%8],x,y)
    n=int(16+46*max(leak,ck))
    for j in range(46):
        z=R_[60+j]
        if leak>0 and j<46*min(1,leak*1.3):
            q=(t*(.42+.25*z[1])+z[0])%1;up=j%2;x0=(92+(R_[j,3]-.5)*34) if not up else (162+(R_[j,3]-.5)*34)
            if j%5==4:x0=206 if not up else 118
            y0_=FB[0][1]-20 if not up else FB[1][0]+20;y1_=VY[0]+18+z[2]*30 if not up else VY[1]-18-z[2]*30;s=ss(q,0,.55);x=x0+18*(z[4]-.5)*s+max(0,q-.45)*170;y=lp(y0_,y1_,s);bead(im,x,y,4 if j%3 else 5)
        if ck>0 and j<44*ck:x=(z[3]*340+t*(52+20*z[1]))%340-16;bead(im,x,VY[0]+13+z[4]*66+2*math.sin(t*4+j),4 if j%3 else 5)
    return im
if __name__=='__main__':
    o=[section(1.),section(3.,.9,.5),section(4.,1.,1.),fibres(1.,0),fibres(2.,.6,.5),fibres(3.,1.,1.,1.)];cv2.imwrite('/home/claude/px/vid/heavykettle/t/sec.png',np.concatenate(o,1)[...,::-1])
