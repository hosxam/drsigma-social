import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/quietsmile')
from scen import *
import kit
C,DUR=cues('quietsmile',dict(milk=('hes drinking',0,-.06),smil=('hes smiling',0,-.08),so=('so why',0,-.06),home=('go home',0,-.04),because=('because of',0,-.10),num=('38',0,-.10),older=('in an older',0,-.10),face=('a face',0,-.02),tells=('a lot',0,-.05),but=('but at',0,-.10),imm=('his immune',0,-.12),germ=('a germ',0,-.06),into=('into his blood',0,-.05),all=('and all',0,-.10),warm=('a warm',0,-.05),look=('look where',0,-.10),throat=('not the throat',0,-.06),ears=('not the ears',0,-.06),urine=('the urine',0,-.06),bact=('bacteria',0,-.12),blad=('bladder',0,-.05),kid=('then his',0,-.06),kidn=('kidney',0,-.10),frm=('and from',0,-.12),thin=('one thin',0,0),cant=('he cant',0,-.12),point=('he doesnt',0,-.06),just=('he just',0,-.06),smiles=('he smiles',0,-.06),lookf=('looking fine',0,.32),test=('test result',0,-.05),under=('so under',0,-.12),t38=('with 38',0,-.02),hosp=('he goes',0,-.08),how=('however',0,-.06),cu=('check his urine',0,-.12),cb=('check his blood',0,-.08),at3=('and at three',0,-.12),full=('he gets the',0,-.08),abx=('and antibiotics',0,-.08),vein=('into the vein',0,-.05),lovely=('its a lovely',0,-.14),enjoy=('enjoy it',0,-.05),send=('then send',0,-.08),last=('urine',2,0)),tail=1.15)
_view=view
def view(im,*cam):
    v,q=_view(im,*cam);return v.copy(),lambda a:q(a[0],a[1])
c=C;DX,DY=-26,14;UXY=(162,300);ARM=(198,302)
T0=.30           # the smile breaks
def blinkq(t,o=0.):return (t+o)%2.3>2.19
def hero(t,k,mode='h',warm=.25,val='38.0',hot=True,feed=None,dx=DX,dy=DY,unit_=True,bot=None):
    """k 0..1 smile"""
    im=MAT.copy()
    if feed is not None:d=BB[mode+'f'][int(t*5)%2]
    elif k<1:d=BB[mode+'m'][min(5,int(cl(k)*5.99))]
    elif blinkq(t):d=BB[mode+'b'][0]
    else:L=BB[mode+'l'];d=L[int(t*7)%len(L)]
    by=int(round(1.2*math.sin(t*2.6)));paste(im,d,dx,dy+by,warm)
    if unit_:unit(im,UXY[0],UXY[1],t,val,hot,(ARM[0]+dx+14,ARM[1]+dy+by))
    if feed is not None:
        b=PR['bot'][int(cl(feed)*3.99)];mx,my=150+dx,260+(5.80-6.36)*84*1+dy+by;put(im,b['im'],b['m'],mx+71+bot,my+76+bot,.92,3*math.sin(t*5))
    return im
def heat(im,t,k,cx=150,cy=90):
    """warm air over his head"""
    if k<=0:return
    for i in range(5):
        x0=cx-80+i*40;p=[];
        for j in range(12):y=cy-j*7-((t*34+i*13)%26);p.append((x0+5*math.sin(y/9.+t*3+i),y))
        p=[np.array(p).round().astype(np.int32)];cv2.polylines(im,p,False,(90,16,30),5);cv2.polylines(im,p,False,(255,150,70),3);cv2.polylines(im,p,False,(255,226,150),1)
    q=TILE<.20*k;im[q]=np.clip(im[q]*np.array([1.12,.92,.86])+np.array([26,4,0]),0,255).astype(np.uint8)
def germs(t):
    """the hidden score"""
    K=[(c['bact'],0.),(c['blad']+.5,.22),(c['kidn']+.6,.45),(c['thin'],.55),(c['cant'],.78),(c['smiles'],.92),(c['abx']+.2,.92),(c['lovely'],.10),(DUR,.0)]
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b:return lp(p,q,ss(t,a,b)) if t>=a else p
    return 0.
