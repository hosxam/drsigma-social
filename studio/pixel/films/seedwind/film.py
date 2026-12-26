"""She has given up bread, milk, beans. The bloating stays. Lower down, seeds are on the wind."""
import sys;sys.path.insert(0,'/home/claude/px/vid/seedwind')
from scen import *
C,DUR=cues('seedwind',dict(table=('given up',0,.32),milk=('then milk',0,.02),beans=('then beans',0,.05),she=('shes 62',0,-.06),still=('shes still',0,-.05),day=('single day',0,0),look=('so look',0,-.08),down=('down beside',0,-.08),small=('something small',0,-.08),hurt=('it doesnt',0,-.05),room=('plenty',0,-.10),then=('then a few',0,-.08),drop=('drop off',0,-.05),belly=('the belly',0,-.08),drift=('drift',0,-.10),seeds=('like seeds',0,-.08),land=('they land',0,-.06),lining=('on the lining',0,-.10),grow=('and there',0,.0),fluid=('fluid can',0,-.08),waist=('so her',0,-.06),full=('shes full',0,-.06),toilet=('she needs',0,-.08),feels=('it feels',0,-.06),called=('so it gets',0,-.05),but=('but that',0,-.08),most=('most bloating',0,-.08),new=('but when',0,-.05),back=('keeps coming',0,-.05),earns=('it earns',0,-.08),ca=('called',1,0),high=('high for',0,-.10),scan=('urgent scan',0,-.12),normal=('normal',0,-.10),stays=('but the',0,-.05),go=('go back',0,-.12),lump=('and a lump',0,-.06),orf=('or fluid',0,-.05),spec=('a specialist',0,-.10),never=('it was never',0,-.10)),1.0)
c=C;LOOP=DUR-.34;POP=.36
kf=lambda t,*q:keys(t,list(q));add2=lambda a,b:[x+y for x,y in zip(a,b)]
CUTS=['table','she','still','look','small','then','belly','seeds','land','lining','fluid','waist','full','toilet','feels','but','most','new','earns','high','scan','normal','go','lump','spec','never']
def ndays(t):
    if t>=LOOP:return 1
    return 1+5*ss(t,c['still'],c['look'])+1*(t>c['waist'])+1*(t>c['stays'])
