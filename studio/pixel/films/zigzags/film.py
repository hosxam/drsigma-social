"""First the zigzags, then the headache. Two stroke risks as two blocks; the pill block can be lifted off."""
import sys;sys.path.insert(0,'/home/claude/px/vid/zigzags')
from world import *
import world as WD, artery as AR
C,DUR=cues('zigzags',dict(ache=('then the headache',0,-.05),why=('so why',0,-.05),cr=('crossing',0,-.10),eye=('those zigzags',0,-.10),arent=('arent',0,-.05),wave=('a slow wave',0,-.10),back=('crossing the back',0,-.05),fire=('cells',0,-.30),quiet=('then go quiet',0,-.05),flow=('and the blood',0,-.06),dip=('dip',0,-.05),aura=('thats called',0,-.10),pas=('it passes',0,-.05),but=('but people',0,-.10),high=('higher risk',0,-.10),age=('at her age',0,-.06),still=('its still',0,-.05),add=('now add',0,-.10),pilln=('pill',1,-.05),cont=('it contains',0,-.06),mk=('and estrogen',0,-.10),rdy=('little more',0,-.10),so1=('so thats one',0,-.10),stk=('stacked',0,-.05),says=('she says',0,0),only=('its only',0,-.05),isn=('but the headache',0,-.06),clue=('the clue is',0,-.10),bef=('comes before',0,-.05),ask=('so ask',0,-.10),li=('any lights',0,-.04),ln=('any lines',0,-.04),bl=('any blind',0,-.04),pain=('before the pain',0,-.05),yes=('if its yes',0,-.05),nop=('no combined',0,-.10),npa=('no patch',0,-.06),nri=('and no ring',0,-.02),they=('they carry',0,-.05),st=('and she isnt',0,-.10),pop=('the progestogen',0,-.05),coil=('so is a',0,-.05),end=('the zigzags may',0,-.10),ex=('that extra',0,-.10),dn=('doesnt have',0,-.05)),tail=1.0)
c=C;LOOP=DUR-.42
def hud(v,x,y,w,name,val,col,t0,t):
    """a small bar gauge without numbers"""
    y=int(y-60*(1-ss(t,t0,t0+.18)))
    if y<-30:return
    v[max(0,y+3):y+39,x+3:x+w+3]=(6,6,12);v[max(0,y-1):y+36,x-1:x+w+1]=(10,8,16);v[max(0,y):y+35,x:x+w]=(14,22,36);v[max(0,y):max(0,y+2),x:x+w]=col
    if y>0:
        txt(v,(x+8,y+6),name,SK,(176,196,214));n=14;s=(w-16)//n
        for i in range(n):v[y+18:y+29,x+8+i*s:x+8+i*s+s-2]=col if i<val*n else (34,44,62)
# ------------------------------------------------------------ the desk (600 wide)
def mkdesk():
    r=[]
    for sd,pal in((1,'08242a 0e363c 164c50 206266 2e7a7c 46969a 72b6b6'),(2,'0a2a1c 103e28 185638 22704a 32905e 58b282 92d4ae')):
        v=.42+.05*n26+.05*n1+.03*n2+.14*np.exp(-((X-120)**2+(Y-120)**2)/30000);r.append(ramp(np.clip(v,0,.99),hx(pal),.8))
    d=np.concatenate(r,1).copy();d[:,296:304]=(20,14,26);d[:,298:302]=(196,150,90)
    for x0,x1,tt in((22,278,'RX'),(322,578,None)):
        d[30:512,x0+7:x1+8]=(d[30:512,x0+7:x1+8]*.45).astype(np.uint8);p=ramp(np.clip(.80+.04*n26[24:504,:x1-x0]+.03*n1[24:504,:x1-x0],0,.99),hx('8a7a80 b4a4a2 d2c6bc e8dfd0 f4eee0 fbf8ee'),.6);d[24:504,x0:x1]=p;d[24:504,x0:x0+1]=L;d[24:504,x1-1:x1]=L;d[24:25,x0:x1]=L
        d[24:44,x0+1:x1-1]=(30,110,120) if tt else (24,130,90)
        for y in range(70,500,22):d[y,x0+14:x1-14]=(196,206,212)
    return d
