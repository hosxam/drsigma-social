import sys;sys.path.insert(0,'/home/claude/px/vid/goodbyerash')
from parts import *
C,DUR=cues('goodbyerash',dict(gone=('its gone',0,-.05),why=('so why',0,-.06),spots=('pink spots',0,-.05),one=('shes won',0,-.10),caught=('she caught',0,-.08),saliva=('in somebodys',0,-.05),mult=('for days',0,-.10),brain=('her brain',0,-.10),forty=('40 degrees',0,-.05),play=('and she still',0,-.10),anti=('then her antibodies',0,-.10),lost=('the virus lost',0,-.05),drop=('the fever dropped',0,-.12),fast=('fast',0,-.05),only=('and only then',0,-.08),skin=('did the skin',0,-.10),chest=('chest and',0,-.10),neck=('then the neck',0,-.06),so=('so the spots',0,-.12),arent=('arent the',0,.05),seem=('they seem',0,-.12),pas=('passing through',0,-.08),allergy=('is it an',0,-.10),med=('if shes',0,-.06),ask=('ask the doctor',0,-.05),look=('but look',0,-.10),days=('days of fever',0,-.06),fgone=('fever gone',0,-.06),rash=('then a rash',0,-.06),happy=('in a happy',0,-.08),name=('thats',0,-.05),fades=('it fades',0,-.10),fit=('a fit',0,-.10),wake=('a child whos',0,-.08),glass=('or spots',0,-.10),stay=('that dont',0,-.02),wait=('dont wait',0,-.06),help=('get help',0,-.08),end=('the rash isnt',0,-.10),bye=('its the goodbye',0,-.06)),tail=1.25)
CUTS=['one','caught','mult','brain','play','anti','drop','skin','chest','so','seem','allergy','look','happy','fades','fit','wake','glass','wait','end']
def lb(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366):LB(v,t,a,b-.03,s1,s2,ptr,acc,y)
c=C
def room(t,n,k=0.,rk=0.,fl=0.,dy=0,toy=True,dx=0):
    im=rooms(k);motes(im,t);
    if toy:toys(im)
    q=sit(im,n,rk,fl,dx,int(dy+round(1.2*sin(t*2.6))));return im
def hold(im,q,s,x,y,part=2):
    """toy held: goes over the body, under the hands"""
    blit(im,s['im'],s['m'],x,y);k=q['pt']==part;blit(im,her(q),q['m']&k,GX+q['o'][0],GY+q['o'][1])
def hook(t):
    T=lp(40,37,ss(t,.14,.62));rk=ss(t,.16,.85);im=room(t,blk(t,'look') if t<c['why']+.4 else blk(t,'up',2.7,.4),0,rk,1-ss(t,.1,.7),dy=-6*abs(sin(max(0,t-.25)*9))*math.exp(-max(0,t-.25)*4));thermo(im,T,262,96,170);sh=shake(t-.62,3)
    z=keys(t,[(0,(166,252,1.14)),(c['gone'],(164,256,1.18)),(c['why'],(150,250,1.24)),(c['why']+.5,(150,262,1.32)),(c['one'],(150,256,1.44))])
    v,p=view(im,z[0]+sh[0],z[1]+sh[1],z[2]);x,y=p(222,96)
    if t<c['why']:degrees(v,T,min(x,222),max(y,92))
    lb(v,t,.05,c['gone']-.02,'4 DAYS','OF HIGH FEVER');lb(v,t,c['gone'],c['why'],'GONE','THIS MORNING',acc=(20,150,138));lb(v,t,c['why'],c['one'],'SO WHY','PINK SPOTS NOW?');return v