def scene(t):
    if t<c['table']:
        im=macro(t,POP);v,p=view(im,*add2(kf(t,(0,(150,250,1.24)),(POP,(150,248,1.34)),(c['table'],(150,240,1.14))),(*shake(t-POP,8),0)));LB(v,t,.04,c['table']-.02,'BLOATED EVERY DAY','',None,RED);return v
    if t<c['she']:
        F_=[('bread',88,18,c['table']+.12),('milk',150,30,c['milk']+.42),('beans',216,18,c['beans']+.38)];L=[]
        for k,x,dy,h in F_:u=ss(t,h+.12,h+.42);L.append((k,x+(-150 if k=='bread' else 160 if k=='beans' else 0)*u,dy+(95*u if k=='milk' else 0),0))
        ps='down' if t<c['milk'] else 'p0' if t<c['beans']+.38 else 'p1';im=kitchen(t,ps,L)
        for k,x,dy,h in F_:
            if h<=t<h+.42:redx(im,L[[q[0] for q in F_].index(k)][1],FOOD[k+'s']['c'][1]+dy-18+(95*ss(t,h+.12,h+.42) if k=='milk' else 0),26,t-h)
        v,p=view(im,*kf(t,(c['table'],(150,330,1.30)),(c['milk'],(150,322,1.22)),(c['she'],(150,316,1.13))));a=c['table']
        LB(v,t,a+.04,c['milk'],'NO BREAD','',None,GOLD,190);LB(v,t,c['milk'],c['beans'],'NO MILK','',None,GOLD,190);LB(v,t,c['beans'],c['she'],'NO BEANS','',None,GOLD,190);return v
    if t<c['still']:
        a=c['she'];im=face(t,0,.92,.75,(-.05,-.10));v,p=view(im,*kf(t,(a,(150,230,1.12)),(c['still'],(150,216,1.26))));LB(v,t,a+.04,c['still']-.02,"SHE'S 62",'',None,GOLD);return v
    if t<c['look']:
        a=c['still'];im=HALL.copy();n=25*ss(t,a+.15,c['day']+.45);hang(im,calendar(n),100,236,.96,1.2*math.sin(t*2));her(im,4 if (t*.6)%1>.94 else 3,222,500,.80,t);v,p=view(im,*kf(t,(a,(128,230,1.36)),(c['day'],(150,250,1.12)),(c['look'],(190,270,1.26))));LB(v,t,a+.05,c['look']-.03,'STILL BLOATED','EVERY SINGLE DAY',None,RED);return v
    if t<c['small']:
        a=c['look'];d=c['down'];q=ss(t,a+.25,d+.55);im,o=travel(lp(280,322,q),lp(360,700,q));v,p=view(im,*kf(t,(a,(150,240,1.60)),(a+.5,(150,250,1.12)),(d+.5,(150,260,1.12)),(c['small'],(176,300,1.24))));w=p(TALL['w'][0]-o[0],TALL['w'][1]-o[1]);u=p(TALL['ov'][0][0]-o[0]+6,TALL['ov'][0][1]-o[1]+6)
        LB(v,t,a+.05,d-.03,'LOOK LOWER','THAN THE GUT',None,GOLD);LB(v,t,d+.10,c['small']-.02,'BESIDE THE WOMB','',u if t>d+.6 else None,RED,72);return v
    if t<c['then']:
        a=c['small'];h=c['hurt'];r=c['room'];g=ss(t,a+.15,h-.1)*.70;im,g0=tube_end(t,g*(1+.03*math.sin(t*3)))
        v,p=view(im,*kf(t,(a,(150,250,1.14)),(h,(168,282,1.62)),(r,(172,286,1.66)),(r+.5,(150,262,1.12)),(c['then'],(152,262,1.13))));gx,gy_=p(*g0)
        if t>r:
            q=ss(t,r+.1,r+.5)
            for an in(-2.3,-1.2,.35,1.2,2.4):
                A=(gx+44*math.cos(an),gy_+44*math.sin(an));B=(gx+(44+46*q)*math.cos(an),gy_+(44+46*q)*math.sin(an));[cv2.line(v,tuple(int(z) for z in A),tuple(int(z) for z in B),cc,w) for cc,w in((INK,6),((255,240,196),3))]
                u=np.array([math.cos(an),math.sin(an)]);n=np.array([-u[1],u[0]]);poly(v,[np.array(B)+u*10,np.array(B)+n*8,np.array(B)-n*8],(255,240,196),INK,1)
        LB(v,t,a+.05,h-.02,'SOMETHING SMALL','STARTS TO GROW',(gx,gy_+18),GOLD);LB(v,t,h,r-.02,"IT DOESN'T HURT",'',None,GRN);LB(v,t,r,c['then']-.02,'PLENTY OF ROOM','',None,GRN);return v
    if t<c['belly']:
        a=c['then'];d=c['drop'];im,g0=tube_end(t,.74)
        for i in range(6):
            q=(t-a-.25-.16*i)/1.5
            if q>0:e=ss(q,0,.9);x=g0[0]+(i%3-1)*10+e*(-30+34*i-60*(i%2));y=g0[1]+14-e*(150+22*(i%3))+40*math.sin(min(1,q)*3.1);seed(im,x,y,.30+.45*e,25*math.sin(t*2+i),t,ss(q,.25,.7),7 if i%2 else 4,i)
        streaks(im,t,.8*ss(t,d,d+.4),7);v,p=view(im,*kf(t,(a,(176,286,1.72)),(d,(172,272,1.50)),(c['belly'],(150,216,1.16))));LB(v,t,a+.05,c['belly']-.02,'A FEW CELLS','DROP OFF',None,RED);return v
    if t<c['seeds']:
        a=c['belly'];b=c['drift'];im=belly(t,1.);streaks(im,t,.8,8,60);rim(im);flight(im,t,a+.45,c['seeds']+.7,1.);v,p=view(im,*kf(t,(a,(210,372,1.9)),(a+.75,(150,262,1.10)),(b,(150,258,1.10)),(c['seeds'],(146,250,1.20))));LB(v,t,a+.05,b-.02,'THE BELLY IS','ONE OPEN SPACE',None,GOLD);LB(v,t,b,c['seeds']-.02,'THEY DRIFT','THROUGH IT',None,GOLD);return v
    if t<c['land']:
        a=c['seeds'];q=t-a;im=np.roll(LBG,-int(q*34),1).copy();streaks(im,t,1.,12,150)
        for i,(x,y,s) in enumerate(((52,120,.55),(238,96,.5),(250,330,.62),(66,350,.7))):seed(im,x+22*q+6*math.sin(t*2+i),y+9*math.sin(t*1.7+i*2)-8*q,s,16*math.sin(t*1.6+i),t,1.,4,i)
        seed(im,138+14*q+4*math.sin(t*1.8),262+8*math.sin(t*2.1)-6*q,1.75,12*math.sin(t*1.5),t,1.,7,1);v,p=view(im,*kf(t,(a,(156,236,1.34)),(c['land'],(150,236,1.14))));LB(v,t,a+.05,c['land']-.03,'LIKE SEEDS','ON THE WIND',None,GOLD);return v
    if t<c['lining']:
        a=c['land'];im=loopsc(t);T_=((150,300,1.3),(84,196,.85),(214,238,.95),(118,398,.8),(196,404,.7))
        for i,(x,y,s) in enumerate(T_):
            d=a+.05+.12*i;u=cl((t-d)/.55)
            if u<=0:continue
            if u<1:seed(im,x-90*(1-u)**1.4,y-150*(1-u)**1.5,s*.9,20*math.sin(t*3+i),t,1.,7,i)
            else:nod(im,x,y,.08+.10*ss(t,d+.6,d+1.4),s*(1+.08*math.sin((t-d-.55)*18)*math.exp(-(t-d-.55)*7)),0,i)
        v,p=view(im,*kf(t,(a,(150,280,1.12)),(c['lining'],(150,290,1.34))));LB(v,t,a+.05,c['lining']-.02,'THEY LAND','ON THE BOWEL',None,RED);return v
    if t<c['fluid']:
        a=c['lining'];b=c['grow'];im=ground(t,a-.02,b+.1);v,p=view(im,*kf(t,(a,(150,250,1.12)),(b,(150,292,1.30)),(c['fluid'],(150,300,1.52))));LB(v,t,a+.04,b-.01,'ON THE LINING','',None,RED,392);LB(v,t,b,c['fluid']-.02,'AND THEY GROW','',None,RED,392);return v
    if t<c['waist']:
        a=c['fluid'];q=ss(t,a+.05,c['waist']-.1);im=belly(t,1.,lp(462,222,q),7*q,.55+.3*q);v,p=view(im,*kf(t,(a,(150,330,1.42)),(c['waist'],(150,266,1.11))));LB(v,t,a+.05,c['waist']-.02,'FLUID GATHERS','BETWEEN THEM',None,GOLD);return v
    if t<c['full']:
        a=c['waist'];im=HALL.copy();q=ss(t,a+.1,a+1.1);her(im,int(round(3*q)),160,498,1.12,t);v,p=view(im,*kf(t,(a,(140,262,1.16)),(c['full'],(126,270,1.62))));k=.5+.5*math.sin(t*9)
        for s,y in((-1,int(lp(200,178,q))),):
            x=int(lp(60,40,q)-5*k);poly(v,[(x-20,y),(x-2,y-12),(x-2,y-5),(x+16,y-5),(x+16,y+5),(x-2,y+5),(x-2,y+12)],(255,214,90),INK,2)
        LB(v,t,a+.05,c['full']-.02,'WAISTBAND','GETS TIGHT',None,RED);return v
    if t<c['toilet']:
        a=c['full'];im=plate(t,a);v,p=view(im,*add2(kf(t,(a,(150,240,1.32)),(c['toilet'],(150,250,1.12))),(*shake(t-a-.75,4),0)));LB(v,t,a+.05,c['toilet']-.02,'FULL AFTER','A FEW BITES',None,RED);return v
    if t<c['feels']:
        a=c['toilet'];im=wc(t,a,c['feels']);v,p=view(im,*kf(t,(a,(150,270,1.12)),(c['feels'],(150,268,1.30))));LB(v,t,a+.05,c['feels']-.02,'NEEDS THE TOILET','MORE OFTEN',None,RED);return v
    if t<c['but']:
        a=c['feels'];b=c['called'];im=face(t,1,.75,.6,(.25,-.12),x=158,y=280);v,p=view(im,*kf(t,(a,(150,250,1.30)),(b,(150,240,1.12)),(c['but'],(150,244,1.16))));LB(v,t,a+.05,c['but']-.03,'IT FEELS LIKE','DIGESTION',None,GOLD) if t<b else None
        if t>=b:card(v,t-b-.05,'IT MUST BE','IRRITABLE BOWEL',352)
        return v
    if t<c['most']:
        a=c['but'];im=ages(t,a);v,p=view(im,*kf(t,(a,(150,250,1.11)),(a+1.2,(154,250,1.12)),(c['most'],(196,264,1.34))));q=card(v,9.,'IT MUST BE','IRRITABLE BOWEL',352) if t<a+.75 else None
        if q:cross(v,t-a-.12,*q)
        LB(v,t,a+.80,c['most']-.03,'RARELY STARTS','AFTER 50',None,RED);return v
    if t<c['new']:
        a=c['most'];im=face(t,0,.80,.10,(0,0),.42);v,p=view(im,*kf(t,(a,(150,236,1.26)),(c['new'],(150,240,1.13))));LB(v,t,a+.05,c['new']-.02,'MOST BLOATING',"ISN'T CANCER",None,GRN);return v
    if t<c['earns']:
        a=c['new'];b=c['back'];im=HALL.copy();n=3+22*ss(t,a+.2,c['earns']-.2);hang(im,calendar(n),150,248,1.22,-3+1.5*math.sin(t*2.4));v,p=view(im,*kf(t,(a,(150,236,1.36)),(c['earns'],(150,256,1.13))));LB(v,t,a+.04,b-.02,"BUT WHEN IT'S NEW",'',None,GOLD);LB(v,t,b,c['earns']-.02,'AND KEEPS','COMING BACK',None,RED);return v
    if t<c['high']:
        a=c['earns'];b=c['ca'];im=LAB.copy();tubeb(im,150,150,392,34,ss(t,a+.15,b+.6)*.86)
        for i in range(4):
            u=(t*1.6+i/4)%1
            if a+.15<t<b+.5:y=int(162+u*52);cv2.circle(im,(150,y),3,(200,30,40),-1)
        v,p=view(im,*kf(t,(a,(150,300,1.46)),(b,(150,236,1.12)),(c['high'],(150,262,1.44))));LB(v,t,a+.05,b-.02,'IT EARNS','A BLOOD TEST',None,GRN);LB(v,t,b+.05,c['high']-.03,'CALLED CA-125','',None,GRN);return v
    if t<c['scan']:
        a=c['high'];im=LAB.copy();tubeb(im,82,152,372,34,.86);q=.18+.66*ss(t,a+.1,a+.75);yl=meter(im,206,146,380,q);txt(im,(198,122),'FOR HER AGE',VT(32),(255,240,206),'mm',(16,30,40));v,p=view(im,*add2(kf(t,(a,(154,220,1.11)),(c['scan'],(160,222,1.16))),(*shake(t-a-.6,3),0)));LB(v,t,a+.04,c['scan']-.02,'HIGH FOR HER AGE?','',None,RED);return v
    if t<c['normal']:
        a=c['scan'];im=scan(t,ss(t,a+.45,a+.75));v,p=view(im,*kf(t,(a,(150,210,1.40)),(a+.4,(150,236,1.12)),(c['normal'],(150,226,1.22))));LB(v,t,a+.04,c['normal']-.03,'AN URGENT SCAN','',None,RED);return v
    if t<c['go']:
        a=c['normal'];b=c['stays'];im=R_(.58+.05*np.sin(X*.02+Y*.16+2*n8)+.03*n1-.0004*Y,WD);y=lp(-90,190,ss(t,a,a+.22));hang(im,slip(t,a+.28,'CA-125','NORMAL'),144,y,1.12,-4)
        if t>b:hang(im,calendar(5+20*ss(t,b+.1,c['go'])),lp(330,190,ss(t,b,b+.22)),334,.86,5)
        v,p=view(im,*kf(t,(a,(148,214,1.24)),(b,(150,214,1.12)),(c['go'],(152,218,1.12))));LB(v,t,a+.06,b-.02,'NORMAL?','',None,GRN);LB(v,t,b,c['go']-.02,'BUT THE BLOATING','STAYS',None,RED,64);return v
    if t<c['lump']:
        a=c['go'];u=ss(t,a,c['lump']+.1);im=doors(t,'CLINIC',ss(t,a+.1,a+.5));her(im,3,lp(262,166,u),462+2*abs(math.sin(t*9)),lp(.70,.64,u),t*3);v,p=view(im,*kf(t,(a,(158,218,1.11)),(c['lump'],(150,222,1.17))));LB(v,t,a+.04,c['lump']-.02,'GO BACK','',None,GRN);return v
    if t<c['spec']:
        a=c['lump'];f=c['orf'];q=ss(t,f,f+.6);im=belly(t,1.,lp(470,300,q) if t>f else None,4*q,.5);x,y=WC_;r=26+4*math.sin(t*7)
        if t<f+.1:cv2.circle(im,(int(x),int(y)),int(r),INK,5);cv2.circle(im,(int(x),int(y)),int(r),(255,80,80),3)
        v,p=view(im,*kf(t,(a,(192,360,1.75)),(f,(186,352,1.62)),(c['spec'],(150,290,1.12))));LB(v,t,a+.05,f-.02,'A LUMP','',None,RED);LB(v,t,f,c['spec']-.02,'OR FLUID','IN THE BELLY',None,RED);return v
    if t<c['never']:
        a=c['spec'];im=doors(t,'SPECIALIST',ss(t,a+.35,a+1.0),'5a0a1a 8c1828 c03440 e87068 fcb0a0');arrows(im,t);v,p=view(im,*kf(t,(a,(150,218,1.11)),(a+.65,(150,220,1.13)),(c['never'],(150,256,1.46))));LB(v,t,a+.05,c['never']-.02,'A SPECIALIST','STRAIGHT AWAY',None,RED);return v
    a=c['never'];q=t-a;x=lp(-60,150,ss(q,.0,.35));ps=('sL','sR')[int(q/.30)%2] if .40<q<1.25 else ('blink' if 1.35<q<1.48 else 'idle');im=kitchen(t,ps,[('bread',x,26,0)]);v,p=view(im,*kf(t,(a,(150,300,1.12)),(LOOP,(150,316,1.42))));LB(v,t,a+.04,LOOP-.03,'IT WAS NEVER','THE BREAD',None,GRN,190);return v
def frame(t):
    t=float(t);v=scene(t) if t<LOOP else view(macro(0,POP),150,250,1.24)[0];hud(v,ndays(t));return cuts(v,t,C,CUTS+[LOOP])
if __name__=='__main__':main('seedwind',frame,DUR,sys.argv)
