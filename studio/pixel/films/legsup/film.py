"""A signal chasing its own tail: why her legs go in the air"""
import sys;sys.path.insert(0,'/home/claude/px/vid/legsup')
from scen import *
C,DUR=cues('legsup',dict(why=('so why',0,-.06),she=('shes',0,-.08),bp=('her blood',0,-.05),trac=('and on',0,-.08),nar=('are narrow',0,-.04),reg=('and perfectly',0,-.04),inside=('inside',0,-.08),gate=('theres a',0,-.05),two=('hers has',0,-.08),fast=('one fast',0,.02),slow=('one slow',0,.02),ton=('tonight',0,-.08),down=('went down',0,-.05),upf=('and came',0,-.03),rnd=('round',0,-.05),sig=('a signal',0,-.05),
    brk=('to break',0,-.08),close=('to close',0,-.05),body=('her body',0,-.08),vag=('the vagus',0,-.06),strain=('so she',0,-.08),hard=('hard',0,-.08),flat=('then flat',0,-.08),lup=('legs up',0,-.06),blood=('blood rushes',0,-.08),press=('the nerve',0,-.06),pause=('the gate pauses',0,-.07),hits=('hits',0,.12),one=('one beat',0,-.06),norm=('a normal',0,-.05),
    didnt=('it didnt',0,-.08),then=('then a',0,-.06),faint=('and if',0,-.08),crash=('or her',0,-.05),skip=('skip the',0,-.08),shock=('shock',0,-.08),intime=('in time',0,-.05),bt=('beat',2,.02),down2=('now put',0,-.08)),tail=1.05)
c=C;RR=1/3.
# ------------------------------------------------ the loop: where the spark is on the ring
E0=c['down']-.70;UK=[(c['down']-.02,0.),(c['upf']-.10,.46),(c['upf']+.02,.5),(c['rnd']-.12,1.),(c['rnd'],1.02)]
def uloop(t):
    if t<UK[-1][0]:return float(np.interp(t,[q[0] for q in UK],[q[1] for q in UK]))
    q=t-UK[-1][0];r0,r1,T_=1.25,3.,1.7;return 1.02+(r0*q+(r1-r0)*q*q/(2*T_) if q<T_ else (r0+r1)/2*T_+r1*(q-T_))
ts=np.arange(c['down'],c['brk'],.002);us=np.array([uloop(q) for q in ts]);LAPS=[float(ts[np.argmax(us>=n+.5)]) for n in range(int(us[-1]+.5))]
bt=c['bt'];SHK=bt;L=[(i*RR,1) for i in range(-6,int(c['inside']/RR)+1)]
NB=[c['inside']+.10+i*.80 for i in range(12) if c['inside']+.10+i*.80<E0-.1];L+=[(q,0) for q in NB]+[(q,1) for q in LAPS]
g0=LAPS[-1]+RR;last=c['pause']+.10;L+=[(g0+i*RR,1) for i in range(60) if g0+i*RR<last];LASTB=max(q[0] for q in L)
ONE=c['one']+.16;L+=[(ONE,0),(ONE+.80,0)];g1=c['didnt']+.12
L+=[(SHK-i*RR,1) for i in range(40) if SHK-i*RR>g1];RS=c['down2']+.12;L+=[(RS+i*.80,0) for i in range(3) if RS+i*.8<DUR-.35]
R=Rhythm(L);END=DUR-.16
def mode(t):
    if t<c['inside'] or t>END:return '180'
    if t<c['down']:return 'NORMAL'
    if t<c['rnd']-.1:return ''
    if t<c['pause']+.15:return '180'
    if t<ONE:return ''
    if t<c['didnt']+.1:return 'NORMAL'
    if t<SHK+.05:return '180'
    if t<RS:return ''
    return 'NORMAL'
