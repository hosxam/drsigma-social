"""Clozapine and a sore throat: the carousel in the marrow stops, the guards wear out, nobody stands at the gate. Count first."""
import sys;sys.path.insert(0,'/home/claude/px/vid/emptyguards')
from scen import *
C,DUR=cues('emptyguards',dict(honey=('anyone else',0,-.12),bed=('a day',0,-.05),test=('he gets',0,-.16),blood=('blood test',0,-.02),what=('whats different',0,-.12),one=('one tablet',0,-.12),years=('for years',0,-.10),voice=('he heard',0,-.05),two=('two other',0,-.22),didnt=('didnt help',0,-.04),this=('this one',0,-.10),cloz=('clozapine',0,-.10),gave=('gave him',0,-.12),follow=('but follow',0,-.12),bones=('his bones',0,-.05),fac=('this is',0,-.12),made=('are made',0,-.05),guards=('the guards',0,-.08),bill=('billions',0,-.06),few=('and in',0,-.10),shuts=('clozapine shuts',0,-.05),down=('factory down',0,-.03),hurts=('nothing hurts',0,-.12),well=('he feels',0,-.06),wear=('the guards',1,-.12),nob=('nobody',0,-.06),germ=('then an',0,-.12),lands=('lands in',0,-.02),noone=('theres no',0,-.10),gate_=('at the gate',0,-.04),
    trap=('heres the',0,-.12),some=('somebody',0,-.08),para=('take paracetamol',0,-.05),week=('next week',0,.0),cools=('that cools',0,-.12),doesnt=('it doesnt',0,-.06),ask=('clozapine',2,-.12),fever=('fever or',0,-.05),sore2=('sore throat',1,-.08),count=('count the',0,-.12),today=('today',1,-.02),low=('if theyre',0,-.08),stops=('the doctor',0,-.10),stop2=('stops clozapine',0,-.02),hosp=('and hes',0,-.08),weekly=('thats why',0,-.12),every=('every week',0,-.04),start=('at the start',0,-.04),end=('a sore throat',2,-.12),just=('just count',0,-.12),gfirst=('the guards',2,-.04)),tail=1.2)
L_=LB;SW=.30;END=DUR-.30;c=C
def V(im,k,s=(0,0)):return view(im,k[0]+s[0],k[1]+s[1],k[2])
TS=C['shuts']+.12;W0=2.1;KD=1.7
def phi(t):
    """turning angle of the carousel: steady, then it runs down"""
    return W0*t if t<TS else W0*(TS+(1-math.exp(-KD*(t-TS)))/KD)
def level(t):
    if t<c['shuts']:return 1.
    return lp(1.,.72,ss(t,c['shuts'],c['hurts']))-.24*ss(t,c['hurts'],c['wear'])-.42*ss(t,c['wear']+.2,c['germ']-.1)-.05*ss(t,c['noone'],c['trap'])
def swallow(t,a,z=0.):
    """he swallows, it hurts. a: the moment"""
    q=t-a;k=ss(q,-.02,.10)*(1-ss(q,.55,.95));dip=7*math.sin(cl(q/.42)*math.pi)
    im=him(t,.0,dy=dip+1.2*math.sin(t*2.6),eye=(1-.86*k,1-.86*k),worry=max(z,1.*ss(q,0,.12)),sq=.8*k,gaze=(0,0),brow=(-.15*k,-.15*k));sore(im,t,max(.55*ss(q,.1,.3),1.*k)*(q>0));return im
def split(top,bot,k1,k2,col=(255,226,150)):
    a,p=view(top,*k1);b,q=view(bot,*k2);v=a.copy();v[:236]=a[122:358];v[244:480]=b[122:358];v[236:244]=INK;v[238:242]=col;return v
