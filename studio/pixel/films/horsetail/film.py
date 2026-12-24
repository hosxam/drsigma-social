import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/horsetail')
from scen import *
C,DUR=cues('horsetail',dict(but=('but the question',0,-.08),toi=('is about the',0,-.05),cord=('your spinal cord',0,-.10),short=('is shorter',0,-.04),below=('below it',0,-.08),loose=('in a loose',0,-.04),horse=('like a horses',0,-.08),legs=('some run',0,-.08),blad=('others to',0,-.06),bow=('the bowel',0,-.04),skin=('and the skin',0,-.04),sad=('sit on in',0,-.16),disc=('now a disc',0,-.08),slip=('disc slips',0,0),one=('to one side',0,-.06),pin=('it can pinch',0,-.04),pain=('pain down',0,-.10),sci=('thats sciatica',0,-.04),this=('but this one',0,-.04),burst=('straight back',0,-.18),whole=('into the whole',0,-.04),quiet=('so the bladder',0,-.08),goes=('goes quiet',0,0),start=('it wont start',0,-.08),wipe=('he wipes',0,-.08),numb=('and the paper',0,-.05),both=('then both legs',0,-.08),weak=('get weak',0,0),call=('its called',0,-.02),name=('called',0,.12),pk=('painkillers wont',0,-.10),free=('wont free',0,-.02),wait=('wait too long',0,-.08),lose=('and he could',0,-.05),use=('or the use',0,-.04),hosp=('so he needs',0,-.08),mri=('for an emergency',0,-.05),scan=('a bladder scan',0,-.06),fine=('looks fine',0,-.02),clear=('doesnt clear',0,-.04),crush=('and if the',0,-.06),surg=('surgeons take',0,-.05),shy=('he may be',0,-.08),say=('hell say',0,-.06),ask=('so you ask',0,-.06)),tail=1.05)
c=C;pp=math.pi
def LAMP(v,t,b=1.,s=1.,l=1.,k=1.,back=1.,x=12):
    lamps(v,t,[('BACK PAIN','r',back*(.80+.20*math.sin(t*6))),('BLADDER','g',b),('SADDLE','v',s),('LEGS','b',l)],k=k,x=x)
