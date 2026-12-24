import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/thincoat']
from scen import *
C,DUR=cues('thincoat',dict(how=('so how',0,-.06),puz=('start with',0,-.10),acid=('stomach acid',0,-.08),strong=('is strong',0,0),why=('so why',0,-.08),coat=('it wears',0,-.10),slime=('a layer',0,-.04),ant=('with a natural',0,-.02),order=('and that coat',0,-.06),they=('they come',0,-.06),pg=('called',0,-.04),knee=('in her sore',0,-.10),same=('the same family',0,0),brings=('brings',0,-.05),pain=('and the pain',0,0),pill=('so the pill',0,-.10),shuts=('shuts',0,0),mk=('that makes',0,0),feels=('her knee feels',0,-.08),but=('but the pill',0,-.08),frm=('from a',0,0),here=('so here',0,-.04),stop=('stop',0,0),thin=('the coat wears',0,-.04),sacid=('and the same acid',0,-.06),touch=('touches',0,-.05),every=('everyone',0,-.10),stress=('stress',0,0),look=('look in',0,-.10),ibu=('ibuprofen',0,-.06),nap=('naproxen',0,-.06),even=('even',0,-.02),asp=('aspirin',0,-.02),stp=('stop the painkiller',0,-.10),ifc=('if you',0,0),heart=('aspirin for',0,-.10),ask=('ask first',0,-.04),turn=('turn the',0,-.10),so=('so the wall',0,-.02),test=('and test',0,-.10),germ=('a germ',0,-.10),ruins=('ruins',0,0),one=('one pill',0,-.10),two=('two',0,-.03),she=('she only',0,-.10),kn2=('the knee',0,0)),tail=1.0)
BLUC,GRNC=(150,206,244),(150,220,60);LOOP=DUR-.42
CUT=['puz','coat','they','knee','pill','feels','but','here','every','look','stp','heart','turn','test','germ','one','she',LOOP]
def close(t,q):
    """she brings the tablet to her mouth"""
    k=ss(q,-.30,.34);im,(mx,my)=bigface(t,'F',.7,.2,(0,-.10 if q>.3 else -.2),mo=ss(q,-.1,.25)*(1-ss(q,.9,1.1)));x=lp(mx-62,mx-14,k);y=lp(my+64,my+12,k)+1.5*math.sin(t*5);pinch(im,'E',x,y,.40,0,1.0,.5);return im,(x,y)
