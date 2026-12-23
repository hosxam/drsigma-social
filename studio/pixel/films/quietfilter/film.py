import sys;sys.path.insert(0,'/home/claude/px/vid/quietfilter')
from scen import *
import scen as _s_
globals().update({k:v for k,v in vars(_s_).items() if k.startswith('_') and not k.startswith('__')})
C,DUR=cues('quietfilter',dict(why=('so why',0,-.06),year=('for a',0,-.05),six=('hes six',0,-.10),cold=('he had',0,-.05),came=('then these',0,-.08),shin=('his shins',0,-.08),ank0=('his ankles',0,-.05),looks=('it looks',0,-.08),butf=('but he',0,-.05),didnt=('didnt fall',0,-.02),plate=('his platelets',0,-.08),norm=('normal',0,-.03),clot=('so his',0,.10),fever=('spots with',0,-.08),orill=('or a',0,-.05),emerg=('thats an',0,-.05),
 clumps=('clumps of',0,-.10),iga=('called iga',0,-.04),stuck=('got stuck',0,-.05),swell=('the walls swelled',0,-.06),leak=('and they',0,-.02),skin=('in his skin',0,-.08),spot=('thats a',0,-.05),ankle=('in his ankle',0,-.10),gut=('in his gut',0,-.10),cramp=('it cramps',0,-.02),more=('and one',0,-.10),tiny=('full of',0,-.05),filt=('the filter in',0,-.10),heals=('the skin',0,-.10),but=('but the',0,-.06),weeks=('weeks later',0,-.05),hurt=('it doesnt',0,-.10),only=('only the cup',0,-.10),
 check=('so check',0,-.10),bp=('and his blood',0,-.08),twelve=('for 12',0,-.10),most=('most children',0,-.08),name=('its called',0,-.10),spots=('the spots',0,-.10) if 0 else ('the spots are',0,-.10),part=('the part',0,-.05),cup=('the cup shows',0,-.10),rest=('the rest',0,-.02)),tail=1.05)