def s_one(t):
    q=t-c['one'];im=rooms(1-ss(q,.0,.7)*.0 if 0 else (1. if q<.16 else 0.));toys(im);a=sit(im,blk(t,'play'),0,0,0,int(round(1.2*sin(t*2.6))));hold(im,a,PR['ring'],150-PR['ring']['m'].shape[1]//2-2,300+int(4*sin(t*6)));v,p=view(im,*keys(t,[(c['one'],(150,270,1.30)),(c['caught'],(150,262,1.42))]))
    k=int(cl(q/.42)*4);dayflag(v,184,82,str(max(1,5-k)));lb(v,t,c['one']+.02,c['caught'],"SHE'S 1");return v
def s_sal(t):
    q=t-c['caught'];u=ss(q,.75,1.35);im=ROOMS[0].copy();im=cv2.blur(im,(9,9));im=(im*.72).astype(np.uint8);im=(im//18*18).astype(np.uint8);s=PR['spoon'];sx=int(lp(300,38,ss(q,0,.38)))
    blit(im,s['im'],s['m'],sx,232+int(3*sin(t*2)))
    dx,dy=sx+62,262+3*sin(t*2);r=lp(26,126,u);cx,cy=lp(dx,150,u),lp(dy,222,u);wob=1+.04*sin(t*7)
    d=np.hypot((X-cx)/wob,(Y-cy)*wob*(1.55-.55*u))/r;m=d<1;ed=(d>=1)&(d<1+2.2/r);v_=.52+.30*(1-d)-.18*((X-cx)+(Y-cy))/r*.5+.05*n2+.02*np.sin(Y/5+t*2);g=R_(v_,'16506c 2a7c9a 4aaac0 7ccfd8 aee8ea dcf8f6');im[m]=(im[m]*.10+g[m]*.90).astype(np.uint8);im[ed]=(12,40,62)
    for i in range(9):
        a,rr=i*2.4+.25*t,.72*math.sqrt((i+.5)/9);x,y=cx+math.cos(a)*r*rr,cy+sin(a)*r*rr*(.65+.35*u)
        if u>.15 or i<4:vir(im,t,x,y,18 if u>.4 else 7,i,1.)
    h=np.hypot((X-cx+r*.42)*1.,(Y-cy+r*.46)*1.7)<r*.20;im[h]=(255,255,255);h=np.hypot(X-cx+r*.16,(Y-cy+r*.66)*1.5)<r*.06;im[h&m]=(255,255,255)
    v,p=view(im,*keys(t,[(c['caught'],(120,254,1.25)),(c['mult'],(150,226,1.16))]));lb(v,t,c['caught']+.05,c['saliva'],'A COMMON VIRUS');lb(v,t,c['saliva'],c['mult'],'IN SOMEBODY\'S','SALIVA');return v
def cells_(t,t0,n=32,dt=.26,extra=None):
    im=flow(t,26,18);cellv(im,t,150,232,.94)
    for i in range(n):
        o=vpos(i,t,t0,dt)
        if o:vir(im,t,o[0],o[1],18 if i%3 else 11.5,i,cl(.3+o[2]))
    return im
def s_mult(t):
    im=cells_(t,c['mult']+.05,32,.24);v,p=view(im,*keys(t,[(c['mult'],(150,232,1.55)),(c['brain'],(150,240,1.12))]));n=min(4,1+int((t-c['mult'])/(c['brain']-c['mult'])*3));lb(v,t,c['mult']+.03,c['brain'],'FOR DAYS','IT MULTIPLIED');return v
def s_brain(t):
    q=t-c['brain'];k=ss(t,c['brain']+.15,c['forty']+.15);im=R_(.30+.08*n3+.0004*Y,hx('08102c 0e1c48 16306a 22488e')*(1-k*.75)+hx('2a0a18 5a1424 962a2c cc5038')*k*.75)
    h,w=GHM.shape;gx,gy=int(4),-146;blit(im,(np.array([44,92,160])*(1-.7*k)+np.array([190,72,56])*.7*k+0*im).astype(np.uint8),GHM,gx,gy,.62);e=GHM&~(cv2.erode(GHM.astype(np.uint8),np.ones((3,3)))>0);blit(im,np.full((h,w,3),(150,210,250) if k<.5 else (255,190,140),np.uint8),e,gx,gy)
    put(im,BR['im'],BR['m'],BX_,BY_,.66,0,tint=((255,120,70),.22*k));hx0,hy0=BX_+(HYP[0]-135)*.66,BY_+(HYP[1]-105)*.66;halo(im,hx0,hy0,22+4*sin(t*6),(255,220,90),.9);cv2.circle(im,(int(hx0),int(hy0)),5,(40,16,20),-1);cv2.circle(im,(int(hx0),int(hy0)),3,(255,232,120),-1)
    dx,dy=218,306;cv2.line(im,(int(hx0),int(hy0)),(dx,dy-40),(40,16,20),4);cv2.line(im,(int(hx0),int(hy0)),(dx,dy-40),(255,214,96),2);R=46;d=np.hypot(X-dx,Y-dy);im[d<R+7]=(24,14,26);z=(d<R+5);im[z]=R_(.5-.4*np.cos(np.arctan2(Y-dy,X-dx)-.8),'3a2a1a 7a5426 c08c3a f0c460 fff0b0')[z];z=d<R;im[z]=R_(.8-.003*(X-dx+Y-dy),'c4b898 ded2b2 eee6cc faf4e2')[z];ang=(np.degrees(np.arctan2(Y-dy,X-dx))+210)%360;z=(d<R-5)&(d>R-15)&(ang<240);im[z]=R_(ang/240,'2a6fc0 3f9ad8 4cc2b0 58c878 f0d048 f8a030 f06a28 dc3830',1.)[z]
    a=math.radians(-210+lp(62,206,k)+2*sin(t*14)*k);cv2.line(im,(dx,dy),(int(dx+math.cos(a)*(R-12)),int(dy+sin(a)*(R-12))),(60,10,20),5);cv2.line(im,(dx,dy),(int(dx+math.cos(a)*(R-12)),int(dy+sin(a)*(R-12))),(226,48,50),3);cv2.circle(im,(dx,dy),6,(50,30,30),-1)
    v,p=view(im,*keys(t,[(c['brain'],(150,226,1.14)),(c['play'],(162,232,1.24))]));T=37+3*k;x,y=p(dx,dy+26);degrees(v,T,70,326);lb(v,t,c['brain']+.02,c['forty'],'HER BRAIN','TURNS UP THE HEAT');lb(v,t,c['forty'],c['play'],'40 DEGREES');return v
def s_play(t):
    q=t-c['play'];n='clap0' if int(q*5.5)%2==0 else 'clap1';im=room(t,n,0,0,1.,dy=-7*abs(sin(q*8.6)));k=ss(q,.30,.75);b=PR['b3'];r=PR['b2']
    thermo(im,40+.06*sin(t*20),268,96,170);y=lambda f:368-190*f*(1.25-f)*2.0
    f=(q*.95)%1;bl=PR['ring'];bx,by=int(lp(20,120,f)),int(330-200*math.sin(pi*f));put(im,bl['im'],bl['m'],58+16*sin(q*4),(300-120*abs(sin(q*4.3))),1.,q*200)
    v,p=view(im,*keys(t,[(c['play'],(160,250,1.18)),(c['anti'],(152,240,1.36))]));lb(v,t,c['play']+.02,c['anti'],'AND SHE STILL','WANTED TO PLAY');return v
def s_anti(t):
    q=t-c['anti'];im=flow(t,26,18);lostk=ss(t,c['lost']+.05,c['drop']-.1);cellv(im,t,150,232,.94);fr=-60+q*330
    for i in range(NV):
        x,y=VP[i];x+=2.5*sin(t*2+i);y+=2.5*math.cos(t*1.7+i);hit=cl((fr-x)/60);o=(i*.618)%1;dd=cl(lostk*1.6-o*.6)
        if dd<1:vir(im,t,x+dd*12,y+dd*10,18 if i%3 else 11.5,i if hit<1 else 0,1-dd,((150,140,160),.75*hit))
        if hit>0 and dd<1:
            for j in range(4):a=j*pi/2+i;r=lp(60,16 if i%3 else 12,ss(hit,0,1));yy(im,x+math.cos(a)*r,y+sin(a)*r,(-math.degrees(a)+270)%360,7.5,1-dd)
    r=np.random.default_rng(5)
    for i in range(46):
        a,b,d_=r.random(3);x=fr-a*300+20*sin(t+i);y=60+b*400+8*sin(t*2+i*2)
        if x<310:yy(im,x,y,(i*53+t*90)%360,(12,22,12)[i%3])
    v,p=view(im,*keys(t,[(c['anti'],(150,236,1.12)),(c['drop'],(150,236,1.30))]));lb(v,t,c['anti']+.03,c['lost'],'HER ANTIBODIES','ARRIVE',acc=(230,160,30));lb(v,t,c['lost'],c['drop'],'THE VIRUS LOST');return v
def pd_(t):
    k=[(0,5.2),(c['one'],5.2),(c['one']+.4,.6),(c['mult'],1.),(c['brain'],2.1),(c['forty'],2.8),(c['play'],3.1),(c['anti'],3.7),(c['drop'],4.02),(c['drop']+.35,4.05),(c['fast']+.25,4.5),(c['only'],4.55),(c['skin']-.12,5.0),(c['chest'],5.1),(c['so'],5.5),(c['look']-.02,5.5),(c['look']+.05,.1),(c['days']-.15,5.3),(c['days'],.3),(c['fgone'],3.95),(c['rash'],4.5),(c['happy'],5.2),(c['fades'],5.4),(c['fit'],6.9),(c['end'],6.0),(DUR-.9,6.95),(DUR-.35,6.99),(DUR-.05,5.2)]
    return float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
def s_drop(t):
    d=pd_(t);im,e=chart(t,d);z=keys(t,[(c['drop'],(160,232,1.30)),(c['fast']+.2,(172,244,1.26)),(c['skin'],(168,244,1.18))]);v,p=view(im,*z);x,y=p(*e);degrees(v,FV(d),int(cl(x+50,60,222)),int(cl(y if d<4.5 else y-96,100,330)))
    lb(v,t,c['drop']+.02,c['fast'],'THE FEVER DROPPED');lb(v,t,c['fast'],c['only'],'FAST');lb(v,t,c['only'],c['skin'],'ONLY THEN...',acc=(232,60,104));return v
def s_skin(t):
    k=ss(t,c['skin']+.12,c['chest']-.2);im=slab(t,k,k,.35);v,p=view(im,*keys(t,[(c['skin'],(150,236,1.12)),(c['chest'],(150,188,1.42))]));lb(v,t,c['skin']+.02,c['chest'],'THE SKIN','TURNS PINK',acc=(232,60,104));return v
def s_map(t):
    im=bodymap(t,ss(t,c['chest']+.05,c['chest']+.7),ss(t,c['neck'],c['neck']+.55));v,p=view(im,*keys(t,[(c['chest'],(150,268,1.42)),(c['neck'],(150,258,1.34)),(c['neck']+.35,(150,236,1.14)),(c['so'],(150,236,1.12))]));lb(v,t,c['chest']+.02,c['neck'],'CHEST AND TUMMY','FIRST',acc=(232,60,104));lb(v,t,c['neck'],c['so'],'THEN THE NECK','AND ARMS',acc=(232,60,104));return v
def bust(t,n,rk,dy=0,fl=0.,bg=None):
    im=cv2.resize(ROOMS[0][40:300,20:170],(W,H),interpolation=0) if bg is None else bg.copy();q=FACE[n];blit(im,her(q,rk,fl),q['m'],q['o'][0],q['o'][1]+dy);return im
def s_so(t):
    q=t-c['so'];im=bust(t,'sb' if (t%1.9)<.13 else 's',1.,int(40+2*sin(t*2.4)));v,p=view(im,*keys(t,[(c['so'],(150,262,1.12)),(c['seem'],(150,276,1.24))]));b=card(v,q-.05,'THE SPOTS ARE','THE ATTACK',352);cross(v,t-c['arent']-.1,*b);return v
def s_seem(t):
    im=slab(t,1,1,1.);v,p=view(im,*keys(t,[(c['seem'],(110,300,1.75)),(c['pas'],(150,236,1.50)),(c['allergy'],(178,150,1.62))]));lb(v,t,c['seem']+.02,c['pas'],'THEY SEEM TO BE','HER OWN DEFENCE',acc=(230,160,30));lb(v,t,c['pas'],c['allergy'],'PASSING THROUGH','THE SKIN',acc=(230,160,30));return v
def s_all(t):
    im=ROOMS[0].copy();q=t-c['allergy'];sit(im,blk(t,'look',2.3),1.,0,-46,-10+int(1.2*sin(t*2.6)),False);k=Y>376;im[k]=R_(.55+.06*np.sin(Y/3.+3*n3)+.04*n1-.0016*(Y-376),'3a1c10 643420 925234 bc7a50 dca276 f2c8a0')[k];im[374:377]=(60,28,30);m=PR['med'];y=int(lp(-260,406-m['m'].shape[0],ss(q,.08,.42)**1.6));shad(im,224,404,84*ss(q,.1,.42)+2,12);blit(im,m['im'],m['m'],148,y);txt(im,(224,y+126),'NEW',VT(32),(190,40,60),'mm');txt(im,(224,y+156),'?',VT(48),(190,40,60),'mm')
    v,p=view(im,*keys(t,[(c['allergy'],(150,276,1.12)),(c['med'],(166,280,1.22)),(c['look'],(176,290,1.34))]));lb(v,t,c['allergy']+.02,c['med'],'IS IT','AN ALLERGY?',acc=(230,160,30));lb(v,t,c['med'],c['ask'],'A NEW MEDICINE?',acc=(230,160,30));lb(v,t,c['ask'],c['look'],'ASK THE DOCTOR',acc=(20,150,138));return v
def tile(v,t,t0,i,title,pic,col):
    q=ss(t,t0,t0+.16)
    if q<=0:return
    y=84+i*116;x=int(lp(VW+10,12,q));w,h=246,108;P=pic[:h,:w];x1=min(VW,x+w);n=x1-x
    if n<=0:return
    v[y+4:y+h+4,min(VW,x+4):min(VW,x1+4)]=(10,6,18);v[y:y+h,x:x1]=P[:,:n];cv2.rectangle(v,(x-1,y-1),(x+w,y+h),(20,12,30),3);cv2.rectangle(v,(x,y),(x+w-1,y+h-1),col,2);yy_=y+h-30;v[yy_:y+h-2,x+2:min(VW,x+w-2)]=(20,12,30)
    if x<40:cv2.circle(v,(x+18,yy_+13),10,col,-1);txt(v,(x+19,yy_+13),str(i+1),VT(32),(20,12,30),'mm');txt(v,(x+36,yy_+13),title,VT(32),(250,244,228),'lm')
def crop(im,cx,cy,z):A=np.float32([[1/z,0,cx-123/z],[0,1/z,cy-54/z]]);return cv2.warpAffine(im,A,(246,108),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
def armpic(t,rk,col=PINK,bg=(120,196,190),hold=None):
    im=np.zeros((220,300,3),np.uint8);im[:]=(R_(.55+.10*n2+.05*n1,'1e5a62 2f8286 4caaa8 7accc4 aee6da')[:220,:300]);k=np.roll(np.roll(ARM['m'],0),0);o=ARM['o'];a=rashy(ARM,rk,col,hold=hold,al=.60 if col is PINK else .86);sh=np.zeros((220,300),bool);h,w=ARM['m'].shape;sh[o[1]+8:min(220,o[1]+8+h),o[0]:o[0]+w]=ARM['m'][:min(h,212-o[1])];im[sh]=(im[sh]*.55).astype(np.uint8);blit(im,a,ARM['m'],o[0],o[1]);return im
def s_order(t):
    im,_=chart(t,5.3*ss(t,c['look']+.05,c['days']-.15) if t<c['days'] else 5.3);v,p=view(im,150,246,1.14+.02*(t-c['look']))
    a=bust(t,'s',0.,60,1.);pa=crop(a,154,304,.80).copy();b=bust(t+1,'sb' if (t%1.7)<.13 else 's',0.,60,0.);pb=crop(b,154,304,.80).copy();pc_=crop(armpic(t,ss(t,c['rash']+.12,c['rash']+.6)),136,112,1.35)
    degrees(pa,40,196,30);degrees(pb,40-3*ss(t,c['fgone']+.1,c['fgone']+.5),196,30)
    tile(v,t,c['days'],0,'DAYS OF FEVER',pa,(255,92,88));tile(v,t,c['fgone'],1,'FEVER GONE',pb,(80,214,196));tile(v,t,c['rash'],2,'THEN A RASH',pc_,(255,130,180));lb(v,t,c['look']+.02,c['days'],'LOOK AT','THE ORDER',acc=(230,160,30));return v
def s_happy(t):
    q=t-c['happy'];n='clap0' if int(q*5.5)%2==0 else 'clap1';im=room(t,n if t<c['name'] else blk(t,'up'),0,1.,0,dy=-7*abs(sin(q*8.6))*(t<c['name']));v,p=view(im,*keys(t,[(c['happy'],(150,232,1.75)),(c['name'],(150,240,1.62)),(c['name']+.3,(150,268,1.16)),(c['fades'],(150,268,1.14))]));lb(v,t,c['happy']+.02,c['name'],'IN A HAPPY CHILD?')
    k=ss(t,c['name']+.12,c['name']+.30)
    if k>0:
        w,h=212,54;y=int(lp(500,372,k));x=(VW-w)//2;v[y+4:y+h+4,x+4:x+w+4]=(14,8,22);v[y:y+h,x:x+w]=(226,52,104);v[y:y+3,x:x+w]=(255,150,186);cv2.rectangle(v,(x-1,y-1),(x+w,y+h),(30,10,30),2);txt(v,(x+w//2+2,y+h//2+3),'ROSEOLA',VT(48),(90,10,44),'mm');txt(v,(x+w//2,y+h//2+1),'ROSEOLA',VT(48),(255,248,236),'mm')
    return v
def s_fade(t):
    q=t-c['fades'];D=c['fit']-c['fades'];k=q/D;im=room(t,blk(t,'look',2.1,.6),.5-.5*math.cos(cl((k-.12)/.76)*2*pi),1-ss(k,.15,.9));v,p=view(im,*keys(t,[(c['fades'],(140,262,1.95)),(c['fit'],(148,256,1.66))]));dayflag(v,186,82,'1' if k<.5 else '2',.3 if k<.5 else (k-.5)*D+.05,(232,60,104));lb(v,t,c['fades']+.02,c['fit'],'IT FADES','WITHIN 2 DAYS',acc=(20,150,138));return v
def redbg(t):
    im=R_(.26+.08*n3+.0004*Y,'1c0614 3a0c20 5c142c 84203a a83046');return im
def s_fit(t):
    im=redbg(t);put(im,BR['im'],BR['m'],150,214,.98,1.5*sin(t*21),tint=((255,190,90),.12))
    r=np.random.default_rng(int(t*7))
    for j in range(3):
        y0=(168,212,252)[j];x=np.arange(40,262,7);a=r.uniform(-1,1,len(x))*np.exp(-((x-150)/70.)**2)*26;pts=np.array([(int(q),int(y0+d)) for q,d in zip(x,a)],np.int32);cv2.polylines(im,[pts],False,(70,14,30),5);cv2.polylines(im,[pts],False,(255,206,84),2)
    v,p=view(im,*keys(t,[(c['fit'],(150,226,1.16)),(c['wake'],(150,220,1.30))]));edge(v,(214,40,52));lb(v,t,c['fit']+.02,c['wake'],'A FIT');return v
def s_wake(t):
    q=t-c['wake'];im=R_(.42+.10*n3+.05*n2+.04*np.sin(X/9+2*n3),'1a1c4a 2c3270 44509c 6474be 8e9edc bccaf2');k=((np.abs(X-146)/150.)**3+(np.abs(Y-250)/96.)**3)<1;v_=.70-.0016*(X-150+Y-250)+.07*n3+.03*n1;im[k]=R_(v_,'6a78a8 98a6cc c4d0e8 e6ecf8 ffffff')[k];e=k&~(cv2.erode(k.astype(np.uint8),np.ones((5,5)))>0);im[e]=(60,66,110)
    f=FACE['z'];h,w=f['m'].shape;y0=0;m=f['m']&~np.isin(f['pt'],(1,2)) if 0 else f['m'];g=.0
    nud=3*sin(q*9)*(1 if .35<q<.95 else 0);A=np.zeros((H,W,3),np.uint8);M_=np.zeros((H,W),bool);blit(A,f['im'],m,f['o'][0],f['o'][1]);M_[f['o'][1]:f['o'][1]+h,f['o'][0]:f['o'][0]+w]=m;put(im,A,M_,150+nud,262,.86,82)
    v,p=view(im,*keys(t,[(c['wake'],(150,250,1.14)),(c['glass'],(158,250,1.28))]));edge(v,(214,40,52));lb(v,t,c['wake']+.02,c['glass'],'HARD TO WAKE');return v
PURP=np.array([86,14,58.])
def s_glass(t):
    q=t-c['glass'];pr=ss(q,.10,.42);im=R_(.45+.10*n3+.05*n2,'141c4c 20306e 34509a 5078c0 80a6de b8d2f4');gy=0;v=np.zeros((VH,VW,3),np.uint8)
    gx=int(lp(330,152,pr))
    for i,(col,fd) in enumerate(((PINK,1),(PURP,0))):
        yc=164+i*150;cy=92;cx=gx-0
        o=ARM['o'];h,w=ARM['m'].shape;bl=ss(q,.40,.75)*fd
        yy0,xx0=np.indices((h,w));gl=np.hypot(xx0+o[0]-cx,(yy0+o[1]-112)*1.)<47;hold=np.where(gl,1-bl,1.);a=rashy(ARM,1.,col,hold=hold,al=.62 if fd else .90)
        if pr>.9:z=gl&ARM['sk'];a[z]=np.clip(a[z]*.86+np.array([255,244,226])*.14*(1),0,255).astype(np.uint8)
        y=yc-112;m=ARM['m'];sh=np.zeros((H,W),bool);ys=np.s_[max(0,y+o[1]+9):y+o[1]+9+h,o[0]:o[0]+w];sh[ys]=m;im[sh]=(im[sh]*.55).astype(np.uint8);blit(im,a,m,o[0],y+o[1])
        d=np.hypot(X-gx,Y-yc);k=d<48;im[k]=np.clip(im[k]*.93+np.array([170,225,240])*.10,0,255).astype(np.uint8);k=(d>=44)&(d<52);im[k]=np.clip(im[k]*.35+R_(.5-.42*np.cos(np.arctan2(Y-yc,X-gx)-.8),'4a86a4 8cc4d8 c8ecf4 ffffff')[k]*.65,0,255).astype(np.uint8);k=(np.abs(d-52)<1)|(np.abs(d-43)<.7);im[k]=(24,50,84);aa=np.degrees(np.arctan2(Y-yc,X-gx));k=(np.abs(d-36)<2)&(np.abs(aa+130)<26);im[k]=(255,255,255)
    im[237:241]=(20,14,40);v,p=view(im,*keys(t,[(c['glass'],(150,246,1.12)),(c['wait'],(152,250,1.17))]));edge(v,(214,40,52))
    if q>.62:
        for (yy0,s,col) in((p(0,192)[1],'FADE',(20,150,118)),(p(0,342)[1]-12,'STAY',(214,40,52))):
            x=200;v[yy0-16:yy0+16,x-2:x+62]=(20,12,30);v[yy0-14:yy0+14,x:x+60]=col;txt(v,(x+31,yy0+1),s,VT(32),(255,250,240),'mm')
    lb(v,t,c['glass']+.02,c['wait'],"SPOTS THAT DON'T",'FADE UNDER GLASS',y=374);return v
def s_help(t):
    q=t-c['wait'];im=hosp.doors(t,ss(q,.15,.75));halo(im,150,216,120,(255,90,90),.20+.10*sin(t*4));v,p=view(im,*keys(t,[(c['wait'],(150,268,1.14)),(c['end'],(150,284,1.42))]));edge(v,(214,40,52));lb(v,t,c['wait']+.02,c['help'],"DON'T WAIT");lb(v,t,c['help'],c['end'],'GET HELP NOW');return v
def s_end(t):
    q=t-c['end'];L=DUR-.42;w=('wave0','wave1','wave2','wave1')[int(max(0,t-c['bye']+.25)*7)%4] if t>c['bye']-.25 else blk(t,'play');rk=1-ss(t,c['bye']-.1,L-.1)
    if t>=L:w='look';rk=0
    fl=ss(t,L-.1,DUR-.05);im=room(t,w,0,rk,fl);thermo(im,37+3*ss(t,L-.25,DUR-.08),262,96,170);v,p=view(im,*keys(t,[(c['end'],(150,250,1.50)),(c['bye'],(142,246,1.34)),(L,(150,250,1.22)),(DUR,(166,252,1.14))]))
    lb(v,t,c['end']+.02,c['bye'],'THE RASH IS NOT','THE BEGINNING',acc=(232,60,104));lb(v,t,c['bye'],L,"IT'S THE GOODBYE",acc=(232,60,104))
    if t>=L:degrees(v,37+3*ss(t,L-.25,DUR-.08),208,92)
    return v
SEQ=[(0,hook),('one',s_one),('caught',s_sal),('mult',s_mult),('brain',s_brain),('play',s_play),('anti',s_anti),('drop',s_drop),('skin',s_skin),('chest',s_map),('so',s_so),('seem',s_seem),('allergy',s_all),('look',s_order),('happy',s_happy),('fades',s_fade),('fit',s_fit),('wake',s_wake),('glass',s_glass),('wait',s_help),('end',s_end)]
IH=[i for i,n in enumerate(BR['names']) if 'HTH' in n or 'hypothalamus' in n]
BX_,BY_=152,176;HYP=(148,120)
def frame(t):
    f=[g for k,g in SEQ if t>=(0 if k==0 else c[k])][-1];v=np.ascontiguousarray(f(t));strip(v,t,pd_(t),-1);return cuts(v,t,C,CUTS)
if __name__=='__main__':main('goodbyerash',frame,DUR,sys.argv)
