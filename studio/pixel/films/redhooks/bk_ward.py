"""hospital bay: she is propped up in bed, both hands on the thigh; the nurse (hijab) at the bedside asks again"""
import sys;sys.path.insert(0,'/home/claude/px/vid/borrowedache')
from ward import *
import ride as R
Q_='/home/claude/px/vid/redhooks/';q='q' in sys.argv;AO=3 if q else 10
HJ=hx('4a3410 6e5018 94702a b8923c d6b254 eccc70 f8de90 fdebb0 fff4cc fffae4 ffffff');DR=hx('0c0a34 16124e 221e6e 322e90 4644b0 5e60cc 7c80e0 9ca2ee bcc4f6 dce2fc ffffff')
NT=hx('2a0a1a 48122c 6c1c40 902a52 b43e66 ce5a7c e07c98 eea0b4 f8c4d0 fde4ea ffffff');NH=hx('2c2836 484456 686478 8a869a aaa6b8 c4c2d0 d8d6e0 e8e6ee f4f2f6 ffffff ffffff')
V_.update(apri=hx('06222a 0a343c 104a52 1a636a 287e82 3e9898 5eb0ac 86c8c0 b0dcd4 d6eee8 f2fbf8'),dado=hx('081a30 0e2844 163a5e 224e78 326692 4a80aa 6a9ac0 90b4d4 b4cee4 d6e4f0 f2f8fc'),cur=hx('2e1408 4c2210 703618 964e24 b86a38 d08852 e2a672 efc296 f8dabc fdeedc ffffff'))
PRW=dict(PRP,waist=(46,0,0),neck=(14,-34,6),hipR=(-15,0,4),knR=(13,0,0))
F_=dict(sc=.97,sx=.88)
def hers(P):
    o=[]
    for x in her(P)+[bibm(dict(F_,**P),HJ,'bib')]:
        n=x[4];o.append(x[:2]+((HJ if n in('hijab','bib') else R.SKA if n in('fskin','h_skinc') else DR),)+x[3:])
    m=RAW['h_trou'];v=np.asarray(m.vertices,float);n=np.asarray(m.vertex_normals);o.append((trimesh.Trimesh(poser(dict(F_,**P))(v+n*.012,'h_trou'),m.faces,process=False),v,DR,'cloth','robe'));return o
def blanket(P):
    k=poser(dict(F_,**P))(np.array([[-.12,-.40,.03]]),'h_trou')[0]
    g=grid(lambda u,v:(lp(-.50,.50,u),MT+.05+.19*max(0,1-abs(2*u-1)**2.6)**.7*(1-.35*v)+.13*math.exp(-((lp(-.5,.5,u)-k[0])/.13)**2-((lp(.18,1.02,v)-k[2])/.22)**2)+.010*math.sin(u*34+v*9)+.008*math.sin(v*40+u*7),lp(.18,1.02,v)),70,90);v=np.asarray(g.vertices).copy();e=np.abs(v[:,0])>.40;v[e,1]-=(np.abs(v[e,0])-.40)*2.2;return [(trimesh.Trimesh(v,g.faces,process=False),None,PL_['peri'],'cloth','blk')]
def thp(P,y,z=.10,x=-.10):return poser(dict(F_,**P))(np.array([[x,y,z]]),'h_trou')[0]
def grip(P):
    n=thp(P,-.10,.05)-thp(P,-.10,.15);n/=np.linalg.norm(n);a,b=thp(P,-.05)-n*.035,thp(P,-.15)-n*.035;p=hold2(P,a,'R',(.55,-.1,.8),tuple(n));s=hold2(P,b,'L',(-.8,-.1,.35),tuple(n));return dict(p,shL=s['shL'],elL=s['elL'],twL=s['twL'])
def nurse_(P):return [x[:2]+((NT if x[4] in('dslv','dtop','h_trou') else NH if x[4]=='dhij' else x[2]),)+x[3:] for x in doc(P)]
CW=camera(74,11,208,(.44,.43,-.21))
if __name__=='__main__':
    base=ward()+hbed();A=grip(PRW);E=dict(PRP,waist=(43,0,0),neck=(10,-36,4),shR=(6,0,12),elR=(-16,0,0),shL=(6,0,-16),elL=(-12,0,0));o={}
    N=dict(root=(.52,FL_+.90,.22),rroot=(0,-112,0),waist=(30,0,0),neck=(4,6,0),shL=(-20,0,-10),shR=(-20,0,10),elL=(-40,0,0),elR=(-40,0,0),sc=.98,sx=.88);wr=poser(dict(F_,**E))(np.array([[.27,.33,.0]]),'h_skinc')[0];NA=hold(N,wr+np.array([.03,.055,.02]),'R',down=(-.8,-.5,-.1),dn=.1)
    PA=dict(brow=-1.,mouth=.55,o=.35);L=[('p0',A,None,PA,None),('p1',dict(A,waist=(51,0,0),neck=(22,-28,10)),None,dict(PA,o=.05,mouth=.3),None),('q0',A,N,dict(PA,o=.8,mouth=.15,gaze=.003),dict(brow=.3,mouth=.05)),('q1',A,N,dict(PA,o=.8,mouth=.15,gaze=.003),dict(brow=.4,mouth=.55)),('e0',E,NA,dict(brow=.2,mouth=.05,o=1.,gaze=.003),dict(brow=.3,mouth=.05)),('e1',E,NA,dict(brow=.2,mouth=.05,o=.1),dict(brow=.4,mouth=.5))]
    if q:L=[L[i] for i in(0,2,4)]
    for n,P,D_,f,g in L:
        r=shot(base+hers(P)+blanket(P)+(nurse_(D_) if D_ else []),CW,aon=AO,faces=(('fskin',f),)+((('dskin',g),) if D_ else ()));o[n]={k:r[k] for k in('f','s','r','lcd','win','cal')};print(n,round(time.time()-t0),flush=True)
    if not q:pickle.dump(o,open(Q_+'a/ward.pkl','wb'))
    cv2.imwrite(Q_+'t/ward.png',np.concatenate([flatv(x) for x in o.values()],1)[...,::-1])
