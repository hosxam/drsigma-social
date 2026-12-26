"""bakes: bells, the man (blue tee), bare hands, liver in the torso, tablet, cream"""
import sys;sys.path[:0]=['/home/claude/px/mesh','/home/claude/px/vid/deadtenants']
import hbody as T;from hbody import *
from scipy.optimize import minimize
Q='/home/claude/px/vid/cleanskin/';t_=sys.argv[1:]
BRASS=hx('1e0e04 4a2608 7a4410 a8661a cf8c28 ecb040 fcd060 ffe688 fff4b8 fffce4 ffffff')
SKB=(P_['skin'].astype(float)*.62+P_['skindark']*.38).astype(np.uint8)
TEE=hx('0a1c3c 102c5c 184082 2458a8 3672c8 5490de 7aaeec a4caf4 cae2fa e8f4fe ffffff');TRO=hx('14181c 20262c 2e363e 3e4852 505c68 647280 7c8a98 98a4b0 b6c0c8 d6dce0 f2f4f6')
def dump(n,o):pickle.dump(o,open(Q+'a/'+n+'.pkl','wb'))
def lathe(P,n=56):
    P=np.array(P,float);th=np.linspace(0,2*np.pi,n,endpoint=False);m=loft([np.stack([r*np.cos(th),np.full(n,y),r*np.sin(th)],1) for r,y in P]);m.fix_normals();return m
def S(d):return dict(im=d['im'],m=d['m'])
CL=[('h_skinc','.',SKB,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',TRO,'bone'),('h_boot','.',BOOT,'bone'),('h_shirt','.',TEE,'bone')]
def man(p,skf=True,**k):
    d=sprite(CL,deform=poser(p),**dict(dict(aol=.1,aon=14),**k));d=face(d,p) if skf else d;nm=np.array(d['names']+['']);return dict(im=d['im'],m=d['m'],sk=np.isin(nm[d['pid']],['h_skinc']),sh=np.isin(nm[d['pid']],['h_shirt']),pix=None)
def loose():
    ng=lambda c:np.hypot(c[:,0],(c[:,1]-(.668-.030*(c[:,2]>0)))*1.05)>.083
    sel=lambda c:(isarm(c)&(c[:,1]>.355))|(~isarm(c)&(c[:,1]>-.11)&(c[:,1]<.66)&ng(c))
    off=lambda v:.013+.020*ss_(v[:,1],.42,.25)*(~isarm(v))+.010*ss_(v[:,1],.46,.37)*isarm(v)
    m=shell(sel,off,60);v=m.vertices.copy();a=np.arctan2(v[:,2]+.02,v[:,0]);k=~isarm(v);f=ss_(v[:,1],.40,.05)*k
    fl=ss_(v[:,1],.30,.08)*k;a2=np.arctan2((v[:,2]+.015)/.158,v[:,0]/.208);gr=1+.10*np.clip((.12-v[:,1])/.2,0,1);v[:,0]=v[:,0]*(1-fl)+fl*.208*gr*np.cos(a2);v[:,2]=v[:,2]*(1-fl)+fl*(-.015+.158*gr*np.sin(a2))
    w=(.0050*np.sin(a*9+v[:,1]*9)+.0035*np.sin(a*15-v[:,1]*14)+.004*np.sin(v[:,1]*46+3*np.sin(a*2)))*f;r=np.hypot(v[:,0],v[:,2]+.02)+1e-6;v[:,0]*=1+w/r;v[:,2]=(v[:,2]+.02)*(1+w/r)-.02
    k=isarm(v);v[k,2]+=.0035*np.sin(v[k,1]*70+v[k,0]*40);O._C['h_shirt']=[('h_shirt',trimesh.Trimesh(v,m.faces,process=False))]
loose();O._C['h_skinc']=[('h_skinc',shell(lambda c:(c[:,1]>.50)|(isarm(c)),lambda v:-.012*ss_(v[:,1],.365,.385)*isarm(v)))]
_t=T.O._C['h_trou'][0][1] if 'h_trou' in T.O._C else O._C['h_trou'][0][1];O._C['h_trou']=[('h_trou',trimesh.Trimesh(_t.vertices,_t.faces[_t.triangles_center[:,1]<-.075],process=False))]
def reach(P,sd,tgt,w=None):
    """turn shoulder and elbow until the hand lies on tgt"""
    s=1 if sd=='L' else -1;v=SKN.vertices;k=isarm(v)&(v[:,0]*s>0)&(v[:,1]<.10);h=v[k];k2=h[:,1]<h[:,1].min()+.07;tip=h[k2][:40];mid=v[isarm(v)&(v[:,0]*s>0)&(np.abs(v[:,1]-.19)<.012)][:40]
    def f(a):
        q=poser(dict(P,**{'sh'+sd:a[:3]*50,'el'+sd:a[3:]*50}))(tip,'h_skinc').mean(0);g=poser(dict(P,**{'sh'+sd:a[:3]*50,'el'+sd:a[3:]*50}))(mid,'h_skinc').mean(0);return ((q-tgt)**2).sum()*600+((g-np.array([-.09,.36,.23]))**2).sum()*300+.02*(a**2).sum()+.5*max(0,a[3])**2
    b=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500)) for x0 in(np.array([-.5,0,0,-2,0,0]),np.array([-.8,-.6*s,0,-1.5,-1.*s,0]),np.array([-.4,.6*s,0,-1.8,1.*s,0]))),key=lambda r:r.fun);print(sd,tgt,round(b.fun,3),np.round(b.x*50));return dict(P,**{'sh'+sd:tuple(b.x[:3]*50),'el'+sd:tuple(b.x[3:]*50)})