def out(t,a):return 1-ss(t,a,a+.22)
def man_sit(t):return IDLE[int(t*3.2)%4]
def BL(t,a,b):return cl((t-a)/(b-a))
def door(v,p):return v
def frame(t):
    t=float(t)
    if t<c['cord']:                                              # he lowers himself; the toilet door lights up
        u=cl(t/.36);k=1-(1-u)**2;d=SIT[int(k*7.9)] if t<.42 else man_sit(t);lit=ss(t,.34,.66);dy=3*math.exp(-max(0,t-.34)*14)*math.sin(max(0,t-.34)*60)*(t>.34)
        im=roomim(t,lit,d);hx_,hy=d['bk'];painspots(im,hx_-3,hy-9,t,ss(t,.25,.45))
        a,b=c['but'],c['toi'];v,p=view(im,*keys(t,[(0,(150,262+dy,1.11)),(.40,(150,262+dy,1.12)),(a-.12,(158,268,1.22)),(a+.35,(178,226,1.26)),(b,(186,214,1.34)),(b+.4,(208,170,1.80)),(c['cord'],(210,166,1.96))]))
        LB(v,t,.10,a-.04,'HE CAME ABOUT','HIS BACK');LB(v,t,a,b-.04,'THE QUESTION','THAT MATTERS',None,GOLD);LB(v,t,b,c['cord']-.05,'IS ABOUT','THE TOILET',None,GOLD)
    elif t<c['horse']:                                           # travel down behind the bones
        a,s,b,l=c['cord'],c['short'],c['below'],c['loose'];off=float(np.interp(t,[a,a+.5,s,s+.55,b,l,c['horse']],[0,18,120,186,206,400,440]));im,pt,y0=spine(t,off)
        z=keys(t,[(a,(150,262,1.30)),(a+.4,(150,262,1.12)),(s+.5,(150,262,1.12)),(b,(152,262,1.18)),(l,(148,262,1.14)),(c['horse']-.2,(142,262,1.22)),(c['horse'],(140,250,1.60))]);v,p=view(im,*z)
        if s-.05<t<b+.3:                                          # two rulers: cord and spine
            k=ss(t,s,s+.35)*(1-ss(t,b+.05,b+.3));ty=p(0,pt['tip'][1]-y0)[1]
            if k>0:
                xr=VW-16;e=int(VH*k)
                cv2.line(v,(xr,0),(xr,e),(10,6,16),7);cv2.line(v,(xr,0),(xr,e),(232,220,196),3)
                x2=xr-14;cv2.line(v,(x2,0),(x2,int(min(ty,e))),(10,6,16),7);cv2.line(v,(x2,0),(x2,int(min(ty,e))),(255,206,90),3)
                if e>ty:cv2.line(v,(int(p(pt['tip'][0]+12,0)[0]),int(ty)),(x2+4,int(ty)),(10,6,16),5);cv2.line(v,(int(p(pt['tip'][0]+12,0)[0]),int(ty)),(x2+4,int(ty)),(255,206,90),2)
        tp=p(pt['tip'][0]-2,pt['tip'][1]-y0-8);tp=(int(tp[0]),int(tp[1]))
        LB(v,t,a+.05,s-.04,'YOUR SPINAL CORD','',(int(p(154,0)[0]),220),GOLD);LB(v,t,s,b-.05,'IS SHORTER','THAN YOUR SPINE',tp if t>s+.30 else None,GOLD);LB(v,t,b,l-.04,'BELOW IT, NERVES','HANG DOWN');LB(v,t,l,c['horse']-.05,'IN A LOOSE','BUNDLE')
    elif t<c['legs']:                                            # like a horse's tail
        a=c['horse'];d=HO['t'][int((t-a)*8.5+1)%8];im=MEAD.copy();floorsh(im,150,508,130,18);put(im,d['im'],d['m'],136,262);v,p=view(im,*keys(t,[(a,(184,300,1.62)),(a+.40,(160,262,1.14)),(c['legs'],(162,270,1.24))]));LB(v,t,a+.05,c['legs']-.05,'LIKE A','HORSE\'S TAIL',None,GOLD)
    elif t<c['skin']:                                            # who gets which thread
        a,b,w=c['legs'],c['blad'],c['bow'];g=ss(t,a+.05,a+.85);im=ghost(t,grow=max(.05,g),blad=ss(t,b,b+.25),bow=ss(t,w,w+.2));v,p=view(im,*keys(t,[(a,(150,200,1.5)),(a+.45,(150,270,1.12)),(b,(150,290,1.14)),(b+.35,(150,236,1.32)),(c['skin'],(150,236,1.38))]))
        if t>b:
            r=54*ss(t,b+.08,b+.30);e=p(P['bl'][0]-9,P['bl'][1]);L=(64,146);cv2.line(v,(int(e[0]),int(e[1])),L,(20,10,30),5);cv2.line(v,(int(e[0]),int(e[1])),L,CO['g'],2);lens(v,ORG['bl'],L[0],L[1],r*(1+.03*math.sin(t*6)),CO['g'],t)
        if t>w:
            r=54*ss(t,w,w+.2);e=p(P['bl'][0]+10,P['bl'][1]);L=(206,146);cv2.line(v,(int(e[0]),int(e[1])),L,(20,10,30),5);cv2.line(v,(int(e[0]),int(e[1])),L,CO['o'],2);lens(v,ORG['bo'],L[0],L[1],r*(1+.03*math.sin(t*6+1)),CO['o'],t)
        LB(v,t,a+.05,b-.04,'SOME RUN','TO THE LEGS',None,BLU);LB(v,t,b,w-.03,'OTHERS TO','THE BLADDER',None,GOLD);LB(v,t,w,c['skin']-.03,'THE BOWEL','',None,(240,120,80))
    elif t<c['disc']:                                            # a saddle, glowing
        a,s=c['skin'],c['sad'];m=c['disc']-.52
        if t<m:
            d=HO['s'];im=MEAD2.copy();br=2*math.sin(t*3);put(im,d['im'],d['m'],150,262+br);k=np.zeros((H,W),bool);h_,w_=d['seat'].shape;k[:]=np.roll(d['seat'],2+int(round(br)),0);q=ss(t,a+.10,a+.5);recol(im,k,'v',q*(.80+.12*math.sin(t*6)))
            v,p=view(im,*keys(t,[(a,(150,270,1.12)),(m,(132,222,1.42))]));LB(v,t,a+.04,s-.03,'AND THE SKIN','',None,(170,90,240));LB(v,t,s,c['disc']-.04,"YOU'D SIT ON",'IN A SADDLE',None,(170,90,240))
        else:
            im=ghost(t,blad=1,bow=1,sad=1.3);v,p=view(im,*keys(t,[(m,(150,262,1.20)),(c['disc'],(150,262,1.12))]));LB(v,t,s,c['disc']-.04,"YOU'D SIT ON",'IN A SADDLE',None,(170,90,240))
    elif t<c['pain']:                                            # one disc from above, it slips to one side
        a,s,o,q=c['disc'],c['slip'],c['one'],c['pin'];k=.8*ss(t,s,s+.3)+7.2*ss(t,o+.05,q+.28);red=len(AX['sd'][0]['P'])-2 if t>q+.10 else None;im=axial(AX['sd'][int(k+.01)],t,red);dx,dy=shake(t-q-.12,4)
        z=keys(t,[(a,(150,230,1.55)),(a+.4,(150,250,1.12)),(o,(154,236,1.26)),(q+.2,(188,232,1.85)),(c['pain'],(192,234,2.0))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        if t<o:tagt(v,t,a+.1,o,'FROM ABOVE')
        e=AX['sd'][int(k+.01)]['P'][-2];e=p(e[0],e[1]);LB(v,t,a+.05,o-.04,'NOW, A DISC','SLIPS',tuple(int(j) for j in p(150,150)) if t>a+.3 else None,BLU);LB(v,t,o,q-.03,'TO ONE SIDE','',None);LB(v,t,q,c['pain']-.05,'IT CAN PINCH','ONE NERVE',(int(e[0]),int(e[1])+6) if t>q+.30 else None)
    elif t<c['this']:                                            # one leg hurts: sciatica
        a,s=c['pain'],c['sci'];im=ghost(t,legs=(1,1),lc=('b','r'));Q=RT['R'][1];u=ss(t,a+.05,a+.75);n=int(u*(len(Q)-1))
        if u<1:
            for i in(0,1,2):pl(im,RT['R'][i],CO['b'],3,max(.02,u),1.)
        glow(im,Q[n][0],Q[n][1],26,26,CO['r'],1.1);
        for j in range(4):q=Q[int(((t*.8+j/4)%1)*n)];glow(im,q[0],q[1],15,15,(255,120,100),1.0)
        v,p=view(im,*keys(t,[(a,(160,250,1.4)),(a+.45,(158,300,1.18)),(s,(154,290,1.14)),(c['this'],(154,286,1.18))]));LAMP(v,t,k=ss(t,s-.1,s+.18));LB(v,t,a+.05,s-.04,'PAIN','DOWN ONE LEG');LB(v,t,s,c['this']-.04,"THAT'S SCIATICA",'')
    elif t<c['whole']:                                           # this one bursts straight back
        a,b=c['this'],c['burst'];k=10*ss(t,b,b+.24)**1.3;i=int(k+.01);im=axial(AX['cn'][i],t,None,hot=ss(t,b+.15,b+.4));dx,dy=shake(t-b-.14,11);z=keys(t,[(a,(150,238,1.26)),(b,(150,246,1.40)),(b+.22,(150,262,1.86)),(c['whole'],(150,264,1.98))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);LAMP(v,t);LB(v,t,a+.04,b-.03,'BUT THIS ONE','');LB(v,t,b,c['whole']-.04,'BURSTS','STRAIGHT BACK')
        if t>b+.1:edge(v,(236,30,46))
    elif t<c['quiet']:                                           # and flattens the whole tail
        a=c['whole'];k=9*ss(t,a-.05,a+.42);im,d=side(k,ss(t,a+.40,a+.95),t);dx,dy=shake(t-a-.30,8);e=d['Q'][1];z=keys(t,[(a,(150,262,1.14)),(a+.4,(e[0]+58,e[1]-10,1.30)),(c['quiet'],(e[0]+54,e[1]-10,1.40))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);LAMP(v,t);LB(v,t,a+.04,c['quiet']-.05,'INTO THE','WHOLE TAIL');edge(v,(236,30,46))
    elif t<c['start']:                                           # bladder lamp goes out
        a,g=c['quiet'],c['goes'];k=ss(t,g,g+.32);im=BGS.copy();o=ORG['bl'];s=1.0+.012*math.sin(t*4)*(1-k)
        N=[bez([(146+dx,-10),(150+dx*2.2,60),(120+dx*3,120),(150+dx*2.4,205)],40) for dx in(-14,0,14)]
        for j,Q in enumerate(N):
            pl(im,Q,(10,6,20),8);pl(im,Q,tuple(int(x) for x in np.array(CO['g'])*(1-k)+np.array([88,86,104])*k),5);
            for i in range(4):
                u=((t*1.1+i/4+j*.1)%1);q=Q[int(u*39)]
                if u<1-k*1.05:cv2.circle(im,(int(q[0]),int(q[1])),4,(255,250,210),-1)
        a_,m_=o['im'].copy(),o['m']
        if k>0:g_=RP['x'][np.clip((lum(a_)*8),0,7).astype(int)];z_=m_&(TLx(a_)<k*.80);a_[z_]=g_[z_]
        put(im,a_,m_,150,286,1.02*s);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['start'],(150,256,1.26))]));LAMP(v,t,b=out(t,g+.05));LB(v,t,a+.05,c['start']-.05,'THE BLADDER','GOES QUIET',None,GOLD)
    elif t<c['wipe']:                                            # it won't start
        a=c['start'];im=LOO['im'].copy();x0,y0=LOO['water'];
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['wipe'],(150,276,1.34))]));LAMP(v,t,b=0)
        n=int((t-a)/.24)
        for i in range(3):cv2.circle(v,(180+i*24,120),7,(12,30,32),-1);cv2.circle(v,(180+i*24,120),5,(255,240,200) if i<n%4 else (70,120,116),-1)
        LB(v,t,a+.05,c['wipe']-.05,"IT WON'T START",'',None,GOLD)
    elif t<c['both']:                                            # the paper feels numb
        a,b=c['wipe'],c['numb'];q=t-a;i=int(min(3,q/.10)) if q<.4 else 4+int((q-.4)*7)%6;d=PAPER[i];im=d['im'].copy();f=ss(t,b+.05,b+.45);g=ss(t,b+.45,b+.95);S=d['sheet']
        if f>0:
            recol(im,S&(TL<f*.72),'v');z=S&(TL<g*.95);recol(im,z,'x')
            r=np.random.default_rng(int(t*8));n=r.random((H//4,W//4)).repeat(4,0).repeat(4,1);z=S&(n[:H,:W]>.80)&(TL<g);im[z]=(176,174,190)
        v,p=view(im,*keys(t,[(a,(140,240,1.12)),(b,(146,258,1.18)),(c['both'],(152,280,1.32))]))
        if t>b:                                                   # far away figure, clothed: the saddle patch goes out
            k=ss(t,b,b+.2);G=ghost(t,blad=0,sad=1.5*(1-g),legs=(1,1));w=int(92*.72);h=int(172*.72)
            s=cv2.resize(G[60:500,60:240],(92,225),interpolation=0);x0=VW-104;y0=int(lp(VH,132,k));y1=min(VH,y0+225);v[y0-3:y1+3,x0-3:x0+95]=(14,8,24);v[y0-2:y1+2,x0-2:x0+94]=CO['v'] if g<.5 else (112,110,128);v[y0:y1,x0:x0+92]=s[:y1-y0]
        LAMP(v,t,b=0,s=out(t,b+.62));LB(v,t,a+.05,b-.03,'HE WIPES','',None,(170,90,240));LB(v,t,b,c['both']-.05,'THE PAPER','FEELS NUMB',None,(170,90,240))
    elif t<c['call']:                                            # both legs give way
        a,b=c['both'],c['weak'];k=ss(t,a+.10,b+.25);k-=.10*math.exp(-max(0,t-b-.25)*8)*math.sin(max(0,t-b-.25)*26)*(t>b+.25);d=WEAK[int(cl(k)*8.9)];im=roomim(t,.12,d,dx=4,x0=30)
        z=np.zeros((H,W),bool);h_=d['m'];z[:,4:]=h_[:,:-4];z&=(im[...,2]>im[...,0]*1.5)&(Y>220)&(im[...,2]>im[...,1]*1.22);g=out(t,b);recol(im,z&(TL<.55*g+.0),'b');recol(im,z&(TL<.75*(1-g)),'x')
        v,p=view(im,*keys(t,[(a,(140,262,1.12)),(c['call'],(136,280,1.24))]));LAMP(v,t,0,0,out(t,b+.02),x=108);LB(v,t,a+.05,c['call']-.04,'BOTH LEGS','GET WEAK',None,BLU)
    elif t<c['pk']:                                              # its name
        a,b=c['call'],c['name'];q=ss(t,b,b+.7);im,pt,y0=spine(t,lp(250,330,ss(t,a,c['pk'])),col=1.,dead=q*.93,pulse=False);v,p=view(im,*keys(t,[(a,(146,262,1.40)),(c['pk'],(148,262,1.12))]));LAMP(v,t,0,0,0);edge(v,(236,30,46));LB(v,t,b,c['pk']-.05,'CAUDA EQUINA','SYNDROME')
    elif t<c['wait']:                                            # painkillers bounce off
        a,b=c['pk'],c['free'];im,d=side(9,1.,t);e=d['Q'][1];r=np.random.default_rng(7);v,p=view(im,*keys(t,[(a,(e[0]+50,e[1]-40,1.24)),(c['wait'],(e[0]+48,e[1]-44,1.32))]))
        for i in range(9):
            q=t-a-.05-i*.13;x0=r.uniform(120,235);vx=r.uniform(-70,70);sp=r.uniform(4,9)*(1 if i%2 else -1)
            if q>0:
                th=.30;hy=lp(210,262,r.random())
                if q<th:x,y=x0,lp(-20,hy,(q/th)**1.6)
                else:u=q-th;x,y=x0+vx*u*1.6,hy-190*u+560*u*u
                if y<VH+20:pill(v,x,y,i+q*sp,1.05,((240,70,80),(250,246,240)) if i%2 else ((70,190,210),(250,246,240)))
        LAMP(v,t,0,0,0);LB(v,t,b+.02,c['wait']-.05,"WON'T FREE",'THOSE NERVES')
        if t<c['wait']-.02:bx=card(v,t-a,"IT'S SCIATICA",'TAKE PAINKILLERS',146);cross(v,t-b-.10,*bx)
    elif t<c['hosp']:
        a,b,u=c['wait'],c['lose'],c['use']
        if t<b:                                                   # the clock runs
            im=WALL.copy();q=t-a;clock(im,150,262,92,q*1.6+.3);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,246,1.26))]));LAMP(v,t,0,0,0);LB(v,t,a+.05,b-.04,'WAIT TOO LONG','')
        else:
            k=ss(t,b+.35,b+.95);k2=ss(t,u+.15,u+.65);im=ghost(t,legs=(.30*(1-k2)+.0,.30*(1-k2)),brk=k2);x,y=P['bl'][0]-9,P['bl'][1]
            v,p=view(im,*keys(t,[(b,(150,250,1.30)),(u,(150,256,1.34)),(u+.35,(150,330,1.22)),(c['hosp'],(150,336,1.28))]))
            if t<u+.12:
                e=p(x,y);r=58*ss(t,b,b+.2)*(1-ss(t,u,u+.12));L=(204,192);cv2.line(v,(int(e[0]),int(e[1])),L,(20,10,30),5);cv2.line(v,(int(e[0]),int(e[1])),L,(120,116,134),2);lens(v,ORG['bl'],L[0],L[1],r,(120,116,134) if k>.5 else CO['g'],t,dead=k)
                if k>.2:
                    for w,cc in((7,(20,8,20)),(4,CO['r'])):cv2.line(v,(L[0]-int(34*k),L[1]-int(34*k)),(L[0]+int(34*k),L[1]+int(34*k)),cc,w)
            LAMP(v,t,0,0,0);edge(v,(236,30,46));LB(v,t,b,u-.04,'HE COULD LOSE','BLADDER CONTROL',None,GOLD);LB(v,t,u,c['hosp']-.05,'OR THE USE','OF HIS LEGS',None,BLU)
    elif t<c['scan']:                                            # hospital, MRI
        a,b=c['hosp'],c['mri'];k=ss(t,a+.25,b+.55);d=SCAN[int(k*8.9)];im=SBG.copy();floorsh(im,170,440,140,26);put(im,d['im'],d['m'],150,250,1.)
        if t>b:
            q=(t-b)*1.1
            for j in range(3):
                w=(q+j/3)%1;cv2.ellipse(im,(138,226),(int(76+w*50),int(88+w*56)),0,0,360,(255,170,80) if w<.6 else (150,90,70),2 if w<.4 else 1)
        dx,dy=shake(t-b,4);v,p=view(im,*[m_+n_ for m_,n_ in zip(keys(t,[(a,(176,262,1.12)),(b,(166,254,1.18)),(b+.3,(142,236,1.42)),(c['scan'],(142,234,1.52))]),(dx,dy,0))]);LB(v,t,a+.05,b-.04,'HE NEEDS','HOSPITAL NOW',None,RED);LB(v,t,b,c['scan']-.05,'EMERGENCY MRI','',None,GRN)
    elif t<c['crush']:                                           # a fine looking bladder scan doesn't clear him
        a,f,b=c['scan'],c['fine'],c['clear'];im=US.copy();s=((t*1.1)%1);an=np.arctan2(X-150,Y-96);z=USK&(np.abs(an-(-.66+1.32*s))<.025);im[z]=np.minimum(255,im[z].astype(int)+50).astype(np.uint8)
        if t>a+.3:
            k=ss(t,a+.3,a+.6)
            for i in range(int(28*k)):
                w=i/28*2*pp;q=(int(150+66*math.cos(w)),int(262+43*math.sin(w)));im[q[1]-1:q[1]+2,q[0]-1:q[0]+2]=(255,214,90)
        v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['crush'],(150,246,1.24))]));e=p(150,262)
        if t>f:tick(v,int(e[0]),int(e[1]),30*min(1,(t-f)/.10+.2))
        if t>b:cross(v,t-b-.05,int(e[0])-40,int(e[1])-38,80,76)
        LAMP(v,t,0,0,0);LB(v,t,a+.05,b-.04,'A BLADDER SCAN','THAT LOOKS FINE',None,GRN);LB(v,t,b,c['crush']-.05,"DOESN'T","CLEAR HIM")
    elif t<c['shy']:                                             # take the pressure off
        a,s=c['crush'],c['surg'];k=ss(t,s+.10,s+.95);i=int(round(10*(1-k)));fr=AX['cn'][i];im=axial(fr,t,None,dead=.9*(1-ss(t,s+.5,s+1.05)),hot=1-k)
        v,p=view(im,*keys(t,[(a,(150,262,1.30)),(a+.4,(150,262,1.80)),(s,(150,260,1.86)),(s+.9,(150,244,1.44)),(c['shy'],(150,242,1.40))]))
        if s-.02<t:                                               # the pressure arrows let go
            q=ss(t,s,s+.9)
            for sx in(-1,1):
                x=int(VW/2+sx*(34+20*q));y=int(lp(214,150,q));pts=np.array([(x-9,y+4),(x,y-12),(x+9,y+4),(x+4,y+4),(x+4,y+24),(x-4,y+24),(x-4,y+4)],np.int32);cv2.fillPoly(v,[pts],(70,226,160));cv2.polylines(v,[pts],True,(8,30,24),2)
        LB(v,t,a+.05,s-.04,'IF THE NERVES','ARE CRUSHED');LB(v,t,s,c['shy']-.05,'SURGEONS TAKE','THE PRESSURE OFF',None,GRN)
    elif t<c['ask']:                                             # he may be shy
        a,b=c['shy'],c['say'];d=BUST[int(t*3)%4];im=WALL2.copy();put(im,d['im'],d['m'],150+4*ss(t,a,a+.6),268,1.);k=ss(t,a+.2,a+.6)*.30;q=np.zeros((H,W),bool)
        v,p=view(im,*keys(t,[(a,(150,232,1.12)),(b,(152,200,1.40)),(c['ask'],(152,196,1.52))]));LB(v,t,a+.05,b-.04,'HE MAY BE SHY','');LB(v,t,b,c['ask']-.05,'"IT\'S JUST','MY BACK"')
    else:                                                        # so you ask: back to the first frame
        a=c['ask'];lit=ss(t,a+.06,a+.42)*(1-ss(t,DUR-.26,DUR-.03));d=IDLE[4+int(t*3.2)%4] if t<DUR-.22 else SIT[int(7*(1-ss(t,DUR-.22,DUR)))];im=roomim(t,lit,d);painspots(im,d['bk'][0]-3,d['bk'][1]-9,t,.8*(1-ss(t,DUR-.3,DUR)))
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.5,(168,240,1.20)),(DUR-.35,(168,240,1.22)),(DUR,(150,262,1.11))]));LB(v,t,a+.04,DUR-.22,'SO YOU ASK','',None,GOLD)
        if a+.45<t<DUR-.2:
            e=p((X0G+X1G)/2-60+30,Y0G+10);k=min(1,(t-a-.45)/.12);x,y=int(e[0]),int(e[1]);q=int(24*k)
    return cuts(v,t,C,['cord','horse','legs','skin',c['disc']-.52,'disc','pain','this','whole','quiet','start','wipe','both','call','pk','wait','lose','hosp','scan','crush','shy','ask'])