def big_ecg(v,t,R,t0):
    """the tracing itself, wall to wall: paper, a red ink line, a caliper that steps from beat to beat"""
    v[:]=(250,226,214);v[::9]=(244,196,184);v[:,(-int(t*70))%9::9]=(244,196,184);v[::45]=(232,150,144);v[:,(-int(t*70))%45::45]=(232,150,144)
    sp=1.55;x,y,w,h=0,150,VW,180;n=5;ts=t-sp+np.arange(w*n+1)/(w*n)*sp;q=R.wave(ts);yy=y+h*.74-h*.78*q;P=[np.stack([np.arange(w*n+1)/n,yy],1).round().astype(np.int32)];cv2.polylines(v,[P[0]+3],False,(226,170,164),3);cv2.polylines(v,P,False,(40,14,34),3);return lambda q:(q-(t-sp))/sp*w,y+h*.74-h*.78
def tick(v,x,y,s=1.):
    p=[np.array([(x,y),(x+5,y+6),(x+15,y-8)])*1];p=[np.array(p[0],np.int32)];cv2.polylines(v,p,False,(10,40,30),6);cv2.polylines(v,p,False,(90,240,160),3)
def bpchip(v,t,q,ok,x=138,y=82,w=121,h=42):
    """blood pressure as a bar only: the script gives no number"""
    cc=GRNC if q>.6 else AMB if q>.4 else REDC;panel(v,x,y,w,h,cc,0);txt(v,(x+7,y+6),'BLOOD PRESSURE',SK,(160,206,200));n=int(round(10*q))
    for i in range(10):
        a=x+7+i*8;v[y+20:y+35,a:a+6]=cc if i<n else (34,52,60)
        if i<n:v[y+20:y+22,a:a+6]=np.minimum(255,np.array(cc)+50)
    if ok:tick(v,x+w-26,y+26)
    elif int(t*6)%2:cv2.fillPoly(v,[np.array([(x+w-24,y+20),(x+w-8,y+20),(x+w-16,y+34)],np.int32)],REDC)
def timer(v,q,x=22,y=308):
    w,h=226,46;v[y+3:y+h+3,x+3:x+w+3]=(8,8,12);v[y-2:y+h+2,x-2:x+w+2]=(244,236,214);v[y:y+h,x:x+w]=(26,14,40);txt(v,(x+8,y+13),'15 SECONDS',VT(32),(255,240,210),'lm')
    for i in range(15):
        a=x+8+i*14;on=i<q*15+.01;v[y+28:y+41,a:a+11]=(255,150,60) if on else (62,44,84)
        if on:v[y+28:y+31,a:a+11]=(255,222,150)