if 'bell' in t_:
    B=[(.001,0),(.05,-.005),(.09,-.03),(.13,-.09),(.155,-.18),(.17,-.28),(.205,-.37),(.27,-.45),(.30,-.485),(.305,-.51),(.28,-.515),(.22,-.45),(.15,-.30),(.10,-.12),(.001,-.10)]
    O._C['bl']=[('bl',lathe(B))];O._C['bb']=[('bb',trimesh.util.concatenate([lathe([(r,y+.012),(r+.014,y),(r,y-.012)]) for r,y in((.163,-.22),(.232,-.40))]))]
    tor=trimesh.creation.torus(.055,.018);tor.vertices[:,1]+=.045;O._C['bt']=[('bt',tor)];c=trimesh.creation.icosphere(3);O._C['bc']=[('bc',trimesh.util.concatenate([trimesh.Trimesh(c.vertices*.062+np.array([0,-.56,0]),c.faces),trimesh.creation.cylinder(.014,segment=[(0,-.1,0),(0,-.55,0)])]))]
    o={}
    for nm,h,e in(('big',220,.80),('mid',72,.80),('tiny',26,.80)):
        o[nm]=[]
        for a in np.linspace(-26,26,9):
            R=rot(0,0,a);Rc=rot(0,0,-a*.7)
            def df(v,n,R=R,Rc=Rc):return v@((Rc if n=='bc' else R).T)
            o[nm].append(S(sprite([('bl','.',BRASS,'cartilage'),('bb','.',BRASS,'cartilage'),('bt','.',BRASS,'cartilage'),('bc','.',hx('180a08 38180e 5c2c14 84441c b06428 d88c40 f4b460 ffd890 fff0c8 ffffff ffffff'),'cartilage')],w=int(h*1.6),h=h,ext=e,cen=(0,-.27,0),yaw=20,pitch=6,aon=10,aol=.15,deform=df,edge=.02 if h>50 else .05)))
    dump('bell',o);show([o['big'][0],o['big'][4],o['mid'][8],o['tiny'][4]],Q+'t/b1.png',k=2)
if 'man' in t_:
    o={};K=dict(yaw=-6,pitch=3,cen=(0,.47,0),ext=1.02,w=300,h=480);A=dict(shL=(0,0,-14),shR=(0,0,14),neck=(4,0,0))
    P0=dict(A,waist=(2,0,0),neck=(12,14,4),shL=(-12,0,-10),elL=(-40,0,0));P1=[reach(P0,'R',np.array([.235-.010*u,.40-.05*u,.135])) for u in(0,1)]
    o['scr']=[man({k:tuple(np.array(P1[0].get(k,(0,0,0)))*(1-q)+np.array(P1[1].get(k,(0,0,0)))*q) for k in set(P1[0])},**K) for q in(0,.5,1)]
    o['still']=man(dict(A,neck=(2,0,0)),**K);o['front']=man(A,yaw=0,pitch=2,cen=(0,.02,0),ext=2.0,w=300,h=500);o['back']=man(dict(A,shL=(0,0,-20),shR=(0,0,20)),yaw=180,pitch=2,cen=(0,.40,0),ext=1.16,w=300,h=500)
    k=dict(yaw=0,pitch=0,cen=(0,.40,0),ext=.84,w=300,h=500);d=sprite(CL,aol=.1,aon=14,**k);d=face(d,{});o['tor']=S(d);o['liv']=S(sprite([('liver','.','liver','lobe')],aol=.05,**k));o['lpix']=[[float(z) for z in d['pix'](np.array(q))] for q in((-.07,.30,.08),(-.02,.24,.06),(.3,.30,0.),(.185,.50,0.),(0,.49,.03))]
    print(o['lpix']);o['sh']=man(dict(shL=(-8,0,-6),shR=(0,0,14)),yaw=-52,pitch=4,cen=(.20,.45,0),ext=.42,w=300,h=500,aol=.04)
    dump('man',o);show([o['scr'][0],o['scr'][2],o['still'],o['front'],o['back'],o['tor'],o['liv'],o['sh']],Q+'t/b2.png',k=1,bg=(150,170,170))
