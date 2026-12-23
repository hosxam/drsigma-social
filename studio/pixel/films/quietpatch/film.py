"""Quiet isn't clean: a calm colon, and the one flat patch the years of fire left behind."""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietpatch')
from scen import *
C,DUR=cues('quietpatch',dict(great=('he feels great',0,-.06),why=('so why',0,-.08),look=('look inside',0,-.06),uc=('he has',0,-.08),start=('it started',0,-.05),n20=('20',0,-.12),now=('now hes',0,-.08),n32=('32',0,-.12),lining=('his colon keeps',0,-.08),old=('old cells',0,-.05),new=('and new',0,-.05),fire=('but his',0,-.06),onfire=('years on fire',0,.10),d1=('damage',0,-.05),r1=('repair',0,-.05),d2=('damage',1,-.05),r2=('repair',1,-.05),rush=('each repair',0,-.06),copying=('rush of',0,-.05),mist=('and in',0,-.06),slip=('mistakes',0,-.06),patch=('now heres',0,-.08),one=('one small',0,-.05),flat=('its nearly',0,-.06),bleed=('it doesnt',0,-.06),hurt=('it doesnt',1,-.06),wrong=('but the',0,-.08),dys=('thats',0,-.05),canc=('it can',0,-.02),feel=('he cant',0,-.08),fine=('so feeling',0,-.06),isnt=('isnt a',0,-.04),eight=('eight years',0,-.08),checks=('the regular',0,-.06),bile=('bile duct',0,-.08),every=('then every',0,-.06),rect=('if it',0,-.08),skip=('he can usually',0,-.06),caught=('caught early',0,-.08),out=('the patch can',0,-.06),come=('come out',0,-.05),quiet=('his colon has',0,-.08),clean=('quiet isnt',0,-.08)),tail=1.05)
c=C;END=DUR-.42
T_={k:pk('t_'+k) for k in('ride','hot','near','graze','far','dye','lift','hole')};FOOT=pk('t_foot');LIV=pk('liv')
def seq(n,k):f=T_[n];return f[int(round(cl(k)*(len(f)-1)))].copy()
SCM=.88
def _pp():
    """a spot on the descending colon for every running frame (offset from the sprite centre)"""
    o=[]
    for d,(cx,cy) in zip(MIDC,CC_M):
        y=int(cy+24);x=np.nonzero(d['m'][y])[0];g=np.nonzero(np.diff(x)>2)[0];r=x[g[-1]+1:] if len(g) else x;o.append((r.mean()-165,y-250))
    return np.array(o)
PPM=_pp()
def run_mid(t,k=1.,vio=0.,title='TODAY'):
    """close on the jogger; k = how far the page over his belly has dropped"""
    im=front(t,t*150);i=fr(t);streaks(im,t,10);d=MID[i];x,y=146,322;outl(im,d['m'],x,y,SCM);put(im,d['im'],d['m'],x,y,SCM);mx,my=CC_M[:,0].mean(),CC_M[:,1].mean();cx=(.35*CC_M[i][0]+.65*mx-165)*SCM+x;cy=(.5*CC_M[i][1]+.5*my-250)*SCM+y-18
    if k>0:
        a=inside(t,i,y=y-17,x=x,sc=SCM)
        if vio>0:patchglow(a,t,x+PPM[i][0]*SCM,y-17+PPM[i][1]*SCM,vio,6)
        window(im,cx,cy,k,a,title,136,172)
    return im,(cx,cy)
def patchglow(a,t,x,y,k,r=7):
    d=np.hypot((X-x)*(1+.2*np.sin(Y*.6)),(Y-y)*.72);z=(t*1.3)%1;g=(R0<k*.95*np.exp(-(d/15.)**2)-.03);a[g]=np.clip(a[g]*.35+np.array([190,90,240])*.75,0,255).astype(np.uint8);a[d<r*k]=(150,70,200);a[d<r*.55*k]=(226,170,255);cv2.circle(a,(int(x),int(y)),int(r+3+20*z),(236,200,255),1)
