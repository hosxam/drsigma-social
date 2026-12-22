"""two brothers: A teal T-shirt, clean shaven. B orange long sleeves, beard."""
from man import *
import time,sys
HERE='/home/claude/px/vid/twocages/a/';t0=time.time()
TEAL=hx('02181c 06282e 0a3c42 0e545a 147074 1e8e8e 34acA6 5cc6bc 8edcd0 c0eee4 f0fffa'.lower());ORNG=hx('200a04 3c1406 5e220a 863410 ae4a16 d0621e e87e30 f69c4e fcba78 ffd8a8 fff2dc')
HAIRA=hx('0c0a10 161218 221a20 32262a 443438 5a484a 74605e 8e7a76 a89690 c0b0a8 d8ccc4')
JEAN=hx('0a0e1a 121a2c 1c2840 283856 364a6c 465e84 5c769c 7890b2 98aeca bccce0 e4ecf6');SAND=hx('2a1c10 443020 604834 7e6248 9a7c5e b49676 ccb090 dec6a8 ecdac2 f6ecdc fffaf2')
_y=lambda c:c[:,1]
def outfit(tag,long,off,sag):
    f=shell(lambda c:((isarm(c)&(_y(c)>(.125 if long else .385)))|(tors(c)&(_y(c)>.07)))&neckl(c),off,5)
    v=np.asarray(f.vertices).copy();x,y,z=v.T
    if sag:
        a=np.arctan2(x,z+.02);low=ss_(y,.45,.10)*(~isarm(v));fold=.006*sag*np.sin(a*9+2.2*np.sin(y*14))*low+.007*sag*np.sin(y*70+3*np.sin(a*3))*low*.7;r=np.hypot(x,z)+1e-6
        g=1+(.030*sag*low+fold)/r;v[:,0]=x*g;v[:,2]=z*g;v[:,1]-=.03*sag*low
        am=isarm(np.asarray(f.vertices));w=ss_(y,.5,.3)*am;v[:,1]+=.004*sag*np.sin(y*110+z*40)*w;v[:,0]+=np.sign(x)*.006*sag*np.sin(y*85)*w
    f=trimesh.Trimesh(v,f.faces,process=False);tc=shell(lambda c:c[:,1]>-9,0.) if 0 else None;c=f.triangles_center
    arm_=np.abs(c[:,0])>armb(c[:,1])+.004
    for n,k in(('m_shirt',~arm_),('m_slvL',arm_&(c[:,0]>0)),('m_slvR',arm_&(c[:,0]<0))):
        q=trimesh.Trimesh(f.vertices,f.faces[k],process=False);q.remove_unreferenced_vertices();O._C[n+tag]=[(n,q)]
outfit('A',False,.012,.42);outfit('B',True,.014,.55);outfit('F',True,.012,.42);outfit('L',True,.020,1.)
for _s in'LR':
    for _k,_c in(('S',.40),('N',.15)):
        _g=1 if _s=='L' else -1
        O._C['m_arm'+_s+_k]=[('m_arm'+_s,c_(lambda c:isarm(c)&(c[:,0]*_g>0)&(_y(c)<=_c+.01)))];O._C['q_arm'+_s+_k]=[('q_arm'+_s,c_(lambda c:isarm(c)&(c[:,0]*_g>0)&(_y(c)>_c)))]
def lay(tag):
    c=TEAL if tag=='A' else ORNG;return [('m_body','.','skin','skin'),*[x for a in'LR' for x in((f'm_arm{a}'+('S' if tag=='A' else 'N'),'.','skin','skin'),(f'q_arm{a}'+('S' if tag=='A' else 'N'),'.',c,'bone'))],('hair','.',HAIRA,'smooth'),('h_trou','.',SAND if tag=='A' else JEAN,'bone'),('m_shirt'+tag,'.',c,'bone'),('m_slvL'+tag,'.',c,'bone'),('m_slvR'+tag,'.',c,'bone')]
def thin(k):
    def f(v,n):
        if n not in('m_body','m_armL','m_armR','q_armL','q_armR','hair') and not n.startswith('VH'):return v
        v=v.copy();y=v[:,1];h=ss_(y,.60,.68);v[:,0]*=1-.07*k*h;a=isarm(v)
        for s in(1,-1):
            m=a&(v[:,0]*s>0);u=np.clip((v[m,1]-.0)/.5,0,1);cx=s*(.355-.165*u);v[m,0]=cx+(v[m,0]-cx)*(1-.16*k)
        return v
    return f