DESK=mkdesk()
def deskbase(full=True):
    """items lie on the sheets; cached"""
    D_=DESK.copy()
    def pr(n,x,y,sc=1.,rot=0):
        d=PR[n];h,w=d['m'].shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;B=A.copy();B[:,2]+=6;S=(600,H);s=cv2.warpAffine(d['m'].astype(np.uint8),B,S,flags=0)>0;bb=np.tile(BB,(1,2))[:,:600];s&=bb<.8;D_[s]=(D_[s]*.45).astype(np.uint8);a=cv2.warpAffine(d['im'],A,S,flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,S,flags=0)>0;D_[m]=a[m]
    pr('coc',152,150,.96,3)
    if not full:return D_
    pr('patch',92,298,1.02,0);pr('ring',212,298,1.02,0);pr('pop',450,140,.88,-3);pr('coil',452,316,.92,0);return D_
DSK=deskbase();DSK1=deskbase(False)
PEN=HD['pen']
def pen(im,x,y,sc=.9):h,w=PEN['m'].shape;tx,ty=PEN['tip'];cx,cy=x-(tx-w/2)*sc,y-(ty-h/2)*sc;shadow(im,PEN['m'],cx,cy,sc,0,12,.45,.7);put(im,PEN['im'],PEN['m'],cx,cy,sc)
def crossink(im,x0,y0,x1,y1,k):
    """two marker strokes; returns where the tip is"""
    tip=(x0,y0)
    for (a,b),q in zip((((x0,y0),(x1,y1)),((x1,y0),(x0,y1))),(cl(k*2.4),cl(k*2.4-1.4))):
        if q>0:
            e=(int(lp(a[0],b[0],q)),int(lp(a[1],b[1],q)));a=(int(a[0]),int(a[1]))
            for th,cc in((9,(110,8,24)),(6,(222,30,50)),(2,(255,112,112))):cv2.line(im,a,e,cc,th)
            tip=e
    if 1<k*2.4<1.4:q=(k*2.4-1)/.4;tip=(lp(x1,x1,q),lp(y1,y0,q))
    return tip
BX=((46,82,258,216),(46,246,138,350),(166,246,258,350))
# ------------------------------------------------------------ her artery, an ordinary healthy one
ART=AR.build(50.,0.)
PHS=np.random.default_rng(5).random((60,6))
def artery(t):
    im=ART.copy();q0=ss(t,c['rdy'],c['rdy']+1.0)
    for i in range(34):
        a=PHS[i];l=a[1]*2-1;sp=70*(1.2-.6*abs(l));u=(a[0]*400+t*sp)%400-200;v=l*37+AR.wv(u)+2*math.sin(t*2+i*2);x,y=AR.xy(u,v);cell(im,x,y,9.5-2*a[2],AR.TH+t*(a[3]-.5)*3+i,.42+.5*abs(math.sin(i*1.7+t*.9)))
    r=np.random.default_rng(11);S0=(26.,AR.HW-5)                                    # a loose net starts beside the wall
    for i in range(22):
        k=cl(q0*1.7-i*.032)
        if k<=0:continue
        a=(S0[0]+r.uniform(-66,66),S0[1]-r.uniform(0,5));b=(S0[0]+r.uniform(-54,54),S0[1]-r.uniform(16,46));m=((a[0]+b[0])/2+r.uniform(-34,34),(a[1]+b[1])/2+r.uniform(-16,16));P=bez([a,m,b],14)[:max(2,int(14*k))];p=[np.array([AR.xy(u_,v_+float(AR.wv(u_))) for u_,v_ in P]).round().astype(np.int32)];cv2.polylines(im,p,False,(74,34,20),3);cv2.polylines(im,p,False,(255,224,140) if i%3 else (255,248,214),1)
    for i in range(7):
        k=cl(q0*1.6-i*.08);
        if k>0:u=S0[0]-48+i*16;x,y=AR.xy(u,lp(0,S0[1]-6-(i%3)*7,k)+float(AR.wv(u)));bbl(im,x,y,4,'2c1a4a 54348a 8a62c8 bc9cf0 ecdcff')
    k_=ss(t,c['mk'],c['mk']+.5)
    for i in range(20):
        a=PHS[i+36];
        if a[5]>k_:continue
        u=(a[0]*400+t*(38+22*a[2]))%400-200;v=(a[1]*2-1)*36+float(AR.wv(u))+4*math.sin(t*2.4+i);x,y=AR.xy(u,v);bbl(im,x,y,5,'5a3004 9a5a0a d8921c f8c840 ffe88c fffbe0')
    return im