def frame(t):
    t=float(t);c=C;v=None;lab=[];LBL=lambda *a:lab.append(a);H_=True;md=mode(t)
    if t<c['she']:                                       # legs go up
        w=c['why'];k=ss(t,.06,.46);k+=.0;j=t-.46;k=k-.06*math.exp(-j*7)*abs(math.sin(j*16)) if j>0 else k;im=legs(k,t,R,red=.55*(R.since(t)<.12));dx,dy=shake(j,4)
        v,p=view(im,*[i+q for i,q in zip(keys(t,[(0,(146,268,1.02)),(.5,(146,268,1.02)),(w,(148,270,1.08)),(w+.5,(186,262,1.55)),(c['she'],(196,250,1.80))]),(dx,dy,0))])
        if .1<t<.42:
            for i in range(5):x,y=p(222+i*7,322-6*i);yy=int(y-70*k);cv2.line(v,(x,yy+30),(x,yy+52),(240,250,255),1)
        LBL(v,t,.14,w-.05,'HER HEART','RACES AT 180');LBL(v,t,w,c['she']-.05,'WHY ARE HER LEGS','IN THE AIR?',None,GOLD)
    elif t<c['trac']:                                    # she looks at us; pressure fine
        a,b=c['she'],c['bp'];bl=.1 if (t%1.9)<.10 else 1.;im=face(t,0,bl,.55,(.10*math.sin(t*2.2),0),dy=int(1.5*math.sin(t*9)),sweat=2);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(b,(150,212,1.22)),(c['trac'],(150,216,1.16))]));LBL(v,t,a+.02,b-.05,"SHE'S 27",'',None,GRN);LBL(v,t,b,c['trac']-.05,'BLOOD PRESSURE','IS FINE',None,GRN)
        if t>b+.1:bpchip(v,t,.9*ss(t,b+.1,b+.45),t>b+.5)
    elif t<c['inside']:                                  # the strip
        a,n_,g=c['trac'],c['nar'],c['reg'];v=np.zeros((VH,VW,3),np.uint8);H_=t<a+0;fx,yt=big_ecg(v,t,R,a);T=[q for q in R.T if 12<fx(q)<VW-6]
        if n_<t<g:
            for q in T:x=int(fx(q));cv2.rectangle(v,(x-7,int(yt)-8),(x+7,312),(226,60,70),1);cv2.line(v,(x-14,int(yt)-16),(x-7,int(yt)-16),(20,120,110),2);cv2.line(v,(x+7,int(yt)-16),(x+14,int(yt)-16),(20,120,110),2)
        if t>=g:
            for i,(q,r_) in enumerate(zip(T,T[1:])):
                x,y=int(fx(q)),int(fx(r_));yy=int(yt)-22;hot=(int((t-g)*7)%max(1,len(T)-1))==i;cc=(226,60,70) if hot else (20,120,110);cv2.line(v,(x+2,yy),(y-2,yy),cc,3 if hot else 2);cv2.line(v,(x+1,yy-6),(x+1,yy+8),cc,2);cv2.line(v,(y-1,yy-6),(y-1,yy+8),cc,2)
        LBL(v,t,a+.05,n_-.04,'THE TRACING','');LBL(v,t,n_,g-.04,'NARROW','BEATS');LBL(v,t,g,c['inside']-.05,'PERFECTLY','REGULAR',None,GRN);v,p=(cv2.warpAffine(v,np.array([[1+.05*ss(t,a,c['inside']),0,-6.7*ss(t,a,c['inside'])],[0,1+.05*ss(t,a,c['inside']),-11*ss(t,a,c['inside'])]],np.float32),(VW,VH),flags=0),None);H_=True
    elif t<c['two']:                                     # into the opened heart
        a,g=c['inside'],c['gate'];im=cutheart(t,R,t*.9);x,y=AVN
        if t>g-.2:
            r=.5+.5*math.sin(t*9);cv2.circle(im,(x,y),7,(60,30,4),-1);cv2.circle(im,(x,y),5,(255,206,70),-1);cv2.circle(im,(x-1,y-1),2,(255,255,236),-1)
            for j in(0,.5):q=(t*1.5+j)%1;cv2.circle(im,(x,y),int(9+22*q),(255,226,130),1)
        v,p=view(im,*keys(t,[(a,(150,276,1.12)),(g,(140,282,1.35)),(c['two']-.25,(128,296,2.0)),(c['two'],(x,y,4.2))]));LBL(v,t,a+.03,g-.05,'INSIDE','HER HEART',None,BLU);LBL(v,t,g,c['two']-.05,'A GATE FOR','THE SIGNAL',p(x,y+4),GOLD)
    elif t<c['brk']:                                     # two lanes and a loop
        a,f,s,n_,d,u_,r_,sg=(c[k] for k in('two','fast','slow','ton','down','upf','rnd','sig'));cm=[]
        for q in NB:                                     # ordinary beats: through the quick lane and out below
            z=t-q
            if -.60<z<-.28:cm.append((INP,(z+.60)/.32,.25,5))
            elif -.28<=z<.0:cm.append((FASTP,(z+.28)/.28,.2,5))
            elif 0<=z<.22:cm.append((OUTP,z/.22,.3,5))
            elif .22<=z<.45:cm+=[(OL,(z-.22)/.23,.3,4),(OR,(z-.22)/.23,.3,4)]
        if E0<t<d-.02:cm.append((INP,(t-E0)/(d-.02-E0),.3,7))
        if t>=d-.02:cm.append((LOOP,uloop(t)%1,.10 if t<r_ else .22,7))
        for q in LAPS:
            z=t-q
            if 0<=z<.22:cm.append((OUTP,z/.22,.3,5))
            elif .22<=z<.45:cm+=[(OL,(z-.22)/.23,.3,4),(OR,(z-.22)/.23,.3,4)]
        im=nodeview(t,cm);sp=(int(LOOP[int(uloop(t)%1*479)][0]),int(LOOP[int(uloop(t)%1*479)][1])) if t>=d else (150,238)
        v,p=view(im,*keys(t,[(a,(150,238,1.9)),(a+.35,(150,238,1.30)),(f,(166,238,1.36)),(s,(136,238,1.36)),(n_,(140,200,1.22)),(d,(130,212,1.42)),(d+.9,(130,276,1.42)),(u_+.5,(164,262,1.40)),(r_,(156,234,1.30)),(sg,(150,240,1.24)),(c['brk'],(150,240,1.13))]))
        if t>f:x,y=p(206,272);sign(v,x-60,y,'FAST',(16,128,114),t-f)
        if t>s:x,y=p(112,272);sign(v,max(4,x-4),y,'SLOW',(188,104,20),t-s)
        LBL(v,t,a+.03,n_-.05,'TWO LANES','',None,GOLD);LBL(v,t,n_,d-.04,'TONIGHT','AN EARLY BEAT');LBL(v,t,d,u_-.04,'DOWN THE','SLOW LANE',None,GOLD);LBL(v,t,u_,r_-.04,'BACK UP','THE FAST ONE',None,GRN);LBL(v,t,r_,sg-.04,'ROUND','AND ROUND');LBL(v,t,sg,c['brk']-.05,'A SIGNAL CHASING','ITS OWN TAIL',None,GOLD)
    elif t<c['body']:                                    # the ring road
        a,k=c['brk'],c['close'];arm=ss(t,k+.05,k+.36);ts_=k+.78;e=BARA-.34;q=ts_-t;w=5.4;ang=e-w*q+0 if q>.5 else e-w*.5*(max(0,q)/.5)**1.7*.62 if q>0 else e
        if q>.5:ang=e-w*.5*.62-w*(q-.5)
        lit=1. if t<ts_+.25 else 0.;im=roadview(t,ang,arm,lit,1. if -.9<q<.45 else 0.);v,p=view(im,*keys(t,[(a,(150,236,1.14)),(k,(150,240,1.22)),(ts_,(178,270,1.62)),(c['body'],(182,274,1.72))]));H_=True;LBL(v,t,a+.03,k-.04,'TO BREAK','A LOOP',None,GOLD);LBL(v,t,k,c['body']-.05,'CLOSE THE ROAD','FOR A MOMENT')
    elif t<c['strain']:                                  # not a drug first: the brake she already has
        a,k=c['body'],c['vag'];on=ss(t,k-.12,k+.42);im=bodyfront(t,R,on);v,p=viewL(im,*keys(t,[(a,(280,330,.62)),(k-.1,(280,300,.70)),(k+.45,(280,205,1.12)),(c['strain'],(280,290,1.12))]))
        if t<k:
            q=t-a;o=np.zeros((H,W,3),np.uint8);z=cv2.copyMakeBorder(v,0,H-VH,0,W-VW,cv2.BORDER_CONSTANT);dx=int(lp(180,0,ss(t,a,a+.22)))+int(300*ss(t,k-.16,k));syr_(z,108+dx,300,.1);v=z[:VH,:VW].copy()
            bx=card(v,q-.12,'DRUG','FIRST?',150) if t<k-.12 else None
            if bx:cross(v,t-a-.80,*bx)
        LBL(v,t,a+.55,k-.05,'HER BODY','HAS A BRAKE',None,GRN);LBL(v,t,k,c['strain']-.05,'THE VAGUS','NERVE',p(*VG[1][75]) if t>k+.40 else None,GOLD)
    elif t<c['flat']:                                    # fifteen seconds of strain
        a,h=c['strain'],c['hard']
        if t<a+.62:im=bay(STR['s0' if t<a+.26 else 's1'],t,R);v,p=view(im,*keys(t,[(a,(140,280,1.06)),(a+.62,(104,300,1.70))]));LBL(v,t,a+.02,a+.60,'SHE STRAINS','')
        else:
            jx,jy=int(1.6*math.sin(t*63)),int(1.4*math.cos(t*57));im=face(t,2,.05,1.,flush=.55+.45*ss(t,a+.6,c['flat']),sweat=5,dx=jx,dy=jy);v,p=view(im,*keys(t,[(a+.62,(150,236,1.14)),(c['flat'],(150,226,1.30))]));timer(v,ss(t,a+.62,c['flat']-.12)*.999 if t<c['flat']-.12 else 1.);LBL(v,t,a+.70,c['flat']-.05,'STRAIN','HARD',None,GOLD)
    elif t<c['blood']:                                   # flat, then up
        a,l=c['flat'],c['lup']
        if t<l:
            k=ss(t,a+.05,a+.60);o=STR['s1'] if k<.2 else STR['d1'] if k<.6 else STR['d2'] if k<.95 else None;im=bay(o,t,R) if o else legs(0,t,R);v,p=view(im,*keys(t,[(a,(140,284,1.08)),(l,(146,284,1.16))]));LBL(v,t,a+.03,l-.05,'THEN FLAT','ON HER BACK',None,GOLD)
        else:
            k=ss(t,l+.02,l+.42);j=t-l-.42;k=k-.05*math.exp(-j*7)*abs(math.sin(j*16)) if j>0 else k;v,p=view(legs(k,t,R),*keys(t,[(l,(146,284,1.16)),(l+.45,(160,272,1.24)),(c['blood'],(162,270,1.32))]));LBL(v,t,l,c['blood']-.05,'LEGS UP','',None,GRN)
    elif t<c['press']:                                   # blood runs home
        a=c['blood'];im=lying(t,R,ss(t,a-.25,a+.62)**.9,1.2);v,p=view(im,*keys(t,[(a,(200,226,1.36)),(a+.55,(140,250,1.42)),(c['press'],(116,256,1.9))]));LBL(v,t,a+.02,c['press']-.05,'BLOOD RUSHES','TO THE HEART',p(HL[0],HL[1]+8) if t>a+.35 else None,BLU)
    elif t<c['pause']:                                   # nerve on the brake
        a=c['press'];im=bodyfront(t,R,1.,1.6);v,p=viewL(im,*keys(t,[(a,(280,170,1.05)),(a+.75,(284,330,1.45)),(c['pause'],(276,356,2.3))]));LBL(v,t,a+.02,c['pause']-.05,'THE NERVE PRESSES','THE BRAKE',None,GOLD)
    elif t<c['one']:                                     # the gate shuts, the spark dies on it
        a,h=c['pause'],c['hits'];dq=ss(t,a+.10,a+.38);u0=.235;cm=[];h=h+.10
        if t<h:cm.append((LOOP,lp(.80,1.+u0-.02,.25*ss(t,a,h)+.75*cl((t-a)/(h-a)))%1,.10,7))
        im=nodeview(t,cm,dq,1.,1. if t>h-.05 else 0.,ss(t,a+.1,a+.6));P=LOOP[int((u0-.02)*479)];q=t-h
        if q>=0:
            for j in range(16):
                an=j*.41+1.;d=q*150*(.5+.5*((j*7)%5)/4);x,y=P[0]+d*math.cos(an),P[1]+d*math.sin(an)+60*q*q
                if q<.65 and 1<x<W-2 and 1<y<H-2:cv2.circle(im,(int(x),int(y)),2 if q<.35 else 1,(255,226,130) if q<.3 else (190,110,40),-1)
            for j in(0,.10):
                r=(q-j)*150
                if 2<r<90:cv2.circle(im,(int(P[0]),int(P[1])),int(r),(255,240,190),2)
        dx,dy=shake(q,5);v,p=view(im,*[i+z for i,z in zip(keys(t,[(a,(150,236,1.22)),(a+.6,(144,222,1.30)),(h-.05,(122,210,1.72)),(h+.5,(130,222,1.5)),(c['one'],(150,240,1.18))]),(dx,dy,0))]);LBL(v,t,a+.02,a+.93,'THE GATE','PAUSES',None,BLU);LBL(v,t,a+.95,c['one']-.05,'THE SIGNAL HITS','A CLOSED DOOR')
    elif t<c['didnt']:                                   # one beat
        a,n_=c['one'],c['norm'];im=cutheart(t,R,t*.7,1.15);q=t-ONE
        if q>0:
            for j in(0,.12):
                r=(q-j)*230
                if 2<r<230:cv2.circle(im,(158,310),int(r),(150,255,206),2)
        v,p=view(im,*keys(t,[(a,(150,290,1.3)),(ONE,(150,290,1.34)),(ONE+.2,(152,288,1.22)),(c['didnt'],(152,286,1.14))]));LBL(v,t,a+.03,n_-.04,'ONE BEAT','',None,GRN);LBL(v,t,n_,c['didnt']-.05,'A NORMAL ONE','',None,GRN)
        if 0<q<.3:edge(v,(120,255,190))
    elif t<c['faint']:                                   # second step
        a,k=c['didnt'],c['then']
        if t<k:im=face(t,1,1.1,1.,(.06*math.sin(t*3),0),dy=int(1.6*math.sin(t*10)),sweat=3);v,p=view(im,*keys(t,[(a,(150,212,1.30)),(k,(150,214,1.14))]));LBL(v,t,a+.02,k-.04,"IT DIDN'T",'WORK?')
        else:
            im=softb(fv(STR['s0'])).copy();q=t-k-.28;p_=ss(q,0,.30);P=bez([(96,236),(54,238),(34,190),(20,110),(30,-10)],30).astype(np.int32);Q=bez([(96,236),(60,240),(40,300),(24,380),(30,540)],30).astype(np.int32)
            for g in(P,Q):cv2.polylines(im,[g],False,(12,12,24),11);cv2.polylines(im,[g],False,(196,220,232),8);cv2.polylines(im,[g],False,(120,226,226) if (q>0 and g is Q) else (232,244,248),3)
            kit._b(im,96,236,9,hx('203040 4a6478 88a8b8 c8dce4 f4fcff'),(10,14,24));x=lp(290,146,ss(t,k-.05,k+.22));syr_(im,x,236,p_*.88)
            if q>0:
                for j in range(3):comet(im,even(Q,80),(q*2.2-j*.28),.35,5,((20,90,90),(120,226,226),(224,255,252),(255,255,255)))
            v,p=view(im,*keys(t,[(k,(160,240,1.32)),(c['faint'],(140,262,1.16))]));LBL(v,t,k,c['faint']-.04,'THEN','ADENOSINE',None,BLU)
    elif t<c['skip']:                                    # the one who faints
        a,k=c['faint'],c['crash'];bq=lp(.8,.18,ss(t,k-.05,k+.62))
        if t<k:q=ss(t,a+.05,a+.45);im=bay(STR['s0'] if q<.5 else STR['faint'],t,R,red=.5+.3*math.sin(t*12),dim=.8);dx,dy=shake(t-a-.3,4);v,p=view(im,*[i+z for i,z in zip(keys(t,[(a,(140,280,1.08)),(k,(100,296,1.75))]),(dx,dy,0))]);LBL(v,t,a+.03,k-.04,'IF SHE FAINTS','')
        else:e=lp(.62,.05,ss(t,k,k+.65));im=face(t,1,e if e>.14 else .05,.5,(0,-.1),pale=.95,sweat=5,rot=lp(0,6,ss(t,k,k+.7)),dy=int(12*ss(t,k,k+.7)));v,p=view(im,*keys(t,[(k,(150,216,1.14)),(c['skip'],(150,220,1.28))]));bpchip(v,t,bq,False);LBL(v,t,k,c['skip']-.04,'OR HER PRESSURE','CRASHES')
        if int(t*6)%2==0:edge(v,(230,40,56))
    elif t<c['shock']:                                   # no tricks
        a=c['skip'];im=legs(1,t,R,red=.5,dim=.6);v,p=view(im,*keys(t,[(a,(158,272,1.24)),(c['shock'],(150,268,1.06))]));z=card(v,t-a-.02,'STRAIN +','LEGS UP',150);cross(v,t-a-.42,*z);LBL(v,t,a+.05,c['shock']-.04,'SKIP','THE TRICKS')
        if int(t*6)%2==0:edge(v,(230,40,56))
    elif t<c['down2']:                                   # the shock waits for the tall beat
        a,k=c['shock'],c['intime'];z=t-SHK;im=bodyfront(t,R,0,1.,ss(t,a-.05,a+.42)*1.35,z);dx,dy=shake(z,8);v,p=viewL(im,*[i+q for i,q in zip(keys(t,[(a,(280,320,.72)),(k,(292,350,.98)),(SHK,(292,350,1.08)),(c['down2'],(290,340,.98))]),(dx,dy,0))]);H_=False
        x,y,w,h=12,24,246,96;panel(v,x,y,w,h,AMB if z<0 else GRNC);yy=trace(v,x+3,y+22,w-6,h-26,R,t,1.5,REDC if z<0 else GRNC,2,.80,.72);txt(v,(x+7,y+15),'SYNC',VT(32),AMB,'lm');txt(v,(x+w-7,y+15),'180' if z<.05 else '...',VT(32),REDC if z<.05 else GRNC,'rm')
        for q in R.T:
            u=(q-(t-1.5))/1.5
            if .02<u<.99 and q<=SHK+.01:xx=int(x+3+u*(w-6));cv2.fillPoly(v,[np.array([(xx-6,y+24),(xx+6,y+24),(xx,y+33)],np.int32)],(255,255,255) if abs(q-SHK)<.02 else AMB)
        LBL(v,t,a+.02,k-.04,'SYNCHRONISED','SHOCK',None,GOLD);LBL(v,t,k,c['down2']-.05,'IN TIME WITH','HER BEAT',None,GRN);flash(v,z*1.4) if z>=0 else 0
    else:                                                # legs come down, and round we go
        a=c['down2'];k=1-ss(t,a+.10,a+.95);im=legs(k,t,R,GRNC if t<END else REDC);v,p=view(im,*keys(t,[(a,(160,268,1.24)),(a+.9,(146,268,1.02)),(DUR,(146,268,1.02))]));LBL(v,t,a+.03,DUR-.30,'NOW PUT','HER LEGS DOWN',None,GRN)
    if H_:hud(v,t,R,md)
    for a in lab:LB(v,*a[1:])
    return cuts(v,t,C,['she','trac','inside','two','brk','body','strain',C['strain']+.62,'flat','blood','press','pause','one','didnt','then','faint','crash','skip','shock','down2'])
if __name__=='__main__':main('legsup',frame,DUR,sys.argv)
