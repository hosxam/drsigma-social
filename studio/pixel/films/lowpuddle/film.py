"""A perfect scar, a fever, and the lowest pocket of the belly."""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/lowpuddle']
from scen import *
C,DUR=cues('lowpuddle',dict(clean=('its clean',0,-.05),why=('so why',0,-.08),ten=('10 days',0,-.45),app=('his appendix',0,-.08),took=('they took',0,-.05),germs=('but a few',0,-.05),now=('now where',0,-.10),low=('to the lowest',0,-.06),belly=('in his belly',0,-.10),little=('a little',0,-.06),pocket=('in a pocket',0,-.06),wall=('so his body',0,-.08),ins=('and inside',0,-.06),pus=('puss',0,-.0) if 0 else ('that wall',0,.62),skin=('nothing shows',0,-.08),but=('but the pocket',0,-.10),press=('presses',0,-.05),wc=('so he keeps',0,-.08),fam=('his family',0,-.08),ate=('something',0,-.04),ward=('the ward',0,-.08),inn=('and the wound',0,-.06),look=('look underneath',0,-.08),ct=('a ct',0,-.08),bel=('belly and',0,-.05),abx=('antibiotics',0,-.10),rare=('rarely',0,-.04),needs=('puss needs',0,-.08),drain=('often',0,-.08),home=('home after',0,-.10),fev=('and the fever',0,-.05),dont=('dont wait',0,-.10),go=('go back',0,-.08),surg=('the surgeon',1,-.10),proud=('proud',1,-.05),floor=('the trouble',0,-.08),end=('floor',0,.32)),tail=1.0)
c=C;LOOP=DUR-.06
def tag(v,x,y,s):
    x=int(cl(x,len(s)*6+10,262-len(s)*6))
    for dx in(-2,0,2):
        for dy in(-2,0,2):txt(v,(x+dx,y+dy),s,VT(32),INK,'mm')
    txt(v,(x,y),s,VT(32),(255,240,214),'mm')
def hot(t):
    K=[(0,.16),(.36,.16),(.86,.95),(c['rare']-.3,.95),(c['rare'],.80),(c['needs']-.1,.93),(c['drain']+.35,.92),(c['home']-.25,.24),(c['fev'],.22),(c['fev']+.55,.93),(c['surg']-.02,.93),(c['surg'],.20),(DUR,.16)];return float(np.interp(t,*zip(*K)))+.012*sin(t*5)
