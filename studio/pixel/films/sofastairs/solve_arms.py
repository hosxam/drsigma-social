import sys;sys.path.insert(0,'/home/claude/px/vid/sofastairs')
from room import *
from scipy.optimize import minimize
v=np.asarray(O._C['h_skinc'][0][1].vertices)
def hand(s):
    k=isarm(v)&(v[:,0]*s>0)&(v[:,1]<.09);q=v[k];c=q.mean(0);tip=q[np.argsort(q[:,1])[:20]].mean(0);print(s,c.round(3),tip.round(3),q.min(0).round(3),q.max(0).round(3));return c,(tip-c)/np.linalg.norm(tip-c)
def solve(s,base,tgt,nrm,fin,x0,wf=.15,wn=.5,lim=(25,45,-5,70)):
    c,f=hand(s);sd='L' if s>0 else 'R';n0=np.array([0,0,1.]);Q=np.array([c+n0*.03,c+n0*.06,c+f*.08+n0*.03]);nrm=np.array(nrm,float);nrm/=np.linalg.norm(nrm);fin=np.array(fin,float);fin/=np.linalg.norm(fin)
    def e(a):
        P=dict(base);P['sh'+sd]=a[:3];P['el'+sd]=a[3:6];P['tw'+sd]=a[6];o=poser(P)(Q,'h_skinc');n=(o[1]-o[0])/.03;u=(o[2]-o[0])/.08;return 60*((o[0]-tgt)**2).sum()+wn*((n-nrm)**2).sum()+wf*((u-fin)**2).sum()+3e-5*(max(0,abs(a[1])-lim[0])**2+max(0,abs(a[4])-lim[1])**2+max(0,a[3]-lim[2])**2+max(0,abs(a[5])-lim[3])**2+max(0,abs(a[6]-60)-110)**2)+1e-6*((np.array(a)-x0)**2).sum()
    best=None
    for d in range(6):
        r=np.random.default_rng(d);m=minimize(e,np.array(x0)+r.normal(0,12,7)*(d>0),method='Powell',options=dict(maxiter=6000,xtol=1e-3,ftol=1e-7));best=m if best is None or m.fun<best.fun else best
    a=best.x;P=dict(base);P['sh'+sd]=a[:3];P['el'+sd]=a[3:6];P['tw'+sd]=a[6];o=poser(P)(Q,'h_skinc');print(sd,best.fun,o[0].round(3),((o[1]-o[0])/.03).round(2),((o[2]-o[0])/.08).round(2),a.round(1));return {'sh'+sd:[float(z) for z in a[:3].round(1)],'el'+sd:[float(z) for z in a[3:6].round(1)],'tw'+sd:float(round(a[6],1))}
w=SKN.vertices;K=w[(np.abs(w[:,0])<.05)&(np.abs(w[:,1]-.45)<.03)];print("chest z",K[:,2].max())
zc=K[:,2].max()+.022
A=solve(-1,{},(.015,.43,zc),(0,0,-1),(.85,.45,-.1),(-20,0,0,-125,0,-60,0),lim=(25,25,-5,75))
B=dict(hipL=(-88,0,0),hipR=(-88,0,0),knL=(88,0,0),knR=(88,0,0))
L=solve(1,B,(.13,.120,.30),(0,-1,.0),(-.25,0,1),(-15,0,4,-50,0,-10,170),.15,.3,(10,15,-20,30));R=solve(-1,B,(-.13,.120,.30),(0,-1,0),(.25,0,1),(-15,0,-4,-50,0,10,170),.15,.3,(10,15,-20,30))
open(HERE+'arms.py','w').write(f'KLA={A}\nLAPL={L}\nLAPR={R}\n')