def run_wide(t,x=150):
    im=front(t,t*230);streaks(im,t,18);shadow(im,x-4,448,50,8);d=WIDE[fr(t)];outl(im,d['m'],x,300,.92);put(im,d['im'],d['m'],x,300,.92);return im
def stand(t,k=0.,bright=1.):
    im=front(t*.3,900);im=np.clip(im*np.array([.70,.74,.86]),0,255).astype(np.uint8);d=STAND[int(t*4.2)%6 if False else int((t*.45%1)*6)];outl(im,d['m'],150,292);put(im,d['im'],d['m'],150,292);return im
def Fcell(t):
    """distance the cells have climbed: calm, then rushed after every hit"""
    r=lambda a,b:max(0.,min(t,b)-a);return 40+30*r(0,c['fire'])+60*r(c['fire'],c['r1'])+210*r(c['r1'],c['d2'])+60*r(c['d2'],c['r2'])+300*r(c['r2'],c['slip'])+95*r(c['slip'],99)
def gapf(t):
    """burnt edge: arc length above which the cells are gone"""
    g=S_END+20
    for a,b in((c['d1'],c['r1']),(c['d2'],c['r2'])):
        if t>=a:g=lp(S_END+10,188,ss(t,a,a+.16))+ (S_END+30-188)*ss(t,b,b+.42)
    return g
MUTI=int(math.floor((13.4*.5-Fcell(c['slip']-.35))/13.4))
def tag(v,x,y,s,col=(255,240,214),bg=(18,16,24)):
    w=9*len(s)+14 if False else int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+12;x0=int(x-w/2);v[max(0,y-14):y+14,max(0,x0):x0+w]=bg;txt(v,(int(x),y),s,VT(32),col,'mm')