def tagt(v,t,a,b,s):
    if a<t<b:
        d=ImageDraw.Draw(Image.new('1',(1,1)));w=int(d.textlength(s,font=VT(32)))+14;x=(VW-w)//2;v[36:62,x:x+w]=(20,14,30);v[36:38,x:x+w]=CO['b'];txt(v,(VW//2,50),s,VT(32),(210,236,255),'mm')
def _wall(blur):
    im=ROOM['im'][:,0:300].copy();n=noise(H,W,24,3);w=ramp(np.clip(.42+.35*(n-.5)-.0003*(Y-200),0,.99),hx('1c2a10 2a3e18 3c5422 506c30 688642 82a058 9eb876'),.9);k=Y>400;w[k]=ramp(np.clip(.45+.3*(n-.5),0,.99),hx('142e26 1e4436 2a5c48 38765c 4c9074 68aa90'),.9)[k];w[(Y>388)&(Y<402)]=(230,212,170);w[(Y>400)&(Y<403)]=(90,70,40);return w
WALL=_wall(0);_q=ROOM['im'][:,90:390];_q=cv2.resize(cv2.resize(_q,(25,43),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);WALL2=np.clip(_q*np.array([.72,.76,.74]),0,255).astype(np.uint8)
SBG=bgd('06202a 0a3440 104c58 1a6874 2e8890',4,(150,200,130));_k=Y>400;SBG[_k]=ramp(np.clip(.25+.002*(Y-400)+.2*(noise(H,W,20,2)-.5),0,.99),hx('0a2a34 103c48 185260 246c7a'),.9)[_k];SBG[(Y>398)&(Y<403)]=(120,190,190)
def clock(im,x,y,r,u):
    q=np.hypot(X-x-8,Y-y-12)<r+10;im[q&(TL<.6)]=(im[q&(TL<.6)]*.5).astype(np.uint8);d=np.hypot(X-x,Y-y);b=np.clip((-(X-x)-(Y-y))/(2.2*r)+.5,0,.99);k=d<r+10;im[k]=ramp(b,hx('3a1004 84300a d0681c fcaa54 ffe0b0'),.8)[k];k=d<r;im[k]=ramp(np.clip(.55+.5*b,0,.99),hx('9aa8a0 c4cebe e4e6d4 f8f4e4 ffffff'),.8)[k];cv2.circle(im,(x,y),r+10,(20,8,10),2);cv2.circle(im,(x,y),r,(20,8,10),2)
    for i in range(12):a=i*pp/6;n=.80 if i%3 else .72;cv2.line(im,(int(x+r*n*math.sin(a)),int(y-r*n*math.cos(a))),(int(x+r*.90*math.sin(a)),int(y-r*.90*math.cos(a))),(40,30,40),3 if i%3 else 6)
    for a,L,w,cc in((u*2*pp/3,.50,9,(40,30,44)),(u*2*pp*1.5,.76,6,(40,30,44))):e=(int(x+r*L*math.sin(a)),int(y-r*L*math.cos(a)));cv2.line(im,(x,y),e,cc,w)
    cv2.circle(im,(x,y),8,(224,60,50),-1);cv2.circle(im,(x,y),8,(20,8,10),1)
if __name__=='__main__':main('horsetail',frame,DUR,sys.argv)