def beard(d):
    X=d['P'].astype(float);nm=np.array(d['names']+['']);p=nm[d['pid']];x,y,z=X[...,0],X[...,1],X[...,2];sk=p=='m_body';im=d['im'];r=np.random.default_rng(4);ax=np.abs(x);h,w=y.shape
    b=np.clip((np.interp(ax,[0,.030,.046,.058,.064],[.757,.757,.760,.782,.808])-y)/.007,0,1)*np.clip((y-np.interp(ax,[0,.03,.052,.066],[.679,.686,.708,.745]))/.010,0,1);lip=((ax/.030)**2+((y-.729)/.0135)**2)<1;b=np.where(lip,0,b);b=np.where((y>.744)&(ax<.004),b*.3,b)
    hn=gaussian_filter(r.standard_normal((h,w)),(1.2,.5));hn/=hn.std();k=sk&(z>-.01)&(b>.06)&((hn*.24+.5)<b*.95);v=.26+.16*hn+.12*(im.mean(-1)/255);pal=hx('0c080a 160e10 241618 36221e 4c322a 664639');bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im[k]=pal[np.clip((v*6+bb*.8).astype(int),0,5)][k]
def hairfix(d):
    nm=np.array(d['names']+['']);p=nm[d['pid']];im=d['im'];h,w=p.shape;r=np.random.default_rng(5);hr=p=='hair';n=gaussian_filter(r.standard_normal((h,w)),(2.6,.55));n/=n.std();lum=(im@np.array([.3,.59,.11]))/255;v=np.clip(.10+.42*lum+.11*n,0,.99);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im[hr]=hx('08060a 140e12 20161a 2e2024 402e30 564040 6e5452')[np.clip(np.floor(v*7+bb*.7),0,6).astype(int)][hr]
    fr=cv2.dilate(hr.astype(np.uint8),np.ones((5,3),np.uint8))>0;k=(p=='m_body')&fr&(n>-.1);im[k]=(im[k]*.42).astype(np.uint8)
def undo(P,X):
    """posed -> rest coordinates for the head"""
    g=lambda k:np.array(P.get(k,(0,0,0)),float);inv=lambda X,M,j:(X-j)@M+j;X=(X-g('root'))@rot(*g('rroot'));X=inv(X,rot(*g('waist')),np.array(J['waist']));return inv(X,rot(*g('neck')),np.array(J['neck']))
def fill(d,tag):
    nm=np.array(d['names']+['']);p=nm[d['pid']];X=d['P'];im=d['im'];x,y=np.abs(X[...,0]),X[...,1];h,w=y.shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w]
    k=((p=='m_body')&(y<.60)&((x>.085)|(y<.52)));lum=(im@np.array([.3,.59,.11]))/255;q=np.clip(np.floor(lum*8+bb*.8),1,7).astype(int);im[k]=(TEAL if tag=='A' else ORNG)[q][k];k&=y<.105;im[k]=(SAND if tag=='A' else JEAN)[q][k]
def wide(v,wx):
    if wx==1:return v
    v=v.copy();v[:,0]*=1+(wx-1)*ss_(v[:,1],.62,.52);v[:,2]*=1+(wx-1)*.8*ss_(v[:,1],.45,.30);return v
def one(tag,P,th=0.,wx=1.,shut=0,mouth=0.,**k):
    k=dict(dict(w=236,h=330,ext=330/330.,cen=(0,.46,0),yaw=0,pitch=0,aon=16,aol=.05),**k);f=poser2(P);t=thin(th);sh={n+t_:n for n in('m_shirt','m_slvL','m_slvR') for t_ in'ABFL'}
    d=sprite(lay(tag),deform=lambda v,n:wide(f(t(v,n),n),wx),**k);d['P0']=d['P'];d['P']=undo(P,d['P'].astype(float));hairfix(d);fill(d,tag)
    if tag!='A':beard(d)
    if k.get('face',1) and d['view']['s']<700:                    # small painted face
        X=d['P'];nm=np.array(d['names']+['']);sk=(nm[d['pid']]=='m_body')&(X[...,2]>.03);x,y=X[...,0],X[...,1];im=d['im'];e=.55/d['view']['s']
        for s in(-1,1):
            u=np.abs(x-s*.0355);b=sk&(u<.017)&(np.abs(y-(.827-(.10*(u-.0) if 0 else 0)))<max(.0022,e));im[b]=(30,14,14)
            if shut:q=sk&(u<.015)&(np.abs(y-.808)<e);im[q]=(40,16,16)
            else:
                q=sk&(u<.015)&(np.abs(y-.8085)<max(.0052,e*1.3));im[q]=(226,212,202);q=sk&(u<.0062)&(np.abs(y-.8085)<max(.0056,e*1.3));im[q]=(34,18,14);q=sk&(u<.016)&(np.abs(y-.8150)<e);im[q]=(36,14,14)
        q=sk&(np.abs(x)<.022-.006*mouth)&(np.abs(y-.7285+.004*mouth)<max(.0016,e*.9)+.0085*mouth);im[q]=(70,18,22)
    nm=np.array(d['names']+['']);d['arm']=np.isin(nm[d['pid']],['m_armL','m_armR','m_slvL','m_slvR'])&d['m'];return {a:d[a] for a in('im','m','view','arm')}
