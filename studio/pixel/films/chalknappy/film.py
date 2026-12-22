import sys;sys.path.insert(0,'/home/claude/px/vid/chalknappy');sys.path.insert(0,'/home/claude/px')
from parts import *
C,DUR=cues('chalknappy',dict(feed=('hes feeding',0,-.08),yel=('and hes',0,-.06),why=('so why',0,-.06),opening=('opening his',0,-.10),blood=('yellow comes',0,-.10),old=('old red',0,-.05),liver=('the liver',0,-.10),bile=('in bile',0,-.12),down=('down a',0,-.10),gut=('into the gut',0,-.10),col=('thats what',0,-.05),baby=('in this baby',0,-.08),scar=('scarring',0,-.05),ba=('its called',0,-.08),keep=('the liver',1,-.08),now=('and it has',0,-.08),spill=('so it',0,-.08),ur=('then into',0,-.10),dark=('and that',0,-.05),noth=('but nothing',0,-.10),pale=('so his poo',0,-.08),like=('like chalk',0,-.06),some=('someone',0,-.02),just=('its just',0,-.05),past=('but past',0,-.06),guess=('nobody',0,-.08),test=('it needs',0,-.05),blue=('and the blue',0,-.08),light=('light cant',0,-.05),split=('so split',0,-.10),direct=('if the direct',0,-.05),call=('call the',0,-.10),same=('the same day',0,-.04),surg=('a surgeon',0,-.10),bowel=('bowels',0,-.10),flow=('straight to',0,.05),first=('ideally',0,-.08),well=('he looks',0,-.08),only=('the only',0,-.10),tell=('telling',0,-.05),end=('nappy',1,.10)),tail=1.35)
c=C;K1=.10
def frame(t):
    t=float(t)
    if t<c['feed']:                                       # hook : a tab rips
        pr=ss(t,.06,.34);pl=ss(t,.62,.88);k=.17*ss(t,.92,c['feed']+.1);im,A,B,top=nappy(t,k,pl,pr,1,False)
        u=ss(t,.90,1.0);lu=ss(t,.30,.60)
        hand(im,lp(lp(-60,A[0]-3,lu),top[0]-40,u),lp(lp(230,A[1],lu),top[1]+6,u),8,True);hand(im,lp(B[0]+3,top[0]+40,u),lp(B[1],top[1]+6,u),8);s=shake(t-.30,3);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(166,204,1.34)),(.34,(190,204,1.32)),(.72,(118,204,1.32)),(c['feed'],(150,212,1.44))]),(*s,0))])
        for t0,pt in((.16,B),(.72,A)):
            if 0<t-t0<.22:
                x,y=p(*pt)
                for j in range(7):a=j*.9+t0*9;r=8+110*(t-t0);cv2.line(v,(int(x+r*math.cos(a)),int(y+r*math.sin(a))),(int(x+(r+9)*math.cos(a)),int(y+(r+9)*math.sin(a))),(255,250,220),2)
        LB(v,t,.03,c['feed']-.03,'3 WEEKS OLD','',None,TEAL)
    elif t<c['yel']:
        a=c['feed'];su=math.sin(t*12);im=COT.copy();baby(im,'face',0 if t<a+.8 else 0,t,0,1.4*max(0,su),.004);bottle(im,t,lp(.92,.62,cl((t-a)/1.2)),-3+.6*su,-14+1.8*max(0,su));v,p=view(im,*keys(t,[(a,(158,270,1.16)),(c['yel'],(156,272,1.32))]));LB(v,t,a+.02,c['yel']-.05,'FEEDING WELL','',None,TEAL)
    elif t<c['why']:
        a=c['yel'];im=COT.copy();i=int((t*2.0)%1*6);baby(im,'wide',i*2+blink(t,1.9),t);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.55,(150,200,1.95)),(c['why'],(150,196,2.12))]));q=t-a-.45
        if 0<q<.5:
            for r in(20,42):cv2.circle(v,p(150,192),int(r+190*q),(255,226,90),2)
        LB(v,t,a+.02,c['why']-.05,'A LITTLE YELLOW','',None,G)
    elif t<c['blood']:
        a=c['why'];b=c['opening']+.02
        if t<b:
            k=lp(.05,.40,ss(t,a+.10,b+.15));im,A,B,top=nappy(t,k,1,1,1,False);hand(im,top[0]-40,top[1]+6,6,True);hand(im,top[0]+40,top[1]+6,6);v,p=view(im,*keys(t,[(a,(152,206,1.30)),(b,(150,210,1.52))]))
        else:
            q=ss(t,b+.10,b+.34);im=doctor(t,lp(.62,1.12,q),lp(.10,.55,q),.02,lp(-.24,-.02,q) if t<b+.34 else -.10*math.sin((t-b)*2.2),-3*q);s=(0,0);v,p=view(im,*keys(t,[(b,(150,238,1.14)),(b+.14,(150,226,1.24)),(b+.40,(150,216,1.40)),(c['blood'],(150,214,1.50))]))
        LB(v,t,a+.02,c['blood']-.05,'WHY OPEN','HIS NAPPY?',None,RED)
    elif t<c['liver']:                                    # old red cells break up
        a=c['blood'];o=c['old']+.10;cr=o+.62;yy=lambda T_:lp(90,262,ss(T_,a-.3,o+.3))+10*(T_-a);x,y=172+5*math.sin(t*2),yy(t);im=vessel(t,0,.0 if t<cr else .55*ss(t,cr,cr+.6),skip=(x,y));q=t-cr
        if q<0:
            f=int(t*9)%10;S=SE['old'][25] if t>o+.12 else SE['rbc'][25];w=1.6*math.sin(t*60)*ss(t,o+.2,cr);spr(im,S[f],x+w,y)
        else:
            r=np.random.default_rng(5)
            for j in range(9):an=j*.7;d=q*70*(.7+.5*(j%3)/2);
            for j in range(9):
                an=j*.7;d=8+q*52*(.7+.25*(j%3));xx,y1=x+d*math.cos(an),y+d*math.sin(an)+30*q;z=SE['old'][18][(j*2+int(t*12))%10];z=z[::2,::2];spr(im,z,cl(xx,112,232),y1)
            for j in range(46):
                an=r.uniform(0,6.28);d=(1-math.exp(-q*3.4))*r.uniform(14,96);xx=x+d*math.cos(an)*.72;y1=y+d*math.sin(an)*1.2+(26*q+20*q*q)*r.uniform(.6,1.4);spr(im,GR[int(r.integers(1,4))],cl(xx,110,234),y1)
                if j%8==0 and (t*2+j*.13)%1<.2:star4(im,cl(xx,110,234)-1,y1-2,4,(255,255,230))
        v,p=view(im,*keys(t,[(a,(160,170,1.30)),(o,(172,214,1.75)),(cr,(172,262,2.0)),(c['liver'],(172,280,1.45))]));LB(v,t,a+.02,cr-.02,'OLD RED CELLS','',None,RED);LB(v,t,cr+.02,c['liver']-.04,'BREAK INTO','YELLOW',None,G)
        if 0<=q<.08:v[:]=255-(255-v)//3
    elif t<c['gut']:                                      # liver -> pipe
        a=c['liver'];b=c['bile'];d=c['down'];P_=FAR['p']
        if t<b:
            im=LBG.copy();lay(im,FAR['ok']);q=t-a;r=np.random.default_rng(8)
            for i in range(170):
                x1,y1,z,w,ex=r.uniform(16,290),r.uniform(116,380),int(r.integers(1,4)),r.uniform(),i%2
                if not FAR['ok']['m'][int(y1),int(x1)] or x1>150 and y1>215:continue
                k=(t*.95+w)%1;x0,y0=(x1+(-190 if x1<150 else 190),y1-90)
                if k<.8:spr(im,GR[z],lp(x0,x1,k/.8),lp(y0,y1,(k/.8)**1.3))
                elif k<.9:star4(im,x1,y1,8*(1-(k-.8)*9),(255,240,150))
            v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(146,240,1.38))]));LB(v,t,a+.02,b-.04,'THE LIVER','SENDS IT OUT',None,G)
        else:
            P_=NEAR['p'];im=LBN.copy();lay(im,NEAR['ok']);g=ss(t,b+.05,d+.35);run(im,P_['R']+P_['main'][1:],t,20,1,.75,BI,0,.05+.95*g,2.6);run(im,P_['L']+P_['main'][1:],t,20,1,.75,BI,0,.05+.95*g,2.6,.02);run(im,P_['gb'][::-1]+P_['main'][2:],t,12,1,.6,BI,.1,.1+.9*g,2)
            x,y=P_['main'][4];v,p=view(im,*keys(t,[(b,(136,170,1.25)),(d,(140,190,1.45)),(c['gut'],(150,370,1.75))]));LB(v,t,b+.02,d-.03,'IN BILE','',None,OLV);LB(v,t,d+.01,c['gut']-.04,'DOWN A PIPE','',None,OLV)
    elif t<c['baby']:                                     # bowel gets its colour
        a=c['gut'];im=bowel(t,1,ss(t,a+.10,c['baby']-.35));v,p=view(im,*keys(t,[(a,(92,176,2.0)),(a+.5,(110,196,1.62)),(c['col']+.5,(150,262,1.16)),(c['baby'],(150,280,1.20))]));strip_hud(v,t,c['col']+.05,c['baby']-.02,lp(4.3,2.6,ss(t,c['col']+.1,c['col']+.8)));LB(v,t,a+.02,c['col']-.04,'INTO THE GUT','',None,OLV);LB(v,t,c['col']-.0,c['baby']-.04,'IT GIVES POO','ITS COLOUR',None,OLV)
    elif t<c['ba']:                                       # the scar
        a=c['baby'];s=cl(.10*ss(t,a+.2,c['scar']-.1)+.90*ss(t,c['scar']-.05,c['ba']-.02));s=round(s*14)/14;im=pipe(t,s);e=1.6*math.sin(t*50) if c['scar']<t<c['ba']-.1 else 0;v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['scar'],(150,262,1.30)),(c['ba'],(150,250,1.62))]));LB(v,t,a+.02,c['scar']-.05,'IN THIS BABY','',None,RED);LB(v,t,c['scar']-.02,c['ba']-.03,'THE PIPE','SCARS SHUT',None,RED)
        if c['scar']<t:
            for i,(yy,sd) in enumerate(((190,1),(260,-1),(320,1))):
                x,y=p(150+sd*(58-26*((t*2.2+i*.3)%1)),yy);cv2.arrowedLine(v,(int(x+sd*24),y),(int(x),y),(30,10,20),7,tipLength=.5);cv2.arrowedLine(v,(int(x+sd*22),y),(int(x+sd*2),y),(255,236,150),3,tipLength=.5)
        if t>c['scar'] and int(t*6)%2:edge(v,RED)
    elif t<c['now']:                                      # name it, then the liver goes green
        a=c['ba'];k=c['keep']
        if t<k:im=LBN.copy();lay(im,NEAR['ok']);lay(im,NEAR['scar'],ss(t,a+.05,a+.55));P_=NEAR['p']['main'];v,p=view(im,*keys(t,[(a,(146,220,1.50)),(k,(146,216,1.24))]));LB(v,t,a+.02,k-.04,'BILIARY ATRESIA','',p(*P_[3]),RED)
        else:
            im=LBG.copy();lay(im,FAR['scar']);lay(im,FAR['green'],.95*ss(t,k,c['now']+.2));P_=FAR['p'];u=(t*1.1)%1;r=np.random.default_rng(9)
            for i in range(44):
                x0,y0=r.uniform(20,280),r.uniform(120,390);q=(t*.75+r.uniform())%1
                if not FAR['ok']['m'][int(y0),int(x0)]:continue
                x,y=lp(x0,152,ss(q,0,1)),lp(y0,246,ss(q,0,1));spr(im,BI[2 if i%3==0 else 1],x,y)
            v,p=view(im,*keys(t,[(k,(150,262,1.12)),(c['now'],(150,252,1.42))]));LB(v,t,k+.02,c['now']-.04,'THE LIVER KEEPS','MAKING BILE',None,OLV)
    elif t<c['spill']:
        a=c['now'];im=pipe(t,1.,1,1);d=shake((t-a)%.45,3);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,120,1.55)),(c['spill'],(150,112,1.95))]),(*d,0))]);LB(v,t,a+.02,c['spill']-.04,'NOWHERE TO GO','',p(156,176),RED)
        if int(t*6)%2:edge(v,OLV)
    elif t<c['ur']:                                       # back into the blood
        a=c['spill'];g=ss(t,a,a+1.0);im=vessel(t,1,.35+.65*g);r=np.random.default_rng(2)
        for i in range(40):
            q=(t*.62+r.uniform())%1;y0=r.uniform(20,500);x=lp(-6,r.uniform(130,230),q**1.1);y=y0+(46*max(0,q-.45))*2;z=2 if i%3 else 3;spr(im,GR[z],x,y)
            if i%7==0 and .45<q<.55:star4(im,x-1,y-1,5,(255,255,220))
        v,p=view(im,*keys(t,[(a,(110,240,1.70)),(c['ur'],(160,270,1.24))]));LB(v,t,a+.02,c['ur']-.04,'IT SPILLS BACK','INTO HIS BLOOD',None,G)
    elif t<c['noth']:
        a=c['ur'];dk=ss(t,c['dark']-.35,c['dark']+.55);im=cup(t,dk,lp(.50,.70,cl((t-a)/2)));v,p=view(im,*keys(t,[(a,(150,240,1.20)),(c['dark'],(150,300,1.34)),(c['noth'],(150,304,1.52))]));LB(v,t,a+.02,c['dark']-.06,'THEN INTO','HIS URINE',None,G);LB(v,t,c['dark']-.03,c['noth']-.04,'IT TURNS DARK','',None,RED)
    elif t<c['pale']:
        a=c['noth'];im=bowel(t,0,-.2);v,p=view(im,*keys(t,[(a,(110,200,1.62)),(a+.5,(116,206,1.5)),(c['pale'],(150,270,1.16))]));LB(v,t,a+.02,c['pale']-.04,'NOTHING REACHES','THE GUT',p(*BW['P'][30]) if t<a+.6 else None,RED)
    elif t<c['some']:                                     # the reveal
        a=c['pale'];b=c['like'];m=ss(t,a+.25,a+.95);im,A,B,top=nappy(t,1,1,1,m);q=ss(t,b-.12,b+.14);d=shake(t-b-.12,4)
        if t>b-.12:
            chalk(im,lp(330,226,q),lp(120,250,q),lp(.2,1.15,q),t)
            if 0<t-b-.10<.5:
                r=np.random.default_rng(4);u=t-b-.10
                for j in range(26):an=r.uniform(0,6.28);dd=r.uniform(20,150)*u;x,y=226+dd*math.cos(an),268+dd*math.sin(an)*.8;im[int(y):int(y)+2,int(cl(x,0,297)):int(cl(x,0,297))+2]=(250,248,242)
        v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,270,1.22)),(a+.9,(154,262,1.95)),(b,(162,260,1.85)),(c['some'],(172,258,2.0))]),(*d,0))]);strip_hud(v,t,a+.05,c['some']-.02,lp(2.4,7.6,m));LB(v,t,a+.02,c['some']-.04,'HIS POO TURNS','PALE LIKE CHALK' if t>b-.25 else 'PALE',None,RED)
    elif t<c['guess']:                                    # the tempting answer
        a=c['some'];x=c['past'];im=COT.copy();i=int((t*1.4)%1*6);baby(im,'wide',i*2+blink(t),t);v,p=view(im,*keys(t,[(a,(150,232,1.26)),(x,(150,236,1.34)),(c['guess'],(150,226,1.52))]))
        if t>c['just']:Bx=card(v,t-c['just'],"JUST NEWBORN",'JAUNDICE',268);cross(v,t-x-.04,*Bx)
        dd=int(round(lp(9,21,ss(t,x-.45,x+.55))));daycal(v,t,x-.5,c['guess']-.02,dd,192,26,dd>14)
        LB(v,t,a+.05,x-.02,'SOMEONE SAYS','',None,BLUE);LB(v,t,x+.10,c['guess']-.04,'PAST 2 WEEKS','',None,RED)
    elif t<c['blue']:
        a=c['guess'];im=LAB.copy();l=ss(t,a+.15,c['test']+.45);tube(im,150,120,420,34,.82*l,hx('30040e 5a0a18 8c1622 b82a2e dc4c40 f47c60 ffb496'),hx('4a3408 8a6410 c89a20 f0c840 fce68c fffbe0'),t)
        if l<.98:
            for j in range(6):y=130+((t*3.2+j/6)%1)*(280*(1-.82*l));M.blob(im,150+2*math.sin(j*3+t*9),y,4,6,hx('5a0a18 b82a2e f47c60 ffd0bc'),(40,6,16))
        v,p=view(im,*keys(t,[(a,(150,240,1.18)),(c['test'],(150,276,1.34)),(c['blue'],(150,280,1.48))]));LB(v,t,a+.02,c['test']-.04,'NOBODY GUESSES','',None,RED);LB(v,t,c['test'],c['blue']-.04,'TEST HIS BLOOD','',None,TEAL)
    elif t<c['split']:                                    # blue light on a closed pipe
        a=c['blue'];b=c['light'];im=pipe(t,1.);r=np.random.default_rng(3)
        for j in range(30):
            q=(t*1.3+r.uniform())%1;x0=r.uniform(-70,70);x=150+x0;hit=lp(150,215,abs(x0)/70)
            if q<.6:y=lp(-10,hit,q/.6)
            else:u=(q-.6)/.4;y=hit-70*u+60*u*u;x+=math.copysign(46*u,x0)
            spr(im,PH[j%2],x,y)
            if .58<q<.68:star4(im,x,y,7,(200,236,255))
        v,p=view(im,*keys(t,[(a,(150,204,1.20)),(b,(150,206,1.30)),(c['split'],(150,206,1.52))]));beams(v,t,p(150,186)[1]);lamp(v,t);LB(v,t,a+.02,b-.04,'THE BLUE LIGHT',"WON'T HELP" if t>b-.65 else '',None,BLUE);LB(v,t,b,c['split']-.04,"LIGHT CAN'T",'OPEN A PIPE',None,RED)
    elif t<c['call']:                                     # split it
        a=c['split'];d=c['direct'];q=ss(t,a+.28,a+.72);im=LAB.copy();hi=ss(t,d+.05,d+.75);GI=hx('5a2c04 9a5408 d88c14 f8c030 ffe474 fff8c4')
        if q<=0:tube(im,150,128,400,32,.72,GI,hx('4a3408 8a6410 c89a20 f0c840 fce68c fffbe0'),t)
        else:
            tube(im,lp(150,86,q),128,400,32,lp(.72,.40,q),AMB,hx('2a3a5a 50688c 88a0c0 c0d0e2 eef4fa'),t);tube(im,lp(150,214,q),128,400,32,lp(.72,.30,q)+.42*hi,BILE,hx('4a1020 8a2036 c43a4c ea6e70 fcb4a8'),t,hi)
        s=shake(t-a-.28,4);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,262,1.14)),(d,(150,262,1.14)),(c['call'],(156,262,1.20))]),(*s,0))])
        if q>.9:
            for x0,n,cc in((86,'INDIRECT',(255,214,110)),(214,'DIRECT',(226,240,120))):
                x,y=p(x0,90);w=100 if n=='INDIRECT' else 78;x=int(cl(x,14+w//2,VW-14-w//2));v[y-17:y+17,x-w//2:x+w//2]=(14,16,34);v[y-17:y-15,x-w//2:x+w//2]=cc;txt(v,(x+1,y+1),n,VT(32),cc,'mm')
            x0,y0=p(170,400-4-264*.42);x1=p(258,0)[0]
            for x in range(x0,min(x1,VW-10),10):cv2.line(v,(x,y0),(x+5,y0),(20,6,16),5);cv2.line(v,(x,y0),(x+5,y0),(255,80,90),2)
        LB(v,t,a+.02,d-.04,'SPLIT THE','BILIRUBIN',None,G);LB(v,t,d,c['call']-.04,'DIRECT PART','IS HIGH',None,RED)
        if hi>.9 and int(t*6)%2:edge(v,RED)
    elif t<c['surg']:
        a=c['call'];im=phone(t,0);v,p=view(im,*keys(t,[(a,(150,264,1.16)),(c['surg'],(150,262,1.24))]));LB(v,t,a+.02,c['surg']-.04,'CALL LIVER TEAM','THE SAME DAY' if t>c['same']-.05 else '',None,TEAL)
    elif t<c['well']:                                     # bowel joined to the liver
        a=c['surg'];b=c['bowel'];f=c['flow'];im=LBG.copy()
        if t<a+.45:lay(im,FAR['kasai']);lay(im,FAR['green'],1-ss(t,a+.15,a+.45))
        else:lay(im,FAR['kasai'])
        u=ss(t,a+.40,b+.22);m=lay(im,FAR['loop'],None,int(70*(1-u)),int(210*(1-u)));P_=FAR['p']['loop'];x,y=P_[0]
        if t>b+.2:   # stitches
            for j in range(7):
                if t-b-.2>j*.05:an=math.pi*(1.02+j*.16);sx,sy=x+13*math.cos(an),y+8+10*math.sin(an);cv2.line(im,(int(sx),int(sy)-3),(int(sx),int(sy)+4),(20,20,60),3);cv2.line(im,(int(sx),int(sy)-3),(int(sx),int(sy)+4),(120,190,255),1)
        if t>f:
            g=ss(t,f,f+.9);run(im,P_,t,30,2,.55,BI,0,g,5.5);
            for i in range(14):
                an=i*.62;r_=56*(1-(t*1.1+i/14)%1);spr(im,BI[1],x-8+r_*math.cos(an)*1.3,y-6-abs(r_*math.sin(an)))
        v,p=view(im,*keys(t,[(a,(150,262,1.14)),(b,(160,268,1.52)),(f+.4,(176,290,1.62)),(c['well'],(168,268,1.34))]))
        if 0<t-b-.2<.3:cv2.circle(v,p(x,y),int(14+190*(t-b-.2)),(255,250,200),2)
        LB(v,t,a+.02,c['first']-.04,'JOIN THE BOWEL','TO THE LIVER',None,OLV);monthcal(v,t,c['first']-.02,c['well'],26 if t<0 else 22);LB(v,t,c['first'],c['well']-.04,'IDEALLY IN HIS','FIRST MONTH',None,TEAL)
    elif t<c['only']:
        a=c['well'];im=COT.copy();baby(im,'happy',int((t*1.6)%1*6) if blink(t)==0 else 5,t);v,p=view(im,*keys(t,[(a,(150,240,1.20)),(c['only'],(150,208,1.62))]));LB(v,t,a+.02,c['only']-.04,'HE LOOKS WELL','',None,TEAL)
    else:                                                 # the nappy, then it shuts for the loop
        a=c['only'];e=c['end'];k=1-ss(t,e+.12,e+.62);tb=1-ss(t,e+.62,e+.80);tr_=1-ss(t,e+.86,e+1.04);im,A,B,top=nappy(t,k,tb,tr_)
        if t>e:
            u=ss(t,e-.05,e+.12);w=ss(t,e+.60,e+.86)
            if t<e+.60:hand(im,lp(320,top[0]+34,u),lp(420,top[1]+(6 if k<.5 else -8),u),6)
            else:hand(im,lp(top[0]+34,B[0]+3,w),lp(top[1]+6,B[1],w),lp(6,8,w))
        q=(t-a)
        v,p=view(im,*keys(t,[(a,(150,262,1.22)),(c['tell']+.2,(150,262,1.72)),(e,(150,262,1.78)),(e+.55,(154,226,1.50)),(DUR,(168,206,1.62))]))
        if t<e+.1:
            strip_hud(v,t,a+.05,e+.12,7.6)
        LB(v,t,a+.02,e+.30,'THE NAPPY','TELLS THE TRUTH' if t>c['tell'] else '',None,RED)
    return cuts(v,t,C,['feed','yel','why','blood','liver','bile','gut','baby','ba','keep','now','spill','ur','noth','pale','some','guess','blue','split','call','surg','well','only'])
if __name__=='__main__':main('chalknappy',frame,DUR,sys.argv)
