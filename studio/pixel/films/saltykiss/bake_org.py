import sys
from geo import *
import geo,time
t0=time.time();o={}
pk=lambda d:dict(im=d['im'],m=d['m'],view=d['view'])
# organs in the body frame, sized for the baby
K=dict(w=300,h=520,ext=520/350.,cen=(-.004,.463,.03),yaw=0,pitch=2,aon=16)
o['lungs']=pk(sprite([('lung','.','lung','lung'),('trachea','.','cart','cartilage')],**K));o['panc']=pk(sprite([('pancreas','.','pancreas','lobe')],**dict(K,outline=(60,24,8))));o['gut']=pk(sprite([('sbowel','jejunum|ileum|duod','gut','tube'),('colon','(?<!appendix)$','colon','haustra')],**K));print(time.time()-t0,flush=True)
# pancreas close
K2=dict(w=300,h=520,ext=520/2300.,cen=(.014,.332,.02),yaw=0,pitch=6,aon=20,aol=.012)
a=sprite([('sbowel','duoden','gut','tube')],**K2);b=sprite([('pancreas','.','pancreas','lobe')],**K2);w=sprite([('sbowel','duoden','gut','tube'),('pancreas','.','pancreas','lobe')],**K2);o['pc']=dict(pk(w),pm=b['m'],path=[tuple(float(v) for v in b['pix'](np.array(q))) for q in((.072,.366,-.02),(.052,.357,.0),(.030,.352,.03),(.010,.350,.04),(-.004,.343,.045),(-.016,.330,.04),(-.028,.316,.03),(-.036,.311,.022))]);print(time.time()-t0,flush=True)
# lungs large, for the way in
o['lungL']=pk(sprite([('lung','.','lung','lung'),('trachea','.','cart','cartilage')],300,520,ext=520/900.,cen=(-.004,.50,.0),yaw=0,pitch=2,aon=18));print(time.time()-t0,flush=True)
# a doctor's hand in a white coat
PIN=({1:(10,10,25),2:(48,42,22),3:(46,48,28),4:(50,54,30),5:(50,56,30)},{1:-45,2:3,3:1,4:-1,5:-3})
WH=hx('2a3648 4a5c74 7488a0 9cb0c4 bccddb d6e2ec e8f0f6 f4f8fb fcfeff ffffff ffffff')
m,I=hand(*PIN);p,f=place(m,I,(0,0,0),(-.88,.42,-.1),(-.2,-.6,.75));h=write('dh',p);s,_=place(sleeve(m,I,0,off=.13,a0=-.30),I,(0,0,0),(-.88,.42,-.1),(-.2,-.6,.75));sl=write('ds',s)
d=sprite([(h,'.','skin','skin'),(sl,'.',WH,'skin')],220,180,ext=.36,cen=(.015,-.005,0),aon=18);pi=d['pix']((f(I['jp'][1][3])+f(I['jp'][2][3]))/2);o['doc']=dict(pk(d),pid=d['pid'],pinch=tuple(float(v) for v in pi));print(pi,time.time()-t0)
# bottle : lathe, with the level left open
sys.path.insert(0,'/home/claude/px/vid/sockbowel');import rend as RD
S=RD.Scene();ax=np.array([.50,.80,.28]);ax/=np.linalg.norm(ax);L=np.linspace(0,150,120);R=np.interp(L,[0,3,9,15,19,24,30,31,38,39,46,56,64,140,147,150],[2,5.5,6,7,13,15,16,20,20,17,21,25,26,26,23,2]);C=np.array([150,292,60])+L[:,None]*ax
S.tube(C,R,1,k=40);q=S.cast(c=(150,260,0),aon=16,aol=40);k=q['m'];l=q['A'][...,0];v=RD.light(q['N'],q['ao'],None,.5,.2,.5);o['bot']=dict(m=k,l=l.astype('f4'),v=v.astype('f4'),nz=q['N'][...,2].astype('f4'),nx=q['N'][...,0].astype('f4'),e=RD.edges(q['P'],k,6.))
import pickle
TE=pickle.load(open('/home/claude/px/vid/sockbowel/tele.pkl','rb'));o['tele']={a:TE[0][a] for a in('pid','v')};print(list(TE[0]))
pickle.dump(o,open(D+'org.pkl','wb'))
z=[]
for n in('lungs','panc','gut','pc','lungL'):x=np.full((520,300,3),(40,24,50),np.uint8);x[o[n]['m']]=o[n]['im'][o[n]['m']];z.append(x)
x=np.full((520,300,3),(40,24,50),np.uint8);x[:180,:220][o['doc']['m']]=o['doc']['im'][o['doc']['m']];x[k&(np.arange(520)[:,None]>180)]=(np.stack([v*255]*3,-1).clip(0,255))[k&(np.arange(520)[:,None]>180)];z.append(x)
for q in o['pc']['path']:cv2.circle(z[3],(int(q[0]),int(q[1])),2,(0,255,0),-1)
cv2.imwrite('/tmp/sk/o.png',np.concatenate(z,1)[...,::-1])