def frame(t):
    t=float(t);big=0.
    if t<c['why']:                                         # the plaster comes off a perfect scar
        q=1-ss(t,.10,.42);im=skin(t);e=None
        fl=ss(t,.46,.80)
        if fl<1:
            if fl>0:
                b=skin(t);e=plaster(b,.02,lift=260*fl);im=b
            else:e=plaster(im,max(.001,q))
            handat(im,'pinch',(128,46),float(e[0])-2,float(e[1])+4,.62,-14 if fl==0 else -30,flip=False)
        v,p=view(im,*keys(t,[(0,(150,240,1.20)),(.45,(150,238,1.24)),(c['clean'],(146,240,1.34)),(c['clean']+.02,(146,238,1.60)),(c['why'],(148,238,1.95))]))
        if t>c['clean']:
            u=(t-c['clean'])*1.1%1.6
            for i in range(3):tick(v,64+i*50,64,(t-(c['clean'],c['clean']+.60,c['clean']+1.28)[i])/.22,1.)
        big=1-ss(t,1.,1.4);LB(v,t,.06,c['clean']-.03,'A SURGEON IS','PROUD OF THIS',None,GRNc);LB(v,t,c['clean'],c['why']-.04,'CLEAN, DRY','AND CLOSED',None,GRNc)
    elif t<c['app']:
        a=c['why'];im=face(t);v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['ten'],(150,236,1.26)),(c['app'],(150,226,1.44))]));calendar(v,(t-c['ten']+.15)/.75) if t>c['ten']-.15 else None
        LB(v,t,a+.02,c['ten']-.05,'WHY IS HE','BURNING UP AGAIN?');LB(v,t,c['ten'],c['app']-.04,'TEN DAYS','LATER?')
    elif t<c['now']:                                       # out it came, but not everything
        a=c['app'];b=a+.62;im,(x,y)=appendix(t,max(0,t-b),cl((t-c['took'])/.95) if t>c['took'] else 0);dx,dy=shake(t-b,8);z=keys(t,[(a,(150,250,1.16)),(b,(x-14,y-20,1.72)),(c['took']+.1,(x-14,y-10,1.52)),(c['germs'],(158,276,1.26)),(c['now'],(206,300,1.62))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        LB(v,t,a+.02,c['took']-.03,'HIS APPENDIX','HAD BURST',p(x,y) if t>b else None);LB(v,t,c['took'],c['germs']-.03,'THEY TOOK','IT OUT',None,GRNc);LB(v,t,c['germs'],c['now']-.04,'A FEW GERMS','STAYED BEHIND')
    elif t<c['belly']:                                     # upstairs spill, downstairs puddle
        a=c['now'];l=c['low'];run=ss(t,a+.30,l+1.02)*.5+.5*cl((t-a-.30)/(l+1.02-a-.30));n=min(len(WPTH)-1,int(run*len(WPTH)));im=stairs(t,run,ss(t,l+.7,c['belly']+.1),ss(t,a+.02,a+.34));y=WPTH[n][1]
        v,p=viewL(im,150,max(236,y-24),float(lp(1.10,1.22,ss(t,a,c['belly']))));LB(v,t,a+.03,l-.03,'WHERE DOES','SPILLED WATER GO?',None,BLU);LB(v,t,l,c['belly']-.04,'TO THE LOWEST','PLACE',None,BLU,40 if t>l+.35 and 0 else 366)
    elif t<c['wall']:                                      # the same thing inside him
        a=c['belly'];b=c['little'];k=c['pocket']
        if t<b:
            im,sc=inside(t,.0,kind='wide',drops=(t-a)/(k-a)*.9);x,y=pc(sc,-.034,.04);v,p=viewL(im,*keys(t,[(a,(205,300,.80)),(a+.5,(212,330,.90)),(b,(x-8,y-10,1.36))]))
            if t>a+.75:ring(v,*p(x,y),t,30,(120,220,250))
            LB(v,t,a+.02,c['little']-.72,'IN HIS BELLY','',None,BLU);LB(v,t,c['little']-.70,b-.02,"THAT'S THE",'PELVIS',None,BLU,366)
        else:
            lv=.030*float(ss(t,b+.05,k+.3));im,sc=inside(t,.0,level=lv,drops=lp(.35,1.6,(t-b)/(c['wall']-b)));x,y=pc(sc,-.034,.030);v,p=viewL(im,*keys(t,[(b,(196,250,1.0)),(k,(188,320,1.16)),(c['wall'],(x-4,y+6,1.62))]))
            LB(v,t,b+.02,k-.03,'DIRTY FLUID','SETTLES THERE',None,GOLD,40);LB(v,t,k,c['wall']-.04,'IN A POCKET','BY THE BOWEL',None,GOLD,40)
            tag(v,*p(*pc(sc,.012,.031)),'BLADDER')
            tag(v,*p(*pc(sc,-.054,.030)),'RECTUM')
    elif t<c['skin']:                                      # walled in, then full
        a=c['wall'];b=c['ins'];w=float(ss(t,a+.15,b-.15));pu=float(ss(t,b+.05,c['pus']+.35));pp=.42+.12*w+.46*float(ss(t,b,c['skin']));dx,dy=shake(t-(b-.15),3);im,sc=inside(t,pp,max(.02,w),pu,germs=6+int(6*pu),glow=.4*pu);x,y=pc(sc,-.036,.044);z=keys(t,[(a,(x,y+20,1.72)),(b,(x-4,y+14,1.44)),(c['skin'],(x,y+18,1.72))]);v,p=viewL(im,z[0]+dx,z[1]+dy,z[2])
        LB(v,t,a+.02,b-.03,'HIS BODY BUILDS','A WALL AROUND IT',None,GOLD,366);LB(v,t,b,c['skin']-.04,'AND INSIDE IT','PUS')
    elif t<c['but']:
        a=c['skin'];im=skin(t);v,p=view(im,*keys(t,[(a,(150,236,2.05)),(c['but'],(150,238,1.30))]));tick(v,58,72,(t-a-.35)/.22,1.2);LB(v,t,a+.02,c['but']-.04,'NOTHING SHOWS','ON THE SKIN',None,GRNc)
    elif t<c['wc']:                                        # it leans on the rectum
        a=c['but'];b=c['press'];u=max(0,t-b);pr=.98+.14*float(ss(t,b-.05,b+.25))+.03*sin(u*9)*(u>0);im,sc=inside(t,pr,1,1,germs=12,glow=.5,twitch=float(ss(t,b,b+.2)));x,y=pc(sc,-.050,.040);v,p=viewL(im,*keys(t,[(a,(150,250,1.02)),(b,(x,y,1.30)),(c['wc'],(x+14,y+6,1.62))]))
        if u>0:
            for i in range(3):
                q=(u*1.6+i/3)%1;X0,Y0=p(*pc(sc,-.060-.006*q,.052-.010*i));cv2.arrowedLine(v,(X0-22,Y0),(X0+int(6*q),Y0),INK,7,tipLength=.45);cv2.arrowedLine(v,(X0-22,Y0),(X0+int(6*q),Y0),(255,226,120),3,tipLength=.45)
        LB(v,t,a+.02,c['wc']-.04,'THE POCKET PRESSES','ON HIS RECTUM' ) if 0 else LB(v,t,a+.02,c['wc']-.04,'IT PRESSES','ON HIS RECTUM',p(*pc(sc,-.060,.030)))
    elif t<c['fam']:
        a=c['wc'];n=len(FOOD['wc']);im=FOOD['wc'][int(cl((t-a)/(c['fam']-a),0,.999)*n)];v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['fam'],(146,258,1.34))]));LB(v,t,a+.02,c['fam']-.04,'SO HE KEEPS','RUNNING THERE',None,GOLD)
    elif t<c['ward']:
        a=c['fam'];b=c['ate'];im=FOOD['plate'][int(cl((t-a-.35)/.35)*6)].copy()
        for i in range(3):
            for j in range(24):yy=int(200-j*4-((t*22+i*9)%8));xx=int(112+i*24+5*sin(j*.35+t*2.6+i));im[yy-1:yy+1,xx:xx+2]=(im[yy-1:yy+1,xx:xx+2]*.6+np.array([250,240,226])*.4).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['ward'],(150,232,1.32))]));r=card(v,t-b+.05,'SOMETHING','HE ATE',250);cross(v,t-c['ward']+.62,*r);LB(v,t,a+.02,b-.1,'HIS FAMILY','BLAMES DINNER') if 0 else LB(v,t,a+.02,c['ward']-.04,'HIS FAMILY','THINKS IT IS...')
    elif t<c['look']:                                      # torch and lens, on the wrong floor
        a=c['ward'];b=c['inn'];im=skin(t);gx,gy=150+16*sin((t-a)*1.7),236+9*sin((t-a)*2.3+1);d=np.hypot(X-gx,Y-gy);k=d>74;im[k]=(im[k]*np.array([.34,.36,.52])).astype(np.uint8);k=(d>66)&(d<=74)&(RIM<.5);im[k]=(im[k]*np.array([.34,.36,.52])).astype(np.uint8)
        L=46;k=d<L;f=1.55;m=cv2.remap(SKIN,(gx+(X-gx)/f).astype(np.float32),(gy+(Y-gy)/f).astype(np.float32),0);im[k]=m[k];cv2.ellipse(im,(int(gx),int(gy)),(L+3,L+3),0,0,360,INK,9);cv2.ellipse(im,(int(gx),int(gy)),(L+3,L+3),0,0,360,(206,214,230),5);cv2.ellipse(im,(int(gx),int(gy)),(L-7,L-7),0,196,250,(255,255,255),2)
        g=np.array([gx,gy])+np.array([.72,.70])*(L+6);h=g+np.array([.72,.70])*66;cv2.line(im,tuple(int(q) for q in g),tuple(int(q) for q in h),INK,15);cv2.line(im,tuple(int(q) for q in g),tuple(int(q) for q in h),(70,60,120),10);handat(im,'pinch',(128,60),h[0]-10,h[1]-12,.78,-10)
        v,p=view(im,*keys(t,[(a,(158,250,1.14)),(b,(156,246,1.22)),(c['look'],(150,240,1.42))]));r=card(v,t-a-.15,"IT'S THE",'WOUND',44);cross(v,t-b-.62,*r);LB(v,t,a+.02,b-.03,'THE WARD STARES','AT THE WOUND');LB(v,t,b,c['look']-.04,'THE WOUND','IS INNOCENT',None,GRNc)
    elif t<c['abx']:
        a=c['look'];b=c['ct'];e=c['bel']
        if t<b+.42:
            im=REST['scan'][int(cl(ss(t,a+.05,b+.40)*9.99,0,9))].copy();v,p=view(im,*keys(t,[(a,(150,270,1.12)),(b+.42,(160,262,1.30))]));LB(v,t,a+.02,b+.36,'LOOK','UNDERNEATH',None,BLU)
        else:
            s=b+.42;hl=float(ss(t,e-.10,e+.25));im,ctr=ctside(t,1.,hl);sw=(t-s)/(e-s);v,p=viewL(im,*keys(t,[(s,(205,330,.74)),(e,(212,350,.86)),(c['abx'],(ctr[0]-10,ctr[1]-8,1.60))]))
            if sw<1:y=int(lp(30,440,sw));v[y:y+2]=(120,226,250);v[y+2:y+12]=np.minimum(255,v[y+2:y+12].astype(int)+np.array([10,40,54])).astype(np.uint8)
            if hl>.5:ring(v,*p(*ctr),t,int(40*lp(.8,1.5,ss(t,e,c['abx']))),(255,206,90))
            LB(v,t,s-.02,e-.03,'CT SCAN WITH','CONTRAST',None,BLU);LB(v,t,e,c['abx']-.04,'BELLY AND','PELVIS',None,BLU);txt(v,(12,30),'CONTRAST CT',VT(32),(170,214,232))
    elif t<c['needs']:
        a=c['abx'];im,sc=inside(t,1.,1,1,germs=12,glow=.35,abx=1.);x,y=pc(sc,-.036,.046);v,p=viewL(im,*keys(t,[(a,(x-20,y-30,1.10)),(c['needs'],(x-4,y-6,1.46))]));LB(v,t,a+.02,c['rare']-.03,'ANTIBIOTICS','ALONE',None,BLU);LB(v,t,c['rare'],c['needs']-.04,'RARELY','CLEAR IT')
    elif t<c['home']:                                      # guided by the scan, a way out
        a=c['needs'];b=c['drain']
        if t<b:im,ctr,e=ctaxial(t,ss(t,a+.12,b-.12));v,p=viewL(im,*keys(t,[(a,(180,262,.98)),(b,(ctr[0]+26,ctr[1]+10,1.70))]));txt(v,(12,30),'CT GUIDED',VT(32),(170,214,232));LB(v,t,a+.02,b-.04,'PUS NEEDS','A WAY OUT',None,GOLD)
        else:
            em=float(ss(t,b+.30,c['home']-.15));im,sc=inside(t,lp(1.,.56,em),1,lp(1.,.0,em),germs=int(12*(1-em)),drain=(1.,float(em<.97)),glow=.3*(1-em));x,y=pc(sc,-.044,.036);v,p=viewL(im,*keys(t,[(b,(x,y+16,1.30)),(c['home'],(x-6,y+10,1.62))]));LB(v,t,b+.02,c['home']-.04,'OFTEN','A THIN DRAIN',p(*DP(sc)),GRNc,366)
    elif t<c['dont']:
        a=c['home'];f=c['fev'];n,l,_=REST['bed'][int((t*1.3)%3)];w=float(ss(t,f-.1,f+.25));im=np.clip(n.astype(int)+(l*(.95*w)).astype(int),0,255).astype(np.uint8);hx_,hy_=REST['head'];v,p=view(im,*keys(t,[(a,(150,270,1.12)),(f,(156,280,1.24)),(c['dont'],(hx_-6,hy_+16,1.95))]))
        if w>0:
            X0,Y0=p(hx_,hy_)
            for i in range(5):q=(t*1.1+i/5)%1;xx=X0-20+i*10+4*sin(t*5+i);yy=Y0-16-34*q;cv2.line(v,(int(xx),int(yy)),(int(xx+3*sin(t*6+i*2)),int(yy-7)),(255,120,70) if q<.6 else (190,80,80),2)
        LB(v,t,a+.02,f-.03,'HOME AFTER','SURGERY',None,BLU);LB(v,t,f,c['dont']-.04,'AND THE FEVER','COMES BACK?')
    elif t<c['go']:
        a=c['dont'];r=.62*float(ss(t,a+.25,a+.8));im=skin(t,r);v,p=view(im,*keys(t,[(a,(150,240,1.26)),(c['go'],(150,238,1.62))]));x,y=p(150,236);cross(v,t-a-.98,x-74,y-52,148,104);LB(v,t,a+.02,c['go']-.04,"DON'T WAIT FOR",'A RED SCAR')
    elif t<c['surg']:
        a=c['go'];im=MAN['hosp'].copy();k=np.hypot((X-150)/70,(Y-396)/40);q=(k<1)&(RIM<.30*(1-k));im[q]=(255,236,170);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['surg'],(150,318,2.05))]));LB(v,t,a+.02,c['surg']-.03,'GO BACK IN','TODAY',None,RED)
    elif t<c['end']:                                       # upstairs perfect, one floor down the puddle
        a=c['surg'];f=c['floor'];g=float(ss(t,f+.02,f+.80));im=stairs(t,1.,1.,-1,1.,1.);v,p=viewL(im,*[float(q) for q in(lp(132,110,g),lp(lp(160,176,ss(t,a,f)),716,g),lp(lp(1.5,1.62,ss(t,a,f)),1.42,g))])
        if g<.5:tick(v,*p(196,186),(t-c['proud'])/.22,1.3)
        elif t>f+.75:ring(v,*p(88,722),t,46,(255,214,110))
        LB(v,t,a+.02,f-.03,'THE SURGEON CAN','STILL BE PROUD',None,GRNc);LB(v,t,f,c['end']-.02,'THE TROUBLE WAS','ONE FLOOR DOWN',None,RED,300 if g>.5 and 0 else 366)
    else:                                                  # the plaster goes back on, and round again
        a=c['end'];q=float(ss(t,a+.12,a+.62));im=skin(t);e=plaster(im,max(.02,q));o=float(ss(t,LOOP-.30,LOOP-.02))
        handat(im,'pinch',(128,46),float(e[0])-2,float(e[1])+4,.62,-14)
        v,p=view(im,*keys(t,[(a,(148,238,1.42)),(LOOP,(150,240,1.20))]))
    fever(v,t,hot(t),*((28,262) if c['ward']<=t<c['look'] else (240,122)),big=big)
    return cuts(v,t,C,['why','app','now','belly','little','skin','but','wc','fam','ward','look','abx','needs','drain','home','dont','go','surg','end'])
DP=lambda sc:pc(sc,-.070,.022)
if __name__=='__main__':main('lowpuddle',frame,DUR,sys.argv)