def snare(im,t,k,off=(0,0)):
    """wire loop from the scope: k 0 far .. 1 closed round the patch"""
    d=FOOT['d'];ys,xs=np.nonzero(d<1.05);cx,cy=xs.mean()+off[0],ys.mean()+off[1];q=np.linspace(0,2*np.pi,50);sc=lp(1.35,.98,ss(k,.45,1));P=[]
    cn,_=cv2.findContours((d<1.12).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cn=max(cn,key=len)[:,0,:].astype(float);cn=(cn-[xs.mean(),ys.mean()])*sc+[cx,cy];o=(1-ss(k,0,.45))*np.array([120,190]);P=cn+o
    j=np.argmax(P@np.array([.5,.86]));tip=P[j]+np.array([5,10]);cable(im,[(W+20,H+30),(lp(tip[0],W,.55)+4,lp(tip[1],H,.5)),tip],9,((8,8,14),(210,222,230),(255,255,255)))
    p=np.round(P).astype(np.int32);cv2.polylines(im,[p],True,(20,14,24),4);cv2.polylines(im,[p],True,(255,226,130),2);return tip
def _piece():
    im,d=T_['lift'][-1];m=(d<1.0);ys,xs=np.nonzero(m);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return im[y0:y1,x0:x1],m[y0:y1,x0:x1],((x0+x1)/2,(y0+y1)/2)
PIM,PMK,PCN=_piece()
LBG=bgd('08101e 0e1c30 163048 224a60 3a6c7c',12,(140,240,130))
LIVD=recol(LIV['liv']['im'],hx('12040c 260a14 3e121c 561c24 6c2a2c 823a36 984c42 b06454'),1.05)
def liver(t,bead,k=1.):
    im=LBG.copy();a,m=LIV['liv']['im'],LIV['liv']['m'];y=262+1.6*math.sin(t*1.9);put(im,LIV['pan']['im'],LIV['pan']['m'],150,y);outl(im,m,150,y);g=LIVD;put(im,g,m,150,y);d0,d1=LIV['d0'],LIV['d1'];outl(im,d0['m'],150,y);put(im,d0['im'],d0['m'],150,y)
    if bead>0:
        mm=d1['m']&(Y>H*(1-1.1*bead)-60*0);im2=im.copy();put(im2,g,m,150,y);put(im2,LIV['pan']['im'],LIV['pan']['m']&(Y>300),150,y);outl(im2,d1['m'],150,y);put(im2,d1['im'],d1['m'],150,y);e=int(390-250*bead);im[e:]=im2[e:]
        if bead<1:im[max(0,e-1):e+1][(R0[max(0,e-1):e+1]<.6)]=(200,255,170)
    # bile creeping down
    for i in range(7):
        q=(t*(.55-.25*(bead>=1))+i/7)%1;x,yy=lp(152,182,q**1.2),lp(262,342,q)+y-262
        if bead<1 and q<.95:cv2.circle(im,(int(x),int(yy)),2,(244,255,190),-1)
    return im
def frame(t):
    t=float(t)
    if t<c['great'] or t>=c['quiet']:                      # he jogs; the page over his belly snaps open
        if t<c['great']:
            k=1.12*ss(t,.20,.36)-.12*ss(t,.36,.46);im,q=run_mid(t,k);dx,dy=shake(t-.33,5);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,246,1.12)),(.35,(150,254,1.14)),(1.2,(150,256,1.17)),(c['great'],(152,257,1.18))]),(dx,dy,0))]);LB(v,t,-.35,c['great']-.05,'LAST BAD DAY','YEARS AGO',None,GOLD,26)
        else:
            a,b=c['quiet'],c['clean'];k=1.12*ss(t,a+.05,a+.20)-.12*ss(t,a+.2,a+.3);k*=1-ss(t,END,END+.20);vio=ss(t,b,b+.25);T=t-DUR;i0=0;im,q=run_mid(t-DUR,k,vio);x=q[0]*.5+75;v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b,(x,280,1.22)),(b+.5,(q[0]+8,q[1]+16,1.6)),(END-.1,(q[0]+8,q[1]+16,1.64)),(DUR,(150,246,1.12))]));
            LB(v,t,a+.06,b-.05,'QUIET','FOR YEARS',None,GRN,34);LB(v,t,b,END-.02,"QUIET ISN'T",'THE SAME AS CLEAN',None,(150,70,200))
    elif t<c['why']:                                       # full figure, easy stride
        a=c['great'];u=(t-a)/(c['why']-a);im=run_wide(t,lp(96,190,u));v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['why'],(156,268,1.2))]));LB(v,t,a+.02,c['why']-.04,'HE FEELS GREAT','',None,GRN)
    elif t<c['look']:                                      # why look again
        a=c['why'];im,q=run_mid(t,1.);v,p=view(im,*keys(t,[(a,(150,262,1.2)),(a+.6,(152,258,1.18)),(c['look']-.40,(152,252,1.18)),(c['look'],(q[0]+2,q[1]+8,2.3))]));LB(v,t,a+.02,c['look']+.3,'WHY LOOK INSIDE','AGAIN?',None,RED,26)
    elif t<c['uc']:                                        # down the tunnel: calm and pink
        a=c['look'];u=(t-a)/(c['uc']-a);im=seq('ride',u);v,p=view(im,*keys(t,[(a,(150,250,1.4)),(a+.5,(150,250,1.14)),(c['uc'],(150,250,1.12))]));LB(v,t,c['why']+.02,c['uc']-.05,'WHY LOOK INSIDE','AGAIN?',None,RED,26)
    elif t<c['lining']:                                    # one sheet of inflammation from the rectum up
        a,s,n,b=c['uc'],c['start'],c['now'],c['n32'];lit=lp(.02,1.02,ss(t,a+.15,s+.7));ir=1-ss(t,n,n+.6);im=colmap(t,lit,ir);v,p=view(im,*keys(t,[(a,(150,400,1.7)),(a+.7,(150,340,1.34)),(s,(150,266,1.12)),(n,(150,262,1.14)),(c['lining'],(170,270,1.22))]))
        LB(v,t,a+.02,s-.05,'ULCERATIVE','COLITIS',None,RED);LB(v,t,s,n-.05,'IT STARTED','AT TWENTY',None,RED);LB(v,t,n,c['lining']-.04,'NOW IT LOOKS','QUIET',None,GRN) if False else None
        age=20 if t<n else int(lp(20,32,ss(t,n+.05,b+.05)));stat(v,t,s,str(age),'HIS AGE',(255,120,90) if t<n+.3 else (110,220,190),135,28);LB(v,t,n,c['lining']-.04,"NOW HE'S",'THIRTY TWO',None,GRN)
    elif t<c['fire']:                                      # normal turnover
        a,o,n=c['lining'],c['old'],c['new'];im=lining(t,Fcell(t));flakes(im,t,1.25)
        if t>n:
            for x in(50,150,250):cv2.circle(im,(x,YB-3),int(16+12*((t*1.6)%1)),(255,236,150),1)
        v,p=view(im,*keys(t,[(a,(150,250,1.12)),(o,(150,240,1.18)),(o+.35,(112,166,1.95)),(n-.05,(112,170,1.98)),(n+.4,(150,392,2.05)),(c['fire'],(150,360,1.5))]));LB(v,t,a+.02,o-.05,'THE LINING KEEPS','REPLACING ITSELF',None,GRN);LB(v,t,o,n-.05,'OLD CELLS','FALL OFF',None,GOLD);LB(v,t,n,c['fire']-.04,'NEW ONES','ARE COPIED',None,GRN,40)
    elif t<c['patch']:                                     # years on fire
        a,f,d1,r1,d2,r2,ru,mi,sl=[c[k] for k in('fire','onfire','d1','r1','d2','r2','rush','mist','slip')];ir=ss(t,a+.1,f+.2)*(1-.55*ss(t,sl-.2,sl+.4));hit=max(math.exp(-max(0,t-d1)*5)*(t>=d1),math.exp(-max(0,t-d2)*5)*(t>=d2));fl=ss(t,f-.1,f+.35)*(1-ss(t,mi,mi+.5))*(.80+.35*hit)
        mu=(1,1,MUTI) if t>=sl-.35 else None;im=lining(t,Fcell(t),ir,gapf(t) if d1<=t<ru else None,mu,False,fl);flakes(im,t,1.4+1.8*(t>r1),ir=1) if fl<.3 or t>ru else None
        for h in(d1,d2):
            q=t-h
            if 0<q<.8:
                r=np.random.default_rng(int(h*10))
                for i in range(34):
                    x=r.uniform(0,W)+r.uniform(-60,60)*q;y=YS+r.uniform(-14,50)-r.uniform(120,330)*q+320*q*q;z=int(r.integers(2,6));cv2.circle(im,(int(x),int(y)),z+1,(40,6,14),-1);cv2.circle(im,(int(x),int(y)),z,EPF[int(r.integers(2,6))].tolist(),-1)
        if ru<=t<sl:
            for x in(50,150,250):cv2.circle(im,(x,YB-4),int(12+20*((t*4.)%1)),(255,230,120),1)
        zx=[(a,(150,262,1.12)),(f,(150,236,1.22)),(d1,(150,214,1.34)),(r1,(150,226,1.30)),(ru,(150,250,1.24)),(ru+.5,(150,376,1.72)),(mi,(150,392,1.9)),(sl,(164,412,2.5)),(sl+.3,(168,404,2.7)),(c['patch'],(168,376,2.4))];s=[shake(t-h-.02,7) for h in(d1,d2)];dx,dy=sum(q[0] for q in s),sum(q[1] for q in s);v,p=view(im,*[i+j for i,j in zip(keys(t,zx),(dx,dy,0))])
        yv=lp(0,12,cl((t-a-.1)/(mi-a)));years(v,t,yv,0,24,a) if t<sl else None
        LB(v,t,a+.02,d1-.05,'YEARS','ON FIRE',None,RED);LB(v,t,d1,r1-.02,'DAMAGE','',None,RED);LB(v,t,r1,d2-.02,'REPAIR','',None,GRN);LB(v,t,d2,r2-.02,'DAMAGE','',None,RED);LB(v,t,r2,ru-.05,'REPAIR','',None,GRN);LB(v,t,ru,mi-.05,'A RUSH','OF COPYING',None,GOLD);LB(v,t,mi,c['patch']-.05,'IN A RUSH','MISTAKES SLIP IN',p(171,400) if t>sl else None,(150,70,200))
        for h in(d1,d2):
            if 0<=t-h<.09:v=flash(v,.09+(t-h)*.9)
    elif t<c['wrong']:                                     # the patch
        a,o,f,b,h=c['patch'],c['one'],c['flat'],c['bleed'],c['hurt']
        if t<f:im=seq('near',ss(t,a-.25,f-.25)*.98+.02*cl((t-a)));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(f-.3,(150,250,1.14)),(f,(170,250,1.24))]));q=p(170,262)
        else:im=seq('graze',(t-f)/(c['wrong']-f));v,p=view(im,*keys(t,[(f,(150,250,1.12)),(b,(150,250,1.2)),(c['wrong'],(150,256,1.34))]));q=p(170,250)
        LB(v,t,a+.02,f-.05,'ONE SMALL PATCH','',(int(q[0]),int(q[1])) if t>o+.25 else None,(150,70,200));LB(v,t,f,b-.04,'NEARLY FLAT','',None,(150,70,200));LB(v,t,b,h-.04,"DOESN'T BLEED",'',None,GRN);LB(v,t,h,c['wrong']-.04,"DOESN'T HURT",'',None,GRN)
    elif t<c['feel']:                                      # but the cells look wrong
        a,d,k=c['wrong'],c['dys'],c['canc'];im=lining(t,300+26*t,0,None,None,True);g=ss(t,k-.05,c['feel']+.1);invade(im,t,g) if g>0 else None
        if g>0:q=(t*2.2)%1;cv2.circle(im,(150,470),int(20+46*q),(220,150,255),1)
        v,p=view(im,*keys(t,[(a,(108,300,1.30)),(d,(156,270,1.95)),(k,(168,300,1.9)),(k+.35,(152,444,2.0)),(c['feel'],(152,450,1.8))]));LB(v,t,a+.02,d-.04,'THE CELLS','LOOK WRONG',None,(150,70,200));LB(v,t,d,k+.05,'DYSPLASIA','',p(186,280),(150,70,200));LB(v,t,k+.08,c['feel']-.04,'IT CAN BECOME','CANCER',None,RED,40)
    elif t<c['eight']:                                     # he can't feel it
        a,f,n=c['feel'],c['fine'],c['isnt'];im=stand(t);dx,dy=shake(t-n-.05,6);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,196,1.46)),(f,(150,208,1.36)),(c['eight'],(150,216,1.30))]),(dx,dy,0))]);LB(v,t,a+.02,f-.04,"HE CAN'T",'FEEL IT',None,(150,70,200))
        if t>f:
            z=card(v,t-f,'NO SYMPTOMS','NO SCOPE',318);cross(v,t-n,*z)
            if n<t<n+.45 and int(t*8)%2:edge(v,(224,30,50))
    elif t<c['bile']:                                      # year eight: light on
        a,k=c['eight'],c['checks'];n=ss(t,a+.05,k-.35);on=ss(t,k-.02,k+.22);im=seq('far',(t-a)/(c['bile']-a));fl=1 if on>=1 else on*(.6+.4*(int(t*30)%2));im=lamp(im,fl);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['bile'],(150,250,1.18))]));scopeframe(v,135,250,162);years(v,t,lp(0,8,n),ss(t,k-.4,k-.1),24,a);LB(v,t,a+.02,k-.05,'EIGHT YEARS AFTER','FIRST SYMPTOMS',None,GOLD);LB(v,t,k,c['bile']-.04,'REGULAR CHECKS','BEGIN',None,GRN)
        if 0<=t-k<.1:v=flash(v,.09+(t-k)*.9)
    elif t<c['rect']:                                      # bile duct disease too
        a,e=c['bile'],c['every'];im=liver(t,ss(t,a+.15,a+.75));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.7,(156,280,1.5)),(e,(158,284,1.55)),(e+.35,(150,300,1.16)),(c['rect'],(150,302,1.18))]));LB(v,t,a+.02,e-.04,'BILE DUCT DISEASE','AS WELL?',p(160,287),GRN);LB(v,t,e,c['rect']-.04,'EVERY YEAR','FROM THE START',None,GRN)
        flipcal(v,t,92,26,e,[(e,'1'),(e+.30,'2'),(e+.55,'3'),(e+.80,'4')],86,82,'YEAR')
        for i in range(4):
            if t>e+.12+i*.25:tick(v,30 if i%2==0 else 240,54+ (i//2)*36,t-e-.12-i*.25,.75)
    elif t<c['caught']:                                    # only ever the rectum
        a,s=c['rect'],c['skip'];im=colmap(t,.075,1.,408);v,p=view(im,*keys(t,[(a,(150,300,1.16)),(a+.8,(148,416,1.9)),(s,(148,414,1.85)),(s+.5,(150,280,1.14)),(c['caught'],(150,280,1.14))]));LB(v,t,a+.02,s-.04,'ONLY EVER','THE RECTUM?',p(147,452),GOLD,40);LB(v,t,s,c['caught']-.04,'USUALLY NO','REGULAR CHECKS',None,GRN,40)
    else:                                                  # blue dye, lift, out through the scope
        a,o,m=c['caught'],c['out'],c['come'];e=c['quiet']
        if t<o:im=seq('dye',ss(t,a-.05,o-.10))
        elif t<m:im=T_['lift'][int(round(7*ss(t,o,o+.45)))][0].copy()
        else:im=T_['hole'][0].copy()
        d=FOOT['d']
        if a+.35<t<m:k=(np.abs(d-1.09)<.05)&((np.arctan2(Y-PCN[1],X-PCN[0])*9+t*9)%2<1.2)&(t<o+.35);im[k]=(255,246,170)
        kx=ss(t,o+.05,m-.05)
        if t<m:snare(im,t,kx) if t>o else None
        else:
            q=ss(t,m,m+.55);x,y=lp(PCN[0],215,q),lp(PCN[1],640,q*q);sc=1+.9*q;cable(im,[(W+20,H+60),(x+30,y+90),(x+16,y+44)],9,((8,8,14),(210,222,230),(255,255,255)));put(im,np.zeros(PMK.shape+(3,),np.uint8)+np.array([20,6,24],np.uint8),cv2.dilate(PMK.astype(np.uint8),np.ones((3,3)))>0,x,y,sc*1.02,-20*q);put(im,PIM,PMK,x,y,sc,-20*q)
        v,p=view(im,*keys(t,[(a,(160,250,1.14)),(o,(164,256,1.14)),(m,(168,256,1.2)),(e,(160,254,1.14))]));scopeframe(v,135,216,186);LB(v,t,a+.02,o-.04,'CAUGHT EARLY','',None,GRN);LB(v,t,o,e-.04,'OFTEN COMES OUT','THROUGH THE SCOPE',None,GRN)
        if t>m+.45:q=p(*PCN);tick(v,int(q[0]),int(q[1]),t-m-.45,1.2)
    return cuts(v,t,C,['great','why','look','uc','lining','patch','flat','wrong','feel','eight','bile','rect','caught','quiet'])
if __name__=='__main__':main('quietpatch',frame,DUR,sys.argv)