LB_=lambda v,t,*a:LB(v,t,*a)
def frame(t):
    c=C;p=lambda q:(150,240);hud=None
    if t<c['so']:                                             # the hook: 38.0, and he smiles
        ks=ss(t,T0,T0+.42);feed=None;bot=0
        if c['milk']<=t<c['smil']+.05:feed=(t-c['milk'])/1.3;bot=60*(1-ss(t,c['milk'],c['milk']+.18))+70*ss(t,c['smil']-.12,c['smil']+.05)
        elif t>=c['smil']:ks=ss(t,c['smil']+.02,c['smil']+.30)
        on=t>.17;val='38.0' if on else '--.-';im=hero(t,ks if feed is None else 0,'h',.35,val,on,feed,bot=bot,unit_=feed is None)
        cam=keys(t,[(0,(160,262,1.26)),(.22,(150,258,1.14)),(c['milk'],(148,254,1.18)),(c['milk']+.4,(132,240,1.42)),(c['smil'],(132,240,1.42)),(c['smil']+.5,(130,226,1.45)),(c['so'],(130,224,1.55))]);v,p=view(im,*cam);v=shake_(v,t-.17,5)
        LB_(v,t,.06,c['milk']-.03,'7 WEEKS OLD','WITH A FEVER',None,RED);LB_(v,t,c['milk'],c['smil']-.02,'DRINKING HIS MILK','',None,BLU);LB_(v,t,c['smil'],c['so']-.02,'SMILING AT','THE DOCTOR',None,GRN)
    elif t<c['because']:                                      # car seat ready, a gentle palm
        q=t-c['so'];i=0 if q<.42 else 1 if q<.52 else 2 if q<.62 else 3+(int((t-c['so'])*2.2)%2);
        if q>.62 and blinkq(t,.9):i=5
        im=ROOM[i]['im'].copy();sw=int(round(1.2*math.sin(t*3)));cam=keys(t,[(c['so'],(126,262,1.10)),(c['so']+.45,(132,250,1.12)),(c['home'],(152,226,1.24)),(c['because'],(156,200,1.42))]);v,p=view(im,*cam)
        if q>.62:
            x,y=p((190,146));r=int(8+(q*40)%22);cv2.circle(v,(int(x),int(y)),r+8,(255,250,230),1)
        LB_(v,t,c['so']+.02,c['because']-.04,"SO WHY CAN'T HE",'GO HOME?',None,RED)
    elif t<c['older']:                                        # one number
        q=t-c['num'];im=bigread(t,q);cam=keys(t,[(c['because'],(150,244,1.10)),(c['num'],(150,240,1.12)),(c['num']+.12,(150,236,1.22)),(c['older'],(150,236,1.14))]);v,p=view(im,*cam);v=shake_(v,q-.22,7)
        if 0<q-.22<.12:v=flash(v,q-.22)
        LB_(v,t,c['because']+.03,c['older']-.03,'BECAUSE OF','ONE NUMBER',None,RED)
    elif t<c['but']:                                          # older child: the face changes
        q=t-c['face'];im=SKYB.copy();i=0 if q<.15 else 1 if q<.27 else 2 if q<.42 else 3 if q<.62 else 4
        if i==4 and blinkq(t,.4):i=5
        a=KIDS[i];dy=int(round(1.2*math.sin(t*2.4)));shadow(im,a['m'],8,10,.6);
        if i>=3:
            a=dict(a);g=a['im'].astype(float);l=(g@np.array([.3,.59,.11]))[...,None];a['im']=np.clip(g*.72+l*np.array([.30,.29,.26]),0,255).astype(np.uint8)
        im[a['m']]=a['im'][a['m']];cam=keys(t,[(c['older'],(150,250,1.14)),(c['but'],(150,226,1.27))]);v,p=view(im,*cam);ruler(v,t,c['older']+.05,.88,26,None,'')
        LB_(v,t,c['older']+.05,c['but']-.03,'IN AN OLDER CHILD','A FACE TELLS YOU',None,GRN)
    elif t<c['imm']:                                          # but at seven weeks
        im=hero(t,1,'c',.35,dx=0,dy=6,unit_=False);cam=keys(t,[(c['but'],(150,250,1.12)),(c['imm']-.3,(150,276,1.35)),(c['imm'],(150,420,2.6))]);v,p=view(im,*cam);ruler(v,t,-9,lp(.88,.42,ss(t,c['but']+.05,c['but']+.5)),26,None,'7 WEEKS' if t>c['but']+.45 else '')
        LB_(v,t,c['but']+.03,c['imm']-.06,'BUT AT 7 WEEKS','',None,RED)
    elif t<c['all']:                                          # the young guard
        im=guard(t,c['germ']-.1);cam=keys(t,[(c['imm'],(196,230,1.15)),(c['germ']-.3,(204,222,1.50)),(c['germ']+.3,(132,290,1.24)),(c['into']+.2,(170,320,1.24)),(c['all'],(180,330,1.28))]);v,p=view(im,*cam)
        LB_(v,t,c['imm']+.05,c['germ']-.06,'HIS DEFENCES ARE','STILL LEARNING',None,BLU);LB_(v,t,c['germ'],c['all']-.03,'A GERM CAN SLIP','INTO HIS BLOOD',None,RED)
    elif t<c['look']:                                         # all you see
        im=hero(t,1,'c',.55+.3*ss(t,c['all'],c['look']),dx=0,dy=6,unit_=False);heat(im,t,ss(t,c['warm'],c['warm']+.3),150,86);cam=keys(t,[(c['all'],(150,270,1.40)),(c['look'],(150,250,1.14))]);v,p=view(im,*cam);LB_(v,t,c['all']+.03,c['look']-.03,'ALL YOU SEE IS','A WARM BABY',None,GOLD)
    elif t<c['bact']:                                         # where it starts
        k=ss(t,c['look']+.1,c['look']+.85);o=ss(t,c['urine']-.05,c['urine']+.2);im=scan(t,k,o,.30*o)
        if t>c['throat']-.1:ring(im,151,203,19,(255,226,120) if t<c['throat']+.25 else (236,44,58),t,ss(t,c['throat']+.28,c['throat']+.45))
        if t>c['ears']-.1:
            for s in(-1,1):ring(im,150+s*63,146,16,(255,226,120) if t<c['ears']+.25 else (236,44,58),t+1,ss(t,c['ears']+.26,c['ears']+.42))
        cam=keys(t,[(c['look'],(150,250,1.12)),(c['throat']-.2,(150,200,1.45)),(c['ears'],(150,176,1.45)),(c['urine']-.1,(150,200,1.40)),(c['urine']+.35,(150,290,1.75)),(c['bact']-.12,(150,300,1.95)),(c['bact'],(150,318,2.9))]);v,p=view(im,*cam)
        LB_(v,t,c['look']+.05,c['throat']-.12,'WHERE DOES IT','OFTEN START?',None,GOLD);LB_(v,t,c['throat']-.05,c['ears']-.10,'NOT THE THROAT','',None,RED);LB_(v,t,c['ears']-.04,c['urine']-.08,'NOT THE EARS','',None,RED)
        x,y=p(BLXY);LB_(v,t,c['urine'],c['bact']-.04,'THE URINE','',(int(x),int(y)),GOLD)
    elif t<c['kid']+.28:                                      # up from below
        up=ss(t,c['kid']-.25,c['kidn']+.5);im=tract(t,int(9*ss(t,c['bact']+.5,c['blad']+.5)),up,0,ss(t,c['bact'],c['bact']+.8)*1.1+.35);cam=keys(t,[(c['bact'],(BC[0],BC[1]+20,2.15)),(c['blad'],(BC[0],BC[1]-18,1.75)),(c['kid']-.1,(140,350,1.45)),(c['kid']+.28,(96,190,1.55))]);v,p=view(im,*cam)
        x,y=p((BC[0],BC[1]));LB_(v,t,c['bact']+.05,c['kid']-.08,'GERMS CLIMB INTO','HIS BLADDER',(int(x),int(y)) if c['blad']-.1<t<c['kid']-.2 and y<345 else None,RED)
        LB_(v,t,c['kid']-.02,c['frm']-.03,'THEN UP TO','HIS KIDNEY',None,RED)
    elif t<c['frm']:                                          # the kidney
        im=kidney(t,3+13*ss(t,c['kid']+.3,c['frm']));cam=keys(t,[(c['kid']+.28,(196,330,1.50)),(c['frm'],(176,206,1.22))]);v,p=view(im,*cam);LB_(v,t,c['kid']-.02,c['frm']-.03,'THEN UP TO','HIS KIDNEY',None,RED)
    elif t<c['cant']:                                         # one thin wall
        im=wallv(t,ss(t,c['thin']+.1,c['thin']+.35),t-c['thin']-.05);cam=keys(t,[(c['frm'],(120,250,1.14)),(c['thin'],(150,262,1.30)),(c['cant'],(176,240,1.42))]);v,p=view(im,*cam);LB_(v,t,c['frm']+.05,c['cant']-.03,'BLOOD IS ONE','THIN WALL AWAY',None,RED)
    elif t<c['under']:                                        # outside nothing changes
        q=ss(t,c['cant'],c['lookf']);im=hero(t,1,'c' if t<c['point'] or t>=c['lookf'] else 'h',.35+.6*q,dx=0 if t<c['point'] or t>=c['lookf'] else DX,dy=6 if t<c['point'] or t>=c['lookf'] else 34,unit_=c['point']<=t<c['lookf'])
        if c['just']<=t<c['lookf']:heat(im,t,ss(t,c['just'],c['just']+.4),124,96)
        cam=keys(t,[(c['cant'],(150,262,1.12)),(c['point']-.01,(150,256,1.22)),(c['point'],(140,262,1.12)),(c['lookf']-.01,(134,240,1.30)),(c['lookf'],(150,276,1.13)),(c['under'],(150,282,1.20))]);v,p=view(im,*cam)
        LB_(v,t,c['cant']+.03,c['point']-.05,"HE CAN'T TELL YOU",'THAT IT BURNS',None,RED);LB_(v,t,c['point'],c['just']-.04,"HE DOESN'T POINT",'',None,RED);LB_(v,t,c['just'],c['lookf']-.05,'HE GETS WARM','AND HE SMILES',None,GOLD)
        if t>=c['lookf']-.02:
            b=card(v,t-c['lookf'],'TEST RESULT:','LOOKS FINE',342)
            if t>c['test']-.2:cross(v,t-c['test']+.2,*b)
    elif t<c['cu']:                                           # hospital, however good he looks
        L=COT['a'];im=L[4 if blinkq(t,1.2) else int(t*3)%4].copy();cam=keys(t,[(c['under'],(150,214,1.12)),(c['hosp'],(158,206,1.18)),(c['how']-.1,(166,202,1.19)),(c['how']+.25,(168,170,1.55)),(c['cu'],(168,166,1.70))]);v,p=view(im,*cam)
        ruler(v,t,c['under']+.02,lp(.2,.42,ss(t,c['under']+.1,c['under']+.5)),26,(0,1) if t>c['under']+.5 else None,'7 WEEKS') if t<c['how']-.02 else None
        LB_(v,t,c['under']+.05,c['hosp']-.05,'UNDER 3 MONTHS','38 OR MORE',None,RED);LB_(v,t,c['hosp'],c['how']-.04,'HE GOES TO','HOSPITAL',None,BLU);LB_(v,t,c['how'],c['cu']-.03,'HOWEVER GOOD','HE LOOKS',None,GRN)
    elif t<c['at3']:                                          # urine, blood
        im=BENCH.copy();a=ss(t,c['cu'],c['cu']+.16);f=ss(t,c['cu']+.16,c['cu']+.72);b=ss(t,c['cb'],c['cb']+.16);g=ss(t,c['cb']+.14,c['cb']+.62);y0=262
        if .05<f<1:
            for j in range(4):u=(t*3.4+j/4)%1;bl_(im,104+2*math.sin(j*3),lp(60,y0+10,u*u),4.2,hx('b87410 f0bc3c fff2c0'),(80,40,6))
        d=PR['pot'][int(f*5.99)] if f<.99 or t<c['cu']+.80 else PR['potl'][min(2,int((t-c['cu']-.80)*22))];prop(im,d,104,lp(-120,y0,a) if a<1 else y0,.98)
        if b>0:
            x=226;d=PR['tube'][int(g*5.99)];prop(im,d,lp(360,x,b),232,1.0)
        cam=keys(t,[(c['cu'],(116,262,1.17)),(c['cb'],(124,256,1.24)),(c['cb']+.3,(152,250,1.12)),(c['at3'],(150,246,1.16))]);v,p=view(im,*cam);LB_(v,t,c['cu']+.03,c['cb']-.04,'CHECK HIS URINE','',None,GOLD);LB_(v,t,c['cb'],c['at3']-.03,'CHECK HIS BLOOD','',None,RED)
    elif t<c['full']:                                         # a younger baby
        L=COT['b'];im=L[int(t*2.4)%4].copy();drops(im,t);cam=keys(t,[(c['at3'],(150,214,1.12)),(c['full'],(166,200,1.20))]);v,p=view(im,*cam);ruler(v,t,-9,lp(.42,.13,ss(t,c['at3']+.05,c['at3']+.5)),26,(0,) if t>c['at3']+.5 else None,'')
        LB_(v,t,c['at3']+.04,c['full']-.04,'3 WEEKS OLD','OR LESS',None,RED)
    elif t<c['abx']:                                          # the full work up
        im=BENCH.copy()
        for j,(d,x,n) in enumerate(((PR['tube'][5],72,'BLOOD'),(PR['ur'],150,'URINE'),(PR['csf'],228,'SPINAL'))):
            k=ss(t,c['full']+.02+j*.20,c['full']+.18+j*.20)
            if k>0:prop(im,d,x,lp(-140,222,k),1.02)
        cam=keys(t,[(c['full'],(150,240,1.12)),(c['abx'],(150,232,1.17))]);v,p=view(im,*cam)
        for j,n in enumerate(('BLOOD','URINE','SPINAL')):
            if t>c['full']+.18+j*.20:x,y=p((72+j*78,80));txt(v,(int(x)+1,int(y)+1),n,VT(32),(10,8,20),'mm');txt(v,(int(x),int(y)),n,VT(32),(255,240,200),'mm')
        LB_(v,t,c['full']+.03,c['abx']-.03,'THE FULL WORK-UP','',None,BLU)
    elif t<c['lovely']:                                       # medicine in the vein
        im=vein(t,t-c['abx']-.05);cam=keys(t,[(c['abx'],(130,250,1.30)),(c['lovely'],(166,250,1.16))]);v,p=view(im,*cam);LB_(v,t,c['abx']+.03,c['lovely']-.03,'ANTIBIOTICS','INTO THE VEIN',None,GRN)
    else:                                                     # the smile again, then the pot
        s=c['send'];cl_=t<c['enjoy'];im=hero(t if t<DUR-1 else min(t,DUR),1,'c' if cl_ else 'h',.35,dx=0 if cl_ else DX,dy=6 if cl_ else DY,unit_=not cl_) if t<DUR-.36 else hero(t,1-ss(t,DUR-.36,DUR-.04),'h',.35)
        if t>s-.02:k=ss(t,s,s+.22);j=0 if t<c['last']+.0 else 1 if t<c['last']+.06 else 2;d=PR['potl'][j];x,y=lp(-70,92,k)-190*ss(t,DUR-.30,DUR-.05),332;prop(im,d,x,y,.72,False)
        cam=keys(t,[(c['lovely'],(150,268,1.32)),(c['enjoy']-.01,(150,262,1.12)),(c['enjoy'],(138,240,1.34)),(s,(150,258,1.16)),(DUR-.35,(150,258,1.16)),(DUR,(160,262,1.26))]);v,p=view(im,*cam)
        LB_(v,t,c['lovely']+.03,c['enjoy']-.04,"IT'S A LOVELY",'SMILE',None,GRN);LB_(v,t,c['enjoy'],s-.05,'ENJOY IT','',None,GRN);LB_(v,t,s,DUR-.12,'THEN SEND','THE URINE',None,GOLD)
    if c['bact']+.1<t<c['lookf'] or c['lookf']<=t<c['under']:bars(v,t,germs(t),c['bact']+.12)
    if c['how']<=t<c['cu']:bars(v,t,germs(t),c['how']+.02)
    if c['abx']<=t<DUR-.10:bars(v,t,germs(t),c['abx']+.02)
    return cuts(v,t,C,['so','because','older','but','imm','all','look','bact','frm','cant','lookf','under','cu','at3','full','abx','lovely','enjoy'])
def shake_(v,q,a):
    if q<0 or q>.6:return v
    dx,dy=shake(q,a);return np.roll(np.roll(v,int(dy),0),int(dx),1)
def drops(im,t):
    x,y=COT['cham'];
    u=(t*1.6)%1;bl_(im,x,y-6+u*16,3,hx('4aa8c0 a8e4f0 f4ffff'),(20,50,80))
SKYB=ramp(np.clip(.44+.07*N0+.10*N3+.05*N1+.16*np.sin(X/16)*(np.sin(X/16)>.0)-.0004*Y,0,.99),hx('2a1a04 5a3a0a 8c6014 bc8a26 deb448 f2d47c'),.85)
if __name__=='__main__':main('quietsmile',frame,DUR,sys.argv)