if 'org' in t_:
    a=[lathe([(.001,.10),(.30,.10),(.40,.085),(.44,.05),(.44,-.05),(.40,-.085),(.30,-.10),(.001,-.10)],80)];O._C['tb']=[('tb',a[0])]
    def sc(v,n):v=v.copy();k=(np.abs(v[:,2])<.03)&(v[:,1]>.05);v[k,1]-=.03;return v
    o=dict(tab=S(sprite([('tb','.',hx('485068 687088 8890a4 a8b0c0 c4cad6 dce0e8 eceff4 f8fafc ffffff ffffff ffffff'),'cartilage')],w=200,h=140,ext=.75,cen=(0,0,0),yaw=0,pitch=48,aon=10,aol=.2,deform=sc)))
    TU=lathe([(.10,.62),(.10,.50),(.12,.49),(.30,.42),(.33,.38),(.34,.0),(.35,-.55),(.35,-.62)]);v=TU.vertices.copy();q=np.clip((.42-v[:,1])/1.0,0,1);v[:,2]*=(1-.94*q);v[:,0]*=(1+.22*q);TU=trimesh.Trimesh(v,TU.faces,process=False)
    CAP=lathe([(.001,.84),(.13,.84),(.145,.82),(.155,.60),(.10,.60)]);W=hx('5c7088 7c90a4 9cb0c0 b8cad6 cfdde6 e2ecf2 f0f6fa fafdfe ffffff ffffff ffffff');O._C['cu']=[('cu',TU)];O._C['cc']=[('cc',CAP)]
    d=S(sprite([('cu','.',W,'cartilage'),('cc','.',TEE,'cartilage')],w=180,h=340,ext=1.62,cen=(0,.10,0),yaw=12,pitch=0,aon=10,aol=.2));o['cream']=d
    for n,f,kk in(('kid','kidneytap/a/b_kidney.pkl','kidA'),('thy','parkedcar/a/thy.pkl',None)):x=pickle.load(open('/home/claude/px/vid/'+f,'rb'));x=x[kk] if kk else x;o[n]=S(x)
    x=pickle.load(open('/home/claude/px/vid/thinnerblood/a/her.pkl','rb'));o['her']=[S(q) for q in x[:2]];x=pickle.load(open('/home/claude/px/vid/leaningpipe/a/org.pkl','rb'))['far'];o['far']={k:x[k] for k in('liv','livg','org','orgg','p')};o['far']['duct']=S(x['duct'][0]);o['far']['ductB']=S(x['duct'][4]);o['far']['gb']=S(x['gb'][0]);o['far']['gbB']=S(x['gb'][4])
    dump('org',o);show([o['tab'],o['cream'],o['kid'],o['thy'],o['her'][0],o['far']['ductB']],Q+'t/b3.png',k=1,bg=(150,170,170))
if 'hand' in t_:
    s=open('/home/claude/px/vid/deadtenants/hands.py').read().split("if __na"+"me__=='__main__'")[0];exec(s);BRN=SKB
    sleeve=lambda m,y0=0:trimesh.Trimesh(np.array([[0,90,0],[.01,90,0],[0,90.01,0]]),np.array([[0,1,2]]),process=False)
    o={};REL=({2:(8,16,10),3:(10,18,12),4:(12,20,13),5:(14,22,14),1:(4,10,12)},{2:7,3:2,4:-4,5:-10,1:4})
    o['claw']=[shot(*CL(q),mir=-1,yaw=180,pitch=30,roll=75,w=460,h=380,ext=2.85,cen=(.55,.0,0),aon=14) for q in np.linspace(0,1,4)]
    o['arm']=shot(*REL,w=300,h=620,ext=4.3,cen=(0,-.55,0),yaw=180,pitch=0,aon=14);dump('hand',o);print({k:[tuple(int(z) for z in p) for p in q] for k,q in o['claw'][0]['J'].items()});show([o['claw'][0],o['claw'][3],o['arm']],Q+'t/b4.png',k=1,bg=(150,170,170))
