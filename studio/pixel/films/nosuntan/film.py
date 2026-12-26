"""No sun, bronze skin: the iron gate that never shuts (haemochromatosis)."""
import sys;sys.path[:0]=['/home/claude/px/vid/nosuntan','/home/claude/px']
from scen import *
import scen as SC;globals().update({k:v for k,v in vars(SC).items() if not k.startswith('__')})
C,DUR=cues('nosuntan',dict(works=('he works',0,-.05),so=('so where',0,-.06),tan=('that tan',0,0),fifty=('hes 50',0,-.10),tired=('hes tired',0,-.04),kn=('his knuckles',0,-.10),last=('and last',0,-.10),dia=('diabetes',0,-.05),go=('go down',0,-.12),where=('where the',0,-.06),way=('iron has',0,-.06),noway=('it has no',0,-.05),guard=('so theres',0,-.10),horm=('a hormone',0,-.10),called=('called',0,-.06),when=('when you',0,-.10),shuts=('it shuts',0,0),born=('he was born',0,-.10),hardly=('hardly',0,-.05),stays=('so the gate',0,-.10),open_=('open a',0,0),little=('a little',0,-.06),day=('day after',0,-.06),dec=('for decades',0,-.08),land=('it has to',0,-.10),skin=('in the skin',0,-.10),bron=('it looks',0,0),panc=('in the pancreas',0,-.10),sug=('the sugar',0,-.05),liver=('in the liver',0,-.08),dam=('it damages',0,-.10),name=('its called',0,-.10),haem=('hemochromatosis',0,-.06),chk=('so check',0,-.10),fer=('ferritin',0,-.08),tra=('and his',0,-.02),treat=('the treatment',0,-.10),take=('take blood',0,-.05),ag=('again and',0,-.02),new=('new blood',0,-.10),uses=('uses up',0,0),test=('and test',0,-.08),sun=('it was never',0,-.10),gate=('it was the',0,-.10)),tail=1.05)
c=C;LOOP=DUR-.34;WIPE=.34
gx,gy=GP['gate'];px_,py_=GP['post']
STREAM=lambda t,**k:beads(t,5.2,-9,**k)
def frame(t):
    if t<c['fifty'] or t>=LOOP:                                     # ---- January, office, the tan wipes across him
        if t>=LOOP:t2=t-LOOP;im=office(t,0);v,p=viewL(im,119,226,1.95);return cuts(v,t,dict(L=LOOP),['L'])
        q=cl((t-WIPE)/.55);k=0. if q<=0 else np.clip((q*1.5-(np.mgrid[0:520,0:300][1]-85)/70.*.95)*4,0,1) if q<1 else 1.
        s=c['so'];i=3 if t>s+.5 else 2 if blink(t+.3)<.5 else 0;co=None;dx=0
        if t>s:co=int(round(8*ss(t,s+.18,c['tan']-.05)));dx=int(lp(120,0,ss(t,s,s+.40)))
        im=office(t,i,co,k,cdx=dx);v,p=viewL(im,*keys(t,[(0,(119,226,1.95)),(.9,(122,222,1.88)),(c['works'],(140,200,1.42)),(s,(150,190,1.30)),(c['tan'],(158,164,1.40)),(c['fifty'],(156,168,1.48))]))
        if 0<q<1:                                                     # a thin bright edge rides with the wipe
            x=85+int(q*1.5*70/.95);X=p(x,0)[0];y0,y1=p(0,165)[1],p(0,250)[1]
            if 0<X<VW-2:e=np.zeros((VH,VW),bool);e[max(0,y0):y1,max(0,X-1):X+1]=True;v[e&(BB(VH,VW)<.6)]=(255,226,150)
        LB(v,t,.04,c['works']-.03,"IT'S JANUARY",'',None,CY);LB(v,t,c['works'],s-.03,'HE WORKS','IN AN OFFICE',None,CY);LB(v,t,s,c['fifty']-.03,'SO WHERE DID HE','GET THAT TAN?',None,RUST)
    elif t<c['kn']:                                                   # ---- fifty, tired
        a=c['fifty'];k=ss(t,c['tired']-.05,c['tired']+.35);im=face(FACE,t,SOFT,1.,int(6*k),open=((blink(t)*(1-.55*k)),)*2,brow=-.2-.6*k,mouth=.0,pain=.25*k,gaze=(0,-1.6*k));v,p=viewL(im,150,lp(262,256,k),lp(1.14,1.26,ss(t,a,c['kn'])))
        LB(v,t,a+.02,c['tired']-.03,"HE'S FIFTY",'',None,AMB);LB(v,t,c['tired'],c['kn']-.03,"HE'S TIRED",'',None,AMB)
    elif t<c['last']:                                                 # ---- index and middle knuckles
        a=c['kn'];im,mc=hand(int(round(2-2*math.cos((t-a)*5.2))),t,1.,.45+.45*math.sin((t-a)*7-1));v,p=viewL(im,*keys(t,[(a,(150,250,1.14)),(c['last'],(168,196,1.55))]))
        LB(v,t,a+.02,c['last']-.03,'HIS KNUCKLES','ACHE',p(*mc[0]),RED)
    elif t<c['go']:                                                   # ---- last month's page
        a=c['last'];v=WARM[:VH,:VW].copy();q=ss(t,a,a+.18);y=int(lp(-300,44,q))+int(2*math.sin(t*2));x,w,h=35,200,250;y0=max(0,y);v[y0+6:max(0,y+h+6),x+8:x+w+8]=(v[y0+6:max(0,y+h+6),x+8:x+w+8]*.5).astype(np.uint8);v[max(0,y-3):max(0,y+h+3),x-3:x+w+3]=INK;v[y0:max(0,y+h),x:x+w]=(248,243,232);v[y0:max(0,y+48),x:x+w]=(176,34,62)
        if y>10:
            txt(v,(x+w//2,y+25),'DECEMBER',VT(48),(255,240,230),'mm')
            for i in range(35):
                xx,yy=x+16+(i%7)*26,y+66+(i//7)*34;v[yy:yy+16,xx:xx+14]=(206,200,198)
            r=ss(t,c['dia']-.45,c['dia']-.1);cv2.ellipse(v,(x+100,y+142),(92,34),-6,-90,-90+360*r,INK,7);cv2.ellipse(v,(x+100,y+142),(92,34),-6,-90,-90+360*r,(214,36,48),4)
            if t>c['dia']-.02:s='DIABETES'[:int((t-c['dia'])*26)+1];v[y+122:y+162,x+22:x+178]=(248,243,232);txt(v,(x+100,y+142),s,VT(48),(190,24,44),'mm');cv2.ellipse(v,(x+100,y+142),(92,34),-6,0,360,(214,36,48),4)
        LB(v,t,a+.05,c['go']-.03,'LAST MONTH:','DIABETES',None,RED)
    elif t<c['where']:                                                # ---- down through him to the gut
        a=c['go'];im=ghost(t);v,p=viewL(im,*keys(t,[(a,(230,90,1.25)),(a+.35,(230,170,1.3)),(c['where'],(236,350,2.7))]));LB(v,t,a+.02,c['where']-.03,'DOWN TO HIS GUT','',None,AMB)
    elif t<c['horm'] or c['when']<=t<c['born']:                       # ---- the gate, and a guard who does the job
        w=c['when'];sh=c['shuts']+.42;A=1-ss(t,sh-.30,sh)**2 if t>w else 1.;B=STREAM(t,shut=sh-.05) if t>w else STREAM(t);hp=None
        if t>w:q=ss(t,w+.1,w+.75);u=ss(t,sh-.55,sh-.1);x,y=lp(410,px_,q),lp(470,py_-2,q);hp=(lp(x,gx,u),lp(y,gy+44,u)-26*math.sin(math.pi*u)*.4,int(3+3*math.sin(t*5)),1.15)
        im=gate(t,A,B,hp,capon=False);s_=shake(t-sh,5) if t>w else(0,0)
        z=keys(t,[(c['where'],(190,120,1.32)),(c['way'],(185,215,1.40)),(c['noway'],(170,330,1.55)),(c['noway']+.45,(84,410,1.85)),(c['guard']-.05,(84,412,2.0)),(c['guard']+.45,(270,372,1.75)),(c['horm'],(280,372,1.85))]) if t<w else keys(t,[(w,(235,350,1.35)),(c['shuts'],(214,340,1.6)),(sh,(192,338,1.95)),(c['born'],(188,312,1.45))])
        v,p=viewL(im,z[0]+s_[0],z[1]+s_[1],z[2]);gauge(v,t,.30 if t<w else lp(.34,.43,ss(t,w,c['shuts'])),c['way'],'NORMAL' if t>c['guard'] else None)
        LB(v,t,c['where']+.02,c['way']-.03,'IRON COMES IN','WITH HIS FOOD',None,RUST);LB(v,t,c['way'],c['noway']-.03,'IRON HAS','A WAY IN',p(gx,gy+20),RUST);LB(v,t,c['noway'],c['guard']-.03,'NO REAL','WAY OUT',p(GP['brick'][0],GP['brick'][1]-20),RED);LB(v,t,c['guard'],c['horm']-.03,"SO THERE'S",'A GUARD',p(px_,py_-6),CY)
        LB(v,t,w+.02,c['shuts']-.06,'WHEN YOU HAVE','ENOUGH IRON',None,MINT);LB(v,t,c['shuts']-.03,c['born']-.03,'IT SHUTS','THE GATE',p(gx,gy),MINT)
    elif t<c['when']:                                                 # ---- the liver sends hepcidin
        a=c['horm'];b=c['called']
        if t<b:
            im=organ(BGL,_li,_lm,[],0,t,dy=-40+int(2*math.sin(t*2)))
            for j in range(9):
                u=(t-a)*1.05-j*.085
                if 0<u<1:paste(im,GT['hep'][(j+int(t*8))%7],lp(110+(j*23)%70,150+(j*47)%170,u)+10*math.sin(u*6+j),lp(190,560,u*u),lp(.35,1.0,cl(u*2)))
            v,p=viewL(im,150,lp(236,262,ss(t,a,b)),lp(1.14,1.24,ss(t,a,b)));gauge(v,t,.32,-1,'NORMAL');LB(v,t,a+.02,b-.03,'A HORMONE','FROM THE LIVER',None,CY)
        else:
            im=BGL.copy();q=ss(t,b,b+.28)
            for j in range(5):paste(im,GT['hep'][(j+int(t*7))%7],(j*71+t*36)%360-30,90+(j*97)%330,.8,al=.55)
            paste(im,GT['hepB'][int(round(4+4*math.sin(t*2.6)))],150,lp(620,212+4*math.sin(t*3),q),1.12);v,p=viewL(im,150,240,1.12);gauge(v,t,.33,-1,'NORMAL');LB(v,t,b+.02,c['when']-.03,'HEPCIDIN:','THE GUARD',None,CY)
    elif t<c['day']:                                                  # ---- his post is empty, the gate hangs open
        a=c['born'];s=c['stays'];sw=.88+.12*math.sin(t*3.2);im=gate(t,sw,STREAM(t) if t<s else beads(t,8.,-9),None,capon=True);z=keys(t,[(a,(px_-4,py_+20,2.5)),(c['hardly'],(px_-8,py_+4,2.0)),(s,(238,362,1.75)),(s+.4,(192,318,2.0)),(c['little']-.05,(188,330,2.3)),(c['little']+.35,(230,420,1.7)),(c['day'],(270,430,1.6))]);v,p=viewL(im,*z);gauge(v,t,lp(.40,.52,ss(t,s,c['day'])),-1,'HIM')
        if t>a+.3:
            X,Y=p(px_,py_-34);d=int(5*math.sin(t*3));[cv2.line(v,(X,Y),(X+int(e),Y+22),(214,220,234),1) for e in(-16,16) if 0<Y<VH-30]
        LB(v,t,a+.02,c['hardly']-.02,'HE WAS BORN','WITH A GUARD',None,RUST);LB(v,t,c['hardly'],s-.03,'WHO HARDLY','TURNS UP',p(px_,py_+8),RED);LB(v,t,s,c['little']-.03,'SO THE GATE','STAYS OPEN',p(gx,gy+8),RED);LB(v,t,c['little'],c['day']-.03,'A LITTLE','EXTRA IRON',None,RUST)
    elif t<c['skin']:                                                 # ---- decades: he fills up; then it lands
        a=c['day'];l=c['land'];f=ss(t,a,l+.05)*.90;kk=ss(t,l+.05,l+.75);im=ghost(t,f*(1-kk) if kk<1 else 0,.75*ss(t,l+.3,c['skin']))
        if t>l:
            for j in range(70):
                n=('liver','panc','heart','skin','liver')[j%5];x1,y1=OP[n];x1+=((j*31)%19-9)*(1.9 if n=='liver' else 1.);y1+=((j*17)%13-6)*(1.9 if n!='panc' else .8);u=ss(t,l+.02+j*.006,l+.62+j*.007);x0=170+(j*53)%120;y0=430+(j*37)%240
                if n=='skin':x1=(120 if j%2 else 342)+(j%3)*2;y1=250+(j*29)%170
                paste(im,bead(j,0 if n!='liver' else 1),lp(x0,x1,u),lp(y0,y1,u)-30*math.sin(math.pi*u))
        v,p=viewL(im,*keys(t,[(a,(230,420,.62)),(l,(230,380,.70)),(c['skin'],(230,262,1.55))]));gauge(v,t,lp(.52,1.,ss(t,a,l+.2)),-1,'HIM')
        if t<l+.1:                                                    # the calendar sheds its pages
            for j in range(9):
                u=(t-a)*1.5-j*.19
                if 0<u<1.2:X,Y=int(222+26*math.sin(u*5+j)-u*40),int(120+u*250);w=int(17*abs(math.cos(u*6+j)))+4;cv2.rectangle(v,(X-w-1,Y-19),(X+w+1,Y+19),INK,-1);cv2.rectangle(v,(X-w,Y-18),(X+w,Y+18),(248,243,232),-1);cv2.rectangle(v,(X-w,Y-18),(X+w,Y-10),(176,34,62),-1)
            cv2.rectangle(v,(198,92),(252,152),INK,-1);cv2.rectangle(v,(200,94),(250,150),(248,243,232),-1);cv2.rectangle(v,(200,94),(250,110),(176,34,62),-1)
            for i in range(9):v[116+(i//3)*11:122+(i//3)*11,207+(i%3)*14:215+(i%3)*14]=(196,190,190)
        LB(v,t,a,c['dec']-.03,'DAY AFTER DAY','',None,RUST);LB(v,t,c['dec'],l-.03,'FOR DECADES','',None,RUST);LB(v,t,l,c['skin']-.03,'IT HAS TO LAND','SOMEWHERE',None,AMB)
    elif t<c['panc']:                                                 # ---- skin
        a=c['skin'];im=skinblock(t,ss(t,a+.05,c['panc']-.35));v,p=viewL(im,*keys(t,[(a,(150,290,1.6)),(c['bron'],(150,232,1.2)),(c['panc'],(150,222,1.25))]));gauge(v,t,1.,-1);LB(v,t,a+.02,c['bron']-.03,'IN THE SKIN','',None,RUST);LB(v,t,c['bron'],c['panc']-.03,'IT LOOKS','LIKE BRONZE',p(150,150),RUST)
    elif t<c['liver']:                                                # ---- pancreas, sugar climbs
        a=c['panc'];k=ss(t,a+.1,c['sug']+.4);im=organ(BGP,_pi,_pm,PSP,k,t,dy=0);v,p=viewL(im,*keys(t,[(a,(150,262,1.18)),(c['liver'],(152,262,1.42))]));gauge(v,t,1.,-1);meter(v,lp(.30,.96,ss(t,c['sug']-.1,c['sug']+.75)),t);LB(v,t,a+.02,c['sug']-.03,'IN THE PANCREAS','',None,RUST);LB(v,t,c['sug'],c['liver']-.03,'THE SUGAR','CLIMBS',None,RED)
    elif t<c['dam']:                                                  # ---- liver, heart
        a=c['liver'];k=ss(t,a,a+.7);im=organ(BGT,_li,_lm,LSP,k,t,dx=-34,dy=52);h=HEARTS[int(1.5-1.5*math.cos(t*8))];paste(im,(np.clip(h[0]*(1-.35*ss(t,a+.4,a+1.1)),0,255).astype(np.uint8),h[1]),206,142,.62)
        for j in range(26):
            u=ss(t,a+.30+j*.013,a+.70+j*.013)
            if u>0:paste(im,bead(j,0),lp(150,192+(j*31)%44,u),lp(540,122+(j*23)%62,u))
        v,p=viewL(im,*keys(t,[(a,(150,250,1.14)),(c['dam'],(158,236,1.26))]));gauge(v,t,1.,-1);LB(v,t,a+.02,c['dam']-.03,'IN THE LIVER','AND THE HEART',None,RUST)
    elif t<c['name']:                                                 # ---- cells
        a=c['dam'];k=ss(t,a+.05,c['name']-.05);im,hu=livercells(t,k);v,p=viewL(im,*keys(t,[(a,(150,250,1.9)),(c['name'],(150,244,1.35))]));gauge(v,t,1.,-1)
        for (x,y),q in hu:
            if .02<q<.6:
                X,Y=p(x,y)
                for j in range(5):an=j*1.257+x;r=8+q*34;cv2.line(v,(int(X+r*math.cos(an)),int(Y+r*math.sin(an))),(int(X+(r+6)*math.cos(an)),int(Y+(r+6)*math.sin(an))),(255,214,120),2)
        LB(v,t,a+.02,c['name']-.03,'IT DAMAGES','CELLS',None,RED)
    elif t<c['chk']:                                                  # ---- not a tan: its name
        a=c['name'];im=face(BUST,t,SOFT,1.,open=(blink(t),)*2,brow=.3);v,p=viewL(im,150,lp(204,200,ss(t,a,c['chk'])),lp(1.12,1.22,ss(t,a,c['chk'])));gauge(v,t,1.,-1)
        b=card(v,t-a-.02,'NICE','HOLIDAY TAN',66);cross(v,t-a-.32,*b);LB(v,t,c['haem'],c['chk']-.03,'HAEMOCHROMATOSIS','TOO MUCH IRON',None,RED)
    elif t<c['treat']:                                                # ---- inside the sample: ferritin, transferrin
        a=c['chk'];T0=c['tra'];v=np.zeros((VH,VW,3),np.uint8);im=np.roll(BLOODB,int(t*22),1)[60:580,40:340].copy()
        for x,y,v_,i,sc in RC[:14]:paste(im,PR['rbc'][i],(x+t*v_*.6)%340-20,(y-370)*3.4+30,sc*1.1)
        q=ss(t,a+.02,a+.35);paste(im,PR['ferr'],lp(150,116,ss(t,T0,T0+.4)),lp(640,lp(214,164,ss(t,T0,T0+.4)),q)+3*math.sin(t*3),lp(1.05,.74,ss(t,T0,T0+.4)))
        if t>T0:
            for r in range(2):
                y=276+r*54;im[y+24:y+30]=(90,16,30);im[y+30:y+32]=INK
                for j in range(-1,4):
                    x=((j*112+r*50+(t-T0)*(74 if r==0 else 60))%448)-64;n=1 if (r==1 and j==1) else 2;paste(im,PR['truck'][n],lp(x-300,x,ss(t,T0-.1,T0+.35)),y,.92)
        v,p=viewL(im,150,240,1.12);v[:,:13]=np.where(BB(VH,13)[...,None]<.6,(196,214,224),(150,176,194)).astype(np.uint8);v[:,-13:]=np.where(BB(VH,13)[...,None]<.4,(196,214,224),(126,150,172)).astype(np.uint8);v[:,13:15]=INK;v[:,-15:-13]=INK;v[:,5:7]=255
        gauge(v,t,1.,-1);LB(v,t,a+.02,T0-.03,'CHECK HIS','FERRITIN',None,CY);LB(v,t,T0,c['treat']-.03,'AND TRANSFERRIN','SATURATION',None,CY)
    elif t<c['new']:                                                  # ---- take blood, again and again
        a=c['take'];im=face(BUST,t,WARM,1.,open=(blink(t),)*2,smile=.2,gaze=(2.0,-.8));im=np.roll(im,-46,1);im[:,-46:]=WARM[:,-46:];im=(im*.92).astype(np.uint8);n=2.2;P0=c['treat'];q=(t-P0)/(c['new']-P0)*3;i=int(min(2,q));f=q-i;lv=.12+.88*ss(f,.0,.70)
        bag(im,lp(204,204,0)+(0 if i==0 or f>.14 else lp(130,0,ss(f,0,.14)))+3*math.sin(t*4),276,lv,t,.96)
        for j in range(i):x=36+j*30;cv2.rectangle(im,(x-11,392),(x+11,424),INK,-1);cv2.rectangle(im,(x-9,394),(x+9,422),(190,30,42),-1);cv2.rectangle(im,(x-9,394),(x+9,398),(240,240,246),-1)
        v,p=viewL(im,152,lp(242,250,ss(t,P0,c['new'])),lp(1.12,1.2,ss(t,P0,c['new'])));gauge(v,t,lp(1.,.72,cl(q/3)),-1);LB(v,t,P0+.02,a-.03,'THE TREATMENT?','',None,MINT);LB(v,t,a,c['ag']-.03,'TAKE BLOOD','',None,MINT);LB(v,t,c['ag'],c['new']-.03,'TAKE BLOOD','AGAIN AND AGAIN',None,MINT)
    elif t<c['test']:                                                 # ---- new red cells use the stored iron
        a=c['new'];u=ss(t,a,c['test']);im=BGT.copy();paste(im,PR['pile'][min(3,int(u*4))],150,398,1.0)
        for j in range(15):
            x,y=34+(j%4)*76+(j//4%2)*24,90+(j//4)*58;q=cl((t-a-.12-j*.055)/.62);y+=3*math.sin(t*3+j);paste(im,PR['rbc'][int(round(5*ss(q,.65,1.)))],x,y,1.12)
            if 0<q<.78:e=q/.78;paste(im,bead(j,1),lp(150+(j*31)%120-60,x,e),lp(390,y,e*(2-e)))
        v,p=viewL(im,150,lp(268,250,u),1.13);gauge(v,t,lp(.72,.42,u),-1);LB(v,t,a+.02,c['uses']-.03,'NEW BLOOD','',None,MINT);LB(v,t,c['uses'],c['test']-.03,'USES UP','STORED IRON',None,MINT)
    elif t<c['sun']:                                                  # ---- brother, sister: test them too
        a=c['test'];im=SOFT.copy();yy=np.mgrid[0:520,0:300][0];d=yy>318;im[d]=ramp(.50+.10*noise(520,300,(1.5,40),3)-.0006*(yy-330),hx('42202a 5e3034 7c443e 9a5a4a b4735a ca8e70 dcaa8c'),.9).astype(np.uint8)[d]
        for n,(x0,q0) in enumerate(((36,0.),(154,.16))):
            y0=int(lp(-240,112,ss(t,a+q0*.5,a+.22+q0*.5)));w,h=110,200;cv2.rectangle(im,(x0-3,y0-3),(x0+w+3,y0+h+3),INK,-1);cv2.rectangle(im,(x0,y0),(x0+w,y0+h),(206,160,70),-1);cv2.rectangle(im,(x0,y0),(x0+w,y0+3),(250,220,140),-1);cv2.rectangle(im,(x0+8,y0+8),(x0+w-8,y0+h-8),INK,-1)
            s=PORT[n]
            if y0>-190:
                a0=max(0,y0+10);im[a0:y0+h-10,x0+10:x0+w-10]=s[a0-y0-10:]
        v,p=viewL(im,150,lp(236,246,ss(t,a,c['sun'])),lp(1.12,1.18,ss(t,a,c['sun'])))
        for n,x in enumerate((74,196)):
            q=ss(t,a+.36+n*.14,a+.60+n*.14)
            if q>0:X,Y=p(x+40,int(lp(560,296,q)));tubeic(v,X,Y,.8)
        LB(v,t,a+.02,c['sun']-.03,'TEST HIS','CLOSE FAMILY',None,CY)
    elif t<c['gate']:                                                 # ---- never the sun
        a=c['sun'];im=office(t,0 if blink(t)>.5 else 2,None,1.,sun=ss(t,a,a+.25));v,p=viewL(im,*keys(t,[(a,(150,190,1.2)),(c['gate'],(118,164,1.55))]));x,y=p(62,92);r=int(44*1.4);cross(v,t-a-.42,x-r+8,y-r+8,2*r-16,2*r-16);LB(v,t,a+.02,c['gate']-.03,'IT WAS NEVER','THE SUN',None,RUST)
    else:                                                             # ---- it was the gate
        a=c['gate'];im=gate(t,.88+.12*math.sin(t*3.2),beads(t,8.,-9),None,capon=True);v,p=viewL(im,*keys(t,[(a,(235,350,1.4)),(LOOP,(188,332,2.35))]));LB(v,t,a+.02,LOOP-.03,'IT WAS','THE GATE',p(gx,gy+6),RED)
    return cuts(v,t,C,['fifty','kn','last','go','where','horm','called','when','born','day','skin','panc','liver','dam','name','chk','treat','new','test','sun','gate'])
def _port():
    a=face(BRO,0.,WARM,0.,open=(1.,1.),smile=.5);h=HER;b=SOFT.copy();m=h['m'];im=h['im'];b[dil(m)]=INK;b[m]=im[m];return a,b
_pa,_pb=_port();PORT=[cv2.resize(_pa[60:440,55:245],(90,180),interpolation=cv2.INTER_AREA),cv2.resize(_pb[60:440,55:245],(90,180),interpolation=cv2.INTER_AREA)]
if __name__=='__main__':main('nosuntan',frame,DUR,sys.argv)