def frame(t):
    t=float(t);c=C
    if t<c['honey']:                                       # one swallow
        im=swallow(t,SW);q=t-SW;v,p=V(im,keys(t,[(0,(150,236,1.12)),(SW,(150,238,1.13)),(SW+.2,(150,250,1.20)),(c['honey'],(150,262,1.27))]),shake(q,6));L_(v,t,-.5,c['honey']-.05,"IT'S ONLY A",'SORE THROAT',None,RED,34)
        if 0<q<.45:edge(v,(236,60,50))
    elif t<c['what']:                                      # honey for everyone else, a tube for him
        a,b=c['honey'],c['test'];im=bench(t);k=1-(1-cl((t-a)/.42))**3;hx_=lp(380,144,k);o=ss(t,b+.02,b+.46);tx=lp(430,hx_+52,ss(t,b-.30,b+.02))-300*o*(t>=b+.02)+600*ss(t,b+.48,b+.75)*(t>b+.48);hx2=hx_-300*o
        if hx2>-90:honey(im,hx2,246,1 if (t-a<.3 or 0<o<1) else 0,.90)
        if t>b-.30 and tx<520:push(im,tx,258,.86)
        u=ss(t,c['blood']-.12,c['blood']+.22)
        if u>0:pinch(im,lp(300,146,u),lp(-160,238,u)+2*math.sin(t*4),.98)
        v,p=V(im,keys(t,[(a,(150,250,1.12)),(b,(148,250,1.20)),(c['blood']+.2,(150,246,1.14)),(c['what'],(148,240,1.36))]),shake(t-c['blood']-.2,3))
        L_(v,t,a+.10,c['bed']-.05,'ANYONE ELSE','WOULD GET HONEY',None,GOLD);L_(v,t,c['bed'],b-.05,'AND A DAY','IN BED',None,GOLD);L_(v,t,b+.05,c['what']-.05,'HE GETS','A BLOOD TEST',None,RED)
        if t>c['today_']:tag(v,206,70,'TODAY',rot=lp(-26,-6,ss(t,c['today_'],c['today_']+.12)))
    elif t<c['one']:
        a=c['what'];im=him(t,0.,dy=1.3*math.sin(t*2.6),gaze=(2.2*math.sin((t-a)*3),0),worry=.25,smile=.15);sore(im,t,.45);v,p=V(im,keys(t,[(a,(150,262,1.12)),(c['one'],(150,240,1.32))]));L_(v,t,a+.02,c['one']-.05,"WHAT'S DIFFERENT",'ABOUT HIM?',None,RED)
    elif t<c['years']:                                     # one tablet
        a=c['one'];q=t-a;im=bench(t);y=246-90*abs(math.cos(min(q,.45)/.45*math.pi/2))*(q<.45)-150*(1-ss(q,0,.16));r=54+10*(246-y)/90
        k=(np.hypot((X-156)/r,(Y-300)/(r*.28))<1)&(TL<.62);im[k]=(im[k]*.55).astype(np.uint8);stamp(im,TAB[int(q*13)%12 if q<.5 else int(6+3*math.sin((q-.5)*5))],150,y,1.05);v,p=V(im,keys(t,[(a,(150,250,1.14)),(c['years'],(150,250,1.34))]),shake(q-.16,4));L_(v,t,a+.04,c['years']-.05,'ONE TABLET','',None,GOLD)
    elif t<c['two']:                                       # years of voices
        a=c['years'];im=voices(t,ss(t,a,c['two']-.5)*1.1);v,p=V(im,keys(t,[(a,(134,220,1.12)),(c['two'],(136,184,1.34))]));L_(v,t,a+.02,c['two']-.05,'FOR YEARS','HE HEARD VOICES',None,BLU)
    elif t<c['this']:                                      # two that did not do enough
        a,d=c['two'],c['didnt'];im=bench(t,.62)
        for i,(x1,y1,t0) in enumerate(((112,196,a+.02),(184,306,a+.30))):
            u=1-(1-cl((t-t0)/.26))**3;x=lp((-190,470)[i],x1,u);sl=ss(t,d+.30+.14*i,d+.75+.14*i)*0;shd(im,MED[i],x+sl,y1,8,9,.74);stamp(im,MED[i],x+sl,y1,.74)
        v,p=V(im,keys(t,[(a,(150,250,1.12)),(c['this'],(150,250,1.20))]),shake(t-a-.5,3))
        for i,(x1,y1) in enumerate(((112,196),(184,306))):x,y=p(x1,y1);w=106;cross(v,t-d-.04-.16*i,int(x-w),int(y-46),2*w,92)
        L_(v,t,a+.02,d-.04,'TWO OTHER','MEDICINES',None,BLU,366);L_(v,t,d,c['this']-.05,"DIDN'T HELP",'ENOUGH',None,RED,366)
    elif t<c['follow']:
        a,b,g=c['this'],c['cloz'],c['gave']
        if t<g:im=bench(t,.62*(1-ss(t,a,b+.3)));u=cl((t-a)/.24);carton(im,150,lp(-120,246,u*u),ss(t,b,b+.4),.98);v,p=V(im,keys(t,[(a,(150,248,1.12)),(g,(152,248,1.20))]),shake(t-a-.24,7));L_(v,t,a+.02,g-.05,'THIS ONE','CLOZAPINE' if t>=b else '',None,GRN)
        else:im=work(t,ss(t,g+.1,g+.7),ss(t,g,g+.8));v,p=V(im,keys(t,[(g,(130,230,1.12)),(c['follow'],(142,236,1.32))]));L_(v,t,g+.05,c['follow']-.05,'GAVE HIM','HIS LIFE BACK',None,GRN)
    elif t<c['fac']:                                       # into the hip bone
        a,b=c['follow'],c['bones'];y0=lp(120,470,ss(t,a,b+.45));q=ss(t,a-.05,b+.36);u=(t-b-.34)*1.;im=glass(t,y0,q,u);x,y=path(1.);y-=int(np.clip(y0,0,GL_.shape[0]-H));v,p=V(im,keys(t,[(a,(150,216,1.12)),(b,(172,250,1.30)),(b+.40,(196,y,1.7)),(c['fac'],(206,y,2.9))]),shake(u,4));L_(v,t,a+.04,c['fac']-.05,'FOLLOW IT','INTO HIS BONES',None,GOLD)
    elif t<c['hurts']:                                     # the marrow
        a,m,g,b,f,s,d=[c[k] for k in('fac','made','guards','bill','few','shuts','down')]
        lamp=[1-ss(t,s+.30+.32*j,s+.62+.32*j) for j in(2,1,0)] ;lamp=[lamp[0],lamp[1],lamp[2]];day=1-ss(t,s+.4,d+.55);full=1-ss(t,s+.25,d+.75)*1.0
        im=carousel(t,phi(t),lamp,full,1-.45*ss(t,s,d+.5),day)
        if t>f:pills(im,t,f,s,s-.1<t<d+.3)
        v,p=V(im,keys(t,[(a,(150,214,2.0)),(a+.55,(150,250,1.24)),(g,(156,262,1.13)),(b-.05,(176,330,1.62)),(b+.55,(146,410,1.70)),(f,(150,262,1.12)),(s,(150,262,1.55)),(d+.2,(150,250,1.14)),(c['hurts'],(150,250,1.12))]),(1.6*math.sin(t*70)*(s-.1<t<d+.2),0))
        L_(v,t,a+.15,g-.05,'WHERE WHITE CELLS','ARE MADE',None,GOLD);L_(v,t,g,b-.05,'THE GUARDS','',None,GRN);L_(v,t,b,f-.05,'BILLIONS','EVERY DAY',None,GRN,40);L_(v,t,f+.02,s-.05,'IN A FEW PEOPLE','',None,GOLD);L_(v,t,s,c['hurts']-.05,'CLOZAPINE SHUTS','IT DOWN',None,RED)
        if t>f:hud(v,t,level(t))
    elif t<c['wear']:                                      # he notices nothing
        a,b=c['hurts'],c['well'];im=work(t,1.-.5*(.5+.5*math.sin((t-a)*3.4)));v,p=V(im,keys(t,[(a,(150,250,1.12)),(b,(140,226,1.26)),(c['wear'],(120,190,1.62))]));hud(v,t,level(t));L_(v,t,a+.04,b-.04,'NOTHING HURTS','',None,GRN);L_(v,t,b,c['wear']-.05,'HE FEELS WELL','',None,GRN)
    elif t<c['germ']:                                      # they wear out
        a,b=c['wear'],c['nob'];im=vessel(t,1-ss(t,a+.25,c['germ']-.25)*.98);v,p=V(im,keys(t,[(a,(150,262,1.46)),(b,(150,262,1.22)),(c['germ'],(150,262,1.12))]));hud(v,t,level(t));L_(v,t,a+.04,b-.05,'HIS GUARDS','WEAR OUT',None,RED);L_(v,t,b,c['germ']-.05,'NOBODY','REPLACES THEM',None,RED)
    elif t<c['noone']:
        a,b=c['germ'],c['lands'];u=(t-a-.05)/(b+.22-a-.05);im=throat(t,u if u<1 else 1+(t-b-.22),.5*ss(t,b+.2,b+.7));v,p=V(im,keys(t,[(a,(150,236,1.12)),(b,(160,246,1.24)),(c['noone'],(184,262,1.62))]),shake(t-b-.22,4));hud(v,t,level(t));L_(v,t,a+.04,c['noone']-.05,'AN ORDINARY GERM','LANDS HERE',None,GOLD)
    elif t<c['trap']:                                      # the empty box
        a,g=c['noone'],c['gate_'];q=(t-a)/(c['trap']-a);im=gate(t,ss(t,a+.05,a+.4),[lp(-2.1,.9,q),lp(-2.7,.1,q),lp(-3.3,-.6,q)],0.);v,p=V(im,keys(t,[(a,(142,232,1.42)),(g,(148,246,1.20)),(c['trap'],(152,250,1.14))]));hud(v,t,level(t));L_(v,t,a+.04,c['trap']-.05,'NO ONE','AT THE GATE')
    elif t<c['cools']:                                     # the tempting answer
        a,s,k=c['trap'],c['some'],c['para'];im=him(t,0.,dy=1.5*math.sin(t*2.6),worry=.7,flush=1.1,gaze=(0,1.5 if t<k else -2.4),brow=(.1,.1));sore(im,t,.6);v,p=V(im,keys(t,[(a,(150,262,1.12)),(k,(150,250,1.18)),(c['cools'],(150,250,1.26))]));L_(v,t,a+.02,s-.04,"HERE'S THE TRAP",'')
        if t>k-.10:B=card(v,t-k+.10,'TAKE PARACETAMOL','BACK NEXT WEEK' if t>c['week']-.5 else '',344);cross(v,t-c['cools']+.44,*B)
    elif t<c['ask']:
        a,b=c['cools'],c['doesnt'];im=cooled(t,ss(t,a+.15,b-.05),0);v,p=V(im,keys(t,[(a,(132,238,1.26)),(b,(150,238,1.12)),(c['ask'],(168,232,1.24))]));L_(v,t,a+.02,b-.04,'IT COOLS','THE FEVER',None,BLU);L_(v,t,b,c['ask']-.05,'NOT ONE GUARD','COMES BACK')
    elif t<c['count']:                                     # the question that matters
        a,f,s=c['ask'],c['fever'],c['sore2'];u=cl((t-a)/.22);tp=bench(t);carton(tp,150,lp(-60,240,u*u),0,.98)
        bt=him(t,0.,dy=1.4*math.sin(t*3),worry=.8,flush=1.4*ss(t,f-.1,f+.2),gaze=(0,1)) if t<s else swallow(t,s+.05,.8);kk=(150,170,1.12) if t<s else (150,lp(170,320,ss(t,s-.02,s+.22)),1.2)
        v=split(tp,bt,(150,246,1.12+.06*ss(t,a,c['count'])),kk,(255,110,90));L_(v,t,a+.02,c['count']-.05,'CLOZAPINE + FEVER' if t>=f else 'CLOZAPINE','OR SORE THROAT?' if t>=s else '',None,RED,208)
    elif t<c['stops']:                                     # count today
        a,d,l=c['count'],c['today'],c['low'];im=machine(t,(t-a)/.62,1. if t>a+.6 else 0.,ss(t,l+.35,l+.4));v,p=V(im,keys(t,[(a,(150,250,1.12)),(a+.6,(150,256,1.16)),(l,(146,214,1.62)),(c['stops'],(146,210,1.72))]),shake(t-a-.55,4))
        if d<t<l:tag(v,205,56,'TODAY',rot=lp(-28,-6,ss(t,d,d+.12)))
        L_(v,t,a+.04,l-.05,'COUNT THE','WHITE CELLS',None,GRN);L_(v,t,l,c['stops']-.05,'IF TOO LOW','')
    elif t<c['hosp']:
        a,b=c['stops'],c['stop2'];im=give(t,ss(t,a+.10,b+.45));v,p=V(im,keys(t,[(a,(150,250,1.12)),(c['hosp'],(152,244,1.24))]));L_(v,t,a+.02,c['hosp']-.05,'THE DOCTOR STOPS','CLOZAPINE')
    elif t<c['weekly']:
        a=c['hosp'];im=ward(t);v,p=V(im,keys(t,[(a,(150,250,1.12)),(c['weekly'],(116,290,1.42))]));L_(v,t,a+.02,c['weekly']-.05,'HE IS TREATED','IN HOSPITAL',None,BLU,366)
    elif t<c['end']:                                       # one tube a week
        a,e,s=c['weekly'],c['every'],c['start'];im=weeks(t,8,lambda i:a+.35+i*.20);v,p=V(im,keys(t,[(a,(150,240,1.12)),(c['end'],(150,232,1.20))]));L_(v,t,a+.02,e-.04,"THAT'S WHY",'HE IS TESTED',None,GRN);L_(v,t,e,c['end']-.05,'EVERY WEEK','AT THE START' if t>=s else '',None,GRN)
    elif t<c['just']:
        a=c['end'];im=swallow(t,a+.10);v,p=V(im,keys(t,[(a,(150,262,1.12)),(c['just'],(150,276,1.24))]));L_(v,t,a+.02,c['just']-.05,'A SORE THROAT?','')
    elif t<END:                                            # somebody is back at the gate
        a,g=c['just'],c['gfirst'];q=ss(t,a,a+1.1);x=lp(-2.6,-1.42,q)-.45*ss(t,a+1.15,END);im=gate(t,1-ss(t,a+.15,a+.55),[x,x-.62],ss(t,a+.05,a+.4),0,ss(t,a+.55,a+.95));v,p=V(im,keys(t,[(a,(150,250,1.14)),(g+.2,(124,252,1.18)),(END,(121,258,1.24))]),shake(t-a-.55,4));L_(v,t,a+.04,END-.04,'JUST COUNT','THE GUARDS FIRST',None,GRN)
    else:
        im=him(t-DUR,0.,dy=0.);v,p=V(im,(150,236,1.12))
    return cuts(v,t,C,['honey','what','one','years','two','this','gave','follow','fac','hurts','wear','germ','noone','trap','cools','ask','count','stops','hosp','weekly','end','just',END])
C['today_']=4.52
if __name__=='__main__':main('emptyguards',frame,DUR,sys.argv)
