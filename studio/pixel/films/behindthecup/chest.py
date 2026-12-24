"""where the smoke goes and where the coffee goes: glass body turned a little, windpipe in front, food pipe behind it"""
import sys;sys.path[:0]=['/home/claude/px/vid/behindthecup']
from man import *
import organ as O
from skimage.measure import marching_cubes
from scipy.interpolate import splprep,splev
os.chdir('/home/claude/px/mesh')
def spl(P,n):P=np.array(P,float);t,_=splprep(P.T,s=0,k=min(3,len(P)-1));return np.stack(splev(np.linspace(0,1,n),t),1)
def blobt(P,r,g=.0016):
    P=np.asarray(P);lo=P.min(0)-max(r)-.006;hi=P.max(0)+max(r)+.006;ax=[np.arange(a,b,g) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);f=np.full(G.shape[:3],9.)
    for p,q in zip(P,r):f=np.minimum(f,np.linalg.norm(G-p,axis=-1)-q)
    v,F,_,_=marching_cubes(gaussian_filter(f,1.),0.);return trimesh.Trimesh(v*g+lo,F[:,::-1],process=False)
MO=(0,.737,.095)
AIR=spl([MO,(0,.738,.062),(0,.732,.030),(0,.708,.014),(0,.684,.020),(-.002,.664,.036),(-.002,.640,.038),(-.003,.60,.024),(-.004,.565,.006),(-.007,.543,-.006)],160)
GUL=spl([MO,(0,.738,.062),(0,.732,.026),(0,.706,.004),(0,.676,.000),(.001,.645,.006),(.003,.60,-.006),(.004,.55,-.030),(.004,.50,-.046),(.010,.455,-.046),(.026,.428,-.030),(.046,.412,-.012)],220)
STO=spl([(.058,.437,-.020),(.070,.412,-.006),(.070,.384,.016),(.055,.360,.036),(.028,.347,.048),(.000,.350,.050)],60);SR=np.interp(np.linspace(0,1,60),[0,.2,.45,.7,.88,1],[.026,.036,.036,.029,.019,.011])
RB=spl([(-.007,.543,-.006),(-.020,.531,-.010),(-.040,.518,-.012),(-.058,.500,-.012),(-.074,.470,-.018)],60);LBr=spl([(-.007,.543,-.006),(.010,.530,-.012),(.034,.514,-.020),(.054,.496,-.026),(.070,.462,-.032)],60)
YAW,PIT=float(os.environ.get('YAW',38)),4;S=1080.;W_,H_=460,760;CEN=(.0,.575,.0)
KW=dict(w=W_,h=H_,ext=H_/S,cen=CEN,yaw=YAW,pitch=PIT,aol=.03,edge=.003)
if __name__=='__main__':
    T='t' in sys.argv;a=5 if T else 16;o={}
    P=dict(shL=(0,0,-8),shR=(0,0,8));cam=camera(YAW,PIT,S,CEN);d=render(him(P,0),cam,w=W_,h=H_,aon=6,aol=.2,edge=.02);nm=np.array(d['names']+[''])[d['pid']];o['body']=dict(m=d['m'],N=d['N'].astype(np.float16),e=d['e'],v=d['v'].astype(np.float16),skin=np.isin(nm,['skin','hair','brow']))
    ph=P_['gut'];O._C['gul']=[('gul',blobt(GUL[25:],np.interp(np.linspace(0,1,195),[0,.12,.25,.9,1],[.0085,.0085,.0075,.0075,.011])))];O._C['sto']=[('sto',blobt(STO,SR))];O._C['pha']=[('pha',blobt(AIR[22:78],np.interp(np.linspace(0,1,56),[0,.5,1],[.010,.0100,.0085])))]
    air=[n for n in O.names('lung') if 'segment' not in n and 'hilum' not in n];print(len(air),[n for n in O.names('lung') if n not in air][:30],flush=True)
    rx='^('+'|'.join(re.escape(n) for n in air)+')$'
    g=lambda d:dict(im=d['im'],m=d['m'])
    o['back']=g(sprite([('gul','.',hx('2a0810 4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0 ffeade ffffff'),'wet'),('sto','.',P_['gut'],'wet')],aon=a,**KW))
    o['air']=g(sprite([('pha','.',P_['gut'],'wet'),('larynx','.','cart','cartilage'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage'),('lung',rx,hx('1c2c34 34505a 547680 789aa2 9cbac0 bcd4d6 d6e8e8 eaf6f4 f8fefc ffffff ffffff'),'smooth')],aon=a,**KW))
    o['lung']=g(sprite([('lung','^(?!'+'|'.join(re.escape(n) for n in air)+').*','lung','lung')],aon=a,**KW))
    pj=lambda Q:proj(cam,np.asarray(Q,float),W_,H_)[:,:2]
    o['p']=dict(air=pj(AIR),gul=pj(GUL),sto=pj(STO),R=pj(RB),L=pj(LBr));pickle.dump(o,open(HERE_+'a/chest.pkl','wb'),4)
    i=np.full((H_,W_,3),(20,14,40),np.uint8);b=o['body'];i[b['m']]=(np.array([60,60,130])*(.3+b['v'][b['m']][:,None])).clip(0,255);i[b['e']&b['m']]=(130,120,220)
    k=o['back'];i[k['m']]=k['im'][k['m']];k=o['lung'];i[k['m']]=(i[k['m']]*.55+k['im'][k['m']]*.45);k=o['air'];i[k['m']]=k['im'][k['m']]
    for q in o['p'].values():
        for x,y in q[::6]:i[int(y),int(x)]=(255,255,0)
    cv2.imwrite(HERE_+'t/chest.png',i[...,::-1])
