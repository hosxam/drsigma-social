"""posable: the doctor who runs, and her on the edge of the bed"""
import sys;sys.path.insert(0,'/home/claude/px/vid/silentchest')
from manbody import *
import manbody as B,hergeo as G,time
T0=time.time();D='/home/claude/px/vid/silentchest/a/'
SCR=hx('02201e 063630 0a4e46 10685c 1a8474 2ca08c 4cbca4 7ad4be a8e8d6 d4f8ec f4fffa');COAT=hx('2a3048 444c66 626c86 828ca4 a2acc0 bec6d6 d6dce6 e8ecf2 f4f6fa ffffff ffffff')
SHOE=hx('30161a 5c2224 8c2e2c b84034 dc5a40 f07c56 f8a27a fcc6a4 fee2cc fff4ea ffffff');SOLE=hx('30343c 505660 747c88 98a0aa bac0c8 d4d8dc e8eaec f6f7f8 ffffff ffffff ffffff')
O._C['h_shoe']=[('h_shoe',shell(lambda c:(c[:,1]<-.785),.014,10))];O._C['h_sole']=[('h_sole',shell(lambda c:(c[:,1]<-.862),.021,6))]
tors=lambda c:~isarm(c)
O._C['h_scrub']=[('h_scrub',shell(lambda c:(isarm(c)&(c[:,1]>.33))|(tors(c)&(c[:,1]>.02)&(c[:,1]<.625-.09*np.clip(c[:,2]/.1,0,1)*(np.abs(c[:,0])<.07))),.017,6))]
def skirt():
    """white coat tails from the waist to the knee, open at the front"""
    R=[];n=60;ys=np.linspace(.30,-.36,40)
    for y in ys:
        k=ss_(y,.10,-.36);a=np.linspace(np.radians(24+10*k),np.radians(336-10*k),n);wx=.178+.05*k;wz=.128+.055*k;f=.010*k*np.sin(a*9)
        R.append(np.stack([(wx+f)*np.sin(a),np.full(n,y),-.005+(wz+f)*np.cos(a)],1))
    V=np.concatenate(R);F=[]
    for j in range(len(ys)-1):
        for i in range(n-1):a,b=j*n+i,j*n+i+1;F+=[[a,b,a+n],[b,b+n,a+n],[a,a+n,b],[b,a+n,b+n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
O._C['c_tail']=[('c_tail',skirt())];O._C['c_coat']=[('c_coat',shell(lambda c:(isarm(c)&(c[:,1]>.10))|(tors(c)&(c[:,1]>.10)&(c[:,1]<.60)&~((c[:,2]>.0)&(np.abs(c[:,0])<.02+(c[:,1]-.10)*.16))),.026,5))]
DOC=[('h_skinc','.',TAN,'skin'),('h_hair','.',HAIR,'skin'),('h_brow','.',HAIR,'x'),('h_trou','.',SCR,'bone'),('h_scrub','.',SCR,'bone'),('h_shoe','.',SHOE,'bone'),('h_sole','.',SOLE,'x')]
def runpose(p):
    """p 0..1 one full stride"""
    s=lambda q:np.sin(2*np.pi*(p+q));P={}
    for sd,o in(('L',0.),('R',.5)):
        h=-18-34*s(o);kn=28+46*max(0,np.sin(2*np.pi*(p+o)+3.9))**1.0+ (22 if s(o)>0 else 0)*s(o);P['hip'+sd]=(h,0,0);P['kn'+sd]=(kn,0,0);P['an'+sd]=(-6+22*max(0,-s(o)),0,0)
        a=34*s(o+.5);P['sh'+sd]=(-a+6,0,-14 if sd=='L' else 14);P['el'+sd]=(-86,0,0)
    P.update(waist=(13,0,0),neck=(-9,0,0),root=(0,.035*abs(np.cos(2*np.pi*p)),0),rroot=(0,0,0));return P
def runner(p,cam,aon=14):
    f=poser(runpose(p))
    def g(v,n):
        if n=='c_tail':
            y=v[:,1];k=ss_(y,.12,-.36)*np.clip(-v[:,2]*7+.55,0,1);v=v.copy();v[:,2]-=(.17+.05*np.sin(4*np.pi*p))*k;v[:,1]+=.08*k*k;w=np.array(poser(dict(waist=(13,0,0),root=runpose(p)['root']))(v,n));return w
        return f(v,n)
    d=sprite(DOC,deform=g,aol=.08,aon=aon,**cam);X=d['P'];nm=np.array(d['names']+['']);im=d['im']
    return dict(im=im,m=d['m'],view=d['view'])
LEG=dict(cen=(0,-.44,-.02),ext=1.02,yaw=-62,pitch=5,w=300,h=340);FULL=dict(cen=(0,-.02,.0),ext=2.0,yaw=-58,pitch=4,w=260,h=420)
# ---- her: female meshes brought into the man's joint frame
KY=1.062
def toman(v):v=np.array(v,float);v[:,1]*=KY;v[:,0]*=1.03;return v
SIT=dict(rroot=(0,0,0),hipL=(-84,0,-7),hipR=(-84,0,7),knL=(80,0,0),knR=(80,0,0),waist=(27,0,0),neck=(-24,0,0),shL=(-46,0,-8),shR=(-46,0,8),elL=(-8,0,0),elR=(-8,0,0))
def her(P,k,cam,aon=14):
    f=poser(P);J_=np.array(J['neck'])
    def df(v,n):
        nn=n
        if 'hijab' in n:v=G.hijab(v,'hijab')
        elif 'trous' in n:v=G.tr_(v)
        elif 'tunic' in n:v=G.drape(v)
        else:v=G.tuck(v)
        v=toman(v);x,y,z=v.T;b=np.clip((y-.36)/.12,0,1)*np.clip((.70-y)/.07,0,1);v[:,1]+=.022*k*b;v[:,2]+=.014*k*b*(z>0);return f(v,'x')
    d=sprite([(D+'skinp.glb','.','skin','skin'),('hijab','.',G.HJ,'x'),(D+'tunic.glb','.',G.TU,'skin'),(D+'trous.glb','.',G.TR,'skin')],deform=df,aol=.08,aon=aon,**cam);return d
SITC=dict(cen=(0,.12,.22),ext=1.75,yaw=52,pitch=6,w=300,h=420)
if __name__=='__main__':
    o={};o['legs']=[runner(i/12,LEG) for i in range(12)];print(time.time()-T0,flush=True);o['full']=[runner(i/12,FULL) for i in range(12)];print(time.time()-T0,flush=True);pickle.dump(o,open(D+'run.pkl','wb'));print(time.time()-T0)
