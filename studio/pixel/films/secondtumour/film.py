"""Before her thyroid comes out, look for the second tumour. The blood pressure bar is the score."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/secondtumour']
from scen import *
C,DUR=cues('secondtumour',dict(why=('so why',0,-.06),kid=('her kidneys',0,-.02),cancer=('her cancer',0,-.10),common=('isnt the',0,-.04),med=('its called',0,-.08),mcan=('medullary',0,-.02),four=('and in',0,-.08),one4=('one in four',0,-.04),runs=('it runs',0,-.06),now=('now the',0,-.08),grow=('can grow',0,-.08),second=('second',0,-.04),notn=('not in the neck',0,-.06),down=('down here',0,-.10),gland=('in the gland',0,-.04),sits=('sits on',0,-.06),makes=('and that gland',0,-.08),adr=('adrenaline',0,-.20),pic=('so picture',0,-.10),table=('on the table',0,-.05),nob=('nobody',0,-.08),emp=('and it',0,-.04),empt=('empties',0,-.08),blood=('into her',0,-.02),clamp=('her vessels',0,-.10),cl2=('clamp down',0,-.04),pres=('and her',0,-.08),roof=('through',0,-.02),roof2=('the roof',0,-.02),over=('over a',0,-.06),so=('so find',0,.04),find=('find it',0,-.06),bef=('before',0,-.08),test=('one test',0,-.10),bl=('blood or',0,-.24),ur=('urine',0,-.18),call=('called',1,-.02),left=('theyre what',0,-.10),leaves=('leaves',0,-.06),clear=('clear',0,-.10),go=('go ahead',0,-.06),notc=('not clear',0,-.10),then=('then that',0,-.06),treat=('treated first',0,-.10),comes=('and comes',0,-.06),neck=('the neck can',0,-.08),wait=('can wait',0,-.02),gene=('and test',0,-.08),what=('whatever',0,-.06),fam=('her family',0,-.10),may=('may need',0,-.04),two=('two glands',0,-.10),one=('one gene',0,-.08),check=('check the',0,-.10),quiet=('quiet',0,-.04)),tail=1.05)
c=C;PU=(196,60,160)
def L_(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=366,d=.04):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-d,s1,s2,ptr,acc,y)
V_=lambda im,t,ks,sh=(0,0):(lambda z:view(im,z[0]+sh[0],z[1]+sh[1],z[2]))(keys(t,ks))
def bp(t):return float(np.interp(t,[0,c['blood'],c['clamp'],c['cl2'],c['pres'],c['roof'],c['roof2']+.1],[.34,.34,.42,.55,.72,.90,1.06]))
HAND_IN=(.24,.44)
def whatif(t):
    """19 to 28 s: the bad version, seen in blue; also played backwards"""
    if t<c['nob']:
        a=c['pic'];d=TH['close']
        if t<c['table']-.28:
            im=theatre(t,1,None);v,p=V_(im,t,[(a,(150,250,1.12)),(c['table'],(120,266,1.5))])
        else:im=closeup(t);v,p=V_(im,t,[(c['table']-.28,(120,210,1.5)),(c['nob'],(150,232,1.2))])
        v=blue(v)
    elif t<c['emp']:                                          # through the drape: nobody knows
        a=c['nob'];im=closeup(t);v,p=V_(im,t,[(a,(150,232,1.2)),(c['emp'],(196,250,1.34))]);v=blue(v);r=54*ss(t,a+.10,a+.34);lens(v,190,196,r,kidney(t,1,bg=BGA),.80,AD['pt']['t'][0],AD['pt']['t'][1]+22,(255,150,226))
    elif t<c['blood']:
        a=c['emp'];v,p=V_(kidney(t,1-.10*ss(t,a,c['blood']),leak=ss(t,a+.05,a+.40),loose=ss(t,a+.2,c['blood'])),t,[(a,(164,150,2.1)),(c['blood'],(130,190,1.35))],shake(t-c['empt'],5));v=cold(v)
    elif t<c['clamp']:
        a=c['blood'];v,p=V_(medulla(t,(t-a)*1.7),t,[(a,(150,262,1.35)),(c['clamp'],(150,266,1.14))]);v=cold(v)
    elif t<c['pres']:
        k=ss(t,c['cl2'],c['cl2']+.30);v,p=V_(ring(t,k),t,[(c['clamp'],(150,226,1.2)),(c['cl2'],(150,226,1.24)),(c['cl2']+.3,(150,224,1.42)),(c['pres'],(150,224,1.46))],shake(t-c['cl2']-.12,7));v=cold(v)
    elif t<c['over']:
        a=c['pres'];b=c['roof'];q=t-b-.10;top=float(np.interp(t,[a,b+.10,b+.45,c['over']],[900,376,150,126]));im=tower(t,top,q);cy=np.interp(t,[a,b,b+.4,c['over']],[790,520,262,255]);y0=int(cl(cy-260,0,TWH-H));v,p=view(im[y0:y0+H],150+shake(q,10)[0],260+shake(q,10)[1],1.14 if q<0 else 1.14+.06*math.exp(-q*5));v=cold(v)
    else:
        a=c['over'];im=closeup(t);v,p=V_(im,t,[(a,(150,240,1.15)),(c['so'],(176,216,1.75))]);v=blue(v);x,y=p(*NP);lens(v,min(x+6,190),y,38*ss(t,a+.10,a+.34),neck(t,1.,.7),.62,NK['pt']['nod'][0]-14,NK['pt']['nod'][1]-12,(255,150,226))
        if int(t*7)%2:edge(v,(224,40,60))
    return v
def cuptag(v,p,t,t0):
    if t<t0:return
    x,y=p(199,272);n=int((t-t0)*40);txt(v,(x,y),'METANEPHRINES'[:n],SK,(60,30,110),'mm')
    x,y=p(85,150);n=ss(t,t0,t0+.12);w=int(44*n);v[y-13:y+13,x-w-1:x+w+1]=(20,24,36);v[y-12:y+12,x-w:x+w]=(246,248,240);txt(v,(x+1,y),'METANEPHRINES'[:int((t-t0)*40)],SK,(60,30,110),'mm')
NP=TH['pt']['close']['neck']
def closeup(t):
    d=TH['close'];im=d['on'].copy();b=.5-.5*math.cos(t*2*math.pi/2.4)                      # the drape rises with each breath
    k=d['drape'];y=(Y+2.2*b*np.clip((X-150)/90,0,1)*np.clip((330-Y)/80,0,1)).astype(np.float32);w=cv2.remap(d['on'],X.astype(np.float32),y,0,borderMode=cv2.BORDER_REPLICATE);im[k]=w[k];dust(im,t);return im
def frame(t):
    t=float(t)
    if t<c['why']:                                            # lights snap on, a hand stops the tray
        on=1. if .07<t<.13 or t>.17 else 0.;h=ss(t,*HAND_IN)**1.6;q=t-HAND_IN[1]+.02;im=hook(t,on,h,math.exp(-q*7) if q>0 else 0)
        v,p=V_(im,t,[(0,(150,262,1.12)),(HAND_IN[1],(150,266,1.14)),(.9,(146,276,1.26)),(c['why'],(148,262,1.16))],shake(q,9));L_(v,t,.62,'why','HER THYROID','COMES OUT TODAY',None,GRN,26)
    elif t<c['cancer']:
        a=c['why'];b=c['kid'];im=surg(t+.45,'sur',3 if t>b-.5 else 2 if t>a+.55 else 0);v,p=V_(im,t,[(a,(140,186,1.62)),(b,(140,206,1.34)),(c['cancer'],(142,214,1.24))])
        r=60*ss(t,b-.14,b+.10)
        if r>4:w=BB[470:470+300];w=w.copy();lens(v,202,270,r,w,.62,150,155,(255,220,130))
        L_(v,t,'why','cancer','SO WHY ASK ABOUT','HER KIDNEYS?',None,GOLD)
    elif t<c['med']:
        a=c['cancer'];g=ss(t,a+.15,c['common']+.4);v,p=V_(neck(t,g,g),t,[(a,(150,250,1.12)),(c['med'],(182,268,1.9))]);L_(v,t,'cancer','med','NOT THE','COMMON KIND',p(*NK['pt']['nod']),PU)
    elif t<c['four']:
        a=c['med'];g=ss(t,a+.10,c['four']-.1);v,p=V_(tissue(t,g),t,[(a,(152,232,2.3)),(c['mcan'],(152,232,1.9)),(c['four'],(152,250,1.14))]);L_(v,t,'med','four','MEDULLARY CANCER','',p(152,232),PU)
    elif t<c['now']:                                          # one in four carries it
        a=c['four'];im=CUR.copy();pos=[(14,52),(156,52),(14,222),(156,222)];hit=ss(t,c['one4'],c['one4']+.18)
        for i,k in enumerate(('sis','aunt','mum','her')):
            u=ss(t,a+.02+i*.06,a+.22+i*.06)
            if u<=0:continue
            me=k=='her';x,y=pos[i];y=y+(1-u)*260;bust(im,k,x,y,t,1.,0,1.,None if me or hit<.5 else ((16,40,50),.45),fr=MAG if me and hit>.5 else (226,226,208))
        if hit>0:glow(im,222,300,104,.55*hit*(.7+.3*math.sin(t*7)))
        if t>c['runs']:q=ss(t,c['runs'],c['runs']+.5);thread(im,bez([(222,232),(227,222),(217,210),(222,196)],16),t,0,1);thread(im,np.array([(222,520),(222,384)]),t,1-q,1.)
        dust(im,t);v,p=V_(im,t,[(a,(150,226,1.10)),(c['runs'],(150,230,1.10)),(c['now'],(200,280,1.42))]);L_(v,t,'one4','runs','ABOUT','1 IN 4',None,PU);L_(v,t,'runs','now','IT RUNS IN','THE FAMILY',None,PU)
    elif t<c['notn']:
        a=c['now'];im,(gx,gy)=helix(t,ss(t,a+.15,a+.4));v,p=V_(im,t,[(a,(150,250,1.12)),(c['grow'],(gx,gy+20,1.7)),(c['second'],(gx,gy+16,1.9)),(c['notn'],(gx,gy,3.4))]);L_(v,t,'now','grow','ONE GENE','BEHIND IT',None,PU);L_(v,t,'grow','notn','CAN GROW A','SECOND TUMOUR',None,PU)
    elif t<c['sits']:                                         # ride the thread down
        a=c['notn'];d=c['down'];g=c['gland'];y0=float(np.interp(ss(t,d,g+.05),[0,1],[96,340]));th=lp(.06,1,ss(t,a+.2,g+.05));g2=ss(t,g-.02,g+.40);im=body(t,y0,1,g2,th);ty=_tp[1]-y0;ay=_ap[1]-y0
        v,p=V_(im,t,[(a,(_tp[0],ty,2.2)),(d,(_tp[0]-6,ty+10,1.5)),(lp(d,g,.5),(160,260,1.12)),(g,(186,ay+30,1.3)),(c['sits'],(200,ay+36,1.75))]);L_(v,t,'notn','down','NOT IN','THE NECK',p(_tp[0],ty),PU);L_(v,t,'down','sits','DOWN HERE','',p(_ap[0],ay) if t>g+.1 else None,PU)
    elif t<c['makes']:
        a=c['sits'];x,y=AD['pt']['t'];v,p=V_(kidney(t,.9),t,[(a,(x,y+30,1.9)),(c['makes'],(166,222,1.18))]);L_(v,t,'sits','makes','THE GLAND ON TOP','OF THE KIDNEY',p(x+4,y+36),GOLD)
    elif t<c['pic']:
        a=c['makes'];v,p=V_(medulla(t,-1),t,[(a,(150,250,2.0)),(c['pic'],(150,262,1.22))]);L_(v,t,'makes','pic','IT MAKES','ADRENALINE',None,GOLD)
    elif t<c['so']:
        v=whatif(t);hud(v,t,c['emp'],bp(t));L_(v,t,'pic','nob',"SHE'S ASLEEP",'ON THE TABLE',None,BLUE);L_(v,t,'nob','emp','NOBODY KNOWS',"IT'S THERE",None,PU);L_(v,t,'empt','clamp','IT EMPTIES','INTO HER BLOOD',None,GOLD);L_(v,t,'clamp','pres','HER VESSELS','CLAMP DOWN',None,RED);L_(v,t,'pres','over','HER PRESSURE GOES','THROUGH THE ROOF',None,RED);L_(v,t,'over','so','ALL OVER A LUMP','IN HER NECK',None,RED)
    elif t<c['find']+.06:                                     # rewind
        a=c['so'];u=cl((t-a)/(c['find']+.06-a));tt=lp(c['so']-.03,c['pic']+.1,u);v=whatif(tt);v=cv2.resize(cv2.resize(v,(VW//2,VH),interpolation=0),(VW,VH),interpolation=0)
        for y in range(int(t*900)%40,VH,40):v[y:y+7]=np.roll(v[y:y+7],int(14*math.sin(y+t*50)),1);v[y:y+2]=(214,236,255)
        for i in(0,1):cv2.fillPoly(v,[np.array([(150+i*34,60),(150+i*34,96),(120+i*34,78)],np.int32)],(246,241,226))
    elif t<c['test']:
        a=c['find']+.06;b=c['bef'];im=hook(t,1,ss(t,b+.10,b+.30)**1.6,math.exp(-(t-b-.28)*7) if t>b+.28 else 0);v,p=V_(im,t,[(a,(150,250,1.12)),(c['test'],(150,262,1.2))],shake(t-b-.28,6));x=card(v,t-a+.02,'OPERATE','NOW',146);cross(v,t-b-.17,*x);L_(v,t,b+.12,'test','FIND IT FIRST','',None,GRN)
    elif t<c['left']:
        a=c['test'];q2=t-c['ur'];im=tests(t,t-a-.02,q2);k=c['call'];nametag(im,150,300 if 0 else 206,214,'',0)
        v,p=V_(im,t,[(a,(100,236,1.35)),(c['ur'],(120,236,1.22)),(c['ur']+.2,(150,240,1.12)),(c['left'],(150,240,1.18))]);cuptag(v,p,t,k);L_(v,t,'test','bl','ONE TEST','',None,GRN);L_(v,t,'bl','call','BLOOD','OR URINE' if t>c['ur']-.1 else '',None,GRN)
        L_(v,t,'call','left','METANEPHRINES','',None,PU)
    elif t<c['clear']:
        a=c['left'];q=cl((t-a)/(c['clear']-a))
        if t<c['leaves']+.42:v,p=V_(leftover(t,(t-a)/(c['leaves']+.42-a)*.86),t,[(a,(150,218,2.0)),(c['leaves']+.42,(150,226,1.35))])
        else:v,p=V_(tests(t,9,9,ss(t,c['leaves']+.40,c['leaves']+.62)),t,[(c['leaves']+.42,(150,240,1.3)),(c['clear'],(150,240,1.14))])
        if t>c['leaves']+.42:cuptag(v,p,t,0)
        L_(v,t,'left','clear','WHAT ADRENALINE','LEAVES BEHIND',None,GRN)
    elif t<c['treat']:                                        # two doors
        a=c['clear'];g=c['go'];n=c['notc'];th=c['then'];la=ss(t,a+.04,a+.12)
        if t<n:i=int(round(3*ss(t,g,g+.34)));im=doors(t,i,la,0);cam=[(a,(150,226,1.12)),(g,(140,226,1.16)),(n,(92,240,1.62))]
        else:k=ss(t,th-.05,th+.25);i=(4+int(round(2*k))) if k>.12 else 0;im=doors(t,i,0,ss(t,n+.04,n+.12));cam=[(n,(200,226,1.3)),(th,(208,226,1.3)),(c['treat'],(236,236,2.2))]
        z=keys(t,cam);v,p=view(im,*z)
        for (x,y),s,on in zip(PR['sg'],('CLEAR','NOT CLEAR'),(t<n,t>=n)):
            X0,Y0=p(x,y);w=9*13 if s!='CLEAR' else 66
            if z[2]<1.7:txt(v,(X0+1,Y0),s,VT(32),(10,24,30) if on else (150,170,170),'mm')
        L_(v,t,'go','notc','GO AHEAD','',None,GRN);L_(v,t,'then','treat','THIS TUMOUR','FIRST',None,AMB)
    elif t<c['neck']:
        a=c['treat'];b=c['comes'];x,y=AD['pt']['t'];s=ss(t,a+.05,b-.1);u=ss(t,b+.10,c['neck']+.10);im=kidney(t,1,out=u,calm=.9*s,shut=s,lift=(26*u,-190*u*u))
        v,p=V_(im,t,[(a,(x,y+16,1.9)),(b,(x,y+20,1.6)),(c['neck'],(166,206,1.16))]);L_(v,t,'treat','comes','TREATED FIRST','',None,AMB);L_(v,t,'comes','neck','AND COMES OUT','FIRST',None,AMB)
    elif t<c['gene']:
        a=c['neck'];im=neck(t,1.,.25);v,p=V_(im,t,[(a,(172,264,1.7)),(c['gene'],(150,250,1.14))]);v=blue(v,.20*ss(t,c['wait'],c['wait']+.2));x,y=p(*NK['pt']['nod']);r=int(24+3*math.sin(t*5));cv2.circle(v,(x,y),r+1,(20,8,24),4);cv2.circle(v,(x,y),r+1,(255,214,240),2);L_(v,t,'neck','gene','THE NECK','CAN WAIT',(x,y+r),PU)
    elif t<c['fam']:
        a=c['gene'];im,(gx,gy)=helix(t,ss(t,a+.45,a+.65),lp(-.05,1.15,cl((t-a-.1)/1.0)),BGP);v,p=V_(im,t,[(a,(150,250,1.12)),(c['what'],(150,250,1.2)),(c['fam'],(gx,gy,1.7))]);L_(v,t,'gene','what','TEST HER','FOR THE GENE',None,GRN);L_(v,t,'what','fam','WHATEVER','IT SHOWS',None,GRN)
    elif t<c['two']:
        a=c['fam'];k=ss(t,a+.08,c['may']+.25);v,p=V_(tree(t,k,1. if t>c['may'] else 0),t,[(a,(150,190,1.9)),(c['may'],(150,222,1.14)),(c['two'],(150,220,1.11))]);qm(v,p,t,c['may']+.10);L_(v,t,'fam','two','HER FAMILY MAY','NEED TO KNOW',None,GOLD)
    elif t<c['check']:                                        # both glands, one thread
        a=c['two'];b=c['one'];A=TB_[int(t*10)%4];s=lp(1.16,1.0,ss(t,a,b+.4));z=cv2.resize(A,None,fx=s*.9,fy=s*.9,interpolation=0);h,w=z.shape[:2];x0=(w-VW)//2 if w>=VW else 0;v=np.zeros((VH,VW,3),np.uint8);y0=int(cl(lp(250,205,ss(t,a,b+.4))*s*.9,0,h-VH));cw=min(w,VW);ox=(VW-cw)//2;v[:]=(3,18,22);v[:,ox:ox+cw]=z[y0:y0+VH,(w-cw)//2:(w-cw)//2+cw]
        for i,q in enumerate((_tp,_ap)):
            f=t-a-.12-.22*i
            if 0<f<.6:X0=int((q[0]*s*.9)-(w-cw)//2+ox);Y0=int(q[1]*s*.9-y0);cv2.circle(v,(X0,Y0),int(10+60*f),(255,220,246),2)
        L_(v,t,'two','one','TWO GLANDS','',None,PU);L_(v,t,'one','check','ONE GENE','',None,PU)
    else:                                                     # the hand lifts: back to the start
        a=c['check'];e=DUR-.62;h=1-ss(t,e,e+.36);on=1. if t<DUR-.10 else 0.;im=hook(t,on,h,0);v,p=V_(im,t,[(a,(140,276,1.34)),(DUR-.05,(150,262,1.12))])
        r=46*ss(t,c['quiet']-.05,c['quiet']+.15)*(1-ss(t,e,e+.15));lens(v,204,196,r,kidney(t,1),.68,AD['pt']['t'][0],AD['pt']['t'][1]+20,(255,150,226));L_(v,t,'check',DUR-.40,'CHECK','THE QUIET ONE',None,PU,26)
    return cuts(v,t,C,['why','cancer','med','four','now','notn','sits','makes','pic','nob','emp','blood','clamp','pres','over','so','test','left','clear','treat','neck','gene','fam','two','check'])
from scen import _tp,_ap
TB_=cache('whole',lambda:[body_full(i/10) for i in range(4)])
if __name__=='__main__':main('secondtumour',frame,DUR,sys.argv)