def frame(t):
    L=[];v=None;c=C
    if t<c['how']-.18 or t>=LOOP:
        q=t if t<LOOP else (t-DUR);im,(x,y)=close(t if t<LOOP else q,q);z=1.10+.05*ss(max(q,0),0,1.2);v,p=view(im,150,268,z);src=p(x,y)
        if q>.28:
            k=cl((q-.28)/.20);tag(v,lp(src[0],26,k),lp(src[1],300,k),'KNEE',CKN,k,8+4*math.sin(t*5),0,src);k=cl((q-.40)/.20);tag(v,lp(src[0],140,k),lp(src[1],330,k),'STOMACH',CST,k,-6+4*math.sin(t*4+1),0,src)
        if t<LOOP:LB(v,t,.02,c['how']-.2,'THE PILL WAS','FOR HER KNEE',None,CKN)
    elif t<c['puz']:
        q=t-c['how']+.18;im=yard(t,'belly_m',.7,.9,(0,-.3));d=YD['belly_m'];v,p=view(im,*keys(t,[(c['how']-.2,(140,300,1.12)),(c['how']+.6,(140,300,1.14)),(c['puz'],(142,316,1.24))]));k=p(*d['kn']);s=p(d['st'][0]+4,d['st'][1]-18);pulse(v,*s,t,(255,92,70),8,34)
        w=ss(q,0,.2);tag(v,lp(k[0],k[0]+8,w),k[1]-4-26*w,'KNEE',CKN,max(.2,w),6+3*math.sin(t*3),0,(k[0],k[1]+10));tag(v,s[0]+34,s[1]-52,'STOMACH' if s[0]<120 else 'STOMACH',CST,max(.2,w),-5+3*math.sin(t*3+1),0,s) if s[0]+34+128<272 else tag(v,140,s[1]-62,'STOMACH',CST,max(.2,w),-5+3*math.sin(t*3+1),0,s)
        LB(v,t,c['how']+.02,c['puz']-.05,'WHY A SORE IN','HER STOMACH?',None,CST)
    elif t<c['coat']:
        mt=None if t<c['acid']-.25 else cl((t-c['acid']+.25)/2.1);im=stomach(t,mt if t<c['why'] else None)
        if t>c['why']:rimglow(im,t,ss(t,c['why'],c['why']+.3))
        v,p=view(im,*keys(t,[(c['puz'],(150,190,1.12)),(c['acid'],(160,200,1.2)),(c['why']-.1,(176,216,1.5)),(c['why']+.5,(158,200,1.16)),(c['coat']-.35,(160,206,1.18)),(c['coat'],(236,262,2.6))]))
        LB(v,t,c['puz']+.08,c['acid']-.10,"HERE'S A PUZZLE",'',None,GOLD);LB(v,t,c['acid'],c['why']-.08,'STOMACH ACID','DIGESTS MEAT',None,GRN);LB(v,t,c['why'],c['coat']-.12,"WHY DOESN'T IT",'DIGEST ITSELF?',None,CST)
    elif t<c['they']:
        im=wall(t,104,0,1.);v,p=view(im,*keys(t,[(c['coat'],(150,190,1.35)),(c['slime'],(150,214,1.14)),(c['ant'],(130,220,1.5)),(c['ant']+1.2,(170,224,1.6)),(c['order'],(160,236,1.16)),(c['they'],(150,262,1.12))]))
        LB(v,t,c['coat']+.02,c['slime']-.06,'IT WEARS A COAT','',None,BLU,340);LB(v,t,c['slime'],c['ant']-.05,'A LAYER','OF SLIME',p(150,196),BLU);LB(v,t,c['ant'],c['order']-.05,'WITH ANTACID','MIXED IN',None,BLU);LB(v,t,c['order'],c['they']-.05,'THE COAT NEEDS','ORDERS',None,GOLD)
        gauge(v,t,c['order']-.1,'COAT',1.,BLUC,28)
    elif t<c['knee']:
        if t<c['pg']:
            im,_=mroom(t,'st',1.2,150,236);v,p=view(im,*keys(t,[(c['they'],(150,236,1.22)),(c['pg'],(150,250,1.10))]));LB(v,t,c['they']+.02,c['pg']-.05,'THEY COME FROM','MESSENGERS',None,GOLD)
        else:
            im=wall(t,104,0,.8,mach=ss(t,c['pg'],c['pg']+.2),on=1);v,p=view(im,*keys(t,[(c['pg'],(150,320,1.5)),(c['pg']+.7,(150,270,1.12)),(c['knee'],(150,250,1.10))]));LB(v,t,c['pg']+.02,c['knee']-.05,'PROSTAGLANDINS','',None,GOLD,392);gauge(v,t,c['pg']-1,'COAT',1.,BLUC,28)
    elif t<c['pill']:
        sw=ss(t,c['same'],c['brings']+.5);im=knee(t,0,sw,ss(t,c['knee']+.2,c['same']+.3));v,p=view(im,*keys(t,[(c['knee'],(140,230,1.35)),(c['same'],(150,262,1.10)),(c['brings'],(150,262,1.10)),(c['pill'],(140,230,1.28))]))
        tag(v,18,66,'KNEE',CKN,ss(t,c['knee']+.05,c['knee']+.25),4+2*math.sin(t*3));LB(v,t,c['same'],c['brings']-.05,'SAME FAMILY OF','MESSENGERS',None,GOLD);LB(v,t,c['brings'],c['pill']-.05,'SWELLING','AND PAIN',None,CKN)
    elif t<c['feels']:
        ts=c['shuts']+.10;pl=cl((t-c['pill']-.05)/(ts-c['pill']-.05));on=1. if t<ts else 0.;im,(px,py)=mroom(t,'kn',1.25,150,240,on,pl,1.,1.,ts);q=t-ts;sx,sy=shake(q,5)
        if 0<=q<.6:
            for j in range(12):a=j/12*6.283;r=20+70*ss(q,0,.6);cv2.circle(im,(int(px+r*math.cos(a)),int(py+r*math.sin(a)*.8)),int(5*(1-q/.6))+1,(240,226,220),-1)
        v,p=view(im,*[a+b for a,b in zip(keys(t,[(c['pill'],(150,236,1.12)),(ts,(146,240,1.2)),(c['feels'],(146,240,1.32))]),(sx,sy,0))]);tag(v,18,66,'KNEE',CKN,1.,4+2*math.sin(t*3));LB(v,t,c['pill']+.02,c['mk']-.05,'THE PILL','STOPS THE MACHINE',None,BLU);LB(v,t,c['mk'],c['feels']-.05,'NO MORE','MESSENGERS',None,BLU)
    elif t<c['but']:
        k=ss(t,c['feels']+.05,c['but']-.25);im=knee(t,min(5,int(k*5.99)),1-ss(t,c['feels'],c['feels']+.55),0,0,1.,1.);v,p=view(im,*keys(t,[(c['feels'],(140,230,1.28)),(c['but'],(150,256,1.12))]));tag(v,18,66,'KNEE',CKN,1.,4+2*math.sin(t*3));LB(v,t,c['feels']+.04,c['but']-.05,'HER KNEE','FEELS BETTER',None,GRN)
        q=ss(t,c['feels']+.5,c['feels']+.7)
        if q>0:P=[np.array([(168,72),(180,86),(int(lp(180,206,q)),int(lp(86,52,q)))],np.int32)];cv2.polylines(v,P,False,INK,10);cv2.polylines(v,P,False,(80,220,140),6)
    elif t<c['here']:
        u=t-c['but'];pl=cl((u-.10)/.55);on=1. if pl<1 else 0.;im,_=mroom(t,'kn',.98,150,150,0.,1.,0,1.,0);b,_=mroom(t,'st',.98,150,370,on,0.,1.,1.,c['but']+.65);im[262:]=b[262:];im[259:263]=INK;im[260:262]=(250,244,226)
        px,py=[(a-w/2)*.98 for a,w in zip(PR['mpt']['port'],(170,150))];g=pl*pl;x=150+px;y=lp(150+py,370+py,g)
        if u>.10:prop(im,'tab',x+34*math.sin(math.pi*g),y,.45*(1+.5*math.sin(math.pi*g)),0,0)
        v,p=view(im,150,260,1.10);tag(v,14,46,'KNEE',CKN,1.,3+2*math.sin(t*3));tag(v,14,278,'STOMACH',CST,1.,-3+2*math.sin(t*3+1));LB(v,t,c['but']+.36,c['here']-.03,"CAN'T TELL WHICH",'',None,BLU,208)
    elif t<c['every']:
        th=lp(104,10,ss(t,c['stop']-.05,c['touch']-.2));q=ss(t,c['touch']+.05,c['every']-.15)*.72;m=1-ss(t,c['sacid']-.1,c['sacid']+.2);im=wall(t,th,q,1.,mach=m,on=0,cou=0,plug=1.)
        sp=t-c['here']
        for j in range(8):
            a=RR[j,2]
            if sp<.7:w=j%2;mx,my=MPOS[w];courier(im,mx+(a-.5)*90,my-70-70*RR[j,3],t*.2,.8,a<.5,1-sp/.7,j)
        v,p=view(im,*keys(t,[(c['here'],(150,300,1.18)),(c['stop'],(150,280,1.12)),(c['sacid'],(150,240,1.12)),(c['touch']-.1,(152,236,1.35)),(c['every'],(152,268,1.62))]))
        gauge(v,t,0,'COAT',th/104*.96+.02,BLUC if th>45 else (255,120,90),28);gauge(v,t,c['here']+.1,'ACID',.75,GRNC,64)
        LB(v,t,c['here']+.04,c['thin']-.05,'HERE, THE','ORDERS STOP',None,CST);LB(v,t,c['thin'],c['sacid']-.05,'THE COAT','WEARS THIN',None,BLU);LB(v,t,c['sacid'],c['touch']-.04,'SAME ACID','AS YESTERDAY',None,GRN);LB(v,t,c['touch'],c['every']-.05,'ON BARE WALL','',None,RED)
    elif t<c['look']:
        im,_=bigface(t,'T',.7,1.,(.1 if t<c['stress'] else -.2,-.1),dy=-30);v,p=view(im,150,240,1.10+.06*ss(t,c['every'],c['look']));b=card(v,t-c['every']-.12,"IT'S JUST",'STRESS',316);cross(v,t-c['stress']-.10,*b)
    elif t<c['stp']:
        ks=[ss(t,c[k]-.12,c[k]+.16) for k in('ibu','nap','asp')];ks[2]=ss(t,c['even']-.05,c['even']+.25);op=ss(t,c['look']+.1,c['look']+.5);jg=max(math.exp(-6*abs(t-c[k])) for k in('ibu','nap','even'));im=handbag(t,ks,jig=jg);v,p=view(im,*keys(t,[(c['look'],(150,320,1.32)),(c['ibu']-.1,(150,300,1.12)),(c['ibu']+.2,(150,262,1.0)),(c['stp'],(150,262,1.0))]))
        LB(v,t,c['look']+.02,c['ibu']-.06,'LOOK IN','HER HANDBAG',None,GOLD,40);LB(v,t,c['even']-.02,c['stp']-.05,'EVEN ASPIRIN','',None,RED,392)
    elif t<c['heart']:
        q=t-c['stp'];im=boxes(t,[('ibu',150,lp(120,150,ss(q,0,.25)),1.1,-4),('nap',152,lp(330,286,ss(q,0,.25)),1.1,4)]);v,p=view(im,150,240,1.10)
        for n,y0 in enumerate((150,286)):x,y=p(150,y0);cross(v,q-.28-.12*n,x-78,y-40,156,80)
        LB(v,t,c['stp']+.02,c['heart']-.05,'STOP IT','IF YOU CAN',None,RED)
    elif t<c['turn']:
        im=np.zeros((H,W,3),np.uint8);im[:]=CH[:H,:W] if CH.shape[0]>=H else 0;heart(im,t,'beat');q=t-c['heart'];prop(im,'asp',160,lp(620,388,ss(q,.0,.28)),1.0,-3+1.5*math.sin(t*3),sh=.6);v,p=view(im,150,250,1.10+.04*ss(t,c['heart'],c['turn']))
        LB(v,t,c['heart']+.04,c['ask']-.04,'ASPIRIN FOR','THE HEART?',None,RED,34);LB(v,t,c['ask'],c['turn']-.05,'ASK FIRST','',None,GOLD,34)
    elif t<c['test']:
        a=1-ss(t,c['turn']+.15,c['so']);h=ss(t,c['so']-.1,c['test']-.1);im=wall(t,lp(10,80,h),max(0,.72*(1-h)),lp(.25,1.,a),mach=None,acid=a);v,p=view(im,*keys(t,[(c['turn'],(152,250,1.45)),(c['so'],(152,250,1.25)),(c['test'],(150,240,1.12))]));gauge(v,t,0,'ACID',lp(.16,.75,a),GRNC,64);gauge(v,t,0,'COAT',lp(.1,.78,h),BLUC if h>.4 else (255,120,90),28)
        LB(v,t,c['turn']+.02,c['so']-.05,'TURN THE','ACID DOWN',None,GRN);LB(v,t,c['so'],c['test']-.05,'SO THE WALL','CAN HEAL',None,CST)
    elif t<c['germ']:
        im=breath(t,ss(t,c['test']+.05,c['germ']-.2));v,p=view(im,150,250,1.10+.05*ss(t,c['test'],c['germ']));x,y=p(150,314);txt(v,(x,y),'BREATH',VT(32),INK,'mm') if t>c['test']+.6 else txt(v,(x,y),'BREATH',SK,INK,'mm');LB(v,t,c['test']+.02,c['germ']-.05,'TEST FOR','H. PYLORI',None,(150,60,190))
    elif t<c['one']:
        k=ss(t,c['ruins']-.2,c['one']);im=wall(t,lp(96,34,k),0,.6,germ=1.);v,p=view(im,*keys(t,[(c['germ'],(150,230,1.6)),(c['ruins'],(150,232,1.3)),(c['one'],(150,240,1.14))]));gauge(v,t,c['germ'],'COAT',lp(.92,.32,k),BLUC if k<.6 else (255,120,90),28);LB(v,t,c['germ']+.02,c['ruins']-.06,'THIS GERM','',None,(150,60,190));LB(v,t,c['ruins']-.02,c['one']-.05,'RUINS THE','SAME COAT',None,(150,60,190))
    elif t<c['she']:
        q=t-c['one'];im=BLM.copy();petals(im,t,8);y=lp(300,232,ss(q,-.05,.3))+1.5*math.sin(t*3);pinch(im,'D',152,y,.62,0,1.12,.5);v,p=view(im,150,250,1.10+.04*ss(t,c['one'],c['she']));s=p(152,y)
        k=ss(t,c['two']-.05,c['two']+.15);tag(v,lp(s[0],30,k),lp(s[1],110,k),'KNEE',CKN,k,8+3*math.sin(t*4),0,s) if k>0 else None;k=ss(t,c['two']+.10,c['two']+.30);tag(v,lp(s[0],136,k),lp(s[1],76,k),'STOMACH',CST,k,-6+3*math.sin(t*4+1),0,s) if k>0 else None
        LB(v,t,c['one']+.02,c['two']-.04,'ONE PILL','',None,BLU);LB(v,t,c['two'],c['she']-.05,'TWO ADDRESSES','',None,BLU)
    else:
        d=YD['both_w'];im=yard(t,'both_w',.7,.3,(0,-.3));v,p=view(im,*keys(t,[(c['she'],(140,250,1.12)),(LOOP,(136,262,1.34))]));k=p(*d['kn']);s=p(d['st'][0],d['st'][1]-6);dm=ss(t,c['she']+.1,c['she']+.5);tag(v,min(s[0]+22,134),s[1]-46,'STOMACH' if dm<.5 else '   ?   ',CST,1.,-4,.75*dm,s);pulse(v,k[0]+14,k[1]-4,t,CKN,6,24);tag(v,24,k[1]-64,'KNEE',CKN,1.,6+3*math.sin(t*3),0,(k[0]+14,k[1]-4))
        LB(v,t,c['she']+.02,LOOP-.05,'SHE ONLY KNEW','ABOUT THE KNEE',None,CKN)
    return cuts(v,t,C,CUT)
if __name__=='__main__':main('thincoat',frame,DUR,sys.argv)
