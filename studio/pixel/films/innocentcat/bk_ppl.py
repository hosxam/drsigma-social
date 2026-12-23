"""her: plum? no: emerald dress, lilac scarf, hand on her belly (standing, sitting); him: blue shirt, kneeling at the tray"""
import sys;sys.path.insert(0,'/home/claude/px/vid/innocentcat')
from pset import *
import pset
SKW=hx('32140e 542618 7c402c a25c40 c07a56 d89870 e8b48c f4ceae fce2ca fff2e4 ffffff')
HJ=hx('1c1038 321e58 4c3280 664aa2 8266c0 9e84d6 b8a2e6 d0c0f2 e4daf8 f4effc ffffff');DR=hx('03140f 06261b 0a3c2a 0f543a 166e4c 228862 3ca27a 66bc98 98d6ba c8ecdc f2fcf8')
SHM=hx('08122e 0e1e4a 162e6a 20428c 2e5aae 4676ca 6894de 90b4ec b8d0f6 dce8fc ffffff');TRM=hx('060818 0c1028 141a3c 1e2852 2a386a 3a4c84 5064a0 6c80ba 94a6d2 c0cce8 eef2fc')
WHO['H']=dict(sk=SKW,hj=HJ,dr=DR,sc=.95,sx=.78)
AM=.098
def bump(v,A=AM):
    v=np.asarray(v,float).copy();k=v[:,2]>-.03;up=np.where(v[:,1]>.17,.150,.20);w=np.exp(-((v[:,0]/.150)**2+((v[:,1]-.17)/up)**2))*k;v[:,2]+=A*w;return v
_robe=pset.robe
def robe(P,ph=None,amp=0.):
    m,v,p,st,n=_robe(dict(P,root=(0,0,0),rroot=(0,0,0),sc=1.),ph,amp);w=np.asarray(m.vertices,float);w[:,0]*=.80;w=bump(w);lo=np.clip((.02-w[:,1])/.5,0,1)*(w[:,2]>0);w[:,2]+=.028*lo
    return trimesh.Trimesh(P.get('sc',1.)*(w@rot(*P.get('rroot',(0,0,0))).T)+np.array(P.get('root',(0,0,0)),float),m.faces,process=False),v,p,st,n
pset.robe=robe
def her(P,sit=False):
    R,Q_=woman('H',P,extra=False,sit=sit);o=[]
    for r in R:
        if r[4]=='top':m=RAW['b_tee'];v=np.asarray(m.vertices,float);r=(trimesh.Trimesh(poser(Q_)(bump(v),'b_tee'),m.faces,process=False),v)+r[2:]
        o.append(r)
    return o
def handbel(P,side,s,y,o,dn):
    f=poser(P);q=f(bump(np.array([[s,y,.13]])),'b_tee')[0];q2=f(bump(np.array([[s,y,.23]])),'b_tee')[0];n=(q2-q)/np.linalg.norm(q2-q);return hold2(P,q+n*o,side,dn,-n)
B0=dict(root=(0,0,0),rroot=(0,-48,0),waist=(-3,0,0),neck=(16,6,0),shL=(4,0,-14),shR=(2,0,12),elL=(-14,0,0),elR=(-14,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
S0=dict(root=(0,-.40,0),rroot=(0,-34,0),hipL=(-86,0,-9),hipR=(-86,0,9),knL=(84,0,0),knR=(80,0,0),waist=(-2,0,0),neck=(14,10,0),shL=(-14,0,-10),shR=(-14,0,10),elL=(-30,0,0),elR=(-30,0,0),sc=.95,sx=.78,twL=0.,twR=0.)
KN=dict(root=(0,-.40,0),rroot=(0,62,0),hipL=(-84,0,-6),hipR=(4,0,8),knL=(88,0,0),knR=(88,0,0),anL=(0,0,0),anR=(40,0,0),waist=(44,0,0),neck=(4,0,0),shL=(-30,0,-10),shR=(-30,0,10),elL=(-30,0,0),elR=(-30,0,0),sc=.97,sx=.90,twL=0.,twR=0.)
def pz(n,f):
    p=A_+'pz_%s.pkl'%n
    if os.path.exists(p) and 're_'+n not in sys.argv:return pickle.load(open(p,'rb'))
    q=f();pickle.dump(q,open(p,'wb'));return q
CS=camera(0,4,255,(.0,.02,0))
if __name__=='__main__':
    A=sys.argv[1:];q='q' in A;n=5 if q else 12;o={}
    def st():
        g=rot(*B0['rroot']);P=handbel(B0,'R',-.045,.115,.028,g@np.array([.75,-.35,.35]));return handbel(P,'L',.045,.255,.028,g@np.array([-.8,-.25,.3]))
    def si():
        g=rot(*S0['rroot']);P=handbel(S0,'R',-.045,.13,.028,g@np.array([.75,-.35,.35]));return handbel(P,'L',.045,.255,.028,g@np.array([-.8,-.25,.3]))
    F=lambda ey,sm=.5,br=.2,gy=-.002:[('fskin',dict(o=ey,brow=br,gy=gy))]
    if 'stand' in A:
        P=pz('stand',st);L=[]
        for w_,nk,ey in([(0,16,1.)] if q else [(0,16,1.),(-.7,16,1.),(-1.4,16,1.),(0,16,.06),(-.7,30,.8),(-1.2,30,.8),(-.7,30,.06)]):L.append(people([her(dict(P,waist=(-3+w_,0,0),neck=(nk,6,0)))],CS,faces=F(ey),aon=n,mood='room'))
        o['stand']=L
    if 'sit' in A:
        P=pz('sit',si);L=[]
        for w_,nk,ey in([(0,14,1.)] if q else [(0,14,1.),(-.7,14,1.),(-1.4,14,1.),(0,14,.06)]):L.append(people([her(dict(P,waist=(-2+w_,0,0),neck=(nk,10,0)),sit=True)],CS,faces=F(ey),aon=n,mood='room'))
        o['sit']=L
    if 'man' in A:
        L=[]
        def mk(u):
            g=rot(*KN['rroot']);P=dict(KN);r=np.array(P['root']);t=r+g@np.array([-.26,-.24,.40+.10*u]);P=hold2(P,t+np.array([0,.10*math.sin(math.pi*u),0]),'R',g@np.array([.1,-.55,.8]),g@np.array([.6,-.7,-.2]));t=r+g@np.array([.16,-.0,.46]);return hold2(P,t,'L',g@np.array([0,-.8,.5]),g@np.array([-.3,-.9,.0]))
        for i,u in enumerate((0.,) if q else (0.,.5,1.)):
            Q['shirt']=SHM;Q['jean']=TRM;Q['shoe']=PC['navy'];P=pz('man%d'%i,lambda:mk(u));cam=camera(0,4,255,(.12,-.32,0));pt=hpt(P,'R');r=people([man(P,skin=SKW)],cam,faces=[('skin',dict(o=.8,brow=.1,gy=-.002))],aon=n,mood='room',pts=[pt]);L.append(r)
        o['man']=L
    for k,v in o.items():
        if not q:pickle.dump(v,open(A_+k+'.pkl','wb'))
        showim(v,'t/p_%s.png'%k,k=1.5,bg=(230,190,120))
    print(time.time()-t0)
