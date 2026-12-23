"""gloved hands: one that works the pump spray, one that says stop"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
import os;os.chdir("/home/claude/px/mesh")
HERE='/home/claude/px/vid/sparring/'
GL=hx('0a1c44 10306a 184890 2462b0 387ecc 5698de 7cb2ea a4cef4 c8e4fa e6f4fe ffffff')
WH=hx('30384a 4a5468 68748a 8894a8 a6b0c2 c0c8d6 d6dce6 e8ecf2 f6f8fa ffffff ffffff');RD=hx('30040c 580a16 841222 ae1c2e d03040 e84c54 f4706c fc9a8c ffc4b4 ffe6dc ffffff')
src=open('hand.py').read().split("if __na"+"me__")[0]
def hand(curl,spr):
    s=re.sub(r"curl=\{.*?\};spr=\{.*?\}","curl=CU;spr=SP",src);g={};exec(s,g);g['SG']=-1;g['CU']=curl;g['SP']=spr;m,r,I=g['build']();return m,I
def norm(m,I):
    """fingers up +y, palm to +z, thumb side along x; wrist at 0"""
    u=I['u'];n=I['n'];l=np.cross(u,n);A=np.stack([l,u,n]);f=lambda p:(np.asarray(p)-I['wr'])@A.T;return trimesh.Trimesh(f(m.vertices),m.faces,process=False),{k:[f(p) for p in q] for k,q in I['jp'].items()}
def lathe(prof,n=28):
    V=[];F=[]
    for r,y in prof:V+=[(r*np.cos(a),y,r*np.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    for j in range(len(prof)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
def spray(curl,spr,press=0.,mir=1,yz=None,r=.17,top=None,LN=.95,sw=0):
    """hand + pump spray; bottle axis vertical, nozzle to -x, wrist to +x"""
    m,J=norm(*hand(curl,spr));t=J[2][3]
    if yz is None:yz=np.mean([J[f][k][1:] for f in(3,4,5) for k in(0,1,2,3)],0)
    A=np.array([[0,-1,0],[-1,0,0],[0,0,-1.]])*np.array([[1],[1],[mir]])          # x->-Y, y->-X
    c=np.array([0,yz[0],yz[1]]);f=lambda p:(np.asarray(p)-c)@A.T;h=trimesh.Trimesh(f(m.vertices),m.faces if mir>0 else m.faces[:,::-1],process=False);T=f(t);h1=T[1]-.07 if top is None else top;h0=h1-LN;H_=LN;y=lambda q:h0+H_*q;k=r/.172
    dy=-.05*press;Q=lambda p:[(a*k,b) for a,b in p];body=lathe(Q([(0,y(0)),(.150,y(0)),(.172,y(.03)),(.172,y(.56)),(.150,y(.60)),(.112,y(.63)),(.112,y(.66)),(0,y(.66))]));lab=lathe(Q([(.176,y(.12)),(.179,y(.13)),(.179,y(.46)),(.176,y(.47))]));col=lathe(Q([(0,y(.64)),(.135,y(.64)),(.135,y(.74)),(.05,y(.74))]));cap=lathe(Q([(0,y(.78)+dy),(.128,y(.78)+dy),(.138,y(.80)+dy),(.138,y(.95)+dy),(.10,y(1.)+dy),(0,y(.985)+dy)]))
    q=lathe([(0,0),(.050,0),(.040,.38),(.026,.40),(0,.395)],16);v=q.vertices;noz=trimesh.Trimesh(np.stack([-.10-v[:,1],y(.88)+dy+v[:,0],v[:,2]],1),q.faces,process=False)
    for q in(body,lab,col,cap,noz):q.fix_normals()
    return h,body,lab,col,cap,noz,np.array([-.50,y(.88)+dy,0]),T
def reg(o):
    for k,m in zip(('g','sb','sl','sc','sp','sn'),o[:6]):O._C[k]=[(k,m)]
LAY=[('g','.',GL,'skin'),('sb','.',RD,'cartilage'),('sl','.',WH,'x'),('sc','.',WH,'cartilage'),('sp','.',WH,'cartilage'),('sn','.',WH,'cartilage')]

GLS=hx('24485a 42707f 6a9cab 94c2cc bcdee2 daf0f0 f2fbfa ffffff');LQ=hx('5a2a4c 86446e b0688e d094ae e8bccc f6dce4 fff4f6');LQ2=hx('33506e 4e7090 7294b0 9cb8cc c4d8e2 e4eff2 ffffff');CPL=hx('5a1c08 8a3410 bc5418 e47c2c f6a654 fccc8c ffeccc ffffff');CPK=hx('1a2230 2c384a 465468 66768a 8a98aa b2bcc8 d8dee4 ffffff')
R1=lambda p,n=36:lathe(p,n)
def vial(y0,r=.19,H_=.98):
    y=lambda q:y0+q*H_;k=r/.19;Q=lambda p:[(a*k,b) for a,b in p]
    body=R1(Q([(0,y(0)),(.165,y(0)),(.19,y(.03)),(.19,y(.62)),(.178,y(.69)),(.115,y(.76)),(.105,y(.80)),(.128,y(.82)),(.128,y(.845)),(0,y(.845))]));lab=R1(Q([(.190,y(.16)),(.194,y(.17)),(.194,y(.50)),(.190,y(.51))]));band=R1(Q([(.192,y(.40)),(.197,y(.41)),(.197,y(.47)),(.192,y(.48))]))
    cap=R1(Q([(0,y(.83)),(.138,y(.83)),(.142,y(.85)),(.142,y(.945)),(.150,y(.95)),(.150,y(.99)),(.135,y(1.)),(0,y(1.))]))
    for q in(body,lab,band,cap):q.fix_normals()
    return body,lab,band,cap
def regv(o,g=None):
    if g is not None:O._C['g']=[('g',g)]
    for k,m in zip(('vb','vl','vn','vc'),o):O._C[k]=[(k,m)]
def LV(live,hand=True):c=CPL if live else CPK;return ([('g','.',GL,'skin')] if hand else [])+[('vb','.',LQ if live else LQ2,'cartilage'),('vl','.',WH,'x'),('vn','.',c,'x'),('vc','.',c,'cartilage')]
def glass(d):
    """clear glass above the liquid, bright streak down the left side"""
    nm=np.array(d['names']+['']);return d
def sheet_(R,f):
    h=max(a.shape[0] for a in R);cv2.imwrite(f,np.concatenate([np.pad(a,((0,h-a.shape[0]),(0,0),(0,0))) for a in R],1)[...,::-1])
def imk(d,bg=(40,30,60)):a=d['im'].copy();a[~d['m']]=bg;return a
def cuff():return lathe([(0,0),(.36,0),(.38,.05),(.40,.5),(.42,.55),(.48,2.6),(.5,4.5)],40)
if __name__=='__main__':
    C0={2:(28,58,30),3:(34,62,34),4:(40,66,36),5:(46,70,40),1:(-20,40,40)};S1={2:10,3:2,4:-4,5:-9,1:-24};o_={}
    C_o={2:(8,22,12),3:(8,24,14),4:(10,26,14),5:(14,28,16),1:(0,14,10)}
    v2=lambda p:np.stack([.98+p[:,1],-.02+p[:,0],p[:,2]],1)
    for nm,c,lv in(('live',C0,1),('kill',C0,0),('open',C_o,2)):
        o=spray(c,S1,mir=-1,r=.19);w=spray(C0,S1,mir=-1,r=.19)
        q=cuff();O._C['cf']=[('cf',trimesh.Trimesh(v2(q.vertices),q.faces,process=False))];O._C['cf'][0][1].fix_normals()
        v=vial(-.66,.205,1.04);g_=o[0];g_=trimesh.Trimesh(g_.vertices,g_.faces[g_.triangles_center[:,0]<1.35],process=False);regv(v,g_);L=LV(lv%2) if lv<2 else [('g','.',GL,'skin')]
        for k,(W_,*ex) in dict(b=(300,2.35,40),s=(150,2.35,40),p=(320,2.6,72)).items():
            ex,yw=ex
            d=sprite(L+[('cf','.',WH,'bone')],w=W_,h=W_,ext=ex,cen=(.55,.0,0),yaw=yw,pitch=14,aon=20,aol=.3,edge=.004);x=d['pix'](np.array([0,-.14,0.]));o_[nm+k]=dict(im=d['im'],m=d['m'],v=(float(x[0]),float(x[1])))
    regv(vial(-.5))
    for b in(1,0):
        for hh in(44,76,130,230):
            for p in(6,22):d=sprite(LV(b,False),w=int(hh*.50),h=hh,ext=1.10,cen=(0,0,0),yaw=0,pitch=p,aon=20,aol=.3,edge=.004);o_[('v',b,hh,p)]=dict(im=d['im'],m=d['m'])
    pickle.dump(o_,open(HERE+'a/hands.pkl','wb'))
    sheet_([imk(o_[k]) for k in('liveb','killb','openb','livep','openp','lives',('v',1,130,22),('v',0,130,6),('v',1,44,6),('v',1,230,6))],HERE+'ref/hd.png')

if __name__=='__main__' and 0:pass
