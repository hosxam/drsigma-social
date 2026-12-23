"""New skin takes about a month. His takes four days: psoriasis as two towers of cells. Light terrazzo world."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/fourdayskin']
from scen import *
C,DUR=cues('fourdayskin',dict(month=('about once',0,-.02),he=('he gets',0,-.05),why=('so why',0,-.05),start=('start at',0,-.08),born=('skin cells',0,-.02),climb=('they climb',0,-.04),flat=('on the way',0,-.05),top=('at the',1,-.05),let=('they let',0,-.03),never=('you never',0,-.08),him=('but in him',0,-.08),imm=('the immune',0,-.03),shout=('shouting',0,-.05),f1=('faster',0,-.03),f2=('faster',1,-.03),race=('so the',0,-.08),arrive=('they arrive',0,-.04),fin=('and they',0,-.06),dont=('they dont',0,-.08),pile=('so they',0,-.05),thick=('thick',0,-.08),red=('on a',0,-.03),edge=('with a',0,-.03),elb=('elbows',0,-.27),it=('it isnt',0,.36),catch=('you cant',0,-.08),name=('its called',0,-.08),calm=('calm the',0,-.08),elbow=('on the elbow',0,-.08),few=('for a',0,-.04),vit=('with vitamin',0,-.05),face=('on the face',0,-.08),fold=('and in',0,-.04),thin=('the skin',0,-.08),weak=('a weaker',0,-.08),nlong=('and not',0,-.02),tabs=('but not',0,-.08),worse=('they can',0,-.08),end=('a month',1,-.08),good=('good skin',0,-.05)),tail=1.0)
c=C;KN=27.38;SC_=27.96;LOOP=round(DUR-.45,3)
def L_(v,t,a,b,s1,s2='',ptr=None,acc=TEAL,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
O7=COLS[7][1]+(.5)              # column 7 is odd: half a row out of step
def ph_of(m,K=60):return m-O7+.35+K          # rows climbed so that the followed cell stands at row m
def mH(t):return float(np.interp(t,[c['start'],c['born']+.1,c['climb'],c['flat'],c['top'],c['let']+.12,c['never']],[-1.6,-.6,.9,7.6,13.6,24.2,27.]))
def mP(t):return float(np.interp(t,[c['race'],c['race']+.12,c['arrive'],c['arrive']+.75,c['fin']],[-.8,.2,7.2,12.7,13.0]))
HU=hud;hud=lambda v,t,d,col:HU(v,t,f'DAY {d}',col)
def streak(v,t,k):
    r=np.random.default_rng(int(t*30))
    for i in range(int(16*k)):x=int(r.integers(0,VW));y=int(r.integers(0,VH));L=int(r.integers(30,90));v[max(0,y):y+L,x:x+1+i%2]=np.clip(v[max(0,y):y+L,x:x+1+i%2].astype(int)+70,0,255).astype(np.uint8)
def split(t,cm):
    p1=(t-c['end'])*.9;a,_=tower('H',40+p1,t);b,_=tower('P',40+(t-c['end'])*lp(9.,.9,cm) if cm==0 else 40+(c['good']-c['end'])*9+(t-c['good'])*3.,t,None,1-cm,1-cm,0,cm);z=1.12
    v1,_=view(a,150,262,z);v2,_=view(b,150,262,z);v=np.concatenate([v1[:,67:202],v2[:,67:202]],1);v[:,133:137]=OL;v[:,134:136]=(246,241,226);return v
def frame(t):
    t=float(t)
    if t<c['start'] or t>=LOOP:
        if t>=LOOP:u=t-DUR;im=arms(u,0);v,p=view(im,150,262,1.12)
        else:
            k=float(np.interp(t,[0,.12,1.3],[0,1,9]));im=arms(t,k);w=c['why'];v,p=view(im,*keys(t,[(0,(150,262,1.12)),(c['he'],(150,262,1.15)),(w,(152,258,1.18)),(w+.5,(222,206,1.95)),(c['start']-.2,(226,206,2.1)),(c['start'],(236,206,3.2))]))
            if t<w+.12:
                q=t-c['month']+.05;cal(v,32,40,'YOU','MONTH' if q>.0 else 'DAY 1',(24,140,126),t-.10,0,82)
                n=int(np.interp(t,[.15,.45,.75,1.05],[1,2,3,4]));pg=((t-.15)/.30)%1 if .15<t<1.05 else 0;cal(v,156,40,'HIM',f'DAY {n}' if t<c['he'] else '4 DAYS',(224,60,70),t-.02,pg,84)
                if c['he']<t<c['he']+.5:cv2.rectangle(v,(152,33),(243,97),(255,214,90) if int(t*16)%2 else (224,60,70),2)
            L_(v,t,.08,'he','NEW SKIN','ONCE A MONTH');L_(v,t,'he','why','HE GETS IT','IN FOUR DAYS',None,RED);L_(v,t,'why','start','SO WHY DOES IT','LOOK WORSE?',None,RED)
    elif t<c['never']:
        m=mH(t);im,g=tower('H',ph_of(m),t,(7,-60));a=c['start']
        if g is None:
            q=max(0,t-c['let']-.12);gx,gy=136+q*44,94-q*52
            if m>10:stamp(im,S['GH'][-1][0],gx,gy);cv2.circle(im,(int(gx),int(gy)),20,(120,70,10),1);g=(gx,gy)
            else:g=(136,404)
        z=float(np.interp(t,[a,a+.5,c['climb'],c['climb']+.6,c['flat'],c['top'],c['let'],c['never']],[1.12,1.7,2.1,1.75,1.75,2.1,1.7,1.35]));v,p=view(im,lp(150,g[0]+8,.8),g[1]+(16 if t<c['climb'] else 26),z)
        if t>c['climb']-.2:hud(v,t,int(np.clip(round(28*m/24),1,28)),(46,200,140))
        elif t>a+.1:tag(v,20,34,'YOUR SKIN',t-a-.1)
        L_(v,t,'start','born','START AT','THE BOTTOM');L_(v,t,'born','climb','SKIN CELLS','ARE BORN HERE',p(*g[:2]) if t>c['born']+.2 else None,SUNF);L_(v,t,'climb','flat','THEY CLIMB','FOR ABOUT 4 WEEKS',None,SUNF);L_(v,t,'flat','top','THEY FLATTEN','AND HARDEN',None,SUNF);L_(v,t,'top','never','AT THE TOP','THEY LET GO',None,SUNF)
    elif t<c['him']:
        im=close(t,0,'you');r=np.random.default_rng(2)
        for i in range(14):q=((t-c['never'])*.55+i*.13)%1;x=120+r.uniform(0,110)+30*q+8*math.sin(t*2+i);y=250-r.uniform(0,60)-150*q;im[int(y):int(y)+2,int(x):int(x)+3]=(255,250,236);im[int(y)+2,int(x):int(x)+3]=(190,150,130)
        v,p=view(im,*keys(t,[(c['never'],(160,226,1.3)),(c['him'],(160,220,1.2))]));L_(v,t,'never','him','YOU NEVER','NOTICE')
    elif t<c['race']:
        a=c['him'];sh=ss(t,c['shout']-.05,c['shout']+.1);sp=float(np.interp(t,[a,c['shout'],c['f1'],c['f2'],c['race']],[0,2.,3.6,6.6,11.]));im,g=tower('P',30+sp,t,None,.12,sh*(.75+.25*(t>c['f1'])),0,0,1,ss(t,c['imm']-.35,c['imm']+.9))
        dx,dy=0,0
        for k in('shout','f1','f2'):x_,y_=shake(t-c[k],4);dx+=x_;dy+=y_
        z=keys(t,[(a,(150,300,1.14)),(c['imm']+.3,(140,430,1.62)),(c['shout'],(128,440,1.75)),(c['f1'],(128,446,1.95)),(c['f2'],(150,440,1.75)),(c['race'],(150,430,1.6))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        if t>c['shout']:edge(v,(235,70,60))
        L_(v,t,a,'imm','HIS SKIN','',None,RED,40);L_(v,t,'imm','shout','IMMUNE SYSTEM','AT THE BOTTOM',p(100,462) if t>c['imm']+.75 else None,(42,174,180),40);L_(v,t,'shout','f1','SHOUTING','',None,RED,40);L_(v,t,'f1','f2','FASTER.','',None,RED,40);L_(v,t,'f2','race','FASTER.','FASTER.',None,RED,40)
    elif t<c['fin']:
        m=mP(t);im,g=tower('P',ph_of(m),t,(7,-60),.10,1.);g=g or (136,150);v,p=view(im,lp(150,g[0],.8),g[1]+20,float(np.interp(t,[c['race'],c['race']+.2,c['arrive'],c['fin']],[1.6,1.75,1.75,2.0])));mv=1-ss(t,c['arrive']+.4,c['arrive']+.8);streak(v,t,mv);hud(v,t,int(np.clip(1+int(3.2*m/12.7),1,4)),(255,74,88));L_(v,t,'race','arrive','THE CELLS','RACE UP',None,RED);L_(v,t,'arrive','fin','THEY ARRIVE','IN DAYS',None,RED)
    elif t<c['dont']:
        q=t-c['fin'];im=two(t,q);v,p=view(im,*keys(t,[(c['fin'],(150,240,1.12)),(c['dont'],(150,262,1.22))]));tag(v,20,34,'FINISHED',q-.02);tag(v,20,214,'HIS',q-.25,RED);L_(v,t,'fin','dont',"HIS AREN'T",'FINISHED',None,RED)
    elif t<c['thick']:
        pl=lp(.10,1,ss(t,c['pile']-.1,c['thick']-.05));im,g=tower('P',43+(t-c['dont'])*7,t,None,pl,.6);dx=1.2*math.sin(t*50)*(1-ss(t,c['pile'],c['pile']+.2));v,p=view(im,*[a+b for a,b in zip(keys(t,[(c['dont'],(150,176,2.0)),(c['pile'],(150,170,1.8)),(c['thick'],(150,150,1.5))]),(dx,0,0))]);hud(v,t,4,(255,74,88));L_(v,t,'dont','pile',"THEY DON'T",'LET GO',None,RED);L_(v,t,'pile','thick','SO THEY','PILE UP',None,RED)
    elif t<c['elb']-.0:
        a=c['thick'];k=float(np.interp(t,[a,a+.6],[4,9]));im=close(t,k)
        u=ss(t,c['edge'],c['edge']+.85)
        if u>0:edgetrace(im,u,t)
        if t<c['red']:
            r=np.random.default_rng(int(t*7))
            for i in range(3):x,y=int(r.uniform(130,205)),int(r.uniform(190,275));cv2.line(im,(x-4,y),(x+4,y),(255,255,255),1);cv2.line(im,(x,y-4),(x,y+4),(255,255,255),1)
        v,p=view(im,*keys(t,[(a,(166,250,1.7)),(c['red'],(166,256,1.5)),(c['edge'],(160,256,1.42)),(c['elb'],(156,262,1.26))]));L_(v,t,a,'red','THICK SILVER','SCALE',p(172,240) if t<c['red']-.2 else None,(120,120,150));L_(v,t,'red','edge','ON A RED','PATCH',None,RED);L_(v,t,'edge','elb','WITH A','SHARP EDGE',None,RED)
    elif t<c['it']:
        a=c['elb'];z=keys(t,[(a,(250,268,.90)),(KN-.12,(250,276,.93)),(KN+.16,(236,560,1.08)),(SC_-.12,(236,556,1.08)),(SC_+.18,(242,130,1.08)),(c['it'],(242,170,1.0))]);v,p=bodyv(t,*z,dict(e=t-a-.05,k=t-KN,s=t-SC_));L_(v,t,a,KN,'ELBOWS','',None,RED);L_(v,t,KN,SC_,'KNEES','',None,RED,300);L_(v,t,SC_,'it','SCALP','',None,RED)
    elif t<c['catch']:
        im=micro_(t);v,p=view(im,150,262-4*(t-c['it']),1.12);b=card(v,t-c['it'],'IS IT','A FUNGUS?',34);cross(v,t-c['it']-.34,*b);L_(v,t,'it','catch',"IT ISN'T",'A FUNGUS',None,TEAL)
    elif t<c['name']:
        a=c['catch'];b=ss(t,a+.05,a+.38)-.12*max(0,math.sin(cl((t-a-.38)/.25)*math.pi));im=arms(t,9,b);x=t-a-.38
        if 0<x<.25:
            for i in range(8):an=i*math.pi/4;cv2.line(im,(int(150+math.cos(an)*(8+60*x)),int(320+math.sin(an)*(8+60*x))),(int(150+math.cos(an)*(16+90*x)),int(320+math.sin(an)*(16+90*x))),(255,214,90),2)
        v,p=view(im,*keys(t,[(a,(150,262,1.15)),(c['name'],(150,270,1.32))]));q=p(150,188);tick(v,q[0],q[1],t-a-.62,1.4);L_(v,t,'catch','name',"YOU CAN'T",'CATCH IT')
    elif t<c['calm']:
        im,p0=man(t,BUST,-30,smile=.75*ss(t,c['name']+.1,c['name']+.6),open=(blink(t),)*2,brow=(.15,.15));v,p=view(im,*keys(t,[(c['name'],(150,220,1.2)),(c['calm'],(150,196,1.36))]));L_(v,t,'name','calm',"IT'S CALLED",'PSORIASIS')
    elif t<c['elbow']:
        a=c['calm'];s=1-.75*ss(t,a+.2,c['elbow']-.1);im,g=tower('P',50+(t-a)*4,t,None,1.,s,0,0);v,p=view(im,*keys(t,[(a,(150,440,1.8)),(c['elbow'],(150,420,1.45))]));L_(v,t,'calm','elbow','CALM','THE SHOUTING',None,TEAL,40)
    elif t<c['face']:
        a=c['elbow'];k=float(np.interp(t,[a,c['few'],c['vit'],c['face']],[9,9,5.6,4.4]));im=close(t,k);u=cl((t-a-.45)/.9);fd=ss(t,c['few']-.05,c['few']+.45);tip=cream(im,u,t,fd)
        if t<c['few']+.3:
            x,y=(tip if tip else (PC_[0]-46,PC_[1]-4));o=(1-ss(t,a,a+.32))*260+ss(t,c['few'],c['few']+.28)*280;prop(im,'strong',x,y-118-o,1.)
        if t>c['vit']-.05:
            u2=cl((t-c['vit']-.22)/.45);tip=cream(im,u2,t,0.,PC_,.72);x,y=(tip if tip else (PC_[0]-33,PC_[1]-3));prop(im,'vitd',x,y-118-(1-ss(t,c['vit']-.05,c['vit']+.2))*260,1.)
        v,p=view(im,*keys(t,[(a,(160,244,1.12)),(c['few'],(160,246,1.2)),(c['face'],(160,240,1.12))]))
        if c['few']<=t<c['vit']+.05:w=(t-c['few']-.05)/(c['vit']-c['few'])*4;cal(v,96,60,'WEEK',str(int(np.clip(w,0,3))+1),(24,140,126),t-c['few'],w%1 if w<3 else 0,78)
        L_(v,t,a,'few','ON THE ELBOW:','STRONG STEROID',None,RED);L_(v,t,'few','vit','FOR A','FEW WEEKS');L_(v,t,'vit','face','WITH','VITAMIN D',None,SUNF)
    elif t<c['tabs']:
        a=c['face']
        if t<c['fold']:im,q=man(t,HEAD,-24,open=(blink(t),)*2,smile=.3);x,y=q(46,772);ring(im,x,y,26,t);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['fold'],(160,240,1.25))]));L_(v,t,a,'fold','ON THE FACE','')
        elif t<c['thin']:
            im=TER.copy();light(im,t);past(im,AR['fold'],AR['foldm'],0,int(1.4*math.sin(t*1.6)),(12,14));ring(im,146,226,30,t);v,p=view(im,*keys(t,[(c['fold'],(140,240,1.35)),(c['thin'],(142,236,1.5))]));L_(v,t,'fold','thin','AND IN','THE FOLDS')
        elif t<c['weak']:
            im,_=tower('H',70+(t-c['thin'])*.8,t);sy=np.where(Y_<255,np.maximum(Y_-157,0),np.where(Y_<332,Y_-157,Y_)).astype(np.float32);b=cv2.remap(im,X_.astype(np.float32),sy,0);v1,_=view(im,150,262,1.12);v2,_=view(b,150,262,1.12);v=np.concatenate([v1[:,60:195],v2[:,60:195]],1);v[:,133:137]=OL;v[:,134:136]=(246,241,226);q=t-c['thin']
            for x,y0,s in((14,72,ss(q,.05,.3)),(148,249,ss(q,.2,.45))):
                e=int(lp(y0,432 if 0 else 356,s));cv2.line(v,(x,y0),(x,e),OL,5);cv2.line(v,(x,y0),(x,e),(255,226,96),2)
                for yy in(y0,e):cv2.line(v,(x-5,yy),(x+5,yy),OL,5);cv2.line(v,(x-5,yy),(x+5,yy),(255,226,96),2)
            tag(v,26,34,'ELBOW',q);tag(v,164,34,'FACE',q-.1,SUNF);L_(v,t,'thin','weak','HERE THE SKIN','IS THIN',None,SUNF)
        else:
            im,q=man(t,HEAD,-34,open=(blink(t),)*2,smile=.35);x,y=q(46,772);s=ss(t,c['weak'],c['weak']+.28);e=ss(t,c['nlong']+.15,c['nlong']+.5);u=cl((t-c['weak']-.3)/.3)
            if u>0:
                f=ss(t,c['nlong'],c['nlong']+.4);R=9*u;
                if f<1:cv2.ellipse(im,(int(x),int(y)),(int(R+2),int(R*.75+2)),0,0,360,(120,80,90),-1);cv2.ellipse(im,(int(x),int(y)),(int(R),int(R*.75)),0,0,360,(240,242,248),-1);cv2.ellipse(im,(int(x-2),int(y-2)),(int(R*.5),int(R*.3)),0,0,360,(255,255,255),-1)
            prop(im,'weak',x+4,y-94-(1-s)*220-e*240,1.);v,p=view(im,*keys(t,[(c['weak'],(152,236,1.12)),(c['tabs'],(156,236,1.18))]));L_(v,t,'weak','nlong','A WEAKER ONE','',None,TEAL);L_(v,t,'nlong','tabs','A WEAKER ONE','NOT FOR LONG',None,TEAL)
    elif t<c['worse']:
        a=c['tabs'];s=ss(t,a,a+.26);o=ss(t,c['worse']-.24,c['worse']);im=DRK.copy();light(im,t);x=lp(420,150,s)+330*o
        for i in range(9):
            q=cl((t-a-.22-i*.03)/.3);r=np.random.default_rng(i+3);tx,ty=150+(r.uniform(-112,112))*q,250+(60+r.uniform(0,66))*q
            if q>0:prop(im,PR['tab'][int(i+q*6+o*8)%8],tx+300*o,ty,1.)
        prop(im,'bottle',x,205,1.25,8*(1-s)+2*math.sin(t*3));v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['worse'],(150,256,1.18))]));cross(v,t-a-.55,int(p(66,0)[0]+400*o*0),int(p(0,96)[1]),int(168*1.15),int(200*1.15));L_(v,t,'tabs','worse','BUT NOT','STEROID TABLETS',None,RED)
    elif t<c['end']:
        a=c['worse'];w=ss(t,a+.3,a+1.0);im,g=tower('P',60+(t-a)*12,t,None,1.,1.,w,0);dx,dy=shake(t-a-.55,5);v,p=view(im,*[q+e for q,e in zip(keys(t,[(a,(150,420,1.5)),(a+.6,(150,400,1.3)),(c['end'],(150,262,1.12))]),(dx+w*1.5*math.sin(t*44),dy,0))]);k=(np.tile(B8+.5,(VH//8+1,VW//8+1))[:VH,:VW]<.26*w);v[k]=np.clip(v[k]*.5+np.array([255,40,30])*.5,0,255).astype(np.uint8);edge(v,(235,50,50));L_(v,t,'worse','end','THEY CAN SET OFF','A WORSE FLARE',None,RED,40)
    else:
        cm=ss(t,c['good']+.05,c['good']+.75);v=split(t,cm);q=t-c['end'];d=int(round(lp(4,28,cm)));tag(v,20,34,'28 DAYS',q);tag(v,154,34,f'{d} DAYS',q-.05,RED if cm<.6 else TEAL);L_(v,t,'end','good','A MONTH','DONE IN 4 DAYS',None,RED);L_(v,t,'good',LOOP,'GOOD SKIN','TAKES ITS TIME')
    return cuts(v,t,C,['start','never','him','race','fin','dont','thick','elb','it','catch','name','calm','elbow','face','fold','thin','weak','tabs','worse','end',LOOP])
if __name__=='__main__':main('fourdayskin',frame,DUR,sys.argv)
