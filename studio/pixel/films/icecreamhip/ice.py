"""ice cream: waffle cone (open, with a dark inside), strawberry scoop with a frilly skirt; cone along +y, rim at y=0, ball centre above"""
from lad import *
WAF=hx('2e1206 54260c 7e3f14 a55c20 c67c30 de9c48 edb964 f7d288 fde6b0 fff5d8 ffffff');SCP=hx('4a0a26 7a1a40 a83058 cc4c72 e46c8c f28ea4 faaebc ffccd4 ffe2e6 fff2f4 ffffff');VAN=hx('5a3a1c 8a6430 b48c4c d4b06c e8cc8c f4e0ac fcefca fff8e4 fffcf2 ffffff ffffff')
def conem(R=.5,L=2.6,nu=150,nv=200,wall=.05):
    def f(u,v):
        y=-L*u;r=R*(1-u)**.96+.012;a=2*np.pi*v;q=u*L/R;p=a*8/np.pi/2*2;g1=(p+q*2.1)%1;g2=(p-q*2.1)%1;g=min(abs(g1-.5),abs(g2-.5));d=.030*(1-min(1,(.5-max(abs(g1-.5),abs(g2-.5)))/.13))*(1-u)**.5
        lip=.05*math.exp(-(u*L/.10)**2);rr=r+d+lip;return (rr*math.sin(a),y,rr*math.cos(a))
    def h(u,v):a=2*np.pi*v;y=-L*.55*u;r=(R-wall)*(1-.55*u);return (r*math.sin(a),y,r*math.cos(a))
    o=grid(f,nu,nv);i=grid(h,30,100);rim=grid(lambda u,v:((R+.062-(wall+.062)*u)*math.sin(2*np.pi*v),.010*math.sin(math.pi*u),(R+.062-(wall+.062)*u)*math.cos(2*np.pi*v)),5,120);return cat(o,rim),i
def scoopm(R=.62,seed=2):
    m=trimesh.creation.icosphere(6);v=np.asarray(m.vertices);n=.030*vn(v,3.,seed)+.026*np.abs(vn(v*[1,2.2,1],7.,seed+3))+.010*vn(v,17.,seed+5);a=np.arctan2(v[:,0],v[:,2]);y=v[:,1]
    sk=np.exp(-((y+.62)/.17)**2);n+=sk*(.13+.05*np.sin(a*7+1.3*np.sin(a*3))+.03*np.sin(a*13+1));w=v*(1+n[:,None])*R;w[:,1]=np.maximum(w[:,1],-.80*R);w[:,1]+=.60*R;return trimesh.Trimesh(w,m.faces,process=False)
def flecks(m,n=60,seed=4):
    r=np.random.default_rng(seed);v=np.asarray(m.vertices);nn_=np.asarray(m.vertex_normals);i=r.choice(np.flatnonzero(v[:,1]>.0),n);return cat(*[ball(v[j]+nn_[j]*-.004,(r.uniform(.018,.034),r.uniform(.012,.022),r.uniform(.018,.034))) for j in i])
FLK=hx('3a0416 640a28 8c1438 b0244a c83c5c de5c74 f08a98 fcb8c0 ffd8dc fff0f0 ffffff')
def iparts(T=lambda v:v,scoop=True,cone=True,**k):
    o=[];tr=lambda m:trimesh.Trimesh(T(np.asarray(m.vertices)),m.faces,process=False)
    if cone:a,b=conem(**k);o+=[(tr(a),np.asarray(a.vertices)*.1,WAF,'x','cone'),(tr(b),None,WAF[:5],'x','inside')]
    if scoop:s=scoopm();o+=[(tr(s),np.asarray(s.vertices)*.1,SCP,'gloss2','scoop'),(tr(flecks(s)),None,FLK,'x','fleck')]
    return o
def fist():
    C={2:(34,46,30),3:(38,48,30),4:(42,48,32),5:(46,46,32),1:(4,16,26)};S={2:3,3:1,4:-2,5:-5,1:-6};import grip as G_
    h,J=G_.norm(*G_.hand(C,S));R=np.array([[0,1,0],[-1,0,0],[0,0,1.]]);return trimesh.Trimesh(np.asarray(h.vertices)@R.T,h.faces,process=False)
