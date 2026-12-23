from place import *
import time;t=time.time()
R=rot(-32,10);what=sys.argv[1:] or ['test']
S0,I0=boyscene(sitP());rt=I0['HD']['root'];V=I0['V'];u=np.unique(F_LEG);foot=V[u][:,1].min()-.12;seat=rt[1]-.55*.9-.32;zb=rt[2]-.6
kn=I0['HD']['lowerleg01.L'];CW=rt+np.array([.15,.35,1.3]);CK=kn+np.array([.0,-1.05,.1])
print('seat',seat,'foot',foot,'root',rt,'knee',kn)
SCW,SCK=25,72
def stage(sw,lid=0.,smile=0.,hd=(0,10,0),wide=True):
    S,I=boyscene(sitP(hd),sw,lid=lid,smile=smile);a,q=cam(S,I,SCW if wide else SCK,CW if wide else CK,R,300,520,sw,lid=lid,smile=smile,aon=12);o=dict(im=a['im'],m=a['m'],sf=a['sf'].astype(np.float16));o['kn']=a['pj'](kn)[:2];o['pt']=a['pt'];return o
def bg(wide=True):
    S=setscene(seat,foot,zb);sc,c=(SCW,CW) if wide else (SCK,CK);setdim(300,520);
    if wide:SW[0]=0
    q=S.cast(R=R,c=(c[0],-c[1],c[2]),w=300,h=520,aon=22,aol=3.*sc,scale=sc);im,pid=shadeS(q,sc);return im
pw=lambda p:((np.asarray(p,float)-CW)@R.T*SCW*[1,-1,1]+[150,260,0])[:2]
if what[0]=='test':
    a=stage(.8);b=bg();x=np.where(a['m'][...,None],a['im'],b);a2=stage(.8,wide=False);b2=bg(False);y=np.where(a2['m'][...,None],a2['im'],b2);bl=ball(3,R=R,scale=SCW);x[-bl['m'].shape[0]:,:bl['m'].shape[1]][bl['m']]=bl['im'][bl['m']];print(time.time()-t);cv2.imwrite('w/t1.png',cv2.resize(np.concatenate([x,y],1)[...,::-1],None,fx=2,fy=2,interpolation=0))
else:
    if 'wide' in what:
        SWS=np.linspace(0,1,8);o=dict(bg=bg(),sw=[stage(s) for s in SWS],bl=[stage(s,lid=1) for s in(0,1)],up=[stage(s,hd=(-6,-4,0),smile=sm) for s,sm in((1,0),(0,.8))],upb=[stage(0,hd=(-6,-4,0),smile=.8,lid=1)],ball=[ball(i,R=R,scale=SCW) for i in range(16)],gnd=pw((0,foot,zb+2.6+3.4)),floor=[pw((x,foot,zb+2.6+3.6)) for x in(-12,12)],land=[pw((x,seat,zb+.6)) for x in(-8,8)],gy=[pw((x,foot-(seat-foot)/2,zb+2.6+6.0)) for x in(-12,12)]);pickle.dump(o,open('a/wide.pkl','wb'));print('wide',time.time()-t,flush=True)
    if 'knee' in what:
        o=dict(bg=bg(False),sw=[stage(s,wide=False) for s in np.linspace(0,1,8)]);pickle.dump(o,open('a/knee.pkl','wb'));print('knee',time.time()-t,flush=True)