T0=.24;TE=DUR-.62
PUR=(170,60,190);LIM=(90,190,60)
rk=np.array([hs(i,2) for i in range(NS)])
def fadegr(k):return 1.0
def tick(v,x,y,s,q,c=(40,200,120)):
    k=cl(q/.14);
    if k<=0:return
    a,b,d=(x-s,y),(x-s//3,y+int(s*.7)),(x+s,y-int(s*.8));P=[a,b] if k<.4 else [a,b,(int(lp(b[0],d[0],(k-.4)/.6)),int(lp(b[1],d[1],(k-.4)/.6)))]
    for th,cc in((max(5,s//2+3),(12,40,34)),(max(3,s//2),c)):cv2.polylines(v,[np.array(P,np.int32)],False,cc,th)
def thermo(v,x,y,h):
    """fever thermometer; bulb at the bottom"""
    cv2.rectangle(v,(x-9,y-90),(x+9,y),(20,20,34),-1);cv2.circle(v,(x,y-90),9,(20,20,34),-1);cv2.circle(v,(x,y+6),16,(20,20,34),-1);cv2.rectangle(v,(x-7,y-90),(x+7,y),(240,244,250),-1);cv2.circle(v,(x,y-90),7,(240,244,250),-1);cv2.circle(v,(x,y+6),14,(240,244,250),-1);cv2.circle(v,(x,y+6),11,(222,40,50),-1);yt=int(lp(y-10,y-86,h));cv2.rectangle(v,(x-3,yt),(x+3,y),(222,40,50),-1);v[yt:y,x-3]=(255,130,120);cv2.circle(v,(x-4,y+2),3,(255,170,160),-1)
    for i in range(8):yy=y-14-i*10;v[yy:yy+2,x+9:x+(17 if i%2 else 14)]=(20,20,34)
_dyy,_dxx=np.mgrid[0:88,0:88]-44.
_ang=np.degrees(np.arctan2(_dyy,_dxx));_rd=np.hypot(_dxx,_dyy)
def dial(v,x,y,a):
    """pressure dial, no numbers: needle settles in the green"""
    s=v[y-44:y+44,x-44:x+44];s[_rd<44]=(16,18,34);s[_rd<41]=(200,210,222);s[(_rd<41)&(_dxx+_dyy<-20)]=(244,248,252);s[_rd<36]=(250,248,238)
    q=(_ang+360-150)%360;z=(_rd<33)&(_rd>25)
    for lo,hi,c in((0,140,(60,196,130)),(140,185,(246,190,60)),(185,240,(228,60,60))):s[z&(q>=lo)&(q<hi)]=c
    for d in range(0,241,20):
        r=math.radians(150+d);cv2.line(s,(int(44+24*math.cos(r)),int(44+24*math.sin(r))),(int(44+33*math.cos(r)),int(44+33*math.sin(r))),(30,30,46),1)
    r=math.radians(150+a);cv2.line(s,(44,44),(int(44+28*math.cos(r)),int(44+28*math.sin(r))),(20,20,34),3);cv2.circle(s,(44,44),5,(20,20,34),-1);cv2.circle(s,(43,43),2,(200,210,222),-1)
_ca=CUF['sw'][0];_a,_b2=np.array(_ca['sh']),np.array(_ca['el']);_ab=_b2-_a;_u=((X_-_a[0])*_ab[0]+(Y_-_a[1])*_ab[1])/(_ab@_ab);_w=((X_-_a[0])*_ab[1]-(Y_-_a[1])*_ab[0])/np.linalg.norm(_ab)
def cuff(t,q,pale=0.,shut=False):
    f=CUF['sw'][1 if shut else 0];im=CUF['bg'].copy();im[f['m']]=f['im'][f['m']]
    if shut:
        for L_ in(((55,199),(60,202),(66,203),(74,199)),((91,197),(97,201),(104,200),(111,194))):cv2.polylines(im,[np.array(L_,np.int32)],False,(58,24,22),2)
    if q is not None:
        pr=.5-.5*math.cos(min(1,q/.55)*math.pi);ro=pr*3
        z=(_u>.10)&(_u<.86)&(np.abs(_w+2)<17+ro);v_=.62-.30*(_w+4)/18+.10*np.sin(_u*22)+.05*N1;c=ramp(np.clip(v_,0,.99),hx('0a1448 16288a 2a48c8 4a72ec 86a8fc c8dcff'),.8);im[z]=c[z];e=ringout(z);im[e]=(14,14,40);s=z&(np.abs(_u-.48)<.05);im[s]=(236,240,250)
        p=bez([(178,292),(212,330),(250,250),(222,196)],24).astype(np.int32)
        for th,cc in((6,(14,14,34)),(3,(70,80,110)),(1,(150,164,196))):cv2.polylines(im,[p],False,cc,th)
        dial(im,222,152,20+170*pr*(1-ss(q,.62,1.25)*.52)+3*math.sin(q*16)*(q>.6))
    return im
def loupe(im,t,x,y,r,k):
    """magnifier over the cup: a few red cells"""
    if k<=0:return
    r=int(r*k);d=np.hypot(X_-x,Y_-y);z=d<r;S=ramp(np.clip(.60+.06*N2+.05*N1-.2*(d/max(r,1))**3,0,.99),hx('946408 c08a14 e0ac28 f2c844 fade74 fff0ac'),.8)
    for i in range(9):a=i*2.4;R=r*.92*math.sqrt(hs(i,5));cp(S,RBC[26 if i%2 else 18][(i*3+int(t*2+i))%10],x+R*math.cos(a)+4*math.sin(t*1.3+i),y+R*math.sin(a)+4*math.cos(t+i*2))
    im[z]=S[z];a=(d>=r)&(d<r+7);im[a]=_rv2[a];im[np.abs(d-r)<.8]=(12,14,24);im[np.abs(d-r-7)<.8]=(12,14,24);n=np.array([.72,.70])
    for th,cc in((15,(12,14,24)),(11,(36,64,192)),(4,(104,146,250))):cv2.line(im,tuple(int(q) for q in np.array([x,y])+n*(r+8)),tuple(int(q) for q in np.array([x,y])+n*(r+52)),cc,th)
_rv2=ramp(np.clip(.55+.2*np.sin((X_-Y_)/14.),0,.99),hx('26305a 5a6a92 9aaac6 d4deec ffffff'),.8)
_cbg=ramp(np.clip(.52+.06*N3+.07*((X_/26.).astype(int)%2)-.20*np.clip(Y_/520.,0,1)+.02*N1,0,.99),hx('96580e c07c18 e0a02a f2be44 fad468 fee694'),.8)
def bigcup(t,q0=None):
    im=_cbg.copy();k=Y_>=392;im[k]=_top[np.clip(Y_-4,0,H-1).astype(int),X_.astype(int)][k];k=Y_>=430;im[k]=_fr[k];im[391]=(26,24,40);im[429]=(20,20,50);im[430:432]=(130,150,220)
    cupshadow(im,150,414,54);cupat(im,150,414,big=True);return im
def minicup(v,x,y):
    v[y-10:y+11,x-8:x+9]=(20,20,34);v[y-4:y+10,x-7:x+8]=(248,214,90);v[y-4:y-1,x-7:x+8]=(214,230,242);v[y+1:y+7,x-3:x+5]=(250,250,250);v[y-9:y-4,x-8:x+9]=(60,102,228);v[y-9:y-8,x-8:x+9]=(164,192,255);v[y-3:y+9,x-6]=(255,246,190)
def minicuff(v,x,y):
    v[y-8:y+9,x-10:x+7]=(20,20,34);v[y-7:y+8,x-9:x+6]=(74,114,236);v[y-7:y-5,x-9:x+6]=(168,196,255);v[y-7:y+8,x-3:x-1]=(236,240,250);cv2.line(v,(x+6,y),(x+11,y-5),(20,20,34),2);cv2.circle(v,(x+12,y-7),5,(20,20,34),-1);cv2.circle(v,(x+12,y-7),4,(250,248,238),-1);cv2.line(v,(x+12,y-7),(x+14,y-10),(226,50,50),1)
_SCR=_cbg[20:20+VH,14:14+VW].copy();_SCR=(_SCR*.86).astype(np.uint8)
def year(t):
    q=t-C['twelve'];v=np.roll(_SCR,0,0).copy();x0,y0,w,h,g=11,34,78,72,7;end=C['name']-.50;n=(t-C['twelve']-.30)/((end-C['twelve']-.30)/12.)
    v[14:VH-122+4,4+4:VW-4+4]=(v[14:VH-122+4,4+4:VW]*.5).astype(np.uint8)[:, :VW-8]
    for i in range(12):
        cx=x0+(i%3)*(w+g);cy=26+(i//3)*(h+g+2);k=ss(q,.0+.018*i,.16+.018*i)
        if k<=.05:continue
        hh=max(2,int(h*k));yy=cy+(h-hh)//2;done=n>=i+.5;v[yy+3:yy+hh+3,cx+3:cx+w+3]=(60,34,10);v[yy-1:yy+hh+1,cx-1:cx+w+1]=(20,18,30);v[yy:yy+hh,cx:cx+w]=(214,246,222) if done else (250,246,234)
        if k<.98:continue
        v[yy:yy+20,cx:cx+w]=(36,166,110) if done else (214,60,54);txt(v,(cx+w//2,yy+10),'MONTH',SK,(255,250,240),'mm') if 0 else None
        for hx_ in(16,w-18):v[yy-4:yy+5,cx+hx_:cx+hx_+3]=(60,60,80)
        minicup(v,cx+16,yy+40);minicuff(v,cx+42,yy+40);txt(v,(cx+w//2,yy+10),str(i+1),VT(32),(255,252,244),'mm')
        if done:tick(v,cx+w-15,yy+60,8,(n-i-.5)*.17)
        if n>=i and n<i+1:
            for a in range(2):cv2.rectangle(v,(cx-2-a,yy-2-a),(cx+w+1+a,yy+hh+1+a),(250,130,30),1)
    return v
def frame(t):
    v=frame_(t)
    return cuts(v,t,C,['six','looks','plate','fever','clumps','ankle','gut','more','heals','hurt','only','check','bp','twelve','name','spots','cup'])
def bar(v,t,t0,k,txt2=None):
    if t<t0:return
    y=int(lp(-44,28,ss(t,t0,t0+.16)));x=14;w=242;h=46
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(14,22,34);v[y:y+2,x:x+w]=(60,210,150);txt(v,(x+9,y+14),'PLATELETS',VT(32),(226,216,250),'lm')
    a,b=x+10,x+w-10;Y0=y+30;v[Y0:Y0+9,a:b]=(66,60,96);m0,m1=a+62,a+176;v[Y0:Y0+9,m0:m1]=(40,170,110);v[Y0:Y0+2,m0:m1]=(130,236,180);px=int(lp(a+4,a+122,k));v[Y0-4:Y0+13,px-3:px+4]=(12,12,20);v[Y0-3:Y0+12,px-2:px+3]=(255,250,236)
    if k>=.99:txt(v,(x+w-8,y+14),'NORMAL',VT(32),(110,236,170),'rm')
def frame_(t):
    c=C
    if t<c['six']:
        al=1-ss(t,.42,1.75);im=legs(t,1.,al);hookcup(im,t,T0);zz=keys(t,[(0,(150,292,1.16)),(1.9,(152,292,1.14)),(2.5,(156,296,1.18)),(c['six'],(160,300,1.24))]);q=t-T0;a=shake(q,3) if q>=0 else(0,0);v,p=view(im,zz[0]+a[0],zz[1]+a[1],zz[2])
        LB(v,t,.10,c['why']-.02,'THE SPOTS','ARE FADING',None,PUR,30);LB(v,t,c['why'],c['six']-.03,'WHY PEE IN A CUP','FOR A WHOLE YEAR?',None,GOLD);return v
    if t<c['came']:
        gr=0.;im=boy(t,1e-3,0);v,p=view(im,*keys(t,[(c['six'],(146,262,1.12)),(c['cold'],(142,244,1.24)),(c['came'],(136,232,1.40))]))
        LB(v,t,c['six']+.05,c['cold']-.02,"HE'S SIX",'',None,BLU);LB(v,t,c['cold'],c['came']-.02,'HE HAD A COLD','',None,CY);return v
    if t<c['looks']:
        gr=np.array([max(1e-3,1.25*ss(t,c['came']+.05+.75*r,c['came']+.18+.75*r)-.25*ss(t,c['came']+.18+.75*r,c['came']+.40+.75*r)) for r in rk]);im=legs(t,gr,1.)
        v,p=view(im,*keys(t,[(c['came'],(150,270,1.16)),(c['shin'],(150,252,1.20)),(c['shin']+.45,(116,226,1.75)),(c['ank0'],(116,232,1.78)),(c['ank0']+.42,(98,312,1.90)),(c['looks'],(97,316,1.98))]))
        LB(v,t,c['came']+.02,c['shin']-.02,'THEN THESE','CAME UP',None,PUR);LB(v,t,c['shin']+.02,c['ank0']-.02,'HIS SHINS','',None,PUR);LB(v,t,c['ank0']+.02,c['looks']-.02,'HIS ANKLES','',None,PUR);return v
    if t<c['plate']:
        im=stairs(t-c['looks']);v,p=view(im,*keys(t,[(c['looks'],(176,208,1.30)),(c['butf'],(136,270,1.16)),(c['plate'],(140,262,1.20))]))
        b=card(v,t-c['looks']-.12,'HE FELL DOWN','THE STAIRS?',44);cross(v,t-c['didnt'],*b);LB(v,t,c['didnt']+.05,c['plate']-.02,"HE DIDN'T FALL",'',None,RED);return v
    if t<c['fever']:
        im=lens(t,ss(t,c['clot'],c['clot']+.95));v,p=view(im,*keys(t,[(c['plate'],(156,250,1.12)),(c['clot'],(166,244,1.20)),(c['fever'],(176,240,1.34))]));bar(v,t,c['plate']+.02,ss(t,c['plate']+.12,c['norm']+.18))
        LB(v,t,c['plate']+.1,c['clot']-.02,'HIS PLATELETS','ARE NORMAL',None,GRN);LB(v,t,c['clot'],c['fever']-.02,'SO HIS BLOOD','CAN CLOT',None,GRN);return v
    if t<c['clumps']:
        em=ss(t,c['emerg'],c['emerg']+.25);dk=lambda a:(a*np.array([.62,.60,.86])).astype(np.uint8)
        if t<c['orill']:
            im=dk(legs(t*.2,1.,1.,0.1));v,p=view(im,*keys(t,[(c['fever'],(140,240,1.20)),(c['orill'],(140,250,1.32))]));thermo(v,196,226+int(120*(1-ss(t,c['fever'],c['fever']+.18))),ss(t,c['fever']+.12,c['fever']+.7))
        else:
            im=cuff(t,None,shut=True);f=CUF['sw'][1];g=im[f['m']].astype(float);l=g@LUMA;im[f['m']]=np.clip(g*.72+l[:,None]*np.array([.30,.30,.31]),0,255).astype(np.uint8);im=(im*np.array([.84,.82,.92])).astype(np.uint8);v,p=view(im,*keys(t,[(c['orill'],(96,196,1.60)),(c['clumps'],(94,200,1.86))]));thermo(v,226,226,1)
        LB(v,t,c['fever']+.03,c['orill']-.02,'SPOTS WITH','A FEVER?',None,RED);LB(v,t,c['orill']+.02,c['emerg']-.02,'OR A CHILD','WHO LOOKS ILL?',None,RED)
        if em>0:
            edge(v,(224,40,50));y=int(lp(480,352,em));h=70
            if y<VH:v[y+4:y+h+4]=(10,6,14);v[y:y+h]=(206,28,42);v[y:y+3]=(255,130,120);v[y+h-3:y+h]=(110,8,24);txt(v,(VW//2,y+h//2),'EMERGENCY',VT(48),(255,250,240),'mm')
        return v
    if t<c['ankle']:
        st=ss(t,c['clumps']+.05,c['stuck']+.30);st=(t-c['clumps'])/(c['stuck']+1.05-c['clumps']);sw=ss(t,c['swell'],c['swell']+.8);lk=ss(t,c['leak'],c['leak']+.35);pool=ss(t,c['leak']+.45,c['spot']+.30)*1.
        im=vessel(t,st,sw,lk,pool,1-.35*sw,c['leak']);v,p=view(im,*keys(t,[(c['clumps'],(100,300,1.9)),(c['iga'],(120,300,1.75)),(c['stuck'],(150,296,1.55)),(c['swell'],(160,296,1.50)),(c['leak'],(150,262,1.50)),(c['skin'],(150,210,1.42)),(c['spot'],(150,176,1.46)),(c['ankle'],(150,168,1.50))]))
        LB(v,t,c['clumps']+.05,c['iga']-.02,'CLUMPS OF','AN ANTIBODY',None,LIM);LB(v,t,c['iga'],c['stuck']-.02,'IGA','',None,LIM);LB(v,t,c['stuck'],c['swell']-.02,'STUCK IN HIS','SMALLEST VESSELS',None,LIM);LB(v,t,c['swell'],c['leak']-.02,'THE WALLS','SWELL',None,RED);LB(v,t,c['leak'],c['skin']-.02,'AND THEY LEAK','',None,RED);LB(v,t,c['skin'],c['ankle']-.02,'IN HIS SKIN:','A SPOT',None,PUR);return v
    if t<c['gut']:
        im,(x,y)=ankle(t,t-c['ankle']);v,p=view(im,*keys(t,[(c['ankle'],(160,270,1.14)),(c['gut'],(176,290,1.42))]));LB(v,t,c['ankle']+.02,c['gut']-.02,'IN HIS ANKLE:','IT ACHES',None,RED);return v
    if t<c['more']:
        im=torso(t,0,t-c['gut']);v,p=view(im,*keys(t,[(c['gut'],(112,300,1.40)),(c['more'],(110,322,1.80))]));LB(v,t,c['gut']+.02,c['more']-.02,'IN HIS GUT:','IT CRAMPS',None,RED);return v
    if t<c['heals']:
        k1=c['more']+1.10
        if t<k1:
            im=torso(t,0,0,1-ss(t,c['more'],c['more']+.35)-.001,ss(t,c['more']+.10,c['more']+.45));v,p=view(im,*keys(t,[(c['more'],(110,320,1.50)),(c['more']+.55,(112,322,1.70)),(k1,(140,330,3.4))]))
        elif t<c['filt']-.10:
            im=kidney(t);v,p=view(im,*keys(t,[(k1,(196,258,1.18)),(c['tiny']+.25,(200,252,1.40)),(c['filt']-.10,(214,240,2.1))]))
        else:im=filt(t);v,p=view(im,*keys(t,[(c['filt']-.10,(150,170,2.6)),(c['filt']+.45,(150,238,1.14)),(c['heals'],(150,246,1.18))]))
        v=cuts(v,t,C,[k1,c['filt']-.10]);LB(v,t,c['more']+.05,c['tiny']-.02,'ONE MORE PLACE','',None,BLU);LB(v,t,c['tiny'],c['filt']-.02,'FULL OF TINY','VESSELS',None,BLU);LB(v,t,c['filt'],c['heals']-.02,'THE FILTER IN','HIS KIDNEY',None,BLU);return v
    if t<c['hurt']:
        tl=c['weeks']-.62;lk=ss(t,tl,tl+.5);a=legs(t,1.,1-ss(t,c['heals']+.05,c['but']+.1));va,_=view(a,98,216,1.55);im=filt(t,lk,tl,ss(t,c['but'],c['but']+.7));z=keys(t,[(c['heals'],(150,240,1.14)),(c['but'],(150,240,1.14)),(c['weeks'],(150,300,1.22)),(c['hurt'],(150,320,1.28))]);vb,_=view(im,*z)
        sx=int(keys(t,[(c['heals'],(270,0)),(c['heals']+.22,(135,0)),(c['but'],(135,0)),(c['but']+.5,(74,0)),(c['hurt'],(66,0))])[0]);v=vb.copy() if 1 else 0
        if sx<270:
            sh=(270+sx)//2-135;v[:,sx:]=vb[:,max(0,sx-sh):max(0,sx-sh)+270-sx] if 0 else np.roll(vb,sh,1)[:,sx:]
        s0=max(0,135-sx//2-6);v[:,:sx]=va[:,s0:s0+sx];v[:,max(0,sx-2):sx+2]=(244,238,222);v[:,max(0,sx-3):max(0,sx-2)]=(16,14,24);v[:,sx+2:sx+3]=(16,14,24)
        LB(v,t,c['heals']+.04,c['but']-.02,'THE SKIN HEALS','',None,GRN);LB(v,t,c['but'],c['weeks']-.02,'BUT THE FILTER','CAN START LEAKING',None,RED);LB(v,t,c['weeks'],c['hurt']-.02,'WEEKS LATER','',None,RED);return v
    if t<c['only']:
        im=boy(t,1e-3,0,sp=.8);v,p=view(im,*keys(t,[(c['hurt'],(146,250,1.14)),(c['only'],(140,240,1.26))]));LB(v,t,c['hurt']+.03,c['only']-.02,"IT DOESN'T HURT",'',None,CY);return v
    if t<c['check']:
        im=bigcup(t);loupe(im,t,142,318,56,ss(t,c['only']+.18,c['only']+.48));v,p=view(im,*keys(t,[(c['only'],(150,292,1.16)),(c['check'],(148,300,1.36))]));LB(v,t,c['only']+.03,c['check']-.02,'ONLY THE CUP','KNOWS',None,GOLD,30);return v
    if t<c['bp']:
        im=bigcup(t);v,p=view(im,*keys(t,[(c['check'],(150,300,1.12)),(c['bp'],(150,300,1.22))]));tick(v,206,120,18,t-c['check']-.40);LB(v,t,c['check']+.02,c['bp']-.02,'CHECK HIS URINE','',None,GOLD);return v
    if t<c['twelve']:
        im=cuff(t,t-c['bp']);v,p=view(im,*keys(t,[(c['bp'],(150,270,1.12)),(c['twelve'],(154,256,1.28))]));LB(v,t,c['bp']+.02,c['twelve']-.02,'AND HIS','BLOOD PRESSURE',None,BLU);return v
    if t<c['name']:
        v=year(t);LB(v,t,c['twelve']+.02,c['most']-.02,'FOR 12 MONTHS','',None,GOLD);LB(v,t,c['most'],c['name']-.02,'MOST CHILDREN','DO VERY WELL',None,GRN);return v
    if t<c['spots']:
        im=vessel(t,2,.75,.0,0,.7,0);v,p=view(im,*keys(t,[(c['name'],(120,300,1.35)),(c['spots'],(176,300,1.55))]));b=card(v,t-c['name']-.05,'IGA','VASCULITIS',40);return v
    if t<c['cup']:
        k=ss(t,c['part']-.15,c['part']+.35);a=legs(t,1.,1.);va,_=view(a,150,222,1.18);vb,_=view(filt(t,1,t-2.2,1),150,250,1.16);y=int(lp(480,206,k));v=va.copy()
        if y<480:v[y:]=vb[60:60+480-y];v[y-2:y+2]=(244,238,222);v[y-3:y-2]=(16,14,24);v[y+2:y+3]=(16,14,24)
        LB(v,t,c['spots']+.03,c['part']-.02,'THE SPOTS ARE','',None,PUR,30);LB(v,t,c['part'],c['cup']-.02,'ONLY THE PART','YOU CAN SEE',None,PUR,30);return v
    # the last cup of the year: comes down at the very end, legs clear
    q=t-TE;im=legs(t,1e-3,0);hookcup(im,t,TE,leave=False);a=shake(q,3) if q>=0 else (0,0);z=keys(t,[(c['cup'],(150,288,1.22)),(DUR,(150,292,1.16))]);v,p=view(im,z[0]+a[0],z[1]+a[1],z[2]);LB(v,t,c['cup']+.03,DUR-.05,'THE CUP SHOWS YOU','THE REST',None,GOLD);return v
if __name__=='__main__':main('quietfilter',frame,DUR,sys.argv)