sit={}
H_=dict(arm('L',(.225,.12,.05),(1,-.2,-.6),(-.1,.1,1)),**arm('R',(-.225,.12,.05),(-1,-.2,-.6),(.1,.1,1)))
def idle(i,n):a=2*np.pi*i/n;return dict(H_,waist=(.8*math.sin(a),0,0),neck=(-.8*math.sin(a),0,.8*math.cos(a)))
def fist(x=.0,y=.695,z=.155):return arm('R',(x-.055,y-.035,z+.03),(-1,-.9,.2),(0,1,.3))
def cough(k,j=0.):
    """k 0 upright .. 1 folded, turned to screen right"""
    P=dict(waist=(34*k+4*j,6*k,-3*k),neck=(16*k+6*j,0,-2*k));P.update(arm('R',(-.20+.10*k,.12+.20*k,.06+.12*k),(-1,-.2,-.6),(.1,.1,1)))
    w=ss_(k,.05,.7);t=np.array([.225,.12,.05])*(1-w)+np.array([.045,.660,.165])*w+np.array([.05,0,.12])*math.sin(math.pi*w);P.update(arm('L',t,(1,-.5+.1*w,-.3),(-.2*w,.2+.8*w,1-.7*w)));return P
def sv(n,x):pickle.dump(x,open(HERE+n+'.pkl','wb'));print(n,len(x),round(time.time()-t0,1),flush=True)
def big(tag,w,h,s,cy,th=0.):
    d=sprite(lay(tag),w=w,h=h,ext=h/s,cen=(0,cy,0),yaw=0,pitch=0,aon=24,aol=.03,deform=thin(th));hairfix(d)
    if tag!='A':beard(d)
    return {a:d[a] for a in('im','m','view')}
def stand(tag,P,th):
    return one(tag,P,th,1.13 if tag=='F' else .93,w=300,h=520,ext=520/410.,cen=(0,.33,0),aon=16,yaw=14)
B={}
B['A']=lambda:[one('A',idle(i,6),yaw=-8) for i in range(6)]
B['B']=lambda:[one('B',idle(i,4),.6,yaw=10) for i in range(4)]
B['Bc']=lambda:[one('B',cough(k,j),.6,shut=k>.3,mouth=m,yaw=9) for k,j,m in((.0,0,0),(.2,0,.3),(.45,0,.8),(.7,.4,1),(.85,1,1),(.72,0,.6),(.85,1,1),(.7,0,.4))]
B['Abig']=lambda:[big('A',300,520,1080,.715)]
B['Bbig']=lambda:[big('B',300,520,1080,.715,.8)]
B['Ahalf']=lambda:[big('A',300,520,640,.60)]
B['Bhalf']=lambda:[big('B',300,520,640,.60,.8)]
B['loose']=lambda:[stand('F',dict(H_),0.),stand('L',dict(H_),1.)]+[stand('L',dict(H_,waist=(1.2*math.sin(a),0,0),**arm('R',(-.26-.03*math.sin(a),.20,.15+.02*math.sin(a)),(-1,-.3,-.5),(0,.6,1))),1.) for a in np.arange(6)*np.pi/3]
def pill():
    o=[]
    for k in np.linspace(0,1,6):
        t=np.array([-.12,.36,.26])*(1-k)+np.array([-.035,.655,.185])*k;o.append(one('F',dict(H_,**arm('R',t,(-1,-.7,-.1),(.2,1,.2))),.2,w=300,h=520,ext=520/760.,cen=(0,.60,0),aon=18))
    return o
B['pill']=pill
def pillA():
    o=[]
    for k in np.linspace(0,1,6):
        t=np.array([-.12,.36,.26])*(1-k)+np.array([-.035,.655,.185])*k;o.append(one('A',dict(H_,**arm('R',t,(-1,-.7,-.1),(.2,1,.2))),0,w=300,h=520,ext=520/760.,cen=(0,.60,0),aon=18))
    return o
B['pillA']=pillA
GV=dict(w=300,h=520,ext=520/760.,cen=(0,.60,0),yaw=0,pitch=0,aol=.03,aon=20)
def glassy():
    t=lambda d:{a:d[a] for a in('im','m','view')};pose=poser2(dict(H_));o={}
    o['skin']=t(sprite([('m_body','.','skin','skin'),('m_armL','.','skin','skin'),('m_armR','.','skin','skin')],deform=lambda v,n:pose(v,n),**GV))
    o['lung']=t(sprite([('lung','(?i)segment','lung','lung')],**GV));o['tree']=t(sprite([('lung','(?i)bronchus$','cart','tube'),('larynx','.','cart','cartilage'),('trachea','.','cart','tube'),('bronchus','.','cart','tube')],**GV));o['skel']=None
    return o
B['glass']=glassy
def glassS():
    GV.update(w=170,ext=520/500.,cen=(0,.52,0));return glassy()
B['glassS']=glassS
if __name__=='__main__':
    for k in(sys.argv[1:] or B):
        x=B[k]();sv(k,x);z=[v for v in(x if isinstance(x,list) else x.values()) if v]
        cv2.imwrite(HERE+'p_'+k+'.png',np.concatenate([np.where(d['m'][...,None],d['im'],np.uint8([40,60,50])) for d in z],1)[...,::-1])
