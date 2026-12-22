from parts2 import *
import parts2
C,DUR=cues('saltykiss',dict(he=('and he',0,-.05),why=('why does',0,-.06),look=('look at',0,-.08),sweat=('every sweat',0,-.06),takes=('and then',0,-.08),uses=('it uses',0,-.08),him=('and in',0,-.08),broken=('is broken',0,.10),so=('so the',0,-.08),now=('now heres',0,-.08),same=('that same',0,-.10),every=('is everywhere',0,.12),lung=('in his',0,-.08),keeps=('it keeps',0,-.12),without=('without it',0,-.08),glue=('mucus turns',0,-.05),germ=('germs move',0,-.08),stay=('and they',0,-.05),panc=('in his',1,-.08),blocks=('glue blocks',0,-.05),fat=('so the',1,-.08),thru=('goes straight',0,-.05),eats=('he eats',0,-.08),eats2=('he eats',1,-.05),grow=('he doesnt',0,-.08),wet=('a wet',0,-.08),greasy=('greasy',0,-.06),small=('a small',0,-.06),three=('three doctors',0,-.08),names=('three names',0,-.05),one=('its one',0,-.08),collect=('so collect',0,-.08),meas=('and measure',0,-.05),sixty=('sixty or',0,-.08),cf=('cystic',0,-.06),today=('and today',0,-.08),drugs=('drugs that',0,-.05),itself=('gate itself',0,-.05),kiss=('one kiss',0,-.08),had=('and she',0,-.05)),tail=1.3)
c=C
SK_=kit.SK
_u=np.clip((0+.12)/.39,0,1);Q0=float(_u*_u*(3-2*_u))
BB=ramp(np.clip(.50+.10*np.sin((X*.7+Y*.7)/24+2.4*noise(H,W,60,81))+.04*noise(H,W,2,82)-.10*np.clip(np.hypot((X-150)/210,(Y-250)/330)-.5,0,1),0,.99),hx('3a1e2c 6a3a44 9c5e60 c88a7e e6b49c f8d8bc fff0dc'),.8)
for _x in range(-10,320,44):
    for _y in range(6,520,48):
        _k=np.abs(X-_x-(22 if (_y//48)%2 else 0))+np.abs(Y-_y)<4;BB[_k]=(255,246,224)
_bm0=BC['body'][0][1]&(BA['body'][0]['pid']!=30);TOR=cv2.erode(_bm0.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))>0;TOR&=(np.abs(X-150)<74)&(Y>206)&(Y<402)
TORB=bgd('060c1c 0c1a34 14304e 20506c 3a7c90',19,(150,260,80))
def kissv(t,q,o=.03,wo=0.,sm=.3,g=(0,0),lid=2,patch=.4,burst=None,lips=0.,push=0.):
    im=NUR.copy();mobile(im,t);bx,by=-22-push,-6+push*.6
    bm=baby(im,'kiss',lid,t,bx,by,.005,rot=6);fx,fy=172+bx+22,236+by+6;d=1-q
    salt(im,t,fx-13,fy+9,patch,cv2.erode(bm.astype(np.uint8),np.ones((7,7))))
    lpx=mom(im,fx+20*d,fy-13*d+.8*math.sin(t*2.1),-5*d,o,wo,sm,g)
    a,m=MH;put(im,a,m,214,452+1.2*math.sin(t*3.4),.80,10)
    if lips>0:
        for i in range(int(3*lips)):spr(im,SE['salt'][0][i],lpx[0]+[-1,3,6][i],lpx[1]+[2,5,3][i])
    if burst is not None and 0<=burst<1.1:
        r=np.random.default_rng(8)
        for i in range(22):an=r.uniform(1.9,4.4);v=r.uniform(50,150);x=fx-14+math.cos(an)*v*burst;y=fy+math.sin(an)*v*burst+190*burst**2;spr(im,SE['salt'][i%3][(i+int(t*14))%8],x,y)
    return im,(fx-12,fy+10)
def salt(im,t,x,y,k,m):
    r=np.random.default_rng(3);n=int(32*k)
    for i in range(n):
        a=r.uniform(0,6.28);d=27*math.sqrt(r.uniform());z=int(r.integers(0,5))//2%2;x1,y1=x+d*math.cos(a)*1.15,y+d*math.sin(a)*.6
        if m[int(y1),int(x1)]:spr(im,SE['salt'][z][i%8],x1,y1)
    for i in range(5):
        q=(t*1.1+i*.31)%1.5
        if q<.28:star4(im,x+(i*13)%40-20,y+(i*7)%18-9,8*k*math.sin(math.pi*q/.28))
def frame(t):
    t=float(t)
    if t<c['look']:
        q=ss(t,-.12,.27)*(1-ss(t,c['he']+.10,c['he']+.55));o=ss(t,c['he']+.25,c['he']+.6);im,f=kissv(t,q,.03+.62*o,.7*o,.35*(1-o),(.5*o,-.2*o),2 if t<1.6 else 0 if t<2.6 else blinkidx(t),.35+.65*ss(t,.27,.45),t-.27,ss(t,c['he']+.1,c['he']+.3),1.6*math.exp(-((t-.36)/.14)**2))
        v,p=view(im,*keys(t,[(0,(150,272,1.14)),(c['he'],(156,262,1.26)),(c['why']-.1,(158,256,1.34)),(c['look'],(f[0],f[1]+6,3.0))]));LB(v,t,.04,c['look']-.05,'WHY DOES HE','TASTE OF SALT?')
    elif t<c['takes']:
        a=c['look'];im=skin(t,1.,.12);v,p=view(im,*keys(t,[(a,(150,104,2.6)),(c['sweat']-.1,(150,150,1.9)),(c['sweat']+.8,(152,340,1.72)),(c['takes'],(152,300,1.45))]));LB(v,t,a+.05,c['sweat']-.05,'LOOK INSIDE','HIS SKIN',None,TEAL);LB(v,t,c['sweat']+.02,c['takes']-.05,'A SWEAT GLAND','MAKES SALTY WATER',None,BLUE)
    elif t<c['uses']:
        a=c['takes'];im=duct(t);v,p=view(im,*keys(t,[(a,(150,280,1.14)),(c['uses'],(178,250,1.62))]));LB(v,t,a+.02,c['uses']-.05,'IT TAKES THE','SALT BACK',None,TEAL)
    elif t<c['so']:
        h,b=c['him'],c['broken'];k=.92+.08*math.sin(t*6) if t<h else lp(.92,0,ss(t,h+.1,h+.3));bd=0. if t<b else ss(t,b,b+.12);s=3.2*math.exp(-max(0,t-b)*6)*math.sin(t*70) if t>b else 0
        im=gate(t,k,bd,1.,s,bd);v,p=view(im,*keys(t,[(c['uses'],(150,196,1.75)),(h,(150,232,1.20)),(h+.01,(150,232,1.20)),(b,(150,226,1.32)),(c['so'],(150,222,1.42))]))
        LB(v,t,c['uses']+.02,h-.05,'ONE TINY GATE','',p(150,GYO+150),TEAL);LB(v,t,h+.02,c['so']-.05,'IN HIM',"IT'S BROKEN" if t>=c['broken']-.35 else '')
        flash(v,t-b);
        if t>b and int(t*6)%2:edge(v,RED)
    elif t<c['same']:
        a=c['so'];im=skin(t,1.,ss(t,a-.3,a+1.5));v,p=view(im,*keys(t,[(a,(150,176,1.5)),(a+1.,(150,118,2.1)),(c['same'],(150,110,2.35))]));LB(v,t,a+.02,c['now']-.05,'THE SALT STAYS','ON HIS SKIN',p(176,84),BLUE)
        if t>=c['now']-.05:B=card(v,t-c['now']+.05,"IT'S ONLY",'SWEAT?',226);cross(v,t-c['now']-.38,*B)
    elif t<c['keeps']:
        a=c['same'];L=c['lung'];im=BB.copy();i=(int(t*3)%4)*2;baby(im,'body',i,t);k=ss(t,a+.05,a+.4)
        w=TOR&(np.hypot((X-150)/86,(Y-296)/112)<k);im[w]=(TORB[w]);J=TORB.copy();on=[]
        for n in('gut','panc','lungs'):put(J,OR[n]['im'],OR[n]['m'],150,260+(1.0*math.sin(t*3) if n=='lungs' else 0),1.)
        im[w]=J[w];e=(cv2.dilate(w.astype(np.uint8),np.ones((3,3)))>0)&~w;im[e]=(160,236,240)
        P=[(150,74,.8),(96,322,.55),(128,268,.55),(174,268,.55),(148,304,.55),(150,352,.55),(212,306,.55)];n0=c['every']-.75
        v,p=view(im,*keys(t,[(a,(150,256,1.14)),(c['every']+.2,(150,232,1.16)),(L-.02,(150,240,1.24)),(L+.12,(150,268,1.6)),(c['keeps'],(136,262,5.2))]))
        if t<L+.1:
            for j,(x,y,s) in enumerate(P):
                q=t-n0-j*.10
                if q>0:
                    X0,Y0=p(x,y);s=[.8,1.,1.5][1 if j else 2] if q>.08 else .8;spr(v,SE['ico'][s][2],X0,Y0)
                    if q<.25:cv2.circle(v,(X0,Y0),int(14+90*q),(255,120,90),2)
        LB(v,t,a+.02,L-.05,'THE SAME GATE','IS EVERYWHERE' if t>c['every']-.3 else '')
        if t>L:LB(v,t,L,c['keeps']+.02,'IN HIS LUNGS','')
    elif t<c['panc']:
        a=c['keeps'];w=c['without'];g=ss(t,w+.15,c['glue']+.75);bad=t>w+.05;parts2._spg[0]=46*min(t,w+.15)+46*.35*(1-math.exp(-max(0,t-w-.15)/.35));gm=cl((t-c['germ']+.05)/1.45);im=airway(t,g,bad,gm)
        v,p=view(im,*keys(t,[(a,(150,250,1.75)),(a+.5,(150,268,1.30)),(w,(146,264,1.40)),(w+.3,(146,262,1.42)),(c['germ']-.1,(150,240,1.5)),(c['germ']+.4,(150,226,1.24)),(c['panc'],(150,216,1.42))]))
        chip(v,t,a,c['panc'],2 if bad else 1,'LUNGS')
        LB(v,t,a+.04,w-.05,'WET MUCUS','KEEPS MOVING',None,BLUE);LB(v,t,w,c['germ']-.05,'WITHOUT THE GATE' if t<c['glue']-.02 else 'MUCUS TURNS','' if t<c['glue']-.02 else 'TO GLUE',None,G);LB(v,t,c['germ'],c['panc']-.05,'GERMS MOVE IN',"AND DON'T LEAVE" if t>c['stay'] else '')
    elif t<c['fat']:
        a=c['panc'];pl=ss(t,c['blocks'],c['blocks']+.95);im=panc(t,pl);v,p=view(im,*keys(t,[(a,(150,232,1.13)),(c['blocks'],(150,236,1.25)),(c['fat'],(96,268,1.95))]));chip(v,t,a,c['fat'],2,'PANCREAS')
        LB(v,t,a+.02,c['blocks']-.05,'IN HIS PANCREAS','',None,G);LB(v,t,c['blocks'],c['fat']-.05,'THE GLUE BLOCKS','THE PIPES',p(*DP[50]),G)
    elif t<c['eats']:
        a=c['fat'];im=bowel(t);v,p=view(im,*keys(t,[(a,(136,190,1.50)),(c['thru'],(134,250,1.16)),(c['eats'],(134,300,1.22))]));LB(v,t,a+.02,c['thru']-.05,'THE FAT IN','HIS MILK',None,G);LB(v,t,c['thru'],c['eats']-.05,'GOES STRAIGHT','THROUGH HIM')
    elif t<c['wet']:
        a=c['eats'];im=BB.copy();su=math.sin(t*11);baby(im,'face',0 if t<c['grow'] or t>c['grow']+9 else 0,t,0,1.2*max(0,su),.004);lev=lp(1,.12,cl((t-a)/(c['grow']-a)));bottle(im,t,lev,1.2*su*.5,1.6*max(0,su))
        v,p=view(im,*keys(t,[(a,(156,268,1.18)),(c['grow'],(160,276,1.28)),(c['grow']+.01,(152,250,1.14)),(c['wet'],(152,246,1.18))]))
        LB(v,t,a+.02,c['grow']-.05,'HE EATS',('AND HE EATS' if t>c['eats2'] else ''),None,TEAL)
        if t>=c['grow']:growth(v,t-c['grow']);LB(v,t,c['grow']+.02,c['wet']-.05,"HE DOESN'T GROW",'')
    elif t<c['one']:
        a=c['wet'];im=BB.copy();i=blinkidx(t);cg=sum(math.exp(-((t-a-z)/.05)**2) for z in(.42,.74));baby(im,'wide',1 if cg>.3 else i,t,0,14-4*cg);v,p=view(im,*keys(t,[(a,(150,176,1.62)),(c['greasy']-.12,(150,190,1.52)),(c['greasy']+.12,(140,292,1.60)),(c['small']-.12,(140,296,1.52)),(c['small']+.3,(150,262,1.16)),(c['three'],(150,262,1.20)),(c['one'],(150,262,1.16))]))
        T3=[('COUGH',c['wet']+.30,(192,236),(200,60,70),0),('STOOLS',c['greasy'],(104,284),(200,140,30),1),('GROWTH',c['small'],(190,322),(60,120,210),2)]
        q=t-c['three']
        for s,t0,(x,y),col,i in T3:
            k=ss(t,t0,t0+.14)
            if k<=0:continue
            x,y=p(x,y);x=cl(x,64,206);y=min(y,330)
            an=p(150+[4,-6,4][i],[262,330,318][i]);bob=3*math.sin(t*2.6+i*2);u=ss(q,.10+.18*i,.45+.18*i);pull=ss(q,.62,1.7);X_1,Y_1=x+[10,-8,4][i]*pull,y+bob+[-20,-8,14][i]*pull;rope(v,an,(X_1-[38,46,44][i],Y_1),10)
            tag(v,X_1,Y_1,s,col,.4+.6*k+.18*math.sin(math.pi*cl((t-t0)/.22)),[-6,5,-4][i]+2*math.sin(t*2+i))
            if q>.1+.18*i:
                fl=i==1;hx_=lp(360 if not fl else -90,X_1+[30,-30,40][i],u);dochand(v,hx_,lp(Y_1+[-110,-90,120][i],Y_1+[-16,-17,19][i],u),i,fl,[78,-66,-52][i],1.0)
        LB(v,t,a+.02,c['greasy']-.05,'A WET COUGH','',None,RED);LB(v,t,c['greasy'],c['small']-.05,'GREASY STOOLS','',None,G);LB(v,t,c['small'],c['three']-.05,'SMALL AND HUNGRY','',None,BLUE);LB(v,t,c['three'],c['one']-.05,'THREE DOCTORS','THREE NAMES' if t>c['names'] else '')
    elif t<c['collect']:
        a=c['one'];q=t-a;hit=.34;s=3*math.exp(-max(0,q-hit)*7)*math.sin(t*70) if q>hit else 0;im=gate(t,0,1.,1.,s,1.);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['collect'],(150,232,1.22))]))
        for i,(s_,col,e,b,r) in enumerate((('COUGH',(200,60,70),(300,60),(196,150),-7),('STOOLS',(200,140,30),(-50,300),(72,196),6),('GROWTH',(60,120,210),(320,340),(190,262),-5))):
            u=ss(q,.04+.06*i,hit+.05*i);x,y=lp(e[0],b[0],u),lp(e[1],b[1],u);rope(v,p(150,GYO+124),(x-36 if i!=1 else x+34,y),6,(255,120,90));tag(v,x,y+1.5*math.sin(t*5+i),s_,col,1.,r)
        LB(v,t,a+.04,c['collect']-.05,'ONE BROKEN GATE','');flash(v,q-hit)
    elif t<c['sixty']:
        a=c['collect'];im=ARM.copy();collector(im,t,ss(t,a+.15,c['sixty']-.25));v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['meas'],(150,300,1.60)),(c['sixty'],(150,308,1.95))]));LB(v,t,a+.02,c['meas']-.05,'COLLECT','HIS SWEAT',None,TEAL);LB(v,t,c['meas'],c['sixty']-.05,'MEASURE','THE CHLORIDE',None,BLUE)
    elif t<c['today']:
        a=c['sixty'];val=lp(0,60,ss(t,a+.02,a+.42)) if t<a+.42 else 60+14*ss(t,a+.55,a+1.3);im=chlor(t,val);dx,dy=shake(t-a-.42,5);v,p=view(im,*[x+y for x,y in zip(keys(t,[(a,(150,300,1.13)),(a+.42,(152,262,1.24)),(c['today'],(152,258,1.36))]),(dx,dy,0))]);xa,ya=p(100,val2y(60));xb,_=p(196,0);on=val>=60
        for x in range(xa-8,xb+12,12):cv2.line(v,(x,ya),(x+6,ya),(40,6,16),6);cv2.line(v,(x,ya),(x+6,ya),(255,70,80) if on else (255,190,80),3)
        txt(v,(xb+16,ya),'60',VT(48),(255,90,90) if on else (255,200,100),'lm',(20,8,18))
        w=184;v[24:74,14:14+w]=(8,8,14);v[26:72,16:12+w]=(14,24,42);v[26:28,16:12+w]=(255,80,90) if on else (90,190,250);txt(v,(22,43),'CHLORIDE',VT(32),(190,220,236),'lm');txt(v,(8+w,62),'MMOL PER LITRE',SK_,(150,190,214),'rm');txt(v,(8+w,43),f'{int(round(min(val,60)))}'+('+' if on else ''),VT(32),(255,96,96) if on else (150,220,255),'rm')
        LB(v,t,a+.02,c['cf']-.05,'60 OR MORE','');LB(v,t,c['cf'],c['today']-.05,'CYSTIC FIBROSIS','')
        flash(v,t-a-.42)
        if on and t>a+.42 and int(t*6)%2:edge(v,RED)
    elif t<c['kiss']:
        a=c['today'];d=c['drugs'];land=d+.35;fix=ss(t,land,land+.32);k=.95*ss(t,land+.18,land+.55);im=gate(t,k,1-fix,1.,0,max(0,1-fix*2))
        for i,(ox,sd) in enumerate(((-52,-1),(52,1))):
            u=ss(t,a+.15+.12*i,land+.1*i);x=lp(150+sd*150,150+ox*(1+.18*k),u);y=lp(120+30*i,GYO+[112,132][i],u)-46*math.sin(math.pi*u);x+=2*math.sin(t*5+i)*(1-u);R=13+1.0*math.sin(t*6+i);M.blob(im,x,y,R,R*.86,hx('6a3c04 b87410 f0b428 ffe070 fff8c8 ffffff'),(50,22,6))
            for j,(ax,ay) in enumerate(((-10,7),(9,8),(2,-11))):M.blob(im,x+ax,y+ay,6.5,6.5,hx('7a2c08 c45c14 f49a34 ffd084 fff4d8'),(50,18,6))
            q=t-land-.1*i
            if 0<q<.4:cv2.circle(im,(int(x),int(y)),int(14+110*q),(255,236,150),2)
        v,p=view(im,*keys(t,[(a,(150,226,1.14)),(land,(150,224,1.32)),(c['kiss'],(150,216,1.24))]));LB(v,t,a+.02,d-.05,'TODAY','',None,G);LB(v,t,d,c['kiss']-.05,'DRUGS THAT HELP','THE GATE ITSELF' if t>c['itself']-.4 else '',None,TEAL)
    else:
        a=c['kiss'];q=ss(t,a-.05,a+.32)*(1-(1-Q0)*ss(t,DUR-.55,DUR+.02));im,f=kissv(t,q,.03,0,.45,(0,0),2,.35+.65*ss(t,a+.32,a+.5)*(1-ss(t,DUR-.6,DUR-.05)),t-a-.32,0,1.6*math.exp(-((t-a-.40)/.14)**2));v,p=view(im,*keys(t,[(a,(158,262,1.30)),(a+1.2,(160,262,1.40)),(DUR-.7,(158,264,1.36)),(DUR,(150,272,1.14))]));LB(v,t,a+.02,c['had']-.05,'ONE KISS','',None,TEAL);LB(v,t,c['had'],DUR-.12,'SHE HAD DONE','THE FIRST TEST',None,TEAL)
    return cuts(v,t,C,['look','takes','uses','him','so','same','keeps','panc','fat','eats','grow','wet','one','collect','sixty','today','kiss'])
if __name__=='__main__':main('saltykiss',frame,DUR,sys.argv)