# ------------------------------------------------------------ the strip, close, one pill pushed out
def bigstrip(t):
    im=WD.CLIN.copy();q=t-c['pilln'];b=PR['big'] if q<0 else PR['big1'];dx,dy=shake(q,4) if q>=0 else (0,0);y=252+3*math.sin(t*1.4);sh=lp(320,0,ss(t,c['add'],c['add']+.30));put(im,b['im'],b['m'],150+dx+sh,y+dy,1.);px,py=PR['bigc'];x0,y0=150+px-210,y+py-260
    if q>=0:
        k=ss(q,0,.45);s=lp(20,40,k);x,yy=lp(x0,150,k),lp(y0,226,k)-26*math.sin(math.pi*k);o=ss(t,c['cont']+.05,c['cont']+.40)
        dk=(BB<.55*k);im[dk]=(im[dk]*.42).astype(np.uint8)
        if o<=0:bbl(im,x,yy,s,'4a0c30 7a1a48 a82e60 d04a7c ea6e98 f694b2 fcb8cc ffd8e2 fff0f4')
        else:
            z=np.zeros((101,101,3),np.uint8);bbl(z,50,50,40,'4a0c30 7a1a48 a82e60 d04a7c ea6e98 f694b2 fcb8cc ffd8e2 fff0f4');m=z.any(-1)
            for i in range(26):
                a=PHS[i];an=a[0]*6.283+.5*t*(a[1]-.5);R=(16+88*a[2]**.6)*o+3*math.sin(t*2+i);bbl(im,150+R*math.cos(an),226+R*.95*math.sin(an),6 if i%3 else 7,'5a3004 9a5a0a d8921c f8c840 ffe88c fffbe0')
            xx=np.mgrid[0:101,0:101][1]
            for sd in(-1,1):
                mm=m&((xx-50)*sd>0);g=74*o;put(im,z,mm,150+sd*g,226+6*o,1.,-sd*24*o);
    return im
# ------------------------------------------------------------ cortex: the front passes, then the flow dips
XF=lambda t:lp(-60,370,cl((t-c['fire'])/(c['flow']+.15-c['fire'])))
_ts=np.arange(0,4.5,1/60);_f=lambda t:1-.58*ss(t,c['flow']+.2,c['dip']+.15)*(1-.75*ss(t,c['aura']-.42,c['aura']));_ph=np.cumsum([_f(c['fire']+x)*74/60 for x in _ts])
def cortexf(t):
    xf=XF(t);q=X-xf+7*n7+3*n3;im=WD.CX['n'].copy();back=ss(t,c['aura']-.40,c['aura'])
    k=(q<-26)&(BB>back);im[k]=WD.CX['q'][k];k=(np.abs(q)<34)&(BB<1.5-np.abs(q)/24.);im[k]=WD.CX['f'][k];f=_f(t);g=np.clip(1-(f-.42)/.58,0,1)
    k=(np.abs(q)<15)&(BB<.30)&(Y<330);im[k]=(255,250,226)
    rbcs(im,_ph[int(np.clip((t-c['fire'])*60,0,len(_ph)-1))],lp(1,.58,g),t);return im
