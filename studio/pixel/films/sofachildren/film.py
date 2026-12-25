"""Three children on his sofa: dementia with Lewy bodies, and why haloperidol can lock him up."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/sofachildren']
from scen import *
C,DUR=cues('sofachildren',dict(only=('only he',0,-.05),why=('so why',0,-.08),drug=('drug for',0,-.10),worst=('worst thing',0,-.05),week=('watch him',0,-.10),sharp=('one day',0,-.05),next=('the next',0,-.05),lost=('lost for',0,-.05),stiff=('hes stiff',0,-.10),shuf=('he shuffles',0,-.05),night=('and at night',0,-.08),fights=('he fights',0,-.05),go=('go into',0,-.10),clump=('small clumps',0,-.10),lewy=('lewy bodies',0,-.08),think=('some are where he thinks',0,-.12),move=('some are where he moves',0,-.10),there=('and there',0,-.08),dopa=('dopamine the',0,-.12),last=('is down',0,-.05),then=('then somebody',0,-.10),hal=('haloperidol',0,-.02),block=('it blocks',0,-.06),even=('even the',0,-.05),cant=('cant get',0,-.05),lock=('and he can',0,-.12),foot=('from head',0,-.04),so=('so first',0,-.06),pat=('look at',0,-.05),dem=('dementia with',0,-.10),vis=('visions and',0,-.05),sti=('stiffness',0,-.05),lb=('think lewy',0,-.06),pain=('is he in',0,-.10),inf=('is there an',0,-.05),fix=('fix that',0,-.06),med=('if he needs',0,-.10),don=('donpezil',0,-.05),riv=('ribostigmine',0,-.05),help=('can help',0,-.03),still=('the children are',0,-.12),dont=('they dont',0,-.10),let=('let them',0,-.10)),tail=.95)
c=C
def L_(v,t,a,b,s1,s2='',ptr=None,acc=TE,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
# dopamine: drops that land, then drops that bounce
DR=[(c['dopa']+.10,1,0),(c['dopa']+.62,2,0),(c['dopa']+1.20,0,0),(c['last']+.25,2,0),(c['then']+.02,1,0)]
BL=[(c['block']+.05,2,1),(c['block']+.62,1,1),(c['even']+.05,3,1),(c['even']+.52,0,1),(c['cant']+.10,2,1)]
LID=[(c['hal']+.05+.17*i,k) for i,k in enumerate((1,2,0,3))]
def ph(t):return 9*sum(cl((t-a-.46)/.42)*.42 for a,k,b in DR)
gl_=lambda t:float(np.interp(t,[c['dopa'],c['last'],c['last']+.7,c['hal']+.3,c['block']+.3,c['cant']],[.34,.30,.14,.13,.05,.02]))
def frame(t):
    t=float(t)
    if t<c['why']:
        def al(i):a=.10+.11*i;return ss(t,a,a+.22)*(1-ss(t,c['only']+.16+.12*i,c['only']+.50+.12*i))
        q=ss(t,.05,.62)
        im,d=room(t,al,q);v,p=view(im,*keys(t,[(0,(148,262,1.11)),(.7,(148,264,1.13)),(c['only'],(149,268,1.15)),(c['why'],(152,280,1.32))]))
        L_(v,t,.05,'only','3 CHILDREN','ON HIS SOFA',None,AM,28);L_(v,t,'only','why','ONLY HE','CAN SEE THEM',None,RED,28)
    elif t<c['week']:
        a=c['why'];im=face(t,1.3,(0,-1.6*ss(t,c['drug']+.1,c['drug']+.4)),1.,.35);k=ss(t,c['drug'],c['drug']+.32)
        if k>0:pillcup(im,196,lp(560,304,k)-6*math.sin(math.pi*k)+1.5*math.sin(t*3))
        v,p=view(im,*keys(t,[(a,(148,196,1.62)),(c['drug'],(148,214,1.40)),(c['worst'],(150,246,1.18)),(c['week'],(152,252,1.24))]));L_(v,t,'why','week','WHY COULD THE','DRUG HARM HIM?',None,RED,372 if 0 else 28)
    elif t<c['stiff']:
        a=c['week'];on=(t-a)/.10+1;f=lambda i:(CELLS[i][0]+56,CELLS[i][1]+54)
        v,p=view(week(t,on),*keys(t,[(a,(150,260,1.12)),(c['sharp']-.12,(150,240,1.16)),(c['sharp']+.22,(*f(2),2.05)),(c['next']-.05,(*f(2),2.12)),(c['next']+.30,(*f(3),2.12)),(c['stiff'],(f(3)[0],f(3)[1]+2,2.35))]))
        L_(v,t,'week','sharp','WATCH HIM','FOR A WEEK',None,AM,28);L_(v,t,'sharp','next','ONE DAY','HE IS SHARP',None,TE,28);L_(v,t,'next','stiff','THE NEXT, HE IS','LOST FOR HOURS',None,RED,28)
    elif t<c['night']:
        a=c['stiff'];x=lp(-30,26,(t-a)/(c['night']-a));v,p=view(shuffle(t,x),*keys(t,[(a,(150+x*.6,226,1.62)),(c['shuf'],(150,236,1.40)),(c['shuf']+.25,(152,276,1.42)),(c['night'],(160,282,1.52))]));L_(v,t,'stiff','shuf',"HE'S STIFF",'',None,RED);L_(v,t,'shuf','night','HE SHUFFLES','',None,RED,28)
    elif t<c['go']:
        a=c['night'];k=-1 if t<c['fights']-.14 else (t-c['fights']+.14)*6.5;sx,sy=(2.2*math.sin(t*23),1.6*math.cos(t*19)) if k>=0 else (0,0);v,p=view(bed(t,k),*keys(t,[(a,(150+sx,236+sy,1.14)),(c['fights'],(154+sx,216+sy,1.24)),(c['go'],(156+sx,200+sy,1.44))]));L_(v,t,'night','fights','AND AT NIGHT','',None,(90,130,230));L_(v,t,'fights','go','HE FIGHTS IN','HIS DREAMS',None,RED)
    elif t<c['clump']:
        a=c['go'];m=a+.78
        if t<m:v,p=view(head(t),*keys(t,[(a,(150,250,1.14)),(m,(120,150,3.0))]))
        else:v,p=view(cell(t,'c',0.),*keys(t,[(m,(150,262,1.12)),(c['clump'],(150,262,1.34))]))
        L_(v,t,'go','clump','GO INTO','HIS BRAIN CELLS',None,AM)
    elif t<c['think']:
        a=c['clump'];g=ss(t,a+.05,a+.95);v,p=view(cell(t,'c',g),*keys(t,[(a,(150,262,1.34)),(c['lewy'],(140,262,1.9)),(c['think'],(134,268,2.45))]));q=CL['c'][-1]['px'][0];L_(v,t,'clump','lewy','SMALL CLUMPS','OF PROTEIN',p(q[0],q[1]) if t>a+.5 else None,AM);L_(v,t,'lewy','think','LEWY BODIES','',p(q[0],q[1]),RED)
    elif t<c['move']:
        a=c['think'];v,p=view(head(t,ss(t,a+.05,a+.95)),*keys(t,[(a,(148,216,1.22)),(c['move'],(144,186,1.55))]));L_(v,t,'think','move','SOME WHERE','HE THINKS',None,(230,130,190))
    elif t<c['dopa']:
        a=c['move'];m=c['there']+.10
        if t<a+.36:v,p=view(head(t,1.,1-ss(t,a,a+.26)),*keys(t,[(a,(144,186,1.55)),(a+.36,(146,204,2.7))]))
        elif t<m:v,p=view(stem(t,ss(t,a+.36,m-.1)),*keys(t,[(a+.36,(190,262,1.12)),(m,(NC2[0],NC2[1]+16,1.75))]))
        else:v,p=view(cell(t,'m',1.),*keys(t,[(m,(150,262,1.9)),(c['dopa'],(150,300,1.35))]))
        L_(v,t,'move',m,'SOME WHERE','HE MOVES',p(*NC2) if t>a+.5 else None,AM);L_(v,t,m,'dopa','AND THERE...','',None,RED)
    elif t<c['lock']:
        a=c['dopa'];n=4 if t<c['last'] else 2 if t<c['block'] else 1 if t<c['even'] else 0;im=syn(t,DR if t<c['hal']+.1 else BL,LID,n);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['last'],(150,280,1.16)),(c['last']+.6,(150,300,1.24)),(c['then'],(150,270,1.12)),(c['block'],(150,316,1.22)),(c['even'],(150,300,1.14)),(c['cant'],(150,306,1.20)),(c['lock'],(150,300,1.13))]))
        gauge(v,t,gl_(t));inset(v,t,46,212,36,1.,ss(t,c['block'],c['even']),ph(t));L_(v,t,'dopa','last','DOPAMINE IS THE','OIL OF MOVEMENT',None,AM);L_(v,t,'last','then','DOWN TO THE','LAST DROPS',None,RED);L_(v,t,'then','block','THEN HE GETS','HALOPERIDOL',None,(120,130,170));L_(v,t,'block','even','IT BLOCKS','DOPAMINE',None,RED);L_(v,t,'even','lock','THE LAST DROPS',"CAN'T GET IN",None,RED)
    elif t<c['dem']:
        a=c['lock'];im,d=room(t if t<a+.2 else a+.2,0.,1.,True);k=ss(t,a+.18,c['foot']+.62) if t<c['pat'] else 1-ss(t,c['pat']+.05,c['pat']+.62)
        if k>0:greyman(im,d,k)
        if t>c['pat']+.62:im,d=room(t,0.,.55+.45*math.sin((t-c['pat'])*5))
        g=ss(t,a+.3,c['foot']+.6) if t<c['pat'] else k
        if g>0:r=u8((im@LG)[...,None]*np.array([.80,.84,1.0]));m=np.zeros((H,W),bool);x,y=d['o'];h,w=d['m'].shape;m[y:y+h,x:x+w]=d['m'];z=~m;im[z]=u8(im*(1-.55*g)+r*.55*g)[z]
        v,p=view(im,*keys(t,[(a,(104,236,1.75)),(c['foot'],(100,262,1.60)),(c['so'],(104,292,1.42)),(c['dem'],(122,276,1.26))]));L_(v,t,'lock','foot','AND HE CAN','LOCK UP',None,RED,28);L_(v,t,'foot','so','FROM HEAD','TO FOOT',None,RED,28)
        if t>c['so']:x=card(v,t-c['so'],'HALOPERIDOL','FOR THE VISIONS',28);cross(v,t-c['so']-.34,*x);L_(v,t,c['pat']+.02,'dem','FIRST, LOOK','AT THE PATTERN',None,TE)
    elif t<c['pain']:
        a=c['dem'];v=bgd2.copy();dust(v,t,20,(200,230,220));y0=24;v[y0:y0+34,12:258]=(16,60,60);v[y0:y0+2,12:258]=(90,220,200);txt(v,(135,y0+18),'DEMENTIA, PLUS:',VT(32),(240,250,240),'mm')
        G=[(a+.22,'GOOD + BAD DAYS'),(c['vis'],'VISIONS'),(c['sti'],'STIFFNESS')]
        for i,(t0,s) in enumerate(G):
            k=ss(t,t0,t0+.16)
            y=66+i*101;h=96
            if k<1:v[y:y+h,12:258]=(14,46,48);v[y:y+2,12:258]=v[y+h-2:y+h,12:258]=(40,96,96);v[y:y+h,12:14]=v[y:y+h,256:258]=(40,96,96);txt(v,(135,y+h//2),'?',VT(48),(70,140,136),'mm')
            if k<=0:continue
            x=int(lp(250,12,k))
            if i==0:b=np.zeros((h,246,3),np.uint8);b[:]=(30,20,44);b[4:,2:114]=pane(2,t)[:92];b[4:,132:244]=pane(3,t)[:92];b[4:,114:132]=(206,190,196)
            elif i==1:im=HK['bg'].copy();kids(im,t,1.);b=im[213:213+h,36:282]
            else:b=strip(t,lp(-20,30,(t-t0)/1.5))
            b=b.copy();w=258-x;tt=[0,66][0];r=v[y:y+h,x:258];r[:]=b[:,:w];v[y-2:y,x:258]=v[y+h:y+h+2,x:258]=(16,10,24)
            if k>=1:n=len(s)*13+12;v[y+h-26:y+h-2,14:14+n]=(238,230,208);txt(v,(20,y+h-13),s,VT(32),(24,18,34),'lm')
        L_(v,t,'lb','pain','THINK','LEWY BODY',None,TE,374)
    elif t<c['med']:
        a=c['pain'];im=DAU['bg'].copy();dust(im,t,24);j=int(t*2.4)%4;pq(im,DAU['man'][j]);pq(im,DAU['dau'][(j+1)%4]);v,p=view(im,*keys(t,[(a,(160,246,1.12)),(c['fix'],(160,250,1.17)),(c['med'],(160,256,1.20))]));panelchk(v,t,a+.02,[('PAIN?',a+.05,c['fix']+.05),('INFECTION?',c['inf']+.05,c['fix']+.28)]);L_(v,t,'fix','med','FIX THAT FIRST','',None,TE)
    elif t<c['still']:
        a=c['med'];im=PR['table'].copy();dust(im,t,24)
        for q,t0 in((PR['b1'],c['don']-.55),(PR['b2'],c['riv']-.38)):
            z=t-t0
            if z>-.05:u=cl((z+.05)/.28);pq(im,q,0,lp(-420,0,u*u)-(5*abs(math.sin((z-.23)*12))*math.exp(-(z-.23)*8) if z>.23 else 0))
        if t>c['help']:
            q=cl((t-c['help'])/.22)
            for th,col in((9,(6,50,46)),(5,(60,214,180))):cv2.line(im,(150,140),(164,156),col,th);cv2.line(im,(164,156),(int(lp(164,194,q)),int(lp(156,112,q))),col,th)
        v,p=view(im,*keys(t,[(a,(160,290,1.14)),(c['don'],(142,276,1.18)),(c['still'],(140,262,1.26))]));L_(v,t,'med','help','IF HE NEEDS','A MEDICINE',None,AM);L_(v,t,'help','still','THESE CAN HELP','',None,TE)
    elif c['dont']<=t<c['let']:
        a=c['dont'];v,p=view(face(t,2.3,(0,-.6),1.,.1),*keys(t,[(a,(148,204,1.30)),(c['let'],(148,198,1.52))]));L_(v,t,'dont','let',"THEY DON'T",'SCARE HIM',None,TE)
    else:
        al=lambda i:1-ss(t,DUR-.62+.10*i,DUR-.30+.10*i);q=.35+.5*ss(t,c['still']+.2,c['still']+.9) if t<c['dont'] else 1-ss(t,DUR-.6,DUR-.05);im,d=room(t,al,q);v,p=view(im,*keys(t,[(c['still'],(164,284,1.36)),(c['dont'],(152,274,1.20)),(c['let'],(149,268,1.15)),(DUR,(148,262,1.11))]));L_(v,t,'still','dont','STILL ON','THE SOFA',None,AM,28);L_(v,t,'let',DUR-.1,'LET THEM SIT','',None,TE,28)
    return cuts(v,t,C,CUTS)
bgd2=bgd('07181c 0c262a 12383a 1a4c4c',5)[20:500,15:285].copy()
CUTS=['why','week','stiff','night','go','clump','think','dopa','lock','dem','pain','med','still','dont','let',c['go']+.78,c['move']+.36,c['there']+.10]
CUTS.remove('clump')
if __name__=='__main__':main('sofachildren',frame,DUR,sys.argv)