# ------------------------------------------------------------ pages
def picard(v,x,y,q,name,kind,t,tick=0.):
    """a small picture of what she sees"""
    w,h=242,88
    if q<=0:return
    k=ss(q,0,.16);x=int(lp(-w-10,x,k));z=np.zeros((h+4,w+4,3),np.uint8);z[4:,4:]=(8,8,14);z[:h,:w]=(18,14,28);z[2:h-2,2:w-2]=CREAM[2:h-2,2:w-2];s=screenim(t+3)
    p=s[60:60+76,20:20+92].copy()
    if kind==0:
        p=dim(p,.55)
        for i in range(13):a=RN[i];u=.5+.5*math.sin(t*2*math.pi*.9+i*2.1);xx,yy=int(6+a[0]*80+4*math.sin(t+i)),int(6+a[1]*64+4*math.cos(t*1.2+i));r=int(1+3*u);cv2.circle(p,(xx,yy),r+2,(150,120,60),-1);cv2.circle(p,(xx,yy),r,(255,246,200),-1);p[yy,max(0,xx-r-3):xx+r+4]=(255,236,150);p[max(0,yy-r-3):yy+r+4,xx]=(255,236,150)
    elif kind==1:aura(p,t,60,38,27,1.,0,262,7,False)
    else:
        d=np.hypot(VX[:76,:92]-46,(VY[:76,:92]-38)*1.1)+2*np.sin(t*1.5+VX[:76,:92]/9);m=d<25+6*BV[:76,:92];p[m]=(np.array([104,100,118])+((BV[:76,:92]-.5)*24)[...,None]).clip(0,255).astype(np.uint8)[m]
    z[6:82,6:98]=p;cv2.rectangle(z,(5,5),(98,82),(18,14,28),1);txt(z,(110,h//2-12 if ' ' in name else h//2),name.split(' ')[0],VT(32),(22,18,30),'lm')
    if ' ' in name:txt(z,(110,h//2+15),name.split(' ')[1],VT(32),(22,18,30),'lm')
    if tick>0:
        P=np.array([(209,46),(217,56),(232,30)]);n=1+tick*2;cv2.polylines(z,[P[:max(2,int(math.ceil(n)))].astype(np.int32)],False,(8,70,50),8);cv2.polylines(z,[P[:max(2,int(math.ceil(n)))].astype(np.int32)],False,(24,170,120),5)
    a,b=max(0,-x),min(w+4,VW-x)
    if b>a:t_=z[:,a:b];m=np.ones((h+4,w+4),bool);m[:4,w:]=False;m[h:,:4]=False;m=m[:,a:b];v[y:y+h+4,x+a:x+b][m]=t_[m]
def strip2(t,k):
    """two pictures in a row, in order: before -> headache. k 0 = at the headache, 1 = at what came before"""
    A=view(pov(t),150,262,1.12)[0];aura(A,t,118,190,92+4*math.sin(t),1.);B=view(face(t,WD.CAFE,.9,eye=.4,pain=.55+.25*math.sin(t*6)),150,262,1.12)[0]
    if k>.02:B=np.where((BV<.75*k)[...,None],(B*.30).astype(np.uint8),B)
    W2=np.zeros((VH,2*VW+18,3),np.uint8);W2[:]=(14,10,22);W2[:,:VW]=A;W2[:,VW+18:]=B;W2[:, :3]=W2[:,VW-3:VW]=(240,232,214);W2[:,VW+18:VW+21]=(240,232,214);x=int(round((VW+18)*(1-k)));return W2[:,x:x+VW].copy()
def pv(t,cam=(150,262,1.12)):return view(pov(t),*cam)
def frame(t):
    if t<c['ache']:                                       # it bursts open over what she's reading
        s=.20;q=t-s;v,p=pv(t,keys(t,[(0,(156,262,1.12)),(s,(156,262,1.12)),(s+.35,(152,252,1.22)),(c['ache'],(152,250,1.26))]))
        if q>0:aura(v,t,124,186,lp(4,58,ss(q,0,.30)**.7)+44*cl(q/1.3),1.)
        LB(v,t,.42,c['ache']-.04,'FIRST','THE ZIGZAGS',None,(150,110,255))
    elif t<c['why']:
        a=c['ache'];P_=.55+.45*math.sin((t-a)*7);im=face(t,WD.CAFE,1.,(0,-.1),0.,eye=lp(.6,.3,ss(t,a,a+.35)),pain=P_,blink=False);v,p=view(im,*keys(t,[(a,(152,214,1.30)),(c['why'],(154,208,1.50))]));LB(v,t,a+.04,c['why']-.04,'THEN','THE HEADACHE')
    elif t<c['eye']:                                       # why is the pill being crossed out
        a=c['why'];im=DSK1[:,:300].copy();k=cl((t-c['cr'])/.55);tip=crossink(im,34,84,268,214,k);u=ss(t,a-.1,c['cr']);w=ss(t,c['cr']+.60,c['cr']+.95);x,y=lp(lp(230,34,u),tip[0],1. if k>0 else 0),lp(lp(300,84,u),tip[1],1. if k>0 else 0);pen(im,x+60*w,y+30*w-6*(1-min(1,k*9)));v,p=view(im,*keys(t,[(a,(160,216,1.14)),(c['cr'],(150,196,1.18)),(c['eye'],(150,190,1.24))]));LB(v,t,a+.02,c['eye']-.05,'WHY CROSS OUT','HER PILL?')
    elif t<c['wave']:
        a=c['eye'];im=eyeclose(t);z=keys(t,[(a,(150,262,1.12)),(c['arent'],(150,258,1.30)),(c['wave']-.35,(EYC[0],EYC[1],1.5)),(c['wave'],(EYC[0],EYC[1],1.8))]);v,p=view(im,*z);x,y=p(*[float(q) for q in EYC]);k=1-ss(t,c['arent']+.05,c['arent']+.5)
        if k>0:aura(v,t,x,y,30*z[2]/1.12,k,0,262,7,False)
        LB(v,t,a+.03,c['arent']-.04,'THE ZIGZAGS','',None,(150,110,255));LB(v,t,c['arent'],c['wave']-.05,"AREN'T IN",'HER EYE')
    elif t<c['fire']:                                      # the wave over the back of the brain
        a=c['wave'];b=c['back']
        if t<b:im=xhead(t,lp(0,.030,(t-a)/(b-a)));v,p=view(im,*keys(t,[(a,(150,262,1.10)),(b,(108,226,1.55))]));o=BR['view'];LB(v,t,a+.06,b-.04,'A SLOW WAVE','',None,GOLD)
        else:im=closebrain(t,lp(.022,.098,(t-b)/(c['fire']-b)));v,p=view(im,*keys(t,[(b,(116,246,1.45)),(c['fire'],(146,250,1.16))]));LB(v,t,b+.05,c['fire']-.04,'CROSSES THE BACK','OF HER BRAIN',None,GOLD)
    elif t<c['aura']:                                      # cells fire, then go quiet; flow dips
        a=c['fire'];b=c['flow'];im=cortexf(t);v,p=view(im,*keys(t,[(a,(150,232,1.12)),(b-.05,(150,236,1.14)),(b+.45,(150,334,1.36)),(c['aura'],(150,334,1.32))]));LB(v,t,a+.12,c['quiet']-.04,'CELLS FIRE','',None,GOLD);LB(v,t,c['quiet'],b-.05,'CELLS FIRE' if 0 else 'THEN','GO QUIET',None,BLU)
        if t>b:f=_f(t);hud(v,67,24,136,'BLOOD FLOW HERE',lp(.48,.93,(f-.42)/.58),(240,96,84),b,t);LB(v,t,b+.12,c['aura']-.05,'BLOOD FLOW','CAN DIP A WHILE',None,RED,78)
    elif t<c['but']:                                       # the star: it fills her view, then slides away
        a=c['aura'];b=c['pas'];v,p=pv(t,keys(t,[(a,(150,262,1.12)),(b,(150,254,1.18)),(c['but'],(150,262,1.12))]));R=lp(96,158,cl((t-a)/(b-a))) if t<b else lp(158,360,ss(t,b,c['but']-.05));aura(v,t,142,196,R,1-ss(t,b+.18,c['but']-.12),20-14*(t-a),290,None,1-ss(t,b-.1,b+.25));LB(v,t,a+.05,b-.04,'THIS IS','AN AURA',None,(150,110,255));LB(v,t,b,c['but']-.05,'IT PASSES','',None,GRN)
    elif t<c['high']:
        a=c['but'];im=face(t,WD.CAFE,.35,(.0,0),.35);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['high'],(150,226,1.26))]));q=ss(t,a+.45,a+.75)
        if q>0:aura(v,t,132,150,96*q,q,0,250,None,False)
        LB(v,t,a+.05,c['high']-.04,'BUT PEOPLE','WHO GET AURAS',None,(150,110,255))
    elif t<c['add']:                                       # first block
        a=c['high'];b=c['age'];h=a+.22;l=max(0,260*(1-((t-a)/.22)**2));q=t-h;l+=5*abs(math.sin(q*18))*math.exp(-q*9) if q>0 else 0;dx,dy=shake(q,5);im=stack(t,l,None,ss(t,c['still'],c['still']+.2)*(.55+.2*math.sin(t*5)));v,p=view(im,*keys(t,[(a,(150+dx,338+dy,1.36)),(b,(150,338,1.34)),(b+.5,(150,262,1.10)),(c['still'],(150,262,1.10)),(c['add'],(150,300,1.22))]));LB(v,t,a+.05,b-.04,'A HIGHER RISK','OF STROKE',None,RED,44);LB(v,t,b,c['still']-.04,'AT HER AGE',"IT'S SMALL",None,GRN,44);LB(v,t,c['still'],c['add']-.04,"IT'S STILL",'THERE',None,GOLD,44)
    elif t<c['mk']:
        a=c['add'];im=bigstrip(t);v,p=view(im,*keys(t,[(a,(150,256,1.12)),(c['pilln'],(156,232,1.24)),(c['mk'],(150,246,1.16))]));LB(v,t,a+.05,c['cont']-.04,'NOW ADD THE','COMBINED PILL',None,(234,110,152));LB(v,t,c['cont']+.02,c['mk']-.04,'IT CONTAINS','OESTROGEN',None,GOLD)
    elif t<c['so1']:
        a=c['mk'];im=artery(t);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['rdy'],(150,240,1.14)),(c['so1'],(158,268,1.42))]));LB(v,t,a+.05,c['rdy']-.04,'IT MAKES','THE BLOOD',None,GOLD);LB(v,t,c['rdy'],c['so1']-.04,'A LITTLE MORE','READY TO CLOT')
    elif t<c['says']:                                      # second block
        a=c['so1'];b=c['stk'];l=None
        if t>b-.05:l=max(0,300*(1-((t-b+.05)/.26)**2));q=t-b-.21;l+=5*abs(math.sin(q*18))*math.exp(-q*9) if q>0 else 0
        q=t-b-.21;dx,dy=shake(q,7);im=stack(t,0,l,.5*(1-ss(t,b,b+.2)));v,p=view(im,*keys(t,[(a,(150,330,1.30)),(b,(150,318,1.26)),(b+.21,(150+dx,300+dy,1.22)),(c['says'],(150,292,1.20))]));LB(v,t,a+.05,b-.04,'ONE STROKE RISK','',None,(150,110,255),44);LB(v,t,b+.02,c['says']-.04,'STACKED','ON ANOTHER',None,RED,44);edge(v,(224,30,50)) if q>0 and q<.5 else 0
    elif t<c['clue']:                                      # only a headache?
        a=c['says'];im=face(t,WD.CLIN,.45,(.25*math.sin(t*1.1),0),.15 if t<c['isn'] else 0.,pain=.35+.15*math.sin(t*6));v,p=view(im,*keys(t,[(a,(150,236,1.14)),(c['isn'],(150,226,1.22)),(c['clue'],(150,222,1.28))]));x=card(v,t-a-.12,"IT'S ONLY",'A HEADACHE',330) if t>a+.12 else None
        if x:cross(v,t-c['isn']-.05,*x)
        LB(v,t,c['isn']+.35,c['clue']-.04,"THAT ISN'T",'THE CLUE',None,RED,40)
    elif t<c['ask']:
        a=c['clue'];v=strip2(t,ss(t,a+.22,c['bef']+.15));LB(v,t,a+.05,c['bef']-.04,'THE CLUE IS','',None,(150,110,255));LB(v,t,c['bef'],c['ask']-.04,'WHAT COMES','BEFORE IT',None,(150,110,255))
    elif t<c['nop']:                                       # ask her
        a=c['ask'];im=face(t,WD.CLIN,.15,(0,0),.3);d=ss(t,c['li']-.1,c['li']+.1);v,p=view(im,*keys(t,[(a,(150,230,1.20)),(c['nop'],(150,236,1.12))]));v=(v*(1-.62*d)).astype(np.uint8);LB(v,t,a+.04,c['li']-.12,'SO ASK HER','',None,GRN);Yk=ss(t,c['yes']+.05,c['yes']+.3)
        for i,(k,n) in enumerate((('li','LIGHTS?'),('ln','LINES?'),('bl','BLIND SPOTS?'))):picard(v,13,34+i*102,t-c[k],n,i,t,Yk)
        LB(v,t,c['pain'],c['yes']-.04,'BEFORE THE PAIN?','',None,RED);LB(v,t,c['yes'],c['nop']-.04,"IF IT'S YES",'',None,GRN)
    elif t<c['end']:                                       # three out, two in
        a=c['nop'];s=c['st'];o=(0,ss(t,s-.05,s+.40))[t>s-.05];D_=DSK.copy();tips=None
        for (x0,y0,x1,y1),k in zip(BX,('nop','npa','nri')):
            q=cl((t-c[k]-(.12 if k=='nop' else .02))/.42)
            if q>0:tips=crossink(D_,x0,y0,x1,y1,q);last=(c[k],q)
        im=D_[:,int(300*o):int(300*o)+300].copy()
        if t<c['they']+.3:
            nx=(BX[0] if t<c['npa']-.1 else BX[1] if t<c['nri']-.1 else BX[2]);w=ss(t,c['they']-.05,c['they']+.3)
            if tips is None:x,y=lp(200,nx[0],ss(t,a,a+.12)),lp(200,nx[1],ss(t,a,a+.12))
            else:
                x,y=tips
                for k,i in(('npa',1),('nri',2)):
                    if c[k]-.22<t<c[k]+.03:u=ss(t,c[k]-.22,c[k]+.02);x,y=lp(BX[i-1][0],BX[i][0],u),lp(BX[i-1][3],BX[i][1],u)
            pen(im,x+190*w,y+120*w,.9)
        if t>c['they'] and o<1:
            for i in range(24):                            # the same thing inside all three
                g=BX[i%3];a_=PHS[i];u=((t-c['they'])*.55+a_[0])%1
                if (t-c['they'])*2>a_[1]:bbl(im,lp(g[0]+8,g[2]-8,a_[2])+4*math.sin(t*3+i)-300*o,lp(g[3]-10,g[1]-12,u),5,'5a3004 9a5a0a d8921c f8c840 ffe88c fffbe0')
        for k,(x,y,w_,h_) in(('pop',(450,140,212,138)),('coil',(452,300,150,226))):  # lit green
            q=ss(t,c[k],c[k]+.2)
            if q>0:
                x-=300*o;pu=2*math.sin(t*4);b=(np.maximum(np.abs(X-x)-w_/2-pu,np.abs(Y-y)-h_/2-pu));m=(b>0)&(b<11)&(BB<q*(1-b/12));im[m]=(70,240,170);m=(b>-2)&(b<=0)&(q>.5);im[m]=(16,120,84);cx,cy=int(x+w_/2-12),int(y-h_/2+12);P=np.array([(-7,0),(-2,6),(8,-7)])+(cx,cy)
                cv2.circle(im,(cx,cy),int(14*q),L,-1);cv2.circle(im,(cx,cy),int(12*q),(24,170,120),-1);cv2.polylines(im,[P],False,(255,255,255),3) if q>.8 else 0
        v,p=view(im,*keys(t,[(a,(150,214,1.16)),(c['npa']-.05,(150,214,1.16)),(c['npa']+.25,(150,266,1.14)),(c['they'],(150,266,1.12)),(c['they']+.4,(150,250,1.10)),(s+.4,(150,250,1.10)),(c['pop'],(150,220,1.16)),(c['coil'],(150,220,1.16)),(c['coil']+.4,(150,268,1.18)),(c['end'],(150,268,1.2))]))
        LB(v,t,a+.04,c['npa']-.04,'NO COMBINED PILL','');LB(v,t,c['npa'],c['nri']-.04,'NO PATCH','');LB(v,t,c['nri']+.02,c['they']-.04,'NO RING','');LB(v,t,c['they'],s-.05,'THEY CARRY','OESTROGEN TOO',None,GOLD);LB(v,t,s,c['pop']-.04,"SHE ISN'T STUCK",'',None,GRN);LB(v,t,c['pop'],c['coil']-.04,'PROGESTOGEN-ONLY','PILL IS FINE',None,GRN);LB(v,t,c['coil'],c['end']-.04,'SO IS A COIL','',None,GRN,38)
    elif t<c['ex']:
        a=c['end'];v,p=pv(t,keys(t,[(a,(150,262,1.12)),(c['ex'],(152,254,1.18))]));aura(v,t,124,186,lp(10,84,ss(t,a+.12,c['ex'])**.7),ss(t,a+.1,a+.35));LB(v,t,a+.05,c['ex']-.04,'THE ZIGZAGS','MAY COME BACK',None,(150,110,255))
    else:                                                  # the pill block lifts off
        a=c['ex'];q=max(0,t-c['dn']+.12);l=0 if q<=0 else 430*q*q*1.4+1.5*math.sin(t*40)*(q<.25);im=stack(t,0,l);v,p=view(im,*keys(t,[(a,(150,300,1.20)),(c['dn'],(150,296,1.20)),(DUR,(150,262,1.10))]));LB(v,t,a+.05,c['dn']-.04,'THAT EXTRA RISK','',None,RED,44);LB(v,t,c['dn'],LOOP-.02,"DOESN'T",'HAVE TO',None,GRN,300 if 0 else 44)
        if t>LOOP:
            w=ss(t,LOOP,LOOP+.24);v2=pv(t-DUR,(156,262,1.12))[0];v=mosaic(v if w<.5 else v2,1-abs(2*w-1))
    return cuts(v,t,C,['ache','why','eye','wave','back','fire','aura','but','high','add','mk','so1','says','clue','ask','nop','end','ex'])
if __name__=='__main__':main('zigzags',frame,DUR,sys.argv)
